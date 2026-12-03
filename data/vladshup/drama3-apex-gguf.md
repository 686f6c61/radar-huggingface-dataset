# vladshup/drama3-apex-gguf

## Resumen

Drama 3 APEX GGUF es una derivación cuantizada del modelo de síntesis de voz `fishaudio/drama-3` (revisión `78e5ab7`), publicada por el usuario vladshup. No se trata de un modelo nuevo ni de un fine-tuning: son pesos GGUF de precisión mixta preparados para inferencia local con llama.cpp, manteniendo la arquitectura original intacta, incluidos los 256 expertos enrutados del modelo base. El objetivo es hacer viable la generación de voz con clonación en hardware de consumo, algo imposible con el checkpoint original en FP8/BF16 (69,4 GB en F16).

El modelo base es un TTS conversacional con arquitectura MoE de aproximadamente 34.700 millones de parámetros totales, desarrollado por Fish Audio (39 AI, INC.). Esta versión cuantizada reduce el peso del backbone a entre 10,29 GB (2,55 bpw) y 11,06 GB (2,74 bpw), más un proyector multimodal (`mmproj`) de 1,45-2,02 GB que contiene la torre de códebooks, el decodificador Fish DAC y, en la variante q8_0, el codificador de códec necesario para clonación de voz.

La relevancia actual radica en que permite ejecutar un TTS de gran tamaño con clonación de voz y calidad cercana al original en una GPU de 16 GB, con un factor de tiempo real (RTF) de 0,377 (2,65× tiempo real) en una RTX 5060 Ti. El autor lo orienta explícitamente a la generación de audiolibros en ruso, con un conjunto de calibración construido sobre seis libros de ficción en ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer para TTS (modelo base Drama 3 de Fish Audio), con torre de códebooks y decodificador Fish DAC en el `mmproj` |
| Parametros totales | 34.676.863.616 (~34,7 B) |
| Parametros activos | no disponible (el modelo base conserva 256 expertos enrutados; no se especifica el número de activos por token) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantizacion | GGUF de precisión mixta: backbone `Q2_K`/`IQ2_XS` (variante 2,55 bpw) y `Q2_K`/`Q3_K` sin IQ (variante 2,74 bpw); `mmproj` en `q8_0` y `q4_k`; incluye `imatrix_full.gguf` |
| Idiomas soportados | ruso (el autor calibra y documenta con textos en ruso; el resto de idiomas del modelo base no se detalla) |
| Licencia | Fish Audio Community License v1.0 (license: other) |
| Formato de pesos | GGUF (llama.cpp), con ficheros auxiliares `imatrix_full.gguf`, `calib.txt`, mapas de tensores y scripts de reproducción |

## Arquitectura y entrenamiento

El modelo base Drama 3 es un TTS de arquitectura MoE con 256 expertos enrutados y aproximadamente 34,7 B de parámetros totales. Esta publicación no modifica la arquitectura ni aplica fine-tuning: es una conversión de precisión pura. El pipeline de cuantización documentado consta de tres pasos: (1) conversión del checkpoint original FP8/BF16 a GGUF F16 con `convert_hf_to_gguf.py` (733 tensores, 69,4 GB); (2) construcción de una importance matrix con `llama-imatrix` sobre unos 147.000 tokens de seis libros de ficción en ruso más prompts de TTS, calculada sobre el modelo completo con 256 expertos para que las formas de los tensores coincidan; (3) cuantización con `llama-quantize --tensor-type-file <map> --imatrix ...`, aplicando una asignación por tensor de estilo APEX: mayor precisión en expertos compartidos y capas de borde, y cuantización más agresiva en los expertos enrutados intermedios.

La innovación técnica principal es esa asignación de precisión por tensor guiada por importancia, que permite bajar a 2,55-2,74 bits por peso manteniendo los 256 expertos (a diferencia de otras cuantizaciones que podan expertos, como la variante LattifAI 2bpw-k192 con 192 expertos). El `mmproj` separado encapsula la torre de códebooks, el decodificador Fish DAC y, en la versión q8_0, el codificador de códec usado para clonación de voz. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) en ruso, orientada a fragmentos largos de texto (el autor recomienda `n_predict` ≈ 3500 para chunks de ~1200 caracteres).
- Clonación de voz: el `mmproj` en q8_0 incluye el codificador de códec necesario para clonar una voz de referencia.
- Generación por chunks con prompts de hablante (`<|speaker:0|>`) y modo `raw_prompt`.
- Control de muestreo mediante `temperature`, `top_p` y `top_k` (el ejemplo usa 1.0 / 0.9 / 30).
- Servido como endpoint HTTP compatible con la API `/tts` de `llama-server` (tag `endpoints_compatible`).
- Integración con llama.cpp, lo que habilita despliegue local sin dependencias de servicios en la nube.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo thinking; el pipeline es exclusivamente text-to-speech.

## Casos de uso

- Producción de audiolibros en ruso: el modelo está calibrado con seis libros de ficción en ese idioma y el autor publica una aplicación Windows específica (`drama3-audiobook-studio`); se generarían capítulos por chunks de ~1200 caracteres con `n_predict` ≈ 3500 para evitar cortes.
- Clonación de voz para narración personalizada: usando el `mmproj` q8_0 se puede registrar una voz de referencia y sintetizar texto nuevo con ese timbre, útil para narradores o podcasters que quieran mantener una voz consistente.
- Doblaje y localización de contenido al ruso: el modelo permite generar pistas de voz a partir de guiones, con control de temperatura y top-p para ajustar expresividad.
- Generación de voz en local con privacidad: al ejecutarse con llama.cpp sobre una GPU de consumo, el audio no sale del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Prototipado de asistentes conversacionales con voz: el endpoint `/tts` de `llama-server` se puede integrar en una pipeline que reciba texto de un LLM y devuelva WAV.
- Pruebas A/B de cuantizaciones: el repositorio incluye dos backbones (2,55 y 2,74 bpw) y dos `mmproj` (q8_0 y q4_k) intercambiables, lo que permite comparar calidad y velocidad en el mismo hardware.
- Investigación sobre cuantización de MoE para audio: los mapas de tensores, la imatrix y los scripts (`make_map.py`, `make_calib2.py`) permiten reproducir y modificar la asignación de precisión.

## Benchmarks y rendimiento

El autor publica una tabla de velocidad (RTF) medida en una RTX 5060 Ti de 16 GB, con 5 chunks, seed 42, clon M4 y `mmproj` q4_k:

| Backbone | RTF | Tiempo real |
|---|---:|---:|
| APEX 2,5 bpw | 0,377 | 2,65× |
| LattifAI 2bpw-k192 | 0,404 | 2,47× |
| LattifAI 3bpw-k192 | 0,747 | 1,34× |

No se han publicado resultados de benchmarks de calidad (MOS, WER, similitud de hablante) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el backbone ocupa 10,29 GB (2,55 bpw) o 11,06 GB (2,74 bpw); hay que sumar el `mmproj` (2,02 GB en q8_0 o 1,45 GB en q4_k) y el contexto KV. En total, entre ~12 y ~14 GB para la configuración recomendada.
- El autor recomienda el `mmproj` q8_0 en GPUs de 16 GB; con q4_k el consumo baja ~0,6 GB con calidad "casi idéntica al oído".
- Cabe en GPU de consumo de 16 GB: la medición de referencia se hizo en una RTX 5060 Ti 16 GB. No se documentan pruebas en GPUs de 8-12 GB.
- Para GPUs profesionales (A100, H100) no hay datos publicados, aunque por tamaño cabría holgadamente; el cuello de botella sería el ancho de banda y no la VRAM.
- Despliegue: llama.cpp mediante `llama-server` (ejemplo con `-ngl 99 -c 4096 --port 9931`) y endpoint `/tts`. No se mencionan vLLM, TGI ni Ollama.
- Rendimiento medido: RTF 0,377 (2,65× tiempo real) con APEX 2,5 bpw en RTX 5060 Ti 16 GB. No se publica throughput en tokens/s ni latencia por chunk.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RTF (RTX 5060 Ti) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama 3 APEX 2,5 bpw (este) | ~34,7 B totales, 256 expertos | no disponible | 0,377 | Fish Audio Community v1.0 | GGUF en HF |
| LattifAI 2bpw-k192 | no disponible (192 expertos) | no disponible | 0,404 | no disponible | cuantización alternativa |
| LattifAI 3bpw-k192 | no disponible (192 expertos) | no disponible | 0,747 | no disponible | cuantización alternativa |
| fishaudio/drama-3 (original) | ~34,7 B totales, 256 expertos | no disponible | no disponible (69,4 GB en F16) | Fish Audio Community v1.0 | checkpoint FP8/BF16 |

La comparativa se limita a las variantes del mismo modelo base porque la información proporcionada no incluye otros TTS comparables (p. ej. XTTS, Fish Speech, Kokoro). No se dispone de datos de calidad comparada entre estas variantes.

## Limitaciones y advertencias

- La licencia Fish Audio Community License v1.0 no autoriza servicios alojados (sección III(c)); es imprescindible revisar `FISH_AUDIO_LICENSE.txt` antes de cualquier uso comercial o de ofrecer el modelo como API.
- El modelo está calibrado y documentado para ruso; el rendimiento en otros idiomas no está verificado en esta publicación.
- La cuantización a 2,55-2,74 bpw puede degradar la calidad de voz respecto al checkpoint original; el autor la describe como "muy buena" pero no aporta métricas objetivas.
- El valor `max_new_tokens=500` publicado por Fish Audio es para streaming corto; con chunks largos trunca el texto, por lo que hay que usar `n_predict` ≈ 3500. Es un caveat operativo importante en producción.
- No hay datos publicados sobre sesgos, alucinaciones (en TTS, artefactos o pronunciación incorrecta) ni robustez ante texto fuera de dominio.
- El repo tiene 1 like y fue creado y actualizado el mismo día (30-11-2026), lo que sugiere una validación comunitaria todavía muy limitada.
- No se documentan requisitos de hardware por debajo de 16 GB de VRAM; en GPUs menores el rendimiento es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vladshup/drama3-apex-gguf
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Licencia: https://huggingface.co/vladshup/drama3-apex-gguf/blob/main/FISH_AUDIO_LICENSE.txt
- Aplicación de audiolibros (Windows): https://github.com/vladshup/drama3-audiobook-studio
