# paragonX/Inkling-2-Mini-HRNAX-N1

## Resumen

Inkling-2-Mini-HRNAX-N1 es un empaquetado de pesos nativo del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por el usuario paragonX. No se trata de un modelo entrenado desde cero, sino de una distribución de pesos optimizada para inferencia nativa en Apple Silicon mediante el motor Ferro (ferro 0.5.0+). El modelo base es un transformer MoE multimodal con bucle (looped transformer) de 26,4B parámetros lógicos, 24 capas físicas, núcleo L6-L17 repetido tres veces (48 visitas efectivas), 128 expertos enrutados con top-k = 8 y una torre de visión.

La propuesta de valor de este pack es la preservación casi literal de los pesos oficiales: el 95,3% de los bytes de los pesos principales y el 97,6% de los bytes del pack (1.243 de 1.244 tensores) se copian bit a bit desde el release oficial, manteniendo los expertos enrutados nativos en NVFP4 (capas L0-L19) y MXFP8 (capas L20-L23), la atención en BF16 en las 24 capas, los embeddings BF16 y el codificador visual BF16. Solo se cuantiza la cabeza de desembebido (unembed), que pasa de BF16 a T8 con rotación Hadamard, reduciendo su tamaño de 0,863 a 0,432 GiB.

El resultado es un pack de 17,754 GiB (5,78 bits por peso efectivos sobre los 26,389B parámetros lógicos) que, combinado con la pila de precisión FP32 por defecto de Ferro (KV y activaciones en FP32), alcanza un 99,88% de acuerdo top-1 y una divergencia KL de 0,000014 nats frente a la referencia exacta en PyTorch FP32. Es relevante para desarrolladores que quieran ejecutar un MoE multimodal de 26B en hardware Apple con pérdida prácticamente nula respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con bucle (looped transformer), 24 capas fisicas, nucleo L6-L17 repetido 3x (48 visitas), 128 expertos enrutados, top-k = 8, torre de vision |
| Parametros totales | 26.389B logicos (17.598.112.872 parametros reales en safetensors del pack) |
| Parametros activos | No disponible (top-k = 8 sobre 128 expertos, sin cifra oficial de activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (expertos L0-L19), MXFP8 (expertos L20-L23), BF16 (atencion, embeddings, vision, routers, normas), T8 con rotacion Hadamard (cabeza unembed) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de thinkingmachines/Inkling-2-Mini) |
| Formato de pesos | hrnax-v3 (safetensors, 4 shards, 1.246 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con bucle: 24 capas fisicas donde el nucleo L6-L17 se recorre tres veces, dando 48 visitas efectivas por token. Dispone de 128 expertos enrutados con top-k = 8, una torre de vision integrada y embeddings de tokens en BF16. La innovacion del pack HRNAX-N1 no reside en el entrenamiento (que corresponde a thinkingmachines) sino en la preservacion del formato nativo de pesos: los expertos enrutados se mantienen en NVFP4 en las capas L0-L19 y en MXFP8 en las capas L20-L23, copiados byte a byte desde el release oficial, igual que la atencion BF16 de las 24 capas, los embeddings BF16, el codificador visual BF16, los routers, las normas y las convoluciones. Solo la cabeza de desembebido se recuantiza a T8 con rotacion Hadamard.

El detalle de layout incluye 160 tensores NVFP4 (10,679 GiB) en capas L0-L19, 16 tensores MXFP8 (3,916 GiB) en L20-L23, 144 tensores de atencion BF16 (1,200 GiB), 923 tensores BF16 de embeddings, vision y planos (embed 0,863 GiB, visual 0,593 GiB, normas/routers/convs/gates 0,073 GiB) y 3 tensores T8 para el unembed (0,432 GiB). El pack omite opcionalmente mtp.safetensors. Ferro aplica por defecto una pila de precision FP32 (KV y activaciones en FP32) con prefill NAX de 2 planos half y 3 planos bfloat, y atencion KV FP32 con split hi+lo, disenada para evitar la acumulacion de error de redondeo a lo largo de las tres pasadas del bucle. Se ofrece un drafter especulativo opcional (incoai/Inkling-2-Mini-DFlash2, 0,923 GiB, 5 capas BF16, Apache-2.0) para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento multimodal image-text-to-text (entrada de imagen y texto).
- Procesamiento de trazas de agente y tool calling (el pack incluye evaluacion sobre trayectorias agenticas y de herramientas).
- Capacidades de vision mediante torre de vision BF16 integrada.
- Soporte de razonamiento multi-paso y agentes (evaluado con secuencias de hasta 2.031 tokens y trazas reales de agente).
- Decodificacion especulativa opcional mediante drafter DFlash2.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el pack esta disenado para el motor Ferro en Apple M5 Max y similares, permitiendo ejecutar un MoE multimodal de 26B en hardware de escritorio Apple con precision practicamente equivalente al modelo original.
- Asistentes conversacionales multimodales: la combinacion de torre de vision y contexto conversacional permite gestionar dialogos donde el usuario adjunta imagenes y espera respuestas textuales coherentes en varios turnos.
- Agentes con tool calling: el modelo base soporta trazas agenticas y el pack preserva esa capacidad, de modo que puede integrarse en pipelines que requieran llamadas a funciones y razonamiento multi-paso.
- Evaluacion de fidelidad de cuantizacion: investigadores pueden usar este pack como referencia para medir el impacto de distintas pilas de precision (FP32 vs BF16 vs FP16) sobre un modelo con bucle, gracias a los datos de ablacion publicados.
- Prototipado de inferencia especulativa: el drafter DFlash2 opcional permite experimentar con decodificacion especulativa sobre un modelo multimodal grande en Metal.
- Desarrollo de motores de inferencia alternativos: el layout hrnax-v3 documentado tensor a tensor sirve como especificacion para implementar kernels Metal o de otro tipo que respeten el formato nativo NVFP4/MXFP8.

## Benchmarks y rendimiento

Evaluacion de fidelidad frente a PyTorch FP32 (test_256: 234 secuencias, 173.971 tokens, incluye trazas agenticas y de herramientas):

| Configuracion | Peso (GiB) | KL media (nats) | IC 95% | Top-1 |
|---|---:|---:|---|---:|
| HRNAX-N1 (atencion BF16 en 24 capas, expertos nativos, KV y activaciones FP32) | 17,754 | 0,000014 | [0,00001, 0,00002] | 99,88% |
| N1-BF16 L0-L17 (atencion T8 en cola, KV y activaciones FP32) | 17,604 | 0,00056 | [0,00037, 0,00084] | 99,74% |
| N0 (expertos nativos + atencion T8, activaciones FP32) | 17,155 | 0,07726 | [0,04700, 0,12491] | 95,78% |
| HRNAX-Q1 (T4/T8 hrnax-v1) | 16,832 | 0,11662 | [0,07835, 0,17415] | 93,54% |

Ablacion de precision en runtime sobre pesos nativos (test_256):

| Precision | KL global | Top-1 global | KL decode-128 | KL agente decode |
|---|---:|---:|---:|---:|
| FP32 prefill + FP32 decode + KV FP32 (por defecto en Ferro para N1) | 0,000014 | 99,88% | 0,00048 | 0,00112 |
| Solo KV BF16 (lineales FP32) | 0,06461 | 96,31% | 0,07240 | 0,20836 |
| Solo KV FP16 (lineales FP32) | 0,03741 | 97,52% | 0,04655 | 0,12307 |
| Prefill FP16 + decode FP32 (KV FP32) | 0,05100 | 96,98% | 0,05806 | 0,16094 |
| Solo atencion FP16 | 0,04519 | 97,29% | — | — |
| Solo expertos FP16 | 0,03846 | 97,57% | — | — |

Acuerdo end-to-end en motor Metal (Apple M5 Max, ferro 0.5.0), texto frente a PyTorch FP32 (ei-v1-fp32/text, allow_tf32=False):

| Suite y referencia | Precision | Posiciones | Top-1 | Top-5 | KLD media | No finitos |
|---|---|---:|---:|---:|---:|---:|
| Texto vs PyTorch FP32 | kv=f32, act=f32 | 868 (7 prompts) | 99,88% (867/868) | 100,00% | 0,0000 | 0 |
| Texto vs PyTorch FP32 | kv=bf16, act=f16 | 868 (7 prompts) | 98,85% (858/868) | 100,00% | 0,0012 | 0 |

## Requisitos de hardware

- VRAM/espacio de pesos: 17,754 GiB para los pesos en formato hrnax-v3; 17,779 GiB totales considerando los 13 ficheros del pack.
- Memoria unificada: disenado para Apple Silicon (Apple M5 Max Mac Studio verificado); requiere memoria unificada suficiente para pesos mas KV cache en FP32, lo que incrementa el consumo frente a KV de 16 bits.
- GPU recomendadas: Apple Silicon de gama alta (M5 Max verificado); no se documentan requisitos para GPU NVIDIA en esta informacion.
- Cabe en GPU consumer: no disponible para NVIDIA; en Apple Silicon depende del modelo concreto y de la memoria unificada disponible.
- Opciones de despliegue: motor Ferro 0.5.0+ (unico soportado de forma nativa para hrnax-v3); el modelo base podria ejecutarse con otras pilas, pero el pack esta empaquetado para Ferro.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Drafter especulativo opcional: incoai/Inkling-2-Mini-DFlash2 (0,923 GiB) para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-HRNAX-N1 | 26,389B logicos (17,598B reales) | No disponible | NVFP4/MXFP8/BF16/T8 | Apache-2.0 | Hugging Face, 69 descargas |
| Inkling-2-Mini-HRNAX-Q1 | No disponible | No disponible | T4/T8 hrnax-v1 | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B MoE | No disponible | NVFP4/MXFP8/BF16 nativo | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El pack depende del motor Ferro 0.5.0+; no es un formato estandar (safetensors con layout hrnax-v3) y no se puede cargar directamente en vLLM, llama.cpp, Ollama o TGI sin conversion.
- La precision por defecto en Ferro usa KV y activaciones FP32, lo que aumenta el consumo de memoria frente a configuraciones de 16 bits; usar KV BF16 o FP16 degrada notablemente la fidelidad (KL de 0,06461 y 0,03741 respectivamente frente a 0,000014).
- El modelo base tiene bucle L6-L17 repetido tres veces, lo que amplifica el error de redondeo en trazas largas de agente; no se recomienda reducir la precision de KV en produccion con trazas agenticas.
- Riesgo de alucinacion: no documentado en la informacion proporcionada, pero inherente a los modelos generativos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los terminos del release original de thinkingmachines.
- El pack omite mtp.safetensors (multi-token prediction opcional); si se necesita esa capacidad, debe obtenerse del modelo base.
- El drafter especulativo DFlash2 se descarga por separado y no esta incluido en el pack.
- Solo se ha verificado end-to-end en Apple M5 Max con ferro 0.5.0; el rendimiento en otros chips Apple no esta documentado.
- El modelo tiene solo 69 descargas y 0 likes en el momento de la ficha; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face del pack: https://huggingface.co/paragonX/Inkling-2-Mini-HRNAX-N1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Ferro: https://github.com/paragontasx/ferro
- Drafter especulativo DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Pack alternativo HRNAX-Q1: https://huggingface.co/paragonX/Inkling-2-Mini-HRNAX-Q1
