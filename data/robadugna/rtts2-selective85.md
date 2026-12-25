# robadugna/rtts2-selective85

## Resumen

`robadugna/rtts2-selective85` es un checkpoint de síntesis de voz (text-to-speech) en amárico con clonación de voz zero-shot, construido sobre `IndexTeam/IndexTTS-2` mediante técnicas de model merging. El autor combina un fine-tune en amárico con los pesos originales de IndexTTS-2 para recuperar calidad en inglés sin perder la capacidad de leer amárico de forma natural, resolviendo el problema clásico de degradación de idioma original tras el fine-tuning.

El repositorio replica toda la estructura auxiliar de IndexTTS-2 (decodificador s2mel, clasificador emocional Qwen 0.6B, tokenizador SentencePiece de 28.000 piezas, cachés de w2v-bert-2.0, BigVGAN, MaskGCT y campplus) con el checkpoint GPT sustituido por la versión fusionada. El tamaño total del repo es de 20,0 GB.

Es relevante porque ilustra una técnica de merging específica y reproducible (trim TIES con `k` variable por profundidad, 0.60 en capas tempranas y 0.25 en tardías, más una corrección escalar de sesgo en el token de parada) para modelos de voz con fine-tunes de bajo recurso. El repositorio tiene 82 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (basada en IndexTTS-2: modelo GPT autorregresivo + decodificador semántico-a-mel s2mel + vocoder BigVGAN) |
| Parametros totales | No disponible (checkpoint GPT de 3,6 GB; Qwen 0.6B emocional; repo total 20,0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `.pth` y `.safetensors` en precisión original; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | am (amárico), en (inglés), om (oromo), ti (tigriña) |
| Licencia | `indextts2-license` (other), heredada de IndexTTS-2 |
| Formato de pesos | `.pth` (checkpoints GPT y s2mel), `.safetensors` (cachés w2v-bert-2.0 y MaskGCT), `.pt` (BigVGAN, feat matrices) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `IndexTeam/IndexTTS-2` posteriormente fusionado con el checkpoint original mediante un esquema de merging por profundidad. El delta `W_finetune - W_stock` está muy concentrado: el coseno entre ambos es 0.989 y el 20 % superior de coordenadas acumula el 68 % de la energía del delta. Sobre esta observación, la fusión aplica un trim estilo TIES que conserva solo los deltas grandes y revierte la deriva difusa al modelo original: `W = W_stock + delta * (|delta| >= quantile(1 - k))`. El parámetro `k` varía con la profundidad de las capas: 0.60 en las capas tempranas (que cargan la lectura de tokens y necesitan más fine-tune) y 0.25 en las tardías (que gobiernan prosodia y naturalidad y toman más stock).

El repositorio incluye tres checkpoints GPT alternativos: `gpt_selective85.pth` (merge anterior con máscara por activación, top 85 % protegido), `gpt_graded.pth` (TIES trim con k graduado) y `gpt_ftsv_d2_sb15.pth`, el predeterminado, que añade al merge F-TSV un sesgo escalar `mel_head.bias[8193] += 1.5` sobre el token de parada para eliminar el corte sin fade al final del audio. El decodificador s2mel, el clasificador emocional Qwen 0.6B, los `feat1.pt`/`feat2.pt`, `wav2vec2bert_stats.pt` y el vocoder BigVGAN se mantienen idénticos al upstream. El tokenizador SentencePiece de 28.000 piezas (`bpe_28000.model`) sustituye al de 12.000 piezas del upstream; el archivo `bpe.model` del repo es una copia del primero para compatibilidad con el loader.

## Capacidades

- Síntesis de voz (text-to-speech) en amárico con vocabulario de oromo y tigriña, con recuperación de calidad en inglés.
- Clonación de voz zero-shot a partir de audio de referencia.
- Control emocional mediante el clasificador Qwen 0.6B y las matrices de emoción incluidas (`feat1.pt`, `feat2.pt`).
- Preservación del registro de tono (pitch) de la voz de referencia: en el checkpoint `gpt_ftsv_d2_sb15`, la relación p50 de f0 entre salida y referencia se sitúa en 0.98–1.17, frente a 0.70–0.94 en la familia `graded`.
- Repositorio autocontenido: incluye las cachés auxiliares necesarias (`w2v-bert-2.0`, `bigvgan`, `MaskGCT`, `campplus`) bajo `hf_cache/` para evitar descargas en el primer arranque.
- No se documenta soporte de tool calling, agentes, visión ni audio de entrada analítico más allá del audio de referencia para clonación.

## Casos de uso

- Locución en amárico para medios y educación: el checkpoint lee texto amárico de forma natural (SECS frente a referencia de 0.851 en `gpt_graded`, 0.843 en `gpt_selective85`) y el `gpt_ftsv_d2_sb15` mantiene el registro de tono de la voz de referencia, adecuado para narración de contenidos formativos.
- Doblaje y localización con voz de un hablante: la clonación zero-shot permite reproducir una voz concreta en inglés y amárico con el mismo timbre, útil en proyectos multilingües de bajo presupuesto.
- Asistentes de voz en mercados etiópicos: el modelo cubre amárico, oromo y tigriña con vocabulario compartido, y por tanto puede atender consultas en las principales lenguas de Etiopía con una única instancia.
- Producción de audiolibros con control emocional: las matrices `feat1.pt`/`feat2.pt` y el clasificador Qwen permiten modular emoción (enfado, calma, alegría, sorpresa); las mediciones SECS del checkpoint predeterminado son .865 (angry), .839 (calm), .798 (happy) y .792 (surprised).
- Lenguaje accesible y lectura de documentos en amárico para personas con discapacidad visual, aprovechando la naturalidad de lectura reportada.
- Generación de muestras para estudios de voz y análisis prosódico: el repo incluye una muestra en inglés y otra en amárico en `samples/`, útil para validación rápida cualitativa antes de desplegar.

## Benchmarks y rendimiento

| Modelo | SECS amárico | SECS inglés | SER arousal spread | Nota |
|---|---|---|---|---|
| `gpt_graded.pth` | 0.851 | 0.837 | 0.294 | merge TIES trim con k 0.60→0.25 |
| `gpt_selective85.pth` | 0.843 | 0.785 | 0.293 | merge con máscara por activación, top 85 % protegido |
| `gpt_ftsv_d2_sb15.pth` | no disponible para lectura global | no disponible para lectura global | no disponible global | SECS por emoción: angry .865, calm .839, happy .798, surprised .792 |

No se publican en la información disponible resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar de ASR/WER; las métricas reportadas son SECS frente a referencia (calculadas con campplus) y dispersión de arousal del SER.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint GPT ocupa 3,6 GB, el decodificador `s2mel.pth` 1,2 GB, el clasificador Qwen 0.6B 1,2 GB, w2v-bert-2.0 2,32 GB y BigVGAN 449 MB; el pico de memoria en inferencia no está documentado en la información proporcionada.
- GPU recomendadas: no disponible (no se especifican A100, H100, RTX 4090 ni otras).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repo sigue la convención de IndexTTS-2 (checkpoint `.pth`, `config.yaml` con `gpt_checkpoint`, `number_text_tokens: 28000` y `bpe_model: bpe_28000.model`), por lo que se despliega con el código del árbol fuente de IndexTTS-2. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `robadugna/rtts2-selective85` | no disponible | no disponible | am, en, om, ti | indextts2-license | Hugging Face, 82 descargas |
| `IndexTeam/IndexTTS-2` (upstream) | no disponible | no disponible | no disponible en la info | indextts2-license | Hugging Face, base del modelo |
| `gpt_graded.pth` (mismo repo) | 3,6 GB (GPT) | no disponible | am, en, om, ti | indextts2-license | incluido en el mismo repo |
| `gpt_selective85.pth` (mismo repo) | 3,6 GB (GPT) | no disponible | am, en, om, ti | indextts2-license | incluido en el mismo repo |

No se dispone de información sobre modelos comparables fuera de la familia IndexTTS-2 en la búsqueda proporcionada.

## Limitaciones y advertencias

- El idioma principal es el amárico; oromo y tigriña aparecen con "vocabulario compartido" y la model card no reporta métricas específicas para esas dos lenguas.
- La calidad del inglés recuperada depende del merge: `gpt_selective85` obtiene 0.785 en SECS inglés frente a 0.837 de `gpt_graded`, por lo que usar el checkpoint antiguo empeora notablemente el inglés.
- Riesgo de alucinación en TTS: no se documenta, pero los modelos autorregresivos de voz pueden producir artefactos, cortes o pronunciaciones incorrectas.
- Riesgo de deriva prosódica: el texto de la model card describe el problema de la familia `graded` en el que la línea "happy" sonaba como una voz distinta (relación de f0 de 0.70–0.94); el merge F-TSV es el que lo corrige.
- Restricciones de licencia: la licencia es `indextts2-license` (otra), no Apache/MIT; el uso comercial exige revisar el `LICENSE.txt` y el `LICENSE_ZH.txt` del repositorio, no se detalla en la información disponible si permite uso comercial.
- Tokenizador: mezclar el checkpoint con un tokenizador de 24.000 o 12.000 piezas provoca desalineación de la tabla de texto; debe usarse `bpe_28000.model` o `bpe.model` (copia idéntica).
- El repo ha sido modificado recientemente (2026-12-25) y tiene 0 likes; la validación se basa en escucha ciega del autor según la model card, no en pruebas independientes.
- No se documentan sesgos conocidos ni evaluación cuantitativa de sesgo lingüístico o de género.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robadugna/rtts2-selective85
- Modelo base: https://huggingface.co/IndexTeam/IndexTTS-2
- Licencia: https://huggingface.co/IndexTeam/IndexTTS-2/blob/main/LICENSE.txt
- Caché `facebook/w2v-bert-2.0`: https://huggingface.co/facebook/w2v-bert-2.0
- Caché `nvidia/bigvgan_v2_22khz_80band_256x`: https://huggingface.co/nvidia/bigvgan_v2_22khz_80band_256x
- Caché `amphion/MaskGCT`: https://huggingface.co/amphion/MaskGCT
- Caché `funasr/campplus`: https://huggingface.co/funasr/campplus
