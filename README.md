# practice-grounded-summarizer

Kişisel hazırlık ve öğrenme projesi. Hiçbir işverenle ilgisi yok, sadece genel bir teknik pratik: herkese açık, anonim tıbbi metinlerden kaynağa bağlı (grounded) özet üretmek.

Küçük pipeline: bir tıbbi metni özetle, her cümlenin alıntısını kaynakta kodla doğrula, başarısızsa tekrar dene.

## Kurulum (Mac, terminal)

```
cd practice-grounded-summarizer
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env     # sonra .env içine kendi OpenAI anahtarını yaz
export $(grep -v '^#' .env | xargs)
```

`.env` dosyasını asla git'e ekleme (.gitignore'da zaten var).

## Veri

`data/mtsamples.csv`: yaklaşık 5.000 anonim tıbbi transkripsiyon (CC0, Kaggle "Medical Transcriptions", Tara Boyle).
Sütunlar: description, medical_specialty, sample_name, transcription, keywords.
33 satırda transcription boş, onları ele.

Doğrudan indirme linki (zip içinde zaten var):
https://github.com/salgadev/medical-nlp/raw/master/data/mtsamples.csv

## Klasörler

- `src/grounded_summarizer/state.py`   : graph'ın ortak state'i
- `src/grounded_summarizer/nodes.py`   : düğümler (özetle, kontrol et)
- `src/grounded_summarizer/graph.py`   : düğümleri ve koşullu kenarı bağlayan graph
- `tests/`                     : pytest testleri (önce deterministik alıntı kontrolü)
- `evals/run_eval.py`          : küçük eval (10-15 metin)

## Plan

1. State'i tasarla (kodu sen yaz).
2. Alıntı kontrol fonksiyonu + testleri (LLM yok).
3. Özetle düğümü (structured output).
4. Graph: özetle, kontrol et, koşullu kenar (en fazla 2 tekrar).
5. Mini eval: kaç özet ilk seferde geçti, kaçı tekrar gerektirdi, kaçı başarısız.
