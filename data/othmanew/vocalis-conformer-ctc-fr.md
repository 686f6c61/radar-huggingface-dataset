# OthmaneW/vocalis-conformer-ctc-fr

## Resumen

Vocalis Conformer CTC FR (`OthmaneW/vocalis-conformer-ctc-fr`) es un modelo de reconocimiento automático del habla (ASR) para francés, desarrollado por OthmaneW como motor del proyecto Vocalis, una aplicación de dictado local y offline para Windows. Se trata de un modelo entrenado desde cero (sin pesos preentrenados) con arquitectura Conformer y cabeza CTC, de tan solo 8,4 millones de parámetros, lo que lo sitúa en la categoría de modelos ultraligeros orientados a ejecución en CPU.

El modelo emplea un espectrograma log-Mel de 80 bandas, submuestreo convolucional ×4 y 16 bloques Conformer con atención de posiciones relativas mediante RoPE e InterCTC. El vocabulario es un tokenizador BPE de 500 subtokens aprendido sobre las transcripciones, y el decodificado combina búsqueda por haz CTC con un modelo de lenguaje BPE de 4-gramas y una segunda pasada fonética/Viterbi embebida en el checkpoint.

Su relevancia radica en que demuestra que un modelo ASR de francés entrenado íntegramente desde cero, con 100 h de datos y entrenado en una GPU de consumo (AMD Radeon RX 9060 XT vía DirectML), puede alcanzar un WER del 22,5 % en un subconjunto de test de Multilingual LibriSpeech francés y ejecutarse a 59× tiempo real en CPU. Está pensado para dictado offline en escritorio, no para transcripción de alta precisión en servidor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer + CTC (16 bloques, anchura 144, 4 cabezas, RoPE, InterCTC) |
| Parámetros totales | 8,4 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (segmentos de audio de 1 a 20 s durante el entrenamiento) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Francés (fr) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`modele_maison.pt`, checkpoint de ~43,8 MB con LM y corrector embebidos) |

## Arquitectura y entrenamiento

La entrada es un espectrograma log-Mel de 80 bandas con ventanas de 25 ms y paso de 10 ms. Tras un submuestreo convolucional ×4, el encoder aplica 16 bloques Conformer de anchura 144, con 4 cabezas de atención de posiciones relativas mediante RoPE y convolución de núcleo 15. La cabeza CTC opera sobre un vocabulario BPE de 500 subtokens aprendido sobre las transcripciones. El decodificado usa búsqueda por haz CTC guiada por un modelo de lenguaje BPE de 4-gramas (`modele/langue.py`) y una segunda pasada fonética/Viterbi (`modele/correcteur.py`).

El entrenamiento se realizó desde cero con 100 h de Multilingual LibriSpeech francés (CC BY 4.0), tomando un enunciado de cada diez del corpus para maximizar la cobertura de hablantes, con enunciados de 1 a 20 s. Se entrenó en una AMD Radeon RX 9060 XT vía DirectML durante aproximadamente 19 h para el modelo base (40 pasadas, 99 336 pasos, arranque de 3 500 pasos, InterCTC 0,3, SpecAugment a partir del paso 8 000), seguido de 1 200 pasos de adaptación diferenciada robusta al ruido. Una adaptación posterior al micrófono del usuario (90 frases, ~4 min) mezclada con 3 500 audiolibros limpios y 800 con ruido (SNR 10–24 dB) produjo el checkpoint v1.0.0, con tasas de aprendizaje 4× menores en capas léxicas altas y estadísticas de BatchNorm1d congeladas.

## Capacidades

- Reconocimiento automático del habla en francés, en minúsculas y sin puntuación.
- Decodificado por haz CTC con modelo de lenguaje BPE de 4-gramas embebido.
- Segunda pasada fonética/Viterbi para corrección de hipótesis.
- Adaptación a la voz del usuario mediante fine-tuning diferenciado por profundidad.
- Robustez al ruido mediante entrenamiento con audiolibros ruidosos (SNR 10–24 dB).
- Inferencia offline en CPU con factor de tiempo real de ~0,017 (búsqueda por haz + LM) o ~0,006 (gloutón).
- No soporta tool calling, agentes, visión, audio de entrada más allá de la transcripción ni razonamiento multi-paso.

## Casos de uso

