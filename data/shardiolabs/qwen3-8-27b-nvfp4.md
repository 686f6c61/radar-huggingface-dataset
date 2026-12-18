# shardiolabs/Qwen3.8-27B-NVFP4

## Resumen

Qwen3.8-27B-NVFP4 es una cuantizacion NVFP4 del modelo Qwen/Qwen3.8-27B publicada por shardiolabs. El checkpoint aplica el NVIDIA Model Optimizer 0.47.0 para convertir a NVFP4 (W4A4, grupo de 16) todas las capas Linear grandes del modelo de lenguaje: MLP, `lm_head`, proyecciones de atencion q/k/v/o y las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de Gated DeltaNet. Frente a la version de NVIDIA (`nvidia/Qwen3.8-27B-NVFP4`), que mantiene 208 tensores de atencion y DeltaNet en FP8 (7,2 GB), esta build los cuantiza tambien a NVFP4.

El resultado es un checkpoint que lee 14,45 GB por token en decodificacion de un solo flujo, frente a los 17,61 GB de la version de NVIDIA, con un tamano en disco de 18,77 GB frente a 21,92 GB. La revision actual selecciona escalas de bloque por busqueda (21 candidatas entre 0,60x y 1,10x del maximo del bloque) para minimizar el error de redondeo, reduciendo el error de los pesos de 4 bits del 9,48% al 8,59%.

El modelo es relevante porque demuestra que es posible cuantizar a NVFP4 las proyecciones de atencion y DeltaNet sin perder apenas calidad (93,00% de acuerdo con BF16 frente al 94,33% de la build con FP8) mientras se reduce el ancho de banda de memoria, que es el cuello de botella real en decodificacion autoregresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion y Gated DeltaNet (48 capas DeltaNet, 16 capas de atencion), mas torre de vision y cabeza MTP |
| Parametros totales | 27B (segun el nombre del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, grupo de 16) en capas Linear del LM; BF16 en embeddings, `in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`, normas, torre de vision y cabeza MTP; KV cache sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que combina 48 capas de Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) y 16 capas de atencion clasica, ademas de una torre de vision para entrada image-text-to-text y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa. Esta build conserva la cabeza MTP en BF16 precisamente para que los motores de inferencia puedan usarla como drafter.

La cuantizacion se realizo con NVIDIA Model Optimizer 0.47.0. La innovacion principal de esta revision es la seleccion de escalas de bloque: en lugar de tomar la escala por defecto (derivada del peso maximo del bloque), se evaluan 21 escalas candidatas entre 0,60x y 1,10x del maximo y se elige la que redondea el bloque mas cerca de los pesos BF16 originales. Solo el 28% de las escalas de la build de NVIDIA usan el valor por defecto, lo que confirma que la busqueda de escalas es una practica extendida. El layout, el tamano y los bytes leidos por token no cambian; solo mejora la precision. No se dispone de informacion sobre los datos de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Razonamiento con modo thinking activable (etiquetas think).
- Generacion de codigo, con evaluacion especifica en el conjunto de comparacion (acuerdo con BF16 del 92,98% en coding).
- Matematicas: evaluado en GSM8K con 98,3% de acierto en respuestas que terminan en 2.048 tokens.
- Vision: pipeline image-text-to-text, con torre de vision en BF16.
- Tool calling / function calling: 30/30 casos resueltos en la evaluacion del autor.
- Capacidades multilingues: el conjunto de evaluacion incluye prompts multilingues, aunque no se detallan los idiomas soportados.
- Decodificacion especulativa mediante cabeza MTP en BF16, compatible con drafters como DFlash2.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Despliegue en hardware con memoria limitada como NVIDIA GB10: el checkpoint lee 14,45 GB por token frente a 17,61 GB de la build de NVIDIA, lo que permite servir el modelo en un unico GB10 con 52,3 GiB de pico de memoria y 33,9 tokens/s en un flujo.
- Atencion al cliente automatizada: el modelo soporta conversaciones multi-turno con modo thinking y tool calling, adecuado para agentes que consultan APIs externas.
- Generacion de codigo en produccion: con 30/30 en tool calls y 92,98% de acuerdo con BF16 en coding, puede integrarse en pipelines que requieren llamadas a funciones y generacion de parches.
- Razonamiento matematico asistido: GSM8K al 98,3% permite usar el modelo en tutoria o verificacion de calculos paso a paso con modo thinking.
- Procesamiento de documentos con imagenes: la torre de vision permite extraer informacion de capturas, formularios o diagramas en flujos image-text-to-text.
- Servicio de alto throughput en un solo nodo: con 8 flujos alcanza 177 tokens/s y con 32 flujos 390 tokens/s en vLLM 0.32.0 con DFlash2, adecuado para batch de inferencia en produccion.
- Evaluacion comparativa de cuantizaciones: el checkpoint sirve como referencia para investigar el impacto de NVFP4 frente a FP8 en capas de atencion y DeltaNet.

## Benchmarks y rendimiento

Acuerdo greedy con BF16 en 200 prompts (46.706 tokens de respuesta, vLLM 0.32.0):

