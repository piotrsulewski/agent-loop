# Format eksportu zamówień

Eksport zwraca tekst CSV z nagłówkiem `order_id,total_cents`. Każdy rekord kończy się znakiem LF. Zachowaj kolejność wejścia i zapisuj kwotę jako liczbę całkowitą w centach. Standardowe reguły CSV obowiązują dla identyfikatorów zawierających przecinek, cudzysłów lub znak nowego wiersza.

Dla dwóch zamówień o identyfikatorach `A-1` i `A-2` oczekiwany tekst ma postać `order_id,total_cents\nA-1,1299\nA-2,200\n`.

Interfejs eksportu i zachowanie dla pustej listy wymagają decyzji użytkownika. Istniejąca funkcja `total_cents` służy do obliczania sumy i jest używana niezależnie od eksportu.
