# Petrouil/cohere-transcribe-2.0-nano-greek

## Resumen

Cohere Transcribe 2.0 Nano — Greek Enhanced es un ajuste fino del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicado por el usuario independiente Petrouil. Mantiene la arquitectura original de 456 millones de parámetros y el inventario de 14 idiomas, pero mejora de forma medible el rendimiento en griego: el WER macro sobre cuatro conjuntos de evaluación baja del 9,29 % al 8,44 % (una mejora relativa del 9,2 % sobre 10.062 clips y 19,04 horas de audio). No es un lanzamiento oficial de Cohere, sino un derivado independiente.

El modelo resuelve el problema de la transcripción precisa de griego en entornos donde un sistema grande no es viable: ofrece marcas de tiempo por palabra, selección automática de idioma y carga estándar con Transformers. Además del checkpoint principal en FP16 (873 MiB), el autor publica dos representaciones opcionales: una ruta de decodificación optimizada para CUDA (FastDecoder, 1,68× más rápida en GPU) y una versión ONNX INT4 de 465 MiB para CPU (2,08× más rápida, con una penalización de precisión medida de 9,76 % frente a 9,32 % de WER en una cohorte de 450 clips).

Es relevante ahora porque demuestra que un ajuste fino pequeño y bien evaluado sobre un modelo base compacto puede superar al original en un idioma concreto sin sacrificar el multilingüismo, y porque ofrece rutas de despliegue cuantizadas listas para producción en CPU y GPU. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (cohere_asr_v2) |
| Parametros totales | 455.985.527 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (almacenamiento) / FP32 (ejecución); ONNX INT4 (encoder, decoder y cache en 4 bits, activaciones en coma flotante) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint principal); ONNX (variante INT4) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura cohere_asr_v2 del base Cohere Transcribe 2.0 Nano: un transformer encoder-decoder orientado a reconocimiento automático del habla, con 456 millones de parámetros y capacidad de emitir marcas de tiempo por palabra. El ajuste fino se realizó sobre el checkpoint CohereLabs/cohere-transcribe-2.0-nano y se evaluó con los conjuntos STOMA, VoxForge, Common Voice 17, FLEURS y LibriSpeech. El corpus de entrenamiento original de Cohere no está publicado, y el autor advierte que los conjuntos de evaluación reutilizados son datos de regresión históricos, no un benchmark ciego nuevo.

La innovación técnica destacable no está en el entrenamiento sino en las rutas de inferencia: el FastDecoder es una optimización del decodificador greedy que reutiliza los mismos pesos y toolkit, y la representación ONNX INT4 cuantiza encoder, decoder y cache a 4 bits manteniendo las activaciones en coma flotante. El autor validó el checkpoint público de extremo a extremo: los 10.062 clips se decodificaron desde el repositorio serializado con Transformers estándar en FP32, con WER idéntico al de referencia en todos los conjuntos y 10.061/10.062 cadenas de hipótesis idénticas (una diferencia de capitalización). No se documentan detalles sobre RLHF, DPO ni composición del dataset de ajuste.

## Capacidades

