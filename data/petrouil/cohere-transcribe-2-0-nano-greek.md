# Petrouil/cohere-transcribe-2.0-nano-greek

## Resumen

Cohere Transcribe 2.0 Nano — Greek Enhanced es un ajuste fino del modelo de reconocimiento automático del habla (ASR) Cohere Transcribe 2.0 Nano, desarrollado por Cohere Labs y adaptado de forma independiente por el usuario Petrouil. El objetivo es mejorar la transcripción en griego moderno manteniendo intactas las capacidades multilingües del modelo original. Conserva la arquitectura y los 456 millones de parámetros del modelo base, así como la ventana de 14 idiomas, las marcas de tiempo a nivel de palabra y la selección automática de idioma.

El modelo resuelve un problema concreto: el Nano original presenta un WER notablemente peor en griego que en inglés, lo que limita su uso en aplicaciones helenófonas. Este ajuste reduce el WER macro griego sobre cuatro conjuntos de evaluación del 9,29 % al 8,44 % (una mejora relativa del 9,2 %), con una mejora especialmente marcada en Common Voice 17 (del 12,26 % al 10,77 %). Es relevante ahora porque ofrece una alternativa compacta y desplegable en CPU para transcripción griega de calidad razonable, con rutas de aceleración opcionales (FastDecoder en GPU, ONNX INT4 en CPU) y licencia Apache 2.0.

Se distribuye en tres representaciones: el checkpoint estándar en FP16 con ejecución en FP32 (873 MiB), una ruta de decodificación optimizada para CUDA (FastDecoder) y una versión ONNX INT4 de 468 MiB para CPU. No es una versión oficial de Cohere, sino un derivado independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (hereda la de Cohere Transcribe 2.0 Nano) |
| Parametros totales | 455.985.527 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (almacenamiento), FP32 (ejecucion), ONNX INT4 (encoder, decoder y cache) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint estandar), ONNX (variante INT4) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Cohere Transcribe 2.0 Nano: un transformer encoder-decoder orientado a reconocimiento automático del habla, con 456 millones de parámetros, marcas de tiempo a nivel de palabra y detección automática de idioma. El ajuste fino se realizó sobre el checkpoint público del modelo base y se validó de extremo a extremo: los 10.062 clips de evaluación se decodificaron desde el repositorio serializado con Transformers estándar en FP32, obteniendo un WER idéntico a la referencia FP32 en todos los conjuntos y 10.061 de 10.062 cadenas de hipótesis idénticas (una diferencia de capitalización).

Los datos de entrenamiento del modelo original no están publicados. El ajuste griego se apoya en los conjuntos STOMA (aangelakis/STOMA), Google FLEURS, Mozilla Common Voice 17 y LibriSpeech, aunque la model card no detalla la composición exacta del corpus de entrenamiento ni el número de tokens o horas utilizadas. No se documenta el uso de RLHF ni DPO, dado que se trata de una tarea ASR. La innovación técnica destacable es la separación entre precisión y aceleración: FastDecoder reutiliza los mismos pesos con un decodificador greedy optimizado (1,68× de velocidad en GPU respecto al Nano original) y la representación ONNX INT4 ofrece 2,08× de velocidad en CPU, a costa de una penalización medible de precisión (9,76 % frente a 9,32 % en una cohorte emparejada de 450 clips).

## Capacidades

