#pragma once
// NIGHT TAPES: 16 embedded sounds, chosen from the real preset menu; the SEQ sounds bring their sequence and play it
// on PLAY alone. Levels, peaks and the silence after the notes are checked on a render of each.
static bool nightTapesTests(){
 const auto names=CinematicBank::names("NIGHT TAPES");
 if(names.size()!=16){std::cerr<<"Night Tapes: expected 16 sounds, found "<<names.size()<<"\n";return false;}
 constexpr int rate=48000,seconds=16;
 int sequenced=0;
 for(const auto& name:names){
  std::unique_ptr<juce::AudioProcessor> processor(createPluginFilter());
  auto xml=CinematicBank::load(name);if(!xml||xml->getStringAttribute("bank")!="NIGHT TAPES"){std::cerr<<"Night Tapes: unreadable "<<name<<"\n";return false;}
  for(auto* child:xml->getChildIterator()){auto* param=dynamic_cast<juce::RangedAudioParameter*>(parameterOf(*processor,child->getStringAttribute("id").toRawUTF8()));const float value=float(child->getDoubleAttribute("value"));
   if(!param||!std::isfinite(value)||value<param->getNormalisableRange().start||value>param->getNormalisableRange().end){std::cerr<<"Night Tapes: invalid "<<child->getStringAttribute("id")<<" in "<<name<<"\n";return false;}}
  {std::unique_ptr<juce::AudioProcessorEditor> editor(processor->createEditor());bool picked=false;
   std::function<void(juce::Component&)> select=[&](juce::Component& c){if(picked)return;if(auto* combo=dynamic_cast<juce::ComboBox*>(&c))for(int i=0;i<combo->getNumItems();++i)if(combo->getItemText(i)==name){combo->setSelectedId(combo->getItemId(i),juce::sendNotificationSync);picked=true;return;}
    for(auto* child:c.getChildren())select(*child);};select(*editor);
   if(!picked){std::cerr<<"Night Tapes: missing from the menu: "<<name<<"\n";return false;}}
  juce::MemoryBlock saved;processor->getStateInformation(saved);auto state=juce::AudioProcessor::getXmlFromBinary(saved.getData(),int(saved.getSize()));
  const bool seq=name.startsWith("SEQ");
  if(state->getStringAttribute("soundName")!=name||state->hasAttribute("bank")){std::cerr<<"Night Tapes: state after loading "<<name<<"\n";return false;}
  if(seq&&state->getStringAttribute("sequence")!=xml->getStringAttribute("sequence")){std::cerr<<"Night Tapes: sequence not loaded: "<<name<<"\n";return false;}
  processor->setRateAndBufferSizeDetails(rate,256);processor->prepareToPlay(rate,256);
  auto setPlay=[&](bool on){if(auto* p=dynamic_cast<juce::RangedAudioParameter*>(parameterOf(*processor,"seqPlay")))p->setValueNotifyingHost(on?1.f:0.f);};
  juce::MidiBuffer score;const auto note=[&](int pitch,double start,double duration){score.addEvent(juce::MidiMessage::noteOn(1,pitch,.8f),int(start*rate));score.addEvent(juce::MidiMessage::noteOff(1,pitch),int((start+duration)*rate));};
  if(!seq){if(name.startsWith("PAD")||name.startsWith("BRASS")){for(int p:{48,55,60,63})note(p,0,5);}else{const int line[]={45,48,52,55,53,52,48,45};for(int n=0;n<8;++n)note(line[n]+(name.startsWith("LEAD")?24:0),n*.6,.5);}}
  else{setPlay(true);++sequenced;}
  double energy=0,tail=0,peak=0;
  for(int start=0;start<rate*seconds;start+=256){if(seq&&start>=rate*6)setPlay(false); // PLAY for six seconds, then stop
   juce::AudioBuffer<float> audio(2,256);juce::MidiBuffer midi;midi.addEvents(score,start,256,-start);processor->processBlock(audio,midi);
   for(int c=0;c<2;++c)for(int i=0;i<256;++i){const float x=audio.getSample(c,i);if(!std::isfinite(x))return false;peak=std::max(peak,double(std::abs(x)));if(start+i<rate*5)energy+=x*x;if(start+i>=rate*(seconds-1))tail+=x*x;}}
  const double rms=std::sqrt(energy/(rate*5*2)),tailRms=std::sqrt(tail/(rate*2));
  std::cout<<"TAPES "<<name<<": rms "<<juce::Decibels::gainToDecibels(rms)<<" peak "<<juce::Decibels::gainToDecibels(peak)<<" tail "<<juce::Decibels::gainToDecibels(tailRms)<<" dBFS\n";
  if(rms<.02||rms>.25||peak>.995||tailRms>rms*.02+.00001){std::cerr<<"Night Tapes: level or release check failed: "<<name<<"\n";return false;}
 }
 if(sequenced!=6){std::cerr<<"Night Tapes: expected 6 sequences\n";return false;}
 std::cout<<"PASS Night Tapes: 16 embedded sounds from the menu, 6 with their sequence, levels and tails\n";return true;
}
