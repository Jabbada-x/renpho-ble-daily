# Renpho BLE für Home Assistant mit täglichem CSV-Export

Diese Variante exportiert pro Profil die letzte Messung jedes Tages. Die ES-26M-W wurde noch nicht am Gerät getestet. Siehe auch die [Originaldokumentation](UPSTREAM.md).

## Installation und Datenspeicherung

Renpho ES-26M-W • lokale Home-Assistant-Variante  
Basis https://github.com/ronnnnnnnnnnnnn/renpho_fitness_scale_ble  
Stand 1cf3b6c, MIT. Änderungen in coordinator.py und daily.py.  
ES-26M mit FCC ID 2A26P-ESCS20MA2 bestätigt, -W ungeprüft.  
  
1. Home Assistant ab 2026.1 sichern. Bluetooth einrichten, bei Bedarf  
   aktiven ESPHome Bluetooth-Proxy im Bad verwenden. Vorhandene Messungen  
   zuerst mit der App synchronisieren. Danach App schließen.  
2. Den Ordner custom_components aus dem ZIP mit /config/custom_components  
   zusammenführen. Andere Integrationen erhalten. Kontrolliere den Pfad  
   /config/custom_components/renpho_fitness_scale_ble/manifest.json  
   Keine zweite Installation derselben Integration per HACS vornehmen.  
   Updates des Originals überschreiben die Anpassungen.  
3. Home Assistant neu starten. Die Waage kurz betreten. Unter Einstellungen  
   → Geräte & Dienste die Entdeckung bestätigen oder Integration hinzufügen  
   → Renpho Fitness Scale BLE wählen. kg einstellen, eigenes Profil mit  
   passendem Gewichtsbereich anlegen. Bei manueller Protokollwahl QN zuerst  
   testen. Bei Problemen Bluetooth am Handy vorübergehend ausschalten.  
4. Über Konfigurieren die maximale Anzahl gespeicherter Messungen je Nutzer  
   auf 1000 setzen (Standard 100). Wiegen, bis die Anzeige stabil ist.  
   Gewichtssensor und CSV prüfen. Unklare Messungen zuerst zuweisen.  
   Die Option zum Leeren des Waagenspeichers wurde deaktiviert. Zum Wiegen  
   sollte HA in Reichweite sein. Offline-Nachlieferung ist nicht garantiert.  
  
Die Datei /config/renpho_tage_&lt;Eintrags-ID&gt;.csv enthält sensible Daten  
aller Profile im Klartext. Zugriff und Sicherungen entsprechend schützen.  
Bei Aktualisierung der Messhistorie wird sie neu geschrieben. Sie enthält  
die letzte zugewiesene Messung pro lokalem Kalendertag und Profil.  
Körperfett bleibt leer, falls im Datensatz nicht vorhanden. Keine Werte  
für Tage ohne Messung. Gelöschte oder aus der Historie herausgefallene  
Werte entfallen auch in der CSV. Für dauerhafte Aufbewahrung regelmäßig  
separat sichern. Bei Deinstallation die CSV bei Bedarf selbst löschen.  
