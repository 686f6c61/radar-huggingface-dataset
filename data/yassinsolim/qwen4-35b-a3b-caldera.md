# yassinsolim/Qwen4-35B-A3B-Caldera

## Resumen

Qwen4-35B-A3B-Caldera es un repositorio de paquetes de modelo cuantizados en formato `.basalt` para el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario yassinsolim. Su proposito es ofrecer una implementacion autocontenida del modelo para GPUs AMD mediante ROCm/HIP, a traves del runtime Caldera, un port del proyecto Basalt originalmente orientado a CUDA. Los paquetes estan pensados para GPUs RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x o superior.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura `35B-A3B`. El repositorio incluye dos variantes cuantizadas: una en NVFP4 con expertos calibrados (34,4 GB) y otra en STQ a 3.000 bits por peso (28,5 GB), ambas con soporte de offload de expertos a RAM del sistema cuando la VRAM es insuficiente.

La relevancia de este repositorio es acotada: no se trata de un modelo nuevo, sino de una adaptacion de despliegue para hardware AMD, con decodificacion especulativa integrada (drafters MTP y DFlash 2) y servidor compatible con la API de OpenAI. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 256 expertos, top 8 activos |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | No disponible (el ejemplo de configuracion usa `max-context: 8192`) |
| Tipos de cuantizacion | NVFP4 (expertos calibrados, dense/head en int8); STQ 3.000 bpw; KV cache en int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (paquete autocontenido con pesos, tokenizer, chat template, vision tower y drafters) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de tipo Mixture of Experts con 256 expertos y activacion top-8, con 35B parametros totales y 3B activos por token. El repositorio no documenta datos de entrenamiento del modelo base: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se detalla la arquitectura interna del vision tower incluido en el paquete.

La innovacion tecnica del repositorio reside en el formato de despliegue y en las optimizaciones de inferencia. Cada archivo `.basalt` empaqueta pesos, tokenizer, chat template, vision tower y dos drafters de decodificacion especulativa (MTP y DFlash 2) en un unico fichero. El runtime Caldera implementa offload automatico de expertos MoE a RAM del sistema cuando no caben en VRAM, lo que permite ejecutar el modelo en GPUs de 16-24 GB. La variante NVFP4 usa cuantizacion calibrada de expertos con dense y head en int8; la variante STQ usa cuantizacion a 3.000 bits por peso optimizada para tarjetas de 16 GB. El servidor expone un endpoint compatible con la API de OpenAI y soporta KV cache en int8.

## Capacidades

- Generacion de texto y razonamiento, con parametro `reasoning_effort` en la API de chat (incluye el valor `none`).
- Procesamiento de vision: el paquete incluye un vision tower, aunque no se detallan las capacidades concretas.
- Decodificacion especulativa mediante drafters MTP y DFlash 2 integrados.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`).
- Soporte de MoE con offload de expertos a RAM del sistema.
- Soporte de cuantizacion de KV cache en int8.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en GPUs AMD RDNA 2, 3, 3.5 o 4: el paquete `.basalt` y el runtime Caldera permiten ejecutar el modelo en hardware AMD con ROCm 7.x sin necesidad de portar manualmente los pesos ni el tokenizer.
- Inferencia en tarjetas de 16 GB: la variante STQ 3.000 bpw con offload de expertos a RAM permite ejecutar un modelo MoE de 35B en GPUs consumer de 16 GB, a costa de latencia adicional por el acceso a memoria del sistema.
- Servidor local compatible con OpenAI: el comando `basalt serve` expone un endpoint `/v1/chat/completions` que permite integrar el modelo con clientes y frameworks existentes que hablan el protocolo de OpenAI.
- Aceleracion de la generacion mediante decodificacion especulativa: los drafters MTP y DFlash 2 incluidos en el paquete reducen el coste por token en generacion autoregresiva, util en cargas de chat interactivo.
- Evaluacion y benchmarking en hardware AMD: el binario `basalt-bench` permite medir rendimiento del modelo en la GPU objetivo antes de desplegarlo en produccion.
- Procesamiento multimodal con vision tower: el paquete incluye el vision tower, por lo que puede usarse en tareas que requieran entrada de imagen, aunque las capacidades concretas no estan documentadas.
- Configuracion de contexto y KV cache: la configuracion del servidor permite fijar `max-context` y `kv: int8` para ajustar el uso de memoria a la VRAM disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para la variante NVFP4: 32 GB o mas para carga completa en GPU; 16-24 GB con offload de expertos a RAM.
- VRAM para la variante STQ 3.000 bpw: 16 GB o mas, con offload de expertos a RAM.
- GPUs soportadas: RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x o superior.
- GPU consumer: la variante STQ esta disenada para tarjetas de 16 GB; la NVFP4 puede ejecutarse en 16-24 GB con offload.
- Opciones de despliegue: runtime Caldera (build con CMake y Ninja, `-DBASALT_MODELS=all`), servidor `basalt serve` con configuracion JSON, y binario `basalt-bench` para benchmarking.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Hardware objetivo |
|---|---|---|---|---|---|
| yassinsolim/Qwen4-35B-A3B-Caldera | 35B totales / 3B activos | No disponible | Apache-2.0 | `.basalt` | AMD ROCm (RDNA 2-4) |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | No disponible | Apache-2.0 | `.basalt` | CUDA (Basalt original) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Apache-2.0 | No disponible | Multiplataforma |

La comparativa se limita a las variantes del mismo modelo base referenciadas en la model card: el original de Qwen, el paquete Basalt de jesdga orientado a CUDA y este port para AMD ROCm. No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documentan datos de entrenamiento del modelo base ni resultados de benchmarks, por lo que no hay evidencia publicada de su rendimiento.
- La longitud de contexto real del modelo base no esta especificada; el ejemplo de configuracion usa 8192 tokens.
- Los idiomas soportados no estan documentados.
- El offload de expertos a RAM del sistema reduce el rendimiento respecto a la carga completa en GPU; la magnitud de la penalizacion no se indica.
- El runtime Caldera requiere ROCm 7.x o superior y GPUs AMD RDNA 2 o posteriores; no es compatible con CUDA ni con GPUs AMD anteriores.
- El formato `.basalt` es especifico del ecosistema Basalt/Caldera, por lo que no es directamente utilizable con vLLM, llama.cpp, Ollama o TGI.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los drafters de terceros (RadixArk) deben cumplir sus propias condiciones de atribucion.
- No se dispone de informacion sobre sesgos conocidos ni sobre el riesgo de alucinacion del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yassinsolim/Qwen4-35B-A3B-Caldera
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Caldera (ROCm/HIP): https://github.com/yassinsolim/caldera
- Proyecto Basalt original: https://github.com/jesdga95/basalt
- Paquete Basalt de jesdga: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
