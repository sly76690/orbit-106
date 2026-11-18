#pragma once
#include <juce_core/juce_core.h>
#include <CinemaData.h>

// Embedded, portable add-on banks (MIDNIGHT SIGNALS, NIGHT TAPES). Each preset names its bank in its "bank" attribute
// (none: MIDNIGHT SIGNALS). Existing factory programs and disk sounds keep their IDs.
class CinematicBank {
public:
 static juce::String nameAt(int index) {
  return juce::String::fromUTF8(OrbitCinemaData::originalFilenames[index]).upToLastOccurrenceOf(".orbitpreset", false, false);
 }
 static juce::StringArray names() {
  juce::StringArray result;
  for(int i=0;i<OrbitCinemaData::namedResourceListSize;++i)result.add(nameAt(i));
  result.sort(true);return result;
 }
 static juce::StringArray banks() {return {"MIDNIGHT SIGNALS","NIGHT TAPES"};}
 // The bank of an embedded sound, read once from the presets themselves ("" when the name is not embedded).
 static juce::String bankOf(const juce::String& name) {
  static const auto table=[]{juce::StringPairArray found;
   for(int i=0;i<OrbitCinemaData::namedResourceListSize;++i){int size=0;const auto* data=OrbitCinemaData::getNamedResource(OrbitCinemaData::namedResourceList[i],size);
    const auto xml=data?juce::XmlDocument::parse(juce::String::fromUTF8(data,size)):nullptr;found.set(nameAt(i),xml?xml->getStringAttribute("bank","MIDNIGHT SIGNALS"):juce::String("MIDNIGHT SIGNALS"));}
   return found;}();
  return table.containsKey(name)?table[name]:juce::String();
 }
 static juce::StringArray names(const juce::String& bank) {juce::StringArray result;for(const auto& n:names())if(bankOf(n)==bank)result.add(n);return result;}
 static bool contains(const juce::String& name) {
  for(int i=0;i<OrbitCinemaData::namedResourceListSize;++i)if(nameAt(i)==name)return true;
  return false;
 }
 static std::unique_ptr<juce::XmlElement> load(const juce::String& name) {
  for(int i=0;i<OrbitCinemaData::namedResourceListSize;++i)if(nameAt(i)==name){
   int size=0;const auto* data=OrbitCinemaData::getNamedResource(OrbitCinemaData::namedResourceList[i],size);
   return data?juce::XmlDocument::parse(juce::String::fromUTF8(data,size)):nullptr;
  }
  return {};
 }
};