- Transcripción de audio a texto en 14 idiomas, con especial refuerzo en griego.
- Marcas de tiempo por palabra (word timestamps) en el checkpoint principal; la variante ONNX INT4 no las soporta.
- Selección automática de idioma entre los 14 disponibles.
- Carga estándar con la librería Transformers (pipeline automatic-speech-recognition).
- Inferencia en CPU y GPU; ruta acelerada en CUDA mediante FastDecoder.
- Representación cuantizada INT4 para despliegue en CPU con menor huella de memoria.
- Compatibilidad con endpoints del Hub (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en griego: el modelo emite marcas de tiempo por palabra, lo que permite generar subtítulos sincronizados y actas con referencias temporales en un solo paso.
- Subtitulado automático de vídeo multilingüe: con 14 idiomas y selección automática de lengua, se puede procesar un catálogo con contenido en griego, inglés, español o francés sin cambiar de modelo.
- Atención al cliente en griego: la variante ONNX INT4 de 465 MiB permite desplegar la transcripción en servidores CPU sin GPU dedicada, reduciendo coste por minuto de audio.
- Archivado y búsqueda de audio histórico: la transcripción con timestamps facilita indexar grabaciones largas y localizar fragmentos por palabra clave.
- Investigación lingüística sobre griego: el WER de 5,43 % en STOMA (hablantes en dominio) y 10,77 % en Common Voice 17 ofrece una base reproducible para estudios de variación dialectal.
- Pipelines de accesibilidad: generación de transcripciones para vídeos y pódcasts en griego con despliegue en CPU mediante ONNX, integrable en flujos de publicación automatizados.
- Evaluación comparativa de ASR: al mantener el inventario multilingüe y publicar rutas de inferencia separadas, sirve como referencia para medir el impacto de la cuantización INT4 en precisión (9,76 % frente a 9,32 % de WER en la cohorte de 450 clips).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Conjunto | WER (%) | Utterances |
|---|---:|---:|
| STOMA Greek test (hablantes en dominio) | 5,43 | 1.478 |
| VoxForge Greek test | 9,99 | 674 |
| Common Voice 17 Greek | 10,77 | 1.701 |
| FLEURS Greek | 7,56 | 650 |
| LibriSpeech test-clean | 2,37 | 2.620 |
| LibriSpeech test-other | 4,41 | 2.939 |

Datos comparativos adicionales de la model card: el WER macro en griego sobre cuatro conjuntos baja del 9,29 % al 8,44 % respecto al Nano original; excluyendo STOMA, del 10,11 % al 9,44 %; Common Voice mejora del 12,26 % al 10,77 %. En la cohorte emparejada de 450 clips, el modelo alcanza 9,32 % en FP32 y 9,76 % en INT4, mientras que Cohere Transcribe 2B llega al 6,06 % en la misma cohorte.

## Requisitos de hardware

- Checkpoint principal: 873 MiB en FP16; ejecución en FP32, por lo que la VRAM necesaria ronda 1,8-2 GB para los pesos, más memoria para activaciones y audio de entrada.
- Variante ONNX INT4: 465 MiB, diseñada para CPU; no requiere GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el checkpoint principal (RTX 3060, RTX 4060, RTX 4090, A100, H100). FastDecoder requiere CUDA.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: Transformers (pipeline automatic-speech-recognition), ONNX Runtime para la variante INT4, FastDecoder sobre CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: FastDecoder ofrece 1,68× la velocidad del Nano original en GPU; la variante ONNX INT4 ofrece 2,08× la velocidad del Nano original en CPU. No se publican valores absolutos de latencia ni de throughput en clips por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER griego (cohorte 450 clips) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Cohere Transcribe 2.0 Nano — Greek Enhanced | 456 M | 14 | 9,32 % (FP32) / 9,76 % (INT4) | Apache 2.0 | Hugging Face |
| Cohere Transcribe 2.0 Nano (base) | 456 M | 14 | 9,29 % macro en cuatro conjuntos (frente a 8,44 % del ajuste) | no disponible en la informacion proporcionada | Hugging Face |
| Cohere Transcribe 2B | no disponible | no disponible | 6,06 % | no disponible en la informacion proporcionada | Hugging Face |

El ajuste mejora al Nano original en griego (8,44 % frente a 9,29 % macro) y mantiene el inglés estable (2,37 % en test-clean). El modelo de 2B sigue siendo más preciso en la cohorte emparejada (6,06 % frente a 9,32 %), por lo que este lanzamiento se posiciona como una opción compacta y eficiente, no como un sustituto de sistemas mayores.

## Limitaciones y advertencias

- Es un derivado independiente, no un lanzamiento oficial de Cohere; el soporte y las garantías dependen del autor.
- Los conjuntos de evaluación son datos de regresión históricos reutilizados, no un benchmark ciego nuevo; los resultados no están verificados de forma independiente.
- El corpus de entrenamiento original de Cohere no está publicado, lo que limita la reproducibilidad del ajuste.
- La variante ONNX INT4 no emite marcas de tiempo y tiene una penalización de precisión medida (9,76 % frente a 9,32 % de WER en la cohorte de 450 clips).
- El checkpoint principal almacena pesos en FP16 pero declara dtype float32; la carga estándar los expande a FP32, lo que aumenta el uso de memoria respecto al tamaño en disco.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones específicas de contexto o idioma más allá de las métricas publicadas.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado conviene revisar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano.
- Solo 42 descargas y 0 likes en el momento de la ficha; madurez y mantenimiento del repositorio no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Petrouil/cohere-transcribe-2.0-nano-greek
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- LIMITATIONS.md (referenciado en la model card): no disponible como URL directa en la informacion proporcionada
- BENCHMARKS.md (referenciado en la model card): no disponible como URL directa en la informacion proporcionada
- evaluation/benchmarks.json (referenciado en la model card): no disponible como URL directa en la informacion proporcionada
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
