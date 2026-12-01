# Grounded Summarizer / Dayanaklı Özetleyici

**EN:** A small practice project: an LLM summarizes a medical note, and every summary sentence must be backed by an exact quote from the note. Plain code checks each quote against the source. Failed quotes are sent back to the model for one retry.
**TR:** Küçük bir pratik proje: bir yapay zeka modeli tıbbi bir notu özetler ve her özet cümlesinin yanına nottan birebir bir alıntı koymak zorundadır. Düz kod her alıntıyı kaynakla karşılaştırır. Bulunamayan alıntılar bir kez daha denenmek üzere modele geri gönderilir.

Personal learning project with public data. Not related to any employer or client.
Herkese açık veriyle yapılmış kişisel öğrenme projesi. Hiçbir işveren ya da müşteriyle ilgisi yoktur.

---

## English

### How it works

```
START -> summarize -> check -> decide
                                 no bad quotes          -> done
                                 bad quotes, attempt<2  -> summarize (retry with feedback)
                                 bad quotes, attempt=2  -> failed
```

- `summarize` calls the model (LangChain `ChatOpenAI`, structured output) and returns a list of `{sentence, quote}`. On a retry it also receives the quotes that were not found.
- `check` is deterministic code. A quote passes only if it appears in the source note. Whitespace is normalized, everything else must match exactly.
- The flow is a LangGraph state graph. A conditional edge creates the retry loop.

### File map

| File | Purpose |
|---|---|
| `src/grounded_summarizer/state.py` | Shared state: source note, summary, bad quotes, attempt count, status |
| `src/grounded_summarizer/nodes.py` | `summarize` (model call) and `check` (quote verification) |
| `src/grounded_summarizer/graph.py` | The LangGraph flow: nodes, edges, retry decision |
| `tests/` | Unit tests for the quote check |
| `evals/run_eval.py` | Runs the graph on 12 sampled notes and counts outcomes |
| `try_*.py` | Small step-by-step scripts used while building |

### Concepts

- **Grounding:** every claim in the output must point to evidence in the source.
- **Deterministic check:** plain code, no model. Same input always gives the same answer.
- **State:** the shared data object that flows through the graph. Each node returns only the fields it changed.
- **Conditional edge:** a decision point in the graph (done, retry, or fail).
- **Eval:** run the whole system on many examples and count outcomes. One example proves nothing.

### Limits

- The check proves a quote exists in the note. It does not prove the quote is not misleading in context. A human expert must stay the final author.
- Results vary between runs because model output is not deterministic.
- Retrying rewrites the whole summary, not only the failed lines. A better design would keep verified lines and regenerate only the failed ones.

### Evaluation (12 notes per run)

Model: `gpt-5.4-mini`. Notes sampled from MTSamples, shorter than 3000 characters.

| Setup | Passed first try | Passed after retry | Failed |
|---|---|---|---|
| First prompt, sample A (two runs) | 9 / 9 | 1 / 2 | 2 / 1 |
| Prompt asks for short, continuous quotes, sample A | 11 | 1 | 0 |
| Same prompt, new sample B | 10 | 1 | 1 |

Failed cases I inspected: the model joined non-adjacent parts of the note into one quote. The check rejected them correctly. The prompt change reduced this but did not remove it. Next step: a code-level length limit on quotes. Sample A was also used to tune the prompt, so sample B is the fairer number.

### Run it

```
pip install -r requirements.txt
cp .env.example .env        # put your own OPENAI_API_KEY in .env
export $(grep -v '^#' .env | xargs)

PYTHONPATH=src pytest                      # unit tests for the check
PYTHONPATH=src python evals/run_eval.py    # small eval
```

### Data

MTSamples medical transcription samples (CC0), from the "Medical Transcriptions" dataset on Kaggle.

---

## Türkçe

### Nasıl çalışır

```
BAŞLA -> summarize (özetle) -> check (kontrol) -> karar
                                 kötü alıntı yok          -> done (tamam)
                                 kötü alıntı var, deneme<2 -> summarize'a geri dön (geri bildirimle)
                                 kötü alıntı var, deneme=2 -> failed (başarısız)
```

