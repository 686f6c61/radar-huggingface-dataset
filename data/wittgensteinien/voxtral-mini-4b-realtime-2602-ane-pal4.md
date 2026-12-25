# wittgensteinien/Voxtral-Mini-4B-Realtime-2602-ANE-pal4

## Resumen

Voxtral-Mini-4B-Realtime-2602-ANE-pal4 es una conversión comunitaria del modelo de reconocimiento automático del habla (ASR) mistralai/Voxtral-Mini-4B-Realtime-2602, adaptada para ejecutarse en la Apple Neural Engine (ANE) mediante Apple Core AI. El autor, wittgensteinien, ha convertido el decodificador a un formato palettizado de 4 bits (LUT con grupos de 32) y ha mantenido los codificadores de audio y la cabeza de lenguaje (`lm_head`) en FP16 sobre la ANE, con el objetivo de permitir transcripción offline en hardware Apple sin depender de la GPU ni de la nube.

El modelo hereda la arquitectura Voxtral Realtime de Mistral AI (un transformer de audio a texto de aproximadamente 4.000 millones de parámetros) y la reorganiza en cinco paquetes `.aimodel`: dos chunks de decodificador palettizados (capas 0–12 y 13–25), una `lm_head` FP16 y dos codificadores de audio FP16 (`encoder1600` para clips cortos y VAD, `encoder3000` para modo directo más largo). El reconocimiento corre completamente offline en un MacBook Pro M1 Pro.

