# yassinsolim/Qwen4-35B-A3B-Caldera

## Resumen

Qwen4-35B-A3B-Caldera es un paquete de cuantizacion del modelo Qwen4-35B-A3B de Qwen, distribuido en el formato propietario `.basalt` y adaptado para ejecutarse sobre GPUs AMD mediante Caldera, el port a ROCm/HIP de la libreria Basalt. El modelo base es un Mixture-of-Experts (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, segun se deduce de la nomenclatura A3B. El repositorio no contiene pesos en safetensors ni GGUF, sino tres ficheros `.basalt` autocontenidos que empaquetan pesos, tokenizador, plantilla de chat, torre de vision y drafters de decodificacion especulativa (MTP y DFlash 2).

La relevancia de esta ficha radica en que cubre un nicho muy concreto: despliegue de un MoE grande en GPUs RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 (ROCm 7.x o superior) con offload automatico de expertos a RAM del sistema cuando la VRAM es insuficiente. Se ofrecen tres niveles de cuantizacion: NVFP4 (34,4 GB), MXFP8 (61,9 GB) y STQ a 3,000 bits por peso (28,5 GB), este ultimo disenado para tarjetas de 16 GB. La licencia del modelo base es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con torre de vision y drafters especulativos MTP y DFlash 2 |
| Parametros totales | 35.000 millones (segun nomenclatura 35B) |
| Parametros activos | 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (la configuracion de ejemplo usa max-context 8192) |
| Tipos de cuantizacion | NVFP4 calibrado (expertos), MXFP8 (expertos) con Q8_0 en densas/head, STQ 3,000 bpw; KV cache en int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (paquete autocontenido para Caldera/Basalt); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 256 expertos y enrutamiento top-8, segun se detalla en la descripcion de los ficheros NVFP4 y MXFP8. La arquitectura combina una torre de vision (incluida en el paquete `.basalt`) con el modelo de lenguaje, y anade dos mecanismos de decodificacion especulativa empaquetados en el mismo fichero: MTP (multi-token prediction) y DFlash 2, este ultimo procedente de RadixArk/Qwen4-35B-A3B-Dflash2 bajo Apache-2.0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. Las cuantizaciones aplicadas son NVFP4 calibrado para expertos con densas y head en int8, MXFP8 para expertos con Q8_0 en densas y head, y STQ a 3,000 bits por peso. El runtime Caldera soporta offload de expertos MoE a RAM del sistema cuando no caben en VRAM, lo que permite ejecutar el modelo en GPUs de 16-24 GB.

## Capacidades

- Generacion de texto y razonamiento, con soporte de un parametro `reasoning_effort` en la API (valores como `none`) que sugiere modos de razonamiento configurables.
- Capacidades de vision, ya que el paquete incluye la torre de vision del modelo base.
- Decodificacion especulativa integrada mediante drafters MTP y DFlash 2, que aceleran la generacion sin necesidad de configuracion externa.
- Servidor con API compatible con OpenAI (`/v1/chat/completions`), lo que facilita la integracion con clientes y frameworks existentes.
- Soporte de plantilla de chat incluida en el paquete `.basalt`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPUs AMD consumer: el fichero STQ de 28,5 GB con offload de expertos a RAM permite ejecutar un MoE de 35B en tarjetas RDNA 2/3/4 de 16 GB, un escenario inviable con pesos en precision completa.
- Servidor de inferencia compatible con OpenAI: el binario `basalt serve` expone `/v1/chat/completions`, de modo que se puede sustituir un endpoint en la nube por uno local sin cambiar el codigo cliente.
- Procesamiento de documentos con vision: al incluir la torre de vision, el modelo puede recibir imagenes y texto en la misma conversacion, util para extraccion de informacion de capturas o PDFs renderizados.
- Evaluacion y benchmarking de cuantizaciones: el binario `basalt-bench` permite comparar NVFP4, MXFP8 y STQ sobre el mismo hardware para decidir el compromiso entre calidad y VRAM.
- Razonamiento con esfuerzo configurable: el parametro `reasoning_effort` permite desactivar el razonamiento (`none`) para respuestas rapidas o activarlo para tareas que requieren pasos intermedios.
- Experimentacion en investigacion sobre MoE y offload: el mecanismo de residencia de expertos en RAM del sistema es un caso de estudio practico para medir el impacto del offload en latencia y throughput.
- Integracion en pipelines de generacion asistida: los drafters MTP y DFlash 2 incluidos en el paquete reducen la latencia de decodificacion, adecuado para aplicaciones interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM minima por fichero: 16 GB para STQ 3,000 bpw (con offload de expertos a RAM), 32 GB para NVFP4 en GPU completa (16-24 GB con offload), y 64-96 GB para MXFP8 en GPU completa.
- GPUs soportadas: RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x o superior. No se mencionan GPUs NVIDIA ni CDNA (MI series) en la informacion proporcionada.
- Cabe en GPU consumer AMD de 16 GB (por ejemplo, RX 7600 XT, RX 7800 XT, RX 9060 XT) usando el fichero STQ con offload de expertos a RAM del sistema.
- Opciones de despliegue: Caldera (`basalt serve` con configuracion JSON) y `basalt-bench` para benchmarking. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Caldera (NVFP4) | 35B totales / 3B activos | No disponible | `.basalt` | Apache-2.0 | Cuantizacion NVFP4 calibrada, drafters MTP y DFlash 2, solo ROCm/HIP |
| Qwen4-35B-A3B-Caldera (MXFP8) | 35B totales / 3B activos | No disponible | `.basalt` | Apache-2.0 | Mayor fidelidad, 61,9 GB, requiere 64-96 GB de VRAM |
| Qwen4-35B-A3B-Caldera (STQ 3,000 bpw) | 35B totales / 3B activos | No disponible | `.basalt` | Apache-2.0 | 28,5 GB, disenado para 16 GB con offload de expertos |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | No disponible | `.basalt` | Apache-2.0 | Version original de Basalt (sin port ROCm de Caldera) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Apache-2.0 | Modelo base sin cuantizar |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de otros ecosistemas (por ejemplo, Llama o DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de ROCm/HIP y GPUs AMD RDNA 2 a RDNA 4: no hay soporte documentado para CUDA ni para GPUs CDNA (MI series).
- El formato `.basalt` es propietario de Basalt/Caldera y no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El offload de expertos a RAM del sistema reduce la VRAM necesaria pero degrada la latencia; no se publican cifras de throughput en la informacion disponible.
- No se documentan sesgos conocidos, tasas de alucinacion ni idiomas soportados.
- La cuantizacion NVFP4 calibrada y STQ a 3,000 bpw implican perdida de precision frente al modelo base; no se proporcionan evaluaciones de calidad tras la cuantizacion.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero el usuario debe verificar las condiciones de los componentes de terceros (DFlash 2 de RadixArk) y del runtime Caldera.
- El repositorio ocupa 124,8 GB, por lo que la descarga completa requiere espacio en disco considerable; conviene descargar solo el fichero `.basalt` correspondiente al hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/yassinsolim/Qwen4-35B-A3B-Caldera
- Repositorio Caldera (ROCm/HIP): https://github.com/yassinsolim/caldera
- Repositorio Basalt (original): https://github.com/jesdga95/basalt
- Cuantizaciones Basalt de jesdga: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
