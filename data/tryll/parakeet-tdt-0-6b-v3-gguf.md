# Tryll/parakeet-tdt-0.6b-v3-GGUF

## Resumen

Parakeet TDT 0.6B v3 GGUF es la conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) Parakeet TDT 0.6B v3 de NVIDIA, publicada por Tryll. El modelo original es un sistema de transcripción multilingüe de unos 627 millones de parámetros que cubre 25 idiomas europeos con puntuación y capitalización automáticas. Esta versión GGUF permite ejecutar el modelo sobre la pila ggml (CPU, Metal, CUDA, Vulkan) dentro del servidor Tryll, algo que el checkpoint NeMo original no permite de forma directa.

La relevancia de esta conversión es práctica: reduce el peso del modelo desde los 2,51 GB del fichero F32 de referencia hasta 503 MB en cuantización Q4_K_M, manteniendo el encoder FastConformer, el decodificador TDT (prediction network LSTM más joint network) y el vocabulario SentencePiece en un único fichero. Está pensada para despliegues de transcripción en entornos con recursos limitados o sin GPU dedicada.

Es importante subrayar que estos ficheros no son un modelo de chat de llama.cpp: requieren un parche que hace opcional la proyección del LLM y un decodificador greedy TDT, ambos integrados en el motor Parakeet GGUF del servidor Tryll. No hay reentrenamiento ni ajuste fino: solo conversión de formato y cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + TDT (decoder LSTM + joint network) |
| Parametros totales | 627.090.582 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0, F32 |
| Idiomas soportados | bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk (25 idiomas europeos) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo combina un encoder FastConformer, una variante de Conformer con atenciones y convoluciones depthwise eficientes, con un decodificador TDT (Token-and-Duration Transducer). El decodificador TDT consta de una prediction network basada en LSTM, una joint network y una lista de duraciones que permite emitir varios tokens por paso y modelar la duración de cada emisión, lo que acelera la decodificación frente a un transducer clásico. El front-end mel y las convoluciones se mantienen en F32 en todas las cuantizaciones, mientras que el decodificador y la joint network se almacenan en F16 (F32 en el fichero de referencia).

La conversión se hizo directamente desde el checkpoint `.nemo` original con el script `convert_nemo_to_gguf.py` de Tryll, usando `ggml_quantize_chunk` para las K-quants. La salida del encoder ggml se verificó trama a trama contra la referencia de NeMo. No hubo reentrenamiento ni ajuste fino; la información sobre datos de entrenamiento, número de tokens y uso de RLHF/DPO no está disponible en esta ficha y remite a la model card original de NVIDIA.

## Capacidades

- Transcripción de voz a texto multilingüe en 25 idiomas europeos.
- Puntuación y capitalización automáticas en la salida.
- Decodificación TDT greedy con emisión de múltiples tokens por paso.
- Ejecución sobre ggml en CPU, Metal, CUDA y Vulkan.
- Cuantización selectiva: solo se cuantizan las matrices grandes del encoder.
- No soporta hotword biasing (solo decodificación greedy).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No incluye capacidades de visión, audio generativo ni modo thinking.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo convierte audio multi-hablante en texto con puntuación y capitalización, adecuado para generar actas automáticas en entornos de oficina.
- Subtitulado de vídeo y podcasts: al cubrir 25 idiomas europeos, permite generar subtítulos en el idioma original de forma local y sin depender de servicios en la nube.
- Dictado por voz en aplicaciones de escritorio: con el fichero Q4_K_M (503 MB) puede integrarse en herramientas de dictado que corren en CPU, sin GPU dedicada.
- Atención al cliente con transcripción de llamadas: permite convertir grabaciones de soporte telefónico a texto para análisis de calidad y búsqueda posterior.
- Indexación y búsqueda de archivos de audio: la transcripción previa habilita búsqueda por texto sobre grandes archivos de audio corporativos.
- Investigación lingüística y corpus multilingües: útil para generar transcripciones alineadas en los 25 idiomas soportados y estudiar variación fonética o léxica.
- Despliegue en dispositivos edge: el tamaño reducido en Q4_K_M y el soporte de Vulkan/Metal permiten transcripción en equipos de gama media sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de NVIDIA para datos de evaluación; la cuantización puede reducir ligeramente la precisión respecto al checkpoint F32.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en Q4_K_M, 0,6 GB en Q5_K_M, 0,7 GB en Q8_0 y 2,5 GB en F32 (cifras basadas en el tamaño de los ficheros; el consumo real en memoria puede ser algo superior por buffers de decodificación y activaciones).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre para cuantizaciones; A100, H100 o RTX 4090 no son necesarias y quedan sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en iGPU con Vulkan.
- Opciones de despliegue: motor Parakeet GGUF del servidor Tryll (requiere parche de llama.cpp con proyección LLM opcional y decodificador greedy TDT). El llama.cpp estándar no puede transcribir con estos ficheros.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 GGUF (este) | 627 M | 25 europeos | GGUF (Q4_K_M a F32) | CC-BY-4.0 | Hugging Face (Tryll) |
| Parakeet TDT 0.6B v3 (original NVIDIA) | 627 M | 25 europeos | NeMo (.nemo) | CC-BY-4.0 | Hugging Face (NVIDIA) |
| Whisper large-v3 | 1.550 M | ~99 | safetensors, GGUF, etc. | MIT | Hugging Face (OpenAI) |
| Whisper small | 244 M | ~99 | safetensors, GGUF, etc. | MIT | Hugging Face (OpenAI) |

La comparación con Whisper es la más directa por categoría (ASR multilingüe): Parakeet cubre menos idiomas pero con un tamaño intermedio entre Whisper small y large-v3, y su licencia CC-BY-4.0 exige atribución, mientras que Whisper usa MIT. No se dispone de comparativas de precisión publicadas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: llama.cpp estándar no puede transcribir con estos ficheros; requiere el motor Parakeet GGUF de Tryll.
- Solo decodificación greedy: no hay hotword biasing ni decodificación con haz.
- La cuantización puede degradar ligeramente la precisión respecto al checkpoint F32 de referencia.
- Cobertura limitada a 25 idiomas europeos; no soporta idiomas fuera de esa lista.
- Licencia CC-BY-4.0: permite uso comercial pero exige atribución a NVIDIA y a los cambios realizados por Tryll; no implica respaldo de NVIDIA.
- Riesgo de errores en audio con ruido, acentos marcados o solapamiento de hablantes; no disponible información específica sobre sesgos en la model card de esta conversión.
- No se han publicado benchmarks propios de esta versión GGUF; conviene validar la precisión en el dominio de uso antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tryll/parakeet-tdt-0.6b-v3-GGUF
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Autor de la conversión: https://huggingface.co/Tryll