Su relevancia radica en la eficiencia: según el autor, en tres clips de benchmark alcanza hasta 4,56 veces más velocidad de transcripción y hasta un 93,13 % menos de energía estimada por ejecución frente a la pipeline oficial de Hugging Face en PyTorch con MPS FP16 sobre un M1 Pro. Es un proyecto de vista previa de investigación (v0.1.1), no afiliado a Mistral AI ni a Apple, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de audio a texto (Voxtral Realtime) con decodificador palettizado de 4 bits y codificadores/`lm_head` en FP16 sobre Apple Neural Engine |
| Parametros totales | No disponible de forma desglosada; el modelo base es Voxtral Mini 4B (aproximadamente 4.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Palettizacion 4 bits LUT group32 en el decodificador; FP16 en codificadores de audio y `lm_head` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (componentes Apple bajo BSD-3-Clause; codigo kmeans1d adaptado bajo MIT) |
| Formato de pesos | Paquetes `.aimodel` (directorios con `metadata.json`, `main.mlirb` y `main.hash`) para Apple Core AI; incluye `tekken.json`, `config.json`, `processor_config.json`, `generation_config.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo es una adaptación de inferencia del Voxtral Realtime de Mistral AI, con revision congelada `8160ae27f7475eb76809dc4ac296817a05fc60e8`. La estructura de ejecución se divide en cinco bundles `.aimodel`: `pal4/chunk0/decoder.aimodel` (capas 0–12), `pal4/chunk1/decoder.aimodel` (capas 13–25), `lmhead/lmhead.aimodel` (FP16), `encoder1600/encoder.aimodel` (FP16, para clips cortos y segmentos VAD) y `encoder3000/encoder.aimodel` (FP16, para modo directo más largo). El decodificador de aproximadamente 4.000 millones de parámetros se almacena con cuantización por palettización de 4 bits con tablas de búsqueda agrupadas de 32 elementos.

No se dispone de información sobre los datos de entrenamiento originales (tokens, composición del dataset ni uso de RLHF/DPO), que corresponden al modelo base de Mistral AI. La innovación técnica de esta conversión es la integración nativa con Apple Core AI para ejecutar la inferencia offline en la Apple Neural Engine, con verificación de integridad del manifiesto mediante SHA256 y descarga estricta de archivos declarados. El sistema incluye un modo de decodificación especulativa (referenciado como `spec32` en los benchmarks) y decodificación greedy como alternativas. El stack validado usa `coreai-core==1.0.0b3`, `coreai-torch==0.4.3`, `coreai-opt==0.5.0`, `torch==2.9.0`, `transformers==5.12.1` y `mistral-common==1.13.1`.

## Capacidades

- Reconocimiento automático del habla (ASR) offline sobre audio en formato WAV a 16 kHz.
- Transcripción en tiempo real o cuasi real (el modelo base es de la línea Realtime de Voxtral).
- Dos modos de codificador de audio: `encoder1600` para clips cortos y segmentación por VAD, y `encoder3000` para modo directo con audio más largo.
- Decodificación greedy y decodificación especulativa (`spec32`) para acelerar la generación.
- Integración mediante el framework Apple Core AI y la librería `coreai`.
- Tokenizador Mistral `tekken.json` incluido para el procesamiento de texto.
- No se documentan capacidades de visión, tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Transcripción offline en Mac: ejecutar ASR de reuniones o entrevistas en un MacBook Pro sin enviar audio a servicios en la nube, usando el decodificador palettizado sobre la ANE y los codificadores FP16 locales.
- Subtitulado de vídeo en local: procesar clips de audio en 16 kHz con segmentación VAD (`encoder1600`) para generar subtítulos, aprovechando el modo offline y la reducción de energía estimada del 93,13 % frente a MPS FP16.
- Aplicaciones accesibles sin conexión: dictado por voz en herramientas de escritorio para usuarios sin conectividad, descargando el bundle de 6,6 GiB y ejecutando todo en hardware Apple.
- Procesamiento por lotes de grabaciones: transcribir archivos de audio largos en modo directo con `encoder3000` en un equipo Apple para flujos de archivo o periodismo.
- Prototipado de pipelines ASR con decodificación especulativa: comparar decodificación greedy y `spec32` para evaluar latencia y energía antes de integrar en producción.
- Investigación en cuantización y ANE: usar esta conversión como referencia reproducible (con manifiesto y SHA256) para estudiar el impacto de la palettización 4 bits en ASR sobre Apple Neural Engine.

## Benchmarks y rendimiento

La información disponible proporciona métricas parciales del autor (comparativa HF MPS FP16 frente a ANE greedy y ANE spec32 en tres clips de benchmark sobre M1 Pro), pero no incluye resultados en benchmarks estándar de ASR como WER en LibriSpeech, Common Voice o FLEURS.

| Dato | Valor |
|---|---|
| Mejora de velocidad | Hasta 4,56× más rápida que la pipeline oficial HF PyTorch MPS FP16 |
| Reducción de energía estimada | Hasta 93,13 % menos energía por ejecución |
| Base de la medición | M1 Pro, 32 GB, macOS 27.2.1, tres clips de benchmark (schema `bench-gpu-vs-ane/5`) |
| WER u otros benchmarks ASR | No disponible |

No se han publicado resultados de benchmarks estándar de ASR en la información disponible.

## Requisitos de hardware

- VRAM equivalente: los bundles ocupan aproximadamente 6,6 GiB, más espacio para el entorno virtual, la caché de compilación de Core AI y archivos temporales de MPSGraph.
- Hardware validado: MacBook Pro M1 Pro con 32 GB de RAM y macOS 27.2.1. Otros Mac y versiones de macOS no están garantizados por el autor.
- No está pensado para GPU NVIDIA (A100, H100, RTX 4090) ni para despliegue con vLLM, llama.cpp, Ollama o TGI; usa el framework Apple Core AI sobre Apple Neural Engine.
- Primera compilación en ANE: puede tardar varios minutos; la caché compilada no se publica.
- Latencia y throughput: no disponibles de forma absoluta en la información proporcionada; solo se reportan ganancias relativas de hasta 4,56× frente a MPS FP16.
- Requiere `ninja==1.13.2` en `PATH` para ciertos pasos de exportación/JIT, Python 3.11.14 y la variable de entorno `USE_OS_COREAI=1`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Ejecucion | Licencia |
|---|---|---|---|---|---|
| Voxtral-Mini-4B-Realtime-2602-ANE-pal4 | ASR Voxtral adaptado a ANE | Base ~4B | No disponible | Apple Neural Engine, offline | Apache-2.0 |
| mistralai/Voxtral-Mini-4B-Realtime-2602 | Modelo base ASR | ~4B | No disponible | PyTorch/MPS/GPU | Apache-2.0 |
| Otras alternativas ASR de ~4B | No disponible | No disponible | No disponible | No disponible | No disponible |

En la información disponible no se identifican otros modelos comparables en la misma categoría disco. Frente a su modelo base, esta conversión no cambia la arquitectura pero sustituye el decodificador por pesos palettizados 4 bits y ejecuta sobre ANE, con la ganancia de velocidad y energía reportada por el autor.

## Limitaciones y advertencias

- Vista previa de investigación v0.1.1: validado solo en MacBook Pro M1 Pro, 32 GB, macOS 27.2.1; no se garantiza funcionamiento en otros Mac ni versiones de macOS.
- Proyecto comunitario independiente, sin afiliación, respaldo ni patrocinio de Mistral AI ni de Apple.
- La palettización 4 bits del decodificador puede degradar la precisión de transcripción (WER) frente a FP16; no se publican cifras de WER para cuantificarlo.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe del modelo base ni de la conversión.
- Riesgo de alucinación inherente a los modelos de transcripción de audio a texto; no se documentan mitigaciones específicas.
- Requiere entorno con bracket de dependencias muy concretas (coreai, coreai-torch, coreai-opt, torch 2.9.0, transformers 5.12.1); cambios de versión pueden romper la ejecución.
- La licencia Apache-2.0 permite uso comercial, pero los componentes Apple quedan bajo BSD-3-Clause y el código kmeans1d adaptado bajo MIT, con obligaciones de atribución.
- Espacio en disco no trivial: ~6,6 GiB de bundles más caché de compilación y archivos temporales; la primera compilación puede tardar varios minutos.
- El nombre Voxtral se usa solo para identificar el modelo base; las marcas pertenecen a sus titulares.
- No es adecuado para despliegue en servidores con GPU NVIDIA ni con stacks estándar de inferencia (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/wittgensteinien/Voxtral-Mini-4B-Realtime-2602-ANE-pal4
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Código y uso: https://github.com/wittgensteinien/voxtral-ane
- Informe de benchmarks: https://github.com/wittgensteinien/voxtral-ane/blob/v0.1.1/benchmarks/release/gpu-vs-ane-v5/summary.md
- Gráfico de benchmark: https://huggingface.co/wittgensteinien/Voxtral-Mini-4B-Realtime-2602-ANE-pal4/resolve/v0.1.1/assets/benchmark-wall-time.png