- Dictado por voz offline en escritorio Windows: el modelo es el motor de la aplicación Vocalis, con inferencia local en CPU a 59× tiempo real, adecuado para escribir texto en aplicaciones sin conexión a internet ni envío de audio a la nube.
- Transcripción de notas de voz personales: segmentos de 1 a 20 s en francés se transcriben con el checkpoint adaptado a la voz del usuario, reduciendo el WER del 71,2 % al 38,8 % en grabaciones de micrófono.
- Procesado por lotes de audiolibros en francés: con 100 h de datos de entrenamiento procedentes de MLS, el modelo transcribe audiolibros limpios con un WER del 22,5 % en el subconjunto de test, suficiente para indexación y búsqueda aproximada.
- Integración en pipelines de accesibilidad: al ejecutarse en CPU con 8,4 M de parámetros y ~43,8 MB de checkpoint, puede embeberse en aplicaciones de escritorio para subtitulado o control por voz sin GPU.
- Prototipado de ASR desde cero para investigación: el repositorio incluye tokenizador BPE, banco de filtros Mel, encoder Conformer y decodificador, lo que sirve como referencia reproducible para experimentos de ASR ligero en francés.
- Transcripción de audio con ruido moderado: el modelo entrenado con audiolibros ruidosos (SNR 10–24 dB) obtiene un WER del 14,3 % en un ejemplo bruité fuera de dominio, útil para grabaciones de campo con calidad irregular.
- Filtrado previo en sistemas de voz: el bajo coste computacional permite usarlo como primera etapa de transcripción rápida antes de un modelo mayor, o para detectar actividad de voz y transcribir borradores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Modelo / Conjunto | WER | Precisión de palabras (1 − WER) | CER |
|---|---|---|---|
| Vocalis `modele_maison.pt` (v1.0.0, haz + LM BPE 4-gramas) — MLS test (485 enunciados) | 22,5 % | 77,6 % | 10,6 % |
| Vocalis base v2 promediado + LM BPE 4-gramas — MLS test (485) | 21,3 % | 78,8 % | 10,0 % |
| Vocalis base (v0, glouton sin LM) — MLS test (485) | 26,5 % | 73,5 % | 11,2 % |
| Whisper small (244 M, 680 000 h) — MLS test (485) | 13,7 % | 86,3 % | 5,7 % |
| Vocalis `modele_maison.pt` (v1.0.0) — `samples/exemple_fr.wav` (limpio, fuera de dominio) | 0,0 % | 100,0 % | 0,0 % |
| Vocalis `modele_maison.pt` (v1.0.0) — `samples/exemple_fr_bruit.wav` (con ruido) | 14,3 % | 85,7 % | 6,8 % |

Adaptación a la voz real de micrófono (`samples/ma_voix/`, 8 frases de test nunca vistas):

| Medida | Base (v0) | 1.ª adaptación | v1.0.0 (`modele_maison.pt`) |
|---|---|---|---|
| WER sobre la voz de micrófono | 71,2 % | 55,0 % | 38,8 % (30,5 % en conjunto de control) |
| Precisión de palabras (1 − WER) | 28,8 % | 45,0 % | 61,3 % (69,5 % en control) |
| CER sobre la voz de micrófono | 44,0 % | 28,9 % | 22,2 % (15,6 % en control) |
| WER sobre los 485 audiolibros MLS | 26,5 % | 29,4 % | 22,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint ocupa ~43,8 MB y el modelo base tiene 8,4 M de parámetros, por lo que cabe en memoria de CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una AMD Radeon RX 9060 XT vía DirectML.
- Cabe en GPU de consumo: sí, por tamaño; el modelo está diseñado para ejecutarse en CPU.
- Opciones de despliegue: inferencia autónoma con PyTorch/NumPy (`modele/inference.py`, clase `Transcripteur`), descarga vía `huggingface_hub`, integración en la aplicación Vocalis para Windows. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real ≈ 0,017 en CPU con haz + LM (59× más rápido que tiempo real) y ≈ 0,006 en decodificado gloutón.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / datos | WER MLS test (fr) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vocalis Conformer CTC FR v1.0.0 | 8,4 M | Segmentos de 1–20 s; 100 h MLS fr | 22,5 % | No disponible | Hugging Face y GitHub (Vocalis) |
| Whisper small | 244 M | 680 000 h | 13,7 % | No disponible en la información | OpenAI / Hugging Face |
| Vocalis base v2 promediado | No disponible (misma familia) | 100 h MLS fr | 21,3 % | No disponible | Repositorio Vocalis |
| Vocalis base v0 (glouton sin LM) | No disponible (misma familia) | 100 h MLS fr | 26,5 % | No disponible | Repositorio Vocalis |

## Limitaciones y advertencias

- Solo francés, en minúsculas y sin puntuación; la puntuación debe restaurarse en la aplicación Vocalis mediante comandos de voz o una relectura local opcional con Ollama.
- WER del 22,5 % en MLS test, muy por encima de Whisper small (13,7 %), por lo que no es adecuado para transcripción de alta precisión sin revisión.
- En voz de micrófono el WER sube al 38,8 % (30,5 % en control), lo que limita su uso en dictado sin adaptación previa.
- Los datos personales usados para la adaptación al micrófono no se publican, lo que impide reproducir el checkpoint v1.0.0 exactamente.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El modelo está entrenado con un subconjunto de MLS (un enunciado de cada diez), lo que reduce la cobertura de dominios y acentos frente a modelos entrenados con corpus mayores.
- El checkpoint embebe el modelo de lenguaje BPE de 4-gramas y el corrector fonético Viterbi, lo que aumenta el tamaño (~43,8 MB) respecto al modelo base.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo CTC puro sin decoder generativo, el riesgo es menor que en modelos seq2seq, pero no hay datos publicados.
- Sesgos conocidos no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/OthmaneW/vocalis-conformer-ctc-fr
- Repositorio GitHub Vocalis: https://github.com/OthmaneW37/Vocalis
- Release v1.0.0: https://github.com/OthmaneW37/Vocalis/releases/tag/v1.0.0
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