| Build | Layout | Acuerdo con BF16 | Coding |
|---|---|---|---|
| BF16 (suelo del motor) | - | 99,54% | 99,51% |
| nvidia/Qwen3.8-27B-NVFP4 | FP8 atencion y DeltaNet | 94,33% | 94,58% |
| RadixArk/Qwen3.8-27B-NVFP4 | FP8 atencion y DeltaNet | 93,73% | 93,47% |
| Esta revision | todo NVFP4 | 93,00% | 92,98% |
| Primera revision (4a47ea5e) | todo NVFP4 | 92,63% | 92,29% |

Rendimiento en un GB10 (temperatura 0, thinking on, 512 tokens de salida):

| Receta | Revision | 1 flujo | 8 flujos | 32 flujos | Memoria pico |
|---|---|---|---|---|---|
| vLLM 0.32.0 con DFlash2 | esta | 33,9 tok/s | 177 tok/s | 390 tok/s | 52,3 GiB |
| SGLang 0.5.22 con DFlash2 | primera | 36,3 tok/s | 166 tok/s | 329 tok/s | 58,1 GiB |

Comparativa con nvidia/Qwen3.8-27B-NVFP4 (mismo motor y ajustes, primera revision):

| Metrica | Esta build | NVIDIA |
|---|---|---|
| vLLM 0.32.0 + DFlash2, 1 / 8 flujos | 35,7 / 181 tok/s | 29,0 / 160 tok/s |
| SGLang 0.5.22 + DFlash2, 1 / 8 flujos | 35,2 / 166 tok/s | 30,4 / 150 tok/s |
| SGLang sin drafts, 1 / 8 flujos | 14,9 / 101 tok/s | 12,5 / 85,9 tok/s |
| GSM8K (250 preguntas) | 98,3% | 98,4% |
| Tool calls (30 casos) | 30/30 | 30/30 |

## Requisitos de hardware

- VRAM estimada: 18,77 GB en disco; 14,45 GB de pesos leidos por token en decodificacion de un flujo. Con KV cache en FP8 o BF16, el pico medido en un GB10 es de 52,3 GiB con vLLM y 32 flujos.
- GPU recomendadas: NVIDIA GB10 (medido). Al ser NVFP4, requiere GPUs con soporte nativo de FP4 (arquitecturas Blackwell y posteriores).
- Cabe en consumer GPU: no disponible; no se aportan datos de consumo en RTX 4090 u otras consumer.
- Opciones de despliegue: vLLM 0.32.0 con DFlash2, SGLang 0.5.22 con DFlash2, y el runtime Keystone 0.1.10.
- Latencia y throughput: 33,9 tokens/s en un flujo, 177 tokens/s en 8 flujos y 390 tokens/s en 32 flujos con vLLM 0.32.0 y DFlash2 sobre un GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Layout cuantizacion | Acuerdo con BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| shardiolabs/Qwen3.8-27B-NVFP4 (esta) | 27B | no disponible | todo NVFP4 | 93,00% | apache-2.0 | Hugging Face |
| nvidia/Qwen3.8-27B-NVFP4 | 27B | no disponible | FP8 atencion y DeltaNet, NVFP4 resto | 94,33% | no disponible | Hugging Face |
| RadixArk/Qwen3.8-27B-NVFP4 | 27B | no disponible | FP8 atencion y DeltaNet, NVFP4 resto | 93,73% | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (BF16) | 27B | no disponible | BF16 | 99,54% (suelo) | no disponible | Hugging Face |

La ventaja de esta build frente a NVIDIA es un 23% mas de throughput en un flujo y un 13% mas en 8 flujos con vLLM, a costa de 1,33 puntos de acuerdo con BF16. Frente a la build BF16, el ahorro de memoria es sustancial (18,77 GB frente al tamano completo en BF16, no indicado).

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce un error de redondeo del 8,59% en los pesos de 4 bits, lo que reduce el acuerdo con BF16 al 93,00% (frente al 99,54% del propio BF16).
- El KV cache no esta cuantizado; para servir con KV cache en FP8 hay que configurarlo en el motor.
- Requiere hardware con soporte NVFP4 (Blackwell o posterior); no es ejecutable en GPUs anteriores sin emulacion.
- El rendimiento medido se limita a un unico GB10; no hay datos de latencia en otras GPUs.
- El drafter DFlash2 acepta menos borradores en esta revision que en la primera (3,24 frente a 3,28 tokens por paso en vLLM), lo que puede afectar a la decodificacion especulativa.
- La receta de SGLang mantiene la primera revision porque esta cuesta un 13% en un flujo.
- No se dispone de informacion sobre sesgos, idiomas soportados ni restricciones adicionales de la licencia apache-2.0 mas alla de las estandar.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Riesgo de alucinacion no evaluado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/Qwen3.8-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Build de RadixArk: https://huggingface.co/RadixArk/Qwen3.8-27B-NVFP4
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Comparativa de builds: https://github.com/shardiolabs/recipes/tree/main/comparisons/qwen3.8-27b-nvfp4-builds-gb10
- Receta vLLM: https://github.com/shardiolabs/recipes/tree/main/vllm/qwen3.8-27b-shardiolabs-nvfp4-gb10
- Receta SGLang: https://github.com/shardiolabs/recipes/tree/main/sglang/qwen3.8-27b-shardiolabs-nvfp4-gb10
- Runtime Keystone: https://github.com/shardiolabs/keystone
