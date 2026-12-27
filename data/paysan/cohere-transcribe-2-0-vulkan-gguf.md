# paysan/cohere-transcribe-2.0-vulkan-gguf

## Resumen

`paysan/cohere-transcribe-2.0-vulkan-gguf` es un repositorio de pesos GGUF cuantizados del modelo de reconocimiento automatico del habla Cohere Transcribe 2.0 (y su variante Nano), preparado para ejecutarse con cohere-vulkan, un fork de transcribe.cpp que optimiza el consumo de memoria y la velocidad en GPU Vulkan. El modelo original lo desarrolla CohereLabs; esta conversion la mantiene el usuario paysan y se publica con licencia Apache-2.0.

El repositorio resuelve un problema muy concreto para desarrolladores: permitir la transcripcion de voz en local con requisitos de memoria muy reducidos (1,05 GB para el modelo de 2B en Q3_K_M y 335 MB para Nano en Q4_K_M), empleando Vulkan en lugar de CUDA. Incluye ademas cabezas de decodificacion especulativa (draft head) opcionales de 23 MB, restringidas a ingles, que reducen el numero de pasadas del decodificador.

Su relevancia actual radica en que los pesos completos tienen 456 millones de parametros (zona 0,5B segun metadatos del Hub, aunque la model card etiqueta el archivo principal como "2B"), lo que permite desplegar transcripcion de voz en GPUs de consumo y equipos con poca VRAM, con una tasa de error de palabras de 1,397 % en LibriSpeech test-clean.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automatico del habla con codificador y decodificador (encoder/decoder) en formato GGUF para transcribe.cpp |
| Parametros totales | 456.018.823 (metadatos del Hub; la model card denomina "2B" al archivo principal y "Nano" al segundo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (encoder en 3 bits y decoder en 4 bits), Q4_K_M, Q8_0 (draft heads) |
| Idiomas soportados | no disponibles como lista oficial; solo ingles validado en los benchmarks; las draft heads son solo en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base es Cohere Transcribe 2.0, de CohereLabs, del que no se publica en la informacion disponible la arquitectura interna ni los datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Los metadatos del Hub indican 456.018.823 parametros en los pesos completos y una variante Nano. La conversion a GGUF para el 2B fue realizada por handy-computer desde el formato F16, y este repositorio la cuantiza: el archivo de 1,05 GB usa 3 bits en el codificador y 4 bits en el decodificador (Q3_K_M).

La innovacion destacable es el soporte de decodificacion especulativa mediante draft heads opcionales de 23 MB (Q8_0 para las capas lineales). Una draft head propone texto que el modelo verifica, de modo que el decodificado requiere menos pasadas. Las draft heads funcionan solo en ingles, en estilo literal (verbatim) y sin timestamps por palabra. La draft head del 2B proviene de d-s-b/cohere-transcribe-ctc-spec (Deepesh Bansal); la de Nano parte de esos pesos y se entreno para este fork sobre LibriSpeech train-clean-100 (CC BY 4.0). El flujo de ejecucion se apoya en cohere-vulkan, fork de transcribe.cpp.

## Capacidades

- Transcripcion de voz (automatic speech recognition) a texto en ingles, con metricas de precisión publicadas en LibriSpeech.
- Decodificacion especulativa opcional con draft head, que reduce el numero de pasadas del decodificador.
- Inicio con el modelo aislado: los archivos GGUF funcionan sin la draft head.
- Funcionamiento sobre GPU con Vulkan, no limitado a CUDA.
- Estilo verbatim (texto literal) y transcripcion en ingles para las draft heads.
- Modelo principal y variante Nano (335 MB) para distintos presupuestos de memoria.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling, agentes o multimodalidad: no disponible.

## Casos de uso

- Subtitulado de video en ingles sobre GPUs de consumo: con 1,05 GB de pesos en Q3_K_M y Vulkan, un portatil o un PC con RTX 3060 puede transcribir audio en local sin depender de CUDA ni de la nube.
- Transcripcion desatendida en servidores sin GPU NVIDIA: al emplear Vulkan, funciona sobre GPUs AMD o Intel integradas, util en entornos de despliegue heterogeneos.
- Procesado por lotes de corpus de audio en investigacion: la variante Nano (335 MB en Q4_K_M) permite encajar la inferencia en equipos muy limitados y experimentar con WER de 1,599 % en test-clean.
- Aplicaciones de accesibilidad para voz en productos de escritorio: el modelo cabe en memoria de una aplicación cliente y no requiere conexion a un servicio externo.
- Comparacion experimental de cuantizaciones: el repo incluye dos tamaños (Q3_K_M de 1,05 GB y Q4_K_M de 1,40 GB de una build anterior) con rendimiento casi idéntico (1,397 % frente a 1,389 % en test-clean), lo que facilita decisiones de compromiso entre huella de memoria y precisión.
- Investigacion en decodificacion especulativa para ASR: las draft heads de 23 MB y la integracion con transcribe.cpp ofrecen un entorno realista para medir aceleracion en Vulkan con el detector `TRANSCRIBE_COHERE_V2_DRAFT`.
- Integracion en pipelines de aplicaciones de dictado o toma de notas: la CLI `transcribe-cli -m ... -l en audio.wav` se puede invocar desde scripts o servicios locales.

## Benchmarks y rendimiento

LibriSpeech WER en ingles:

| Modelo | test-clean | test-other |
|---|---|---|
| 2B Q4_K_M (1,40 GB, build anterior) | 1,389 % | 2,590 % |
| 2B Q3_K_M (1,05 GB) | 1,397 % | 2,595 % |
| 2B Q3_K_M + draft head | 1,397 % | 2,595 % |
| Nano Q4_K_M sin draft head | 1,599 % | 3,298 % |
| Nano Q4_K_M con draft head | 1,599 % | 3,296 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Solo se ha probado ingles, y el archivo de 3 bits se genero a partir de la conversion F16. Los datos de velocidad, memoria y errores por palabra de cada configuracion se remiten al archivo COHERE_VULKAN.md del fork.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,05 GB para el 2B en Q3_K_M, 1,40 GB para Q4_K_M, 335 MB para Nano Q4_K_M y 23 MB extra por draft head. El tamaño del repo completo es 1,4 GB.
- GPUs recomendadas: al ejecutarse mediante Vulkan, sirve cualquier GPU compatible con Vulkan; no se dispone de listado de modelos recomendados ni de cifras de VRAM pico en la informacion proporcionada.
- GPU de consumo: cabe en GPUs integradas y de gama baja gracias al tamaño reducido; no disponible el detalle de qué modelos concretos se han probado (RTX 4090, A100, H100 u otros no figuran en la informacion).
- Opciones de despliegue: cohere-vulkan (fork de transcribe.cpp), CLI `transcribe-cli`, con soporte para `TRANSCRIBE_COHERE_V2_DRAFT`; vLLM, llama.cpp, Ollama o TGI: no disponible (son motores orientados a LLM, no a este encoder/decoder de ASR).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card remite a COHERE_VULKAN.md del fork.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paysan/cohere-transcribe-2.0-vulkan-gguf (2B Q3_K_M) | 456 M en pesos completos (etiquetado 2B) | no disponible | WER 1,397 % test-clean / 2,595 % test-other | Apache-2.0 | GGUF, Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | WER 1,599 % / 3,298 % (via Nano GGUF) | Apache-2.0 | Hugging Face |
| handy-computer/cohere-transcribe-2.0-nano-gguf | no disponible | no disponible | mismos resultados de Nano | Apache-2.0 | GGUF, Hugging Face |

Otras alternativas de ASR de la misma categoria no se han facilitado en la informacion disponible.

## Limitaciones y advertencias

- Solo se ha probado en ingles; el comportamiento en otros idiomas no esta documentado.
- Las draft heads son exclusivamente en ingles y requieren estilo verbatim y sin timestamps por palabra; con la draft head el WER no mejora (1,397 % frente a 1,397 % en el 2B), solo el numero de pasadas.
- El archivo Q3_K_M se genero desde la conversion F16 en lugar de un modelo original en alta precisión, lo que puede introducir diferencias frente al modelo oficial.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; como todo modelo ASR, la transcripcion de audio con ruido o dominios no vistos puede degradar la precisión, como muestran las diferencias test-clean frente a test-other.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; se recomienda revisar tambien las condiciones de los artefactos de terceros (draft head de d-s-b, pesos de handy-computer y LibriSpeech CC BY 4.0 en el entrenamiento de la draft head de Nano).
- Para produccion, verificar el soporte de Vulkan del hardware objetivo y la compatibilidad de versiones de transcribe.cpp; la paralelizacion, latencia y estabilidad en cargas concurrentes no estan documentadas en la informacion disponible.

## Enlaces

- https://huggingface.co/paysan/cohere-transcribe-2.0-vulkan-gguf
- https://github.com/PaysanCorrezien/cohere-vulkan
- https://github.com/PaysanCorrezien/cohere-vulkan/blob/cohere-vulkan/COHERE_VULKAN.md
- https://github.com/handy-computer/transcribe.cpp
- https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- https://huggingface.co/d-s-b/cohere-transcribe-ctc-spec
- https://www.openslr.org/12
