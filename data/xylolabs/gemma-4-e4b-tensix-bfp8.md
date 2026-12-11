# Xylolabs/gemma-4-E4B-Tensix-BFP8

## Resumen

Gemma-4-E4B-Tensix-BFP8 es una cuantización del modelo base google/gemma-4-E4B realizada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una redistribucion de los pesos del Gemma 4 Efficient 4B en formatos de coma flotante en bloque (block floating point) bfloat8_b y bfloat4_b, que son los formatos nativos que consumen las unidades Tensix a traves de tt-metal y ttnn. El pipeline declarado es any-to-any, lo que sugiere que el modelo base conserva capacidades multimodales, aunque la model card no detalla las modalidades concretas.

El repositorio aloja cuatro carpetas: dos variantes de cuantizacion (BFP4 y BFP8) y sus copias empaquetadas en tiles Tensix. La variante BFP8 mantiene atencion y MLP en bfloat8_b con el resto en bf16, alcanzando una divergencia media de KL de 0,00186 frente a BF16 sobre 8.176 posiciones de texto en ingles y coreano, mientras que BFP4 sube a 0,05101. El modelo cuenta con 8.667.245.130 parametros segun los safetensors, lo que indica que el sufijo "E4B" hace referencia a parametros activos o efectivos y no al total.

La relevancia actual del modelo es de nicho pero clara: permite ejecutar un Gemma 4 en hardware de inferencia alternativo a GPU (las NPU Tensix de Tenstorrent) sin tener que recurrir a conversiones manuales, con pesos ya validados tensor a tensor contra el modelo original y con scripts de empaquetado y verificacion incluidos. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo base Gemma suele tener terminos propios que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B); no se detalla en la model card |
| Parametros totales | 8.667.245.130 |
| Parametros activos | no disponible (el sufijo E4B sugiere 4B efectivos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP, resto bf16) y BFP4 (bfloat4_b en atencion y MLP, resto bf16); versiones empaquetadas en tiles Tensix |
| Idiomas soportados | no disponible (la evaluacion KL usa ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4, bfp8, bfp4-packed, bfp8-packed); no hay GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de su identificacion como google/gemma-4-E4B y su referencia al Gemma 4 Technical Report (arXiv:2607.02770). No se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se especifica si el modelo emplea mezcla de expertos, atencion lineal u otra innovacion, aunque el nombre "E4B" y el recuento total de 8,67 mil millones de parametros apuntan a un modelo con parametros efectivos inferiores al total.

La innovacion tecnica de esta ficha no reside en el entrenamiento sino en la cuantizacion: se aplica block floating point con formatos bfloat8_b y bfloat4_b, que empaquetan bloques de valores compartiendo un exponente, lo que encaja con la aritmetica de las unidades Tensix. La validacion se hace mediante divergencia KL sobre 8.176 posiciones de WikiText-2 y Wikipedia en coreano, con un limite de 1,5 veces la referencia Q4_K_M. Las carpetas empaquetadas almacenan los mismos valores que las no empaquetadas, verificadas tensor a tensor, con la unica diferencia de que -0.0 se carga como +0.0.

## Capacidades

- Generacion de texto y continuacion de texto: la model card indica explicitamente que se distribuye el modelo preentrenado, sin plantilla de chat.
- Capacidades any-to-any declaradas en el pipeline tag, aunque sin detalle de las modalidades soportadas.
- Razonamiento, codigo y matematicas: no confirmado en la informacion disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la evaluacion KL incluye ingles y coreano, pero no se publica la lista de idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar Gemma 4 E4B sobre NPU Wormhole o Blackhole usando tt-metal y ttnn, aprovechando los pesos ya empaquetados en tiles Tensix y evitando conversiones manuales.
- Investigacion en cuantizacion de bajo rango: las carpetas BFP4 y BFP8, con sus valores de KL medidos, sirven para estudiar el impacto de bfloat4_b y bfloat8_b en la calidad del modelo frente a BF16 y Q4_K_M.
- Validacion de pipelines de inferencia alternativa: los scripts pack_tensix.py y verify_grid.py permiten comprobar la integridad de los pesos empaquetados y compararlos tensor a tensor con la version en cuadricula.
- Generacion de texto en entornos con restricciones de memoria: la variante BFP8 ocupa 11,337 GB empaquetada y BFP4 9,365 GB, lo que permite ajustar el consumo de DRAM segun el presupuesto del acelerador.
- Prototipado de continuacion de texto: al ser un modelo preentrenado sin plantilla de chat, encaja en tareas de completado y evaluacion de perplejidad sobre corpus en ingles y coreano.
- Benchmarking de hardware: sirve como carga de referencia para medir latencia y throughput de las NPU Tensix con un modelo de 8,67 mil millones de parametros en formatos nativos.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| BFP4 | 9,365 | 0,05101 |
| BFP4 packed | 11,775 | 0,05101 |
| BFP8 | 11,337 | 0,00186 |
| BFP8 packed | 13,720 | 0,00186 |

La KL se calcula sobre 8.176 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia), con un limite de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole, mediante tt-metal y ttnn.
- VRAM/DRAM estimada: entre 9,4 GB (BFP4 sin empaquetar) y 13,7 GB (BFP8 empaquetado); el repo completo ocupa 33,1 GB.
- GPU: no es el destino principal; la model card muestra un ejemplo de carga con transformers y dtype bfloat16, pero no se documentan requisitos de VRAM en GPU.
- Consumer GPU: no confirmado; el modelo esta pensado para aceleradores Tensix.
- Opciones de despliegue: ttnn/tt-metal con tensix-runner (commit 1cd8d64 o posterior), y transformers para carga en bf16.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Destino |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-Tensix-BFP8 | 8,67 B | no disponible | safetensors BFP4/BFP8 | Apache 2.0 | NPU Tensix |
| google/gemma-4-E4B (base) | 8,67 B | no disponible | safetensors bf16 | segun model card del base | GPU/CPU |
| Cuantizaciones Q4_K_M del base | no disponible | no disponible | GGUF | segun base | CPU/GPU consumer |

La comparativa con alternativas de la misma categoria (otras cuantizaciones de Gemma 4 E4B) no esta disponible en detalle; la model card solo menciona Q4_K_M como referencia de calidad para el calculo de KL.

## Limitaciones y advertencias

- Es un modelo preentrenado: no incluye plantilla de chat ni ajuste de instrucciones, por lo que no debe usarse directamente como asistente conversacional.
- La model card no publica la lista de idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- La cuantizacion BFP4 introduce una divergencia KL de 0,05101, muy superior a la de BFP8 (0,00186); conviene validar la calidad en la tarea concreta antes de usar BFP4 en produccion.
- Los pesos estan optimizados para Tensix; fuera de ese hardware pierden su ventaja de formato y deben cargarse en bf16.
- La licencia declarada es Apache 2.0, pero el modelo base Gemma puede tener terminos adicionales que deben revisarse antes de un uso comercial.
- Las carpetas empaquetadas requieren tensix-runner 1cd8d64 o posterior; versiones anteriores no cargaran los tiles.
- No se dispone de datos de latencia, throughput ni comportamiento en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-E4B-Tensix-BFP8/blob/main/BENCHMARKS.md
