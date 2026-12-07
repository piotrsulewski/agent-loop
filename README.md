# Agent Loop

Agent Loop prowadzi zmianę w kodzie przez plan, implementację i niezależne review. Po każdej rundzie review użytkownik decyduje, czy przyjąć wynik, zlecić poprawki, zmienić zakres lub zakończyć pracę. W trakcie jednej sesji koordynator i subagenci działają w tym samym narzędziu.

## Instalacja i uruchomienie

### Z tego repozytorium

Jeśli masz już lokalną kopię projektu, przejdź do jej głównego katalogu. Gdy otrzymasz link do repozytorium, podstaw go zamiast `URL_REPOZYTORIUM` i uruchom:

```bash
git clone URL_REPOZYTORIUM agent-loop
cd agent-loop
```

Skill i role są zapisane w repozytorium. Codex wykrywa `.agents/skills/`, a Claude Code `.claude/skills/`. W aplikacji desktopowej Codexa otwórz sklonowany katalog jako projekt. W terminalu użyj jednej z poniższych komend. [Wykrywanie skilli w Codexie](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) · [Skille projektowe w Claude Code](https://code.claude.com/docs/en/skills#choose-where-skills-load)

| Narzędzie | Komenda w terminalu | Wywołanie skilla w sesji |
| --- | --- | --- |
| Codex CLI | `codex` | `$agent-loop` |
| Claude Code | `claude` | `/agent-loop` |

Po nazwie skilla wpisz prompt z demonstracji. Jeśli narzędzie poprosi o zaufanie do projektu, sprawdź jego pliki przed podjęciem decyzji. Gdy brakuje roli, w Claude Code sprawdź `/agents`, a w Codexie sprawdź, czy sesja wczytuje konfigurację projektu i ma dostęp do natywnej delegacji. W Codex CLI `/subagents` pozwala obejrzeć uruchomione wątki. Podczas planowania skill czeka na zgodę przed edycją. Jeżeli włączysz również natywny tryb tylko do planowania, przejdź do trybu z edycją przed rozpoczęciem implementacji.

### W innym repozytorium

Skopiuj katalog skilla i trzy pliki ról z repozytorium `agent-loop` do tych samych ścieżek w projekcie docelowym.

| Narzędzie | Katalog skilla | Definicje ról |
| --- | --- | --- |
| Codex | `.agents/skills/agent-loop/` | `.codex/agents/lab-*.toml` |
| Claude Code | `.claude/skills/agent-loop/` | `.claude/agents/lab-*.md` |

Możesz też otworzyć projekt docelowy w Codexie i wkleić ten prompt. Wstaw ścieżkę do lokalnej kopii albo URL repozytorium, do którego agent ma dostęp.

> Dodaj Agent Loop do bieżącego repozytorium. Źródło skilla to `ŚCIEŻKA_LUB_URL`. Skopiuj `.agents/skills/agent-loop/` do tej samej ścieżki w bieżącym projekcie. Skopiuj też `lab-researcher.toml`, `lab-implementer.toml` i `lab-reviewer.toml` z `.codex/agents/` źródła do `.codex/agents/` projektu. Zachowaj istniejące pliki. Jeśli plik docelowy o tej samej nazwie ma inną zawartość, pokaż mi konflikt przed nadpisaniem. Na końcu sprawdź, czy `SKILL.md` i trzy definicje ról są na miejscu.

Po skopiowaniu wybierz w Codexie `$agent-loop`. Jeśli skill się nie pojawi, rozpocznij nową sesję w projekcie. Aby udostępnić go zespołowi, dołącz skopiowane pliki do commita.

### Codex w przeglądarce

Codex Cloud wczytuje skille zapisane w repozytorium. Udostępnij repozytorium z plikami skilla środowisku Codex Cloud, uruchom w nim zadanie i wpisz `Użyj skilla agent-loop z .agents/skills/agent-loop/SKILL.md`. Kolejne decyzje o planie i review przesyłaj w tym samym zadaniu. [Środowiska Codex Cloud](https://learn.chatgpt.com/docs/environments/cloud-environments#current-limitations) · [Kontynuowanie zadania w Codex Cloud](https://help.openai.com/en/articles/20001545-using-codex-cloud)

Pełna pętla wymaga dostępu do niestandardowych ról z `.codex/agents/`. Dokumentacja opisuje te role dla lokalnych klientów Codexa, więc pełny przebieg w przeglądarce pozostaje niepotwierdzony. Na początek poproś o uruchomienie `lab-researcher`, żeby odczytał `demo/order-format.md` i podał kolumny CSV. Jeśli rola jest niedostępna, koordynator zgłosi blokadę. [Dokumentacja subagentów](https://learn.chatgpt.com/docs/agent-configuration/subagents)

## Demonstracja

Do lokalnego demo potrzebujesz Git i Pythona 3.11 lub nowszego. Uruchom `python -B -m unittest discover -s tests -v` z głównego katalogu repozytorium. Jeśli interpreter nazywa się u Ciebie `python3`, użyj tej nazwy. Scenariusz uruchom na czystej kopii repozytorium.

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

Źródłem workflow jest `.agents/skills/agent-loop/SKILL.md`. Po jego zmianie skopiuj plik do `.claude/skills/agent-loop/SKILL.md`. Test paczki wykryje rozbieżność.

Skill przechowuje ustalenia w rozmowie. Funkcje sandboxa, zgód i dostarczania wiadomości podczas pracy zależą od CLI. Wiadomość użytkownika może trafić do koordynatora po zakończeniu bieżącego wywołania narzędzia. Powrót do użytkownika po każdej rundzie jest częścią procedury skilla.

## Zakres weryfikacji

Testy lokalne sprawdzają pliki obu integracji i bazowy kod demonstracyjny. Codex CLI 0.173.0 wczytał skill i zatrzymał turę po stwierdzeniu braku roli `lab-researcher` w środowisku testowym. Claude Code 2.1.220 wykrył skill i trzy definicje ról. Pełny przebieg z dwiema rundami review pozostaje do sprawdzenia według scenariusza powyżej.

[Dokumentacja Codexa](https://learn.chatgpt.com/docs/agent-configuration/subagents) · [Dokumentacja Claude Code](https://code.claude.com/docs/en/sub-agents) · [Format Agent Skills](https://agentskills.io/specification)