- `summarize` modeli çağırır (LangChain `ChatOpenAI`, yapılandırılmış çıktı) ve `{sentence, quote}` listesi alır. Yeniden denemede, bulunamayan alıntılar da modele söylenir.
- `check` deterministik koddur. Bir alıntı ancak kaynak notta geçiyorsa kabul edilir. Fazla boşluklar tekleştirilir, geri kalan her şey birebir eşleşmelidir.
- Akış bir LangGraph durum grafiğidir. Koşullu ok, yeniden deneme döngüsünü oluşturur.

### Dosya haritası

| Dosya | Ne işe yarar |
|---|---|
| `src/grounded_summarizer/state.py` | Ortak kutu: not, özet, kötü alıntılar, deneme sayısı, durum |
| `src/grounded_summarizer/nodes.py` | `summarize` (model çağrısı) ve `check` (alıntı doğrulama) |
| `src/grounded_summarizer/graph.py` | LangGraph akışı: adımlar, oklar, yeniden deneme kararı |
| `tests/` | Alıntı kontrolü için otomatik testler |
| `evals/run_eval.py` | Grafiği 12 örnek not üzerinde çalıştırıp sonuçları sayar |
| `try_*.py` | Projeyi kurarken kullandığım küçük adım adım deneme dosyaları |

### Kavramlar

- **Dayanaklılık (grounding):** çıktıdaki her iddia, kaynaktaki bir kanıta işaret etmelidir.
- **Deterministik kontrol:** model yok, düz kod var. Aynı girdi her zaman aynı sonucu verir.
- **State (durum):** grafiğin içinde dolaşan ortak veri kutusu. Her adım sadece değiştirdiği alanları geri verir.
- **Koşullu ok:** grafikte bir karar noktası (tamam, tekrar dene ya da başarısız).
- **Eval (değerlendirme):** tüm sistemi birçok örnekte çalıştırıp sonuçları saymak. Tek bir örnek hiçbir şeyi kanıtlamaz.

### Sınırlar

- Kontrol, alıntının notta var olduğunu kanıtlar. Alıntının bağlam içinde yanıltıcı olmadığını kanıtlamaz. Son yazar bir uzman olmalıdır.
- Model çıktısı deterministik olmadığı için sonuçlar çalıştırmalar arasında değişir.
- Yeniden deneme özetin tamamını baştan yazdırır, sadece hatalı satırları değil. Daha iyi tasarım, doğrulanmış satırları saklayıp sadece başarısızları yeniden yazdırmak olurdu.

### Değerlendirme (her çalıştırmada 12 not)

Model: `gpt-5.4-mini`. Notlar MTSamples veri setinden, 3000 karakterden kısa olanlardan seçildi.

| Durum | İlk denemede geçen | Yeniden denemeyle geçen | Başarısız |
|---|---|---|---|
| İlk prompt, örneklem A (iki çalıştırma) | 9 / 9 | 1 / 2 | 2 / 1 |
| Kısa ve kesintisiz alıntı isteyen prompt, örneklem A | 11 | 1 | 0 |
| Aynı prompt, yeni örneklem B | 10 | 1 | 1 |

İncelediğim başarısız örneklerde model, notun bitişik olmayan parçalarını tek alıntı olarak birleştirmişti. Kontrol bunları doğru şekilde reddetti. Prompt değişikliği bu hatayı azalttı ama ortadan kaldırmadı. Sıradaki adım: alıntı uzunluğuna kodla sınır koymak. Örneklem A prompt'u ayarlamak için de kullanıldığından, örneklem B daha adil bir sayıdır.

### Çalıştırma

```
pip install -r requirements.txt
cp .env.example .env        # kendi OPENAI_API_KEY anahtarını .env içine yaz
export $(grep -v '^#' .env | xargs)

PYTHONPATH=src pytest                      # kontrol için otomatik testler
PYTHONPATH=src python evals/run_eval.py    # küçük değerlendirme
```

### Veri

MTSamples tıbbi transkripsiyon örnekleri (CC0), Kaggle'daki "Medical Transcriptions" veri setinden.