# Synapsr/komz-mini-v1

## Resumen

Komz Mini v1 es un modelo de reconocimiento automático del habla (ASR) en bretón (`br`) y francés (`fr`), desarrollado por Synapsr como parte de la familia Komz 1.x. Se trata de un modelo FastConformer híbrido de 115 millones de parámetros derivado de `nvidia/stt_fr_fastconformer_hybrid_large_pc`, especializado en transcripción de bretón, incluida la variante vannetais/gwenedeg, con un peso total de repositorio de 0,7 GB y un paquete móvil de 194 MB.

Su relevancia radica en ofrecer transcripción offline de una lengua minoritaria con recursos muy limitados (bretón) en dispositivos de bajo consumo: el modelo reporta 156-202× RT sobre 4 hilos de CPU y está empaquetado para sherpa-onnx en formato ONNX con cuantización INT8/FP32. La arquitectura es un FastConformer híbrido con tokenizador BPE dedicado al bretón (vocabulario de 1024 tokens), entrenado mediante doble destilación de conocimiento.

Está diseñado para dictado en teclados de smartphone, dispositivos edge y aplicaciones de transcripción offline, y se distribuye bajo licencia CC-BY-4.0 con 50 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer Hybrid (transformer con convoluciones; arquitectura NeMo) |
| Parametros totales | 115 millones (aproximado, según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 y FP32 (formato ONNX para sherpa-onnx); la model card menciona bundle híbrido INT8/FP32 |
| Idiomas soportados | Bretón (`br`), incluida la variante vannetais/gwenedeg; francés (`fr`) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (librería sherpa-onnx); modelo base en formato NeMo |

## Arquitectura y entrenamiento

Komz Mini v1 es un FastConformer Hybrid de 115 millones de parámetros, una arquitectura que combina bloques convolucionales con atención tipo transformer y una cabeza híbrida CTC/transducer (la base declarada es `nvidia/stt_fr_fastconformer_hybrid_large_pc`). El tokenizador es un BPE dedicado al bretón con 1024 tokens, lo que permite cubrir de forma compacta la morfología de esta lengua.

El entrenamiento emplea doble destilación de conocimiento sin coste adicional en inferencia móvil: por un lado, destila las transcripciones de un "super-teacher" de tres arquitecturas (Komz Super-Teacher); por otro, aplica destilación de características del codificador de `Komz Pro v1` congelado, proyectando de 512 a 1024 dimensiones. El proceso de destilación se realizó sobre datos de audio en bretón y francés (composición detallada del dataset no disponible). No se indica en la información disponible si hubo etapas de RLHF o DPO, ni el número de tokens de audio de entrenamiento.

## Capacidades

- Transcripción automática del habla (speech-to-text) offline en bretón y francés.
- Reconocimiento de la variante dialectal vannetais/gwenedeg del bretón.
- Ejecución en CPU y GPU vía sherpa-onnx (INT8 y FP32).
- Inferencia en dispositivos móviles y edge de bajo consumo (paquete de 194 MB).
- Funcionamiento completamente offline, sin necesidad de red.
- Rendimiento de 156-202× RT en 4 hilos de CPU.
- No soporta tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje, es un modelo ASR puro.
- Requiere emparejarse con un VAD ligero (por ejemplo, Silero VAD) en flujos de audio continuo o música.

## Casos de uso

- Dictado por voz en teclados de smartphone: integración en teclados como Komz para transcribir dictado en bretón y francés sin conexión, gracias al paquete de 194 MB y la ejecución en CPU móvil a más de 150× RT.
- Aplicaciones de transcripción offline para comunidades bretonas: transcripción de notas de voz, entrevistas y grabaciones en zonas sin cobertura, con soporte de la variante vannetais que otros modelos no cubren.
- Archivo y accesibilidad de radio rural bretona: transcripción de programas y podcasts en bretón; la model card reporta 16,67 % de WER en radio verificada por expertos (Selaou), adecuado para indexación y búsqueda posterior.
- Herramientas de aprendizaje de bretón: transcripción de grabaciones de aprendices con la variante vannetais (14,05 % de WER en el test ciego) para retroalimentación de pronunciación y generación de subtítulos.
- Subtitulado en tiempo real en dispositivos edge: al ejecutarse offline a 156-202× RT en CPU, permite subtitular audio en directo en dispositivos domésticos o de campo sin GPU.
- Investigación lingüística en lenguas minoritarias: disponer de un ASR funcional en bretón con licencia CC-BY-4.0 permite crear corpus anotados y estudios dialectales a bajo coste.
- Asistentes de voz embebidos en vehículos o kioscos rurales: con VAD ligero (Silero VAD) y el modelo INT8, se puede montar un asistente de voz bilingüe bretón/francés en hardware sin GPU.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados). WER (%). Menor es mejor.

| Conjunto de evaluacion | WER Sherpa CPU INT8 | WER NeMo GPU |
|---|---:|---:|
| Public Gold Breton Rural Test (1,902 clips disjoints) | 40,04 | 39,82 |
| Selaou Expert Verified Breton Radio (363 clips) | 16,67 | no disponible |
| Vannetais / Gwenedeg Blind Test (559 clips) | 14,05 | 13,77 |
| Mozilla Common Voice 22.0 Breton Test (2,865 clips, 0 % leak) | 16,26 | no disponible |

La model card indica además un WER de 8,05 % en francés limpio (CPU, 300 clips) y un 37,4 % en "HardNegs RAW" sin VAD. También afirma una mejora de −6,93 puntos en CPU (−7,21 GPU) respecto a Komz Mini v0.5 en Vannetais y de −1,96 puntos en "Public Gold rural". No se publican resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 115 M de parámetros; en FP32 ocupa aproximadamente 0,5 GB y en INT8 unos 120-150 MB (no se da una cifra oficial de VRAM en la información disponible).
- Paquete de despliegue: 194 MB en la raíz del repositorio (bundle móvil); repositorio completo de 0,7 GB.
- GPU recomendadas: no se especifican; cualquier GPU con CUDA disponible permite ejecución vía NeMo. En CPU no requiere GPU.
- Cabe en GPU de consumo y en móviles; ejecuta en CPU de 4 hilos con 156-202× RT (0,04 s para transcribir 7,5 s de audio).
- Opciones de despliegue: sherpa-onnx (CPU INT8/FP32), NeMo sobre GPU, y por el formato ONNX puede integrarse en runtimes de inferencia compatibles.
- Latencia y throughput estimados: 156-202× RT en CPU con 4 hilos; la model card menciona además 183× RT en un test concreto.

## Comparativa con modelos similares

Según la matriz publicada por el autor (WER %, menor es mejor; entre paréntesis arquitectura y tamaño):

| Modelo | Arquitectura / tamano | Runtime | Public Gold Rural | Selaou Expert | Vannetais Blind | CV22 | Frances limpio | Licencia |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| Komz Mini v1 | FastConformer 115M | sherpa-onnx INT8 | 40,04 | 16,67 | 14,05 | 16,26 | 8,05 | cc-by-4.0 |
| Komz Pro v1 | Parakeet-TDT 627M | sherpa-onnx INT8 | 40,41 | 16,11 | 12,73 | 16,14 | 9,63 | no disponible |
| Komz Max v1.1 | Whisper Turbo 809M | CT2 | 33,29 | 12,55 | 10,30 | 11,00 | 5,07 | no disponible |
| gweltou/whisper-small-br | Whisper Small 244M | GPU | 40,43 | 37,01 | 39,56 | 27,66 | 106,12 | no disponible |
| gweltou/vosk-model-br | Kaldi/Vosk | CPU | 49,03 | 31,21 | 44,06 | 28,17 | 98,85 | no disponible |
| LumyAgency/bretagne-whisper-ct2 | Whisper Large | GPU | 56,21 | 13,96 | 33,25 | no comparable (leak) | 94,07 | no disponible |

Komz Mini v1 se compara favorablemente en tamaño (194 MB frente a cientos de MB o varios GB de las alternativas Whisper) y mantiene un francés limpio (8,05 %) mucho mejor que los modelos externos de bretón. En Vannetais y Common Voice supera a `gweltou/whisper-small-br` y `gweltou/vosk-model-br`. Como referencia, la model card afirma que supera a `gweltou/whisper-small-br`, `vosk` y `bretagne-whisper` en "Public Gold rural" con solo 194 MB.

## Limitaciones y advertencias

- WER alto en bretón rural: 40,04 % en el test Public Gold Breton Rural (1,902 clips), lo que implica errores frecuentes en audio rural o con ruido.
- Requiere VAD en producción: la model card advierte explícitamente de emparejar con un VAD ligero (Silero VAD) en audio continuo o música; el 37,4 % de "HardNegs RAW" sin VAD es un indicador de este problema.
- El bretón es una lengua minoritaria con datos limitados; el rendimiento puede degradarse en dialectos distintos a vannetais/gwenedeg o con acentos poco representados en entrenamiento.
- Sin datos de sesgos demográficos o lingüísticos publicados; el modelo ASR puede verse afectado por sesgos de los datos de origen (Common Voice, radio, grabaciones rurales).
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se han indicado restricciones adicionales en la información disponible.
- Las métricas de benchmark están declaradas por el autor y marcadas como `verified: false`; conviene validar en un conjunto propio antes de producción.
- La longitud de contexto y la composición exacta del dataset de entrenamiento no están disponibles.
- El repo tiene un 0 de likes y 50 descargas, por lo que la comunidad de validación externa es muy reducida.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-mini-v1
- Modelo base: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Komz Max v1.1 (familia): https://huggingface.co/Synapsr/komz-max-v1.1
- Komz Pro v1 (familia): https://huggingface.co/Synapsr/komz-pro-v1
- Komz Mini v0.5 (familia): https://huggingface.co/Synapsr/komz-mini-v0.5
- Plataforma Komz: https://komz.bzh
- Dataset de evaluación: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
