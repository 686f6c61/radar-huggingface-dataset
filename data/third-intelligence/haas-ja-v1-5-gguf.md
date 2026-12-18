# third-intelligence/Haas-ja-v1.5-GGUF

## Resumen

Haas-ja-v1.5-GGUF es la distribucion en formato GGUF de Haas-ja-v1.5, un modelo de reconocimiento automatico del habla (ASR) en japones desarrollado por third-intelligence. El modelo base cuenta con 616.193.696 parametros y esta pensado para inferencia en dispositivo (on-device), sin dependencia de PyTorch.

Esta variante GGUF permite ejecutar el modelo mediante `haas-gguf`, un binario estatico en C++17 construido sobre ggml que funciona en macOS, Linux, Windows y Android con soporte de Metal, CPU y, opcionalmente, BLAS, Vulkan o CUDA. Se ofrecen tres cuantizaciones (Q8_0, Q4_K y F16) con una degradacion minima de precision: el CER estricto pasa de 5,11% en el modelo original a 5,12% en Q8_0 y F16, y 5,14% en Q4_K.

La relevancia de esta publicacion radica en que habilita ASR en japones de baja latencia (RTFx de 208-219 con Metal en Apple M5 Max) en entornos sin GPU dedicada ni stack de Python, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; el binario usa ggml) |
| Parametros totales | 616.193.696 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K, F16 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde el modelo base con `ondevice.gguf.convert`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Haas-ja-v1.5 (tipo de red, capas, mecanismo de atencion) ni los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO). Lo que si se documenta es el pipeline de cuantizacion: los ficheros GGUF se generaron a partir de Haas-ja-v1.5 mediante la herramienta `ondevice.gguf.convert` del repositorio Haas-ASR.

El runtime `haas-gguf` esta escrito en C++17 sobre ggml y se compila con CMake 3.18 o superior. Soporta aceleracion por Metal, CPU y, de forma opcional, BLAS, Vulkan y CUDA. Entre las innovaciones destacables del runtime se incluyen el modo streaming con ventanas de 0,8 s, el modo focus con voiceprint guardado desde `haas_asr`, Core ML u ONNX, y vocabulario personalizado. El modelo procesa audio WAV mono a 16 kHz.

## Capacidades

- Reconocimiento automatico del habla en japones sobre audio WAV mono de 16 kHz.
- Inferencia offline completa, sin conexion a red ni dependencias de PyTorch.
- Modo streaming con latencia de ventana de 0,8 s.
- Modo focus con identificacion de hablante mediante voiceprint (generado desde `haas_asr`, Core ML u ONNX).
- Vocabulario personalizado para mejorar el reconocimiento de terminos especificos.
- Multiples estilos de salida (`--mode intended` para estilo de salida).
- Ejecucion multiplataforma: macOS, Linux, Windows y Android.
- Aceleracion opcional por Metal, BLAS, Vulkan y CUDA.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en japones en portatiles sin GPU: el binario `haas-gguf` con la cuantizacion Q4_K (344 MB) se ejecuta en CPU con un CER estricto de 5,14%, adecuado para uso personal o de oficina.
- Subtitulado en tiempo real de contenido en japones: el modo streaming con ventanas de 0,8 s permite generar subtitulos con latencia baja en dispositivos Apple con Metal.
- Aplicaciones moviles de dictado en Android: el binario estatico C++17 y la cuantizacion Q4_K (344 MB) caben en el almacenamiento de un telefono y no requieren Python ni servicios en la nube.
- Transcripcion de archivos historicos o archivisticos en japones en servidores Linux: la version F16 (1,18 GB) ofrece el mismo CER estricto que Q8_0 (5,12%) con RTFx de 208, util para procesado por lotes.
- Identificacion de hablante en grabaciones de reuniones: el modo focus con voiceprint permite filtrar o etiquetar la voz de un participante concreto en grabaciones multi-hablante.
- Reconocimiento de vocabulario tecnico o de dominio: el soporte de vocabulario personalizado permite adaptar la transcripcion a jerga medica, legal o de producto sin reentrenar el modelo.
- Integracion en pipelines de accesibilidad: transcripcion de audio a texto en aplicaciones de asistencia para personas con discapacidad auditiva, con despliegue local por privacidad.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el conjunto `asr-ja-bench` v2.0 (CER estricto) y RTFx medido con Metal en Apple M5 Max, procesando una locucion cada vez:

| Fichero | Tipo | Tamano | CER estricto | RTFx |
|---|---|---:|---:|---:|
| `haas-ja-v1.5-q8_0.gguf` (recomendado) | Q8_0 | 634 MB | 5,12% | 219 |
| `haas-ja-v1.5-q4_k.gguf` | Q4_K | 344 MB | 5,14% | 217 |
| `haas-ja-v1.5-f16.gguf` | F16 | 1,18 GB | 5,12% | 208 |
| Modelo original Haas-ja-v1.5 | no disponible | no disponible | 5,11% | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 344 MB para Q4_K, 634 MB para Q8_0 y 1,18 GB para F16, segun el tamano de cada fichero GGUF.
- GPU recomendadas: no se especifican modelos concretos; el runtime soporta Metal (Apple), CUDA (NVIDIA) y Vulkan (multiplataforma) de forma opcional.
- Cabe en GPU de consumo: si, dado el reducido tamano de los ficheros; los datos de rendimiento publicados se midieron en Apple M5 Max con Metal.
- Opciones de despliegue: binario `haas-gguf` (C++17 sobre ggml) compilado con CMake 3.18+; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 208-219 con Metal en Apple M5 Max; el modo streaming usa ventanas de 0,8 s. No se publican cifras de throughput en CPU ni en otras GPU.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La model card solo compara las tres cuantizaciones GGUF entre si y con el modelo base Haas-ja-v1.5 (CER estricto de 5,11% frente a 5,12-5,14% en las versiones cuantizadas).

## Limitaciones y advertencias

- El modelo solo soporta japones; no se documenta soporte multilingue.
- La arquitectura interna, los datos de entrenamiento y el contexto maximo no estan disponibles, lo que dificulta evaluar su comportamiento fuera de los conjuntos de prueba publicados.
- El CER estricto de referencia (5,11-5,14%) se ha medido en `asr-ja-bench` v2.0; el rendimiento en dominios distintos (audio con ruido, acentos, jerga) no esta documentado.
- Los datos de RTFx se midieron unicamente en Apple M5 Max con Metal; no hay cifras publicadas para CPU, CUDA ni Vulkan.
- El runtime `haas-gguf` no es compatible con los servidores de inferencia habituales (vLLM, TGI, Ollama); requiere compilar el binario desde el repositorio Haas-ASR.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime deben verificarse por separado en cuanto a sus dependencias (ggml y librerias asociadas).
- El modelo tiene un numero muy bajo de descargas (2) y likes (0) en el Hub, por lo que no existe una comunidad amplia que haya validado su comportamiento en produccion.
- Riesgo de alucinacion en transcripcion: como todo modelo ASR, puede producir texto plausible pero incorrecto en segmentos de audio ambiguo o con ruido; no se documentan mecanismos de confianza por palabra.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/third-intelligence/Haas-ja-v1.5-GGUF
- Modelo base Haas-ja-v1.5: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Repositorio Haas-ASR (runtime GGUF): https://github.com/third-intelligence/Haas-ASR/tree/main/ondevice/gguf
- Dataset de evaluacion asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- ggml: https://github.com/ggml-org/ggml
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