- Transcripción de voz a texto en 14 idiomas, con foco reforzado en griego moderno.
- Marcas de tiempo a nivel de palabra (word timestamps) en el checkpoint estándar; la variante ONNX INT4 no las incluye.
- Selección automática de idioma (automatic language selection).
- Reconocimiento en inglés estable respecto al modelo base, con WER de 2,37 % en LibriSpeech test-clean y 4,41 % en test-other.
- Carga estándar mediante la librería Transformers, compatible con endpoints.
- Ruta de aceleración en GPU (FastDecoder, solo CUDA) y ruta de inferencia en CPU (ONNX INT4).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y actas en griego: el modelo genera texto con marcas de tiempo por palabra, lo que permite alinear la transcripción con el audio y segmentar intervenciones en entornos corporativos helenófonos.
- Subtitulado automático de vídeo: las marcas de tiempo a nivel de palabra facilitan la generación de subtítulos sincronizados para contenido en griego, inglés y los otros 12 idiomas soportados.
- Atención al cliente por voz en Grecia: al ser un modelo de 456 M de parámetros desplegable en CPU, puede integrarse en sistemas de transcripción en tiempo casi real sin depender de GPUs dedicadas.
- Archivado y búsqueda de grabaciones: la transcripción multilingüe con detección automática de idioma permite indexar audio histórico en griego e inglés para búsqueda textual posterior.
- Investigación lingüística y sociolingüística: el WER documentado sobre STOMA, FLEURS, Common Voice y VoxForge permite usar el modelo como línea base reproducible en estudios de ASR griego.
- Despliegue en dispositivos sin GPU: la variante ONNX INT4 de 468 MiB corre en CPU a 2,08× la velocidad del Nano original, adecuada para servidores modestos o entornos edge.
- Generación de datos etiquetados: la transcripción con timestamps sirve para preanotar corpus de audio y acelerar la creación de datasets supervisados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Conjunto | Enunciados | WER (%) |
|---|---:|---:|
| STOMA Greek test (hablantes in-domain) | 1.478 | 5,43 |
| VoxForge Greek test | 674 | 9,99 |
| Common Voice 17 Greek | 1.701 | 10,77 |
| FLEURS Greek | 650 | 7,56 |
| LibriSpeech test-clean | 2.620 | 2,37 |
| LibriSpeech test-other | 2.939 | 4,41 |

Datos comparativos adicionales aportados en la model card:

| Metrica | Valor |
|---|---|
| WER macro griego (4 conjuntos, 10.062 clips / 19,04 h) | 8,44 % (frente a 9,29 % del Nano original) |
| WER macro griego excluyendo STOMA | 9,44 % (frente a 10,11 % del original) |
| Common Voice 17 griego | 10,77 % (frente a 12,26 % del original) |
| Cohorte emparejada de 450 clips (FP32) | 9,32 % |
| Cohorte emparejada de 450 clips (ONNX INT4) | 9,76 % |
| Cohere Transcribe 2B en la misma cohorte | 6,06 % |

## Requisitos de hardware

- Checkpoint estándar: 873 MiB en disco; almacenamiento FP16 con ejecución FP32, por lo que la VRAM necesaria en inferencia ronda 1,5-2 GB, holgada en cualquier GPU de consumo.
- FastDecoder: requiere CUDA; ofrece 1,68× la velocidad del Nano original en GPU.
- ONNX INT4: 468 MiB, diseñado para CPU; 2,08× la velocidad del Nano original en CPU, sin marcas de tiempo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3060, RTX 4090, A100, H100); el modelo no necesita GPUs de gama alta.
- Cabe en GPU de consumo y en CPU sin dificultad.
- Opciones de despliegue: Transformers estándar, ONNX Runtime (variante INT4); la model card indica compatibilidad con endpoints. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: solo se publican ratios relativos (1,68× en GPU y 2,08× en CPU respecto al Nano original); no se aportan valores absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER griego (cohorte 450 clips) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Greek Enhanced Nano (este modelo) | 456 M | 14 | 9,32 % (FP32) / 9,76 % (INT4) | Apache 2.0 | Hugging Face |
| Cohere Transcribe 2.0 Nano (base) | 456 M | 14 | 9,29 % macro en 4 conjuntos (referencia original) | Apache 2.0 | Hugging Face (CohereLabs) |
| Cohere Transcribe 2B | no disponible | no disponible | 6,06 % | no disponible | Hugging Face (CohereLabs) |

El modelo base y el 2B son las referencias directas citadas en la model card. No se dispone de datos de otros sistemas ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un derivado independiente, no una versión oficial de Cohere.
- Los conjuntos de evaluación son datos de regresión históricos reutilizados, no un benchmark ciego nuevo; los resultados no están verificados de forma independiente.
- El corpus de entrenamiento del modelo original no está publicado, lo que impide auditar la composición de los datos.
- La variante ONNX INT4 pierde precisión (9,76 % frente a 9,32 %) y no genera marcas de tiempo.
- Un modelo mayor (Cohere Transcribe 2B) sigue siendo más preciso (6,06 % en la cohorte emparejada); este modelo prioriza compacidad y eficiencia, no exactitud máxima.
- El rendimiento fuera del griego y el inglés no se documenta con métricas específicas en la información disponible.
- Riesgo de sesgos y alucinaciones inherente a los sistemas ASR, especialmente en audio con ruido, acentos no representados o vocabulario técnico.
- La licencia Apache 2.0 permite uso comercial, pero al ser un derivado conviene revisar las condiciones del modelo base y de los datasets empleados en la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Petrouil/cohere-transcribe-2.0-nano-greek
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
