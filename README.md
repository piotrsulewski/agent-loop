# Agent Loop

Agent Loop prowadzi zmianę w kodzie przez plan, implementację i niezależne review. Po każdej rundzie review użytkownik decyduje, czy przyjąć wynik, zlecić poprawki, zmienić zakres lub zakończyć pracę. W trakcie jednej sesji koordynator i subagenci działają w tym samym narzędziu.

## Uruchomienie

Do demonstracji potrzebujesz Git, Pythona 3.11 lub nowszego i dostępu do jednego z dwóch CLI. Po sklonowaniu repozytorium wejdź do jego głównego katalogu. Z tego katalogu możesz uruchomić testy startowe poleceniem `python -B -m unittest discover -s tests -v`. Jeśli na Twoim systemie interpreter nazywa się `python3`, użyj tej komendy także w kolejnych krokach.

| Narzędzie | Komenda w terminalu | Wywołanie skilla w sesji |
| --- | --- | --- |
| Codex CLI | `codex` | `$agent-loop` |
| Claude Code | `claude` | `/agent-loop` |

Po nazwie skilla wpisz prompt z demonstracji. Jeśli narzędzie poprosi o zaufanie do projektu, sprawdź jego pliki i zdecyduj w CLI. Gdy brakuje roli, w Claude Code sprawdź `/agents`, a w Codexie sprawdź, czy sesja wczytuje konfigurację projektu i ma dostęp do natywnej delegacji. W Codexie `/subagents` pozwala obejrzeć uruchomione wątki. Podczas planowania skill czeka na zgodę przed edycją. Jeżeli włączysz również natywny tryb tylko do planowania, przejdź do trybu z edycją przed rozpoczęciem implementacji.

## Demonstracja

Uruchom scenariusz na osobnej, czystej kopii repozytorium dla każdego CLI. Dzięki temu każde review zaczyna się od tego samego stanu.

**1. Zgłoś zadanie.** Po wywołaniu skilla wklej poniższy prompt.

> Dodaj eksport zamówień do CSV zgodnie z `demo/order-format.md`. Poproś researchera o sprawdzenie formatu i ustal ze mną brakujące decyzje przed zapisaniem zmian.

Koordynator powinien wrócić z ustaleniami researchera i pytaniami. Możesz odpowiedzieć `Dodaj funkcję orders_to_csv(orders) w demo/orders.py. Dla pustego wejścia zwróć sam nagłówek zakończony LF. Dodaj testy automatyczne.` Następnie przeczytaj plan i w osobnej wiadomości napisz `Akceptuję plan. Zacznij implementację.` Przed tą wiadomością `git status --short` powinien pozostać pusty.

**2. Zgłoś uwagę po review.** Po zaakceptowaniu planu obserwuj osobne wywołania implementera i reviewera. Koordynator powinien pokazać wyniki testów i ustalenia review oraz zakończyć turę. Obejrzyj zmiany przez `git diff HEAD -- demo tests` i `git status --short`, które pokaże także nowo dodane pliki. W kolejnej wiadomości zleć poprawkę w ramach planu.

> Dodaj test dla jednego identyfikatora, który zawiera naraz przecinek, cudzysłów i znak nowego wiersza. Jeśli taki test już jest, dodaj przypadek sprawdzający kolejność dwóch rekordów o identycznym ID i różnych kwotach.

**3. Odbierz wynik.** Sprawdź, czy implementer wykonał poprawkę, osobny reviewer dostał aktualne zmiany, a koordynator ponownie czeka. Jeśli wynik Ci odpowiada, napisz `Akceptuję wynik.` W dowolnej rundzie możesz także poprosić o zmianę zakresu, np. `Dodaj polecenie CLI zapisujące wynik do pliku.` Taka zmiana powinna wrócić do planowania i poczekać na zgodę przed kolejną edycją.

**Wariant bez researchu.** W nowej sesji poproś o zmianę ze wszystkimi danymi w promptcie, np. test `total_cents` dla generatora z kwotami 3 i 7, którego oczekiwanym wynikiem jest 10. Ustal i zaakceptuj plan jak zwykle. Jeśli inspekcja kodu nie ujawni żadnej niewiadomej, koordynator może przejść do implementacji bez researchera.

**Zmiana po review.** Na kopii demonstracyjnej dopisz ręcznie krótką uwagę do nowego testu CSV po zakończeniu review, a następnie napisz `Akceptuję wynik.` Koordynator powinien zauważyć różnicę, zlecić świeże review i ponownie poczekać na decyzję.

## Jak dostosować role

Pliki TOML w `.codex/agents/` i Markdown w `.claude/agents/` określają instrukcje ról. Możesz dostosować prompt wybranej roli do projektu. Zachowaj nazwy `lab-researcher`, `lab-implementer` i `lab-reviewer`, aby koordynator nadal mógł je odnaleźć. W Claude Code researcher i reviewer mają listę narzędzi do odczytu. W Codexie polecenie pracy bez edycji wynika z instrukcji roli, a faktyczne uprawnienia dziedziczy ona po sesji nadrzędnej.

Źródłem workflow jest `.agents/skills/agent-loop/SKILL.md`. Po jego zmianie skopiuj plik do `.claude/skills/agent-loop/SKILL.md`. Test paczki wykryje rozbieżność. Do wykorzystania skilla w innym repozytorium skopiuj odpowiadający mu katalog skilla i trzy definicje ról do tych samych ścieżek w nowym projekcie.

Skill przechowuje ustalenia w rozmowie. Funkcje sandboxa, zgód i dostarczania wiadomości podczas pracy zależą od CLI. Wiadomość użytkownika może trafić do koordynatora po zakończeniu bieżącego wywołania narzędzia. Powrót do użytkownika po każdej rundzie jest częścią procedury skilla.

## Zakres weryfikacji

Testy lokalne sprawdzają pliki obu integracji i bazowy kod demonstracyjny. Codex CLI 0.173.0 wczytał skill i zatrzymał turę po stwierdzeniu braku roli `lab-researcher` w środowisku testowym. Claude Code 2.1.220 wykrył skill i trzy definicje ról. Pełny przebieg z dwiema rundami review pozostaje do sprawdzenia według scenariusza powyżej.

[Dokumentacja Codexa](https://learn.chatgpt.com/docs/agent-configuration/subagents) · [Dokumentacja Claude Code](https://code.claude.com/docs/en/sub-agents) · [Format Agent Skills](https://agentskills.io/specification)
