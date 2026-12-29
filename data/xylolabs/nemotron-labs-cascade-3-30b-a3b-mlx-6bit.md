# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit

## Resumen
Nemotron-Labs Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) con 30.000 millones de parametros totales y 3.000 millones activos, desarrollado por NVIDIA Labs dentro de la familia Nemotron Cascade. Esta post-entrenado a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y su objetivo declarado es ofrecer capacidades destacadas de programacion agentica en un formato abierto.

La version aqui documentada es la cuantizacion MLX de 6 bits elaborada por Xylolabs, pensada para ejecucion en Apple Silicon mediante la libreria mlx-lm. El repositorio ocupa 26,2 GB y se distribuye en safetensors con codigo personalizado, lo que permite ejecutar un MoE de 30B en hardware Apple con una degradacion de calidad medida (KL medio de 0,0196 y 93,90 % de acuerdo top-1 frente a la referencia BF16 en PyTorch).

Es relevante ahora porque combina un modelo base orientado a tareas de agentes (entornos de ingenieria de software, terminal, front-end, ciberseguridad y 3D) con una via de despliegue local en equipos Apple, algo poco habitual en MoE de este tamano y que facilita evaluaciones sin GPU dedicada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo `nemotron_h` |
| Parametros totales | 30B (segun nombre del modelo; no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX, `group_size=64`); existen variantes del mismo autor en 3, 4 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base es un MoE de 30B con 3B de parametros activos, con la etiqueta de arquitectura `nemotron_h` en el repositorio. NVIDIA indica que Cascade-3 se post-entrena desde NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y que emplea "Cascade RL" junto con destilacion on-policy multidominio (MOPD). Para el entrenamiento agentico se construyeron cerca de un millon de entornos y tareas repartidos entre ingenieria de software, uso de terminal, programacion front-end, ciberseguridad y creacion 3D.

No se detalla en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset, la presencia de RLHF o DPO clasicos, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La cuantizacion de Xylolabs parte de la revision `69f8b672dd15` del modelo de NVIDIA con `group_size=64` y se evalua frente a la referencia BF16 en PyTorch sobre particiones Wiki, Chat y Held-out.

## Capacidades
- Generacion de texto conversacional y de proposito general (`pipeline_tag: text-generation`).
- Programacion agentica: el modelo base se presenta como lider en su categoria en tareas de codigo con agentes.
- Tareas de ingenieria de software (benchmark SWE Verified y SWE Multilingual reportados por NVIDIA).
- Uso de terminal, programacion front-end, ciberseguridad y creacion 3D como dominios de entrenamiento declarados.
- Razonamiento cientifico evaluado en GPQA-Diamond (mencionado en la figura comparativa del modelo base).
- Compatible con `mlx-lm` para inferencia y generacion en Apple Silicon.
- Soporte de tool calling, function calling, agentes multi-paso o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente de programacion en local sobre Mac: con `mlx-lm` y los pesos de 6 bits (26,18 GB) se puede ejecutar generacion de codigo en un Apple Silicon con memoria unificada suficiente, evitando envios de codigo propietario a la nube.
- Agentes de resolucion de incidencias en repositorios: el modelo base reporta 75,7 en SWE Verified, por lo que resulta adecuado para flujos que leen el repositorio, localizan el fallo y proponen un parche dentro de un bucle de herramientas.
- Automatizacion de tareas de terminal: el entrenamiento incluye uso de terminal, lo que lo hace apto para agentes que ejecutan comandos y validan resultados en entornos aislados.
- Revision de codigo en front-end: el dominio de programacion front-end forma parte del entrenamiento agentico, por lo que puede emplearse en generacion y correccion de componentes y hojas de estilo.
- Evaluacion de modelos en entornos de investigacion: la tabla de precision por cuantizacion (3, 4, 6 y 8 bits) permite estudiar el compromiso entre tamano en disco (15,20 a 33,38 GB) y fidelidad respecto a BF16.
- Prototipado offline en portatiles Apple: la integracion con mlx-lm y el comando `mlx_lm.generate` permiten pruebas rapidas sin infraestructura GPU, util para demos y validaciones de prompts.

## Benchmarks y rendimiento
Resultados del modelo base reportados por NVIDIA (segun la tabla incluida en la model card; no se indican unidades adicionales):

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Cascade-3-30B-A3B |
|---|---|---|---|---|---|---|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | no disponible (tabla truncada) |

Metricas de fidelidad de la cuantizacion MLX de Xylolabs frente a la referencia BF16:

| Cuantizacion | Tamano (GB) | KL medio | Top-1 |
|---|---:|---:|---:|
| MLX 3 bits | 15,20 | 0,1063 | 85,76 % |
| MLX 4 bits | 17,76 | 0,0531 | 89,83 % |
| MLX 6 bits (esta) | 26,18 | 0,0196 | 93,90 % |
| MLX 8 bits | 33,38 | 0,0119 | 95,23 % |

No hay resultados publicados en la informacion disponible para MMLU, HumanEval, GSM8K ni GPQA-Diamond con valores numericos.

## Requisitos de hardware
- Pesos en disco: 26,18 GB para esta cuantizacion de 6 bits; el repositorio ocupa 26,2 GB.
- VRAM/memoria unificada estimada para inferencia: aproximadamente 26,2 GB de pesos mas overhead de contexto y cache KV; con contexto largo puede requerir por encima de 30 GB de memoria unificada.
- Plataforma objetivo: Apple Silicon con MLX (`mlx-lm`). No esta pensado para GPUs CUDA en este formato.
- Equipos compatibles en la practica: Mac con 32 GB o mas de memoria unificada para esta version de 6 bits; para Mac de 16-24 GB habria que usar las variantes de 3 o 4 bits del mismo autor.
- Opciones de despliegue: `mlx-lm` (recomendado por el autor); vLLM, llama.cpp, Ollama o TGI no estan indicados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | SWE Verified | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Cascade-3-30B-A3B (este, MLX 6 bits) | 30B totales / 3B activos | no disponible | 75,7 (base) | OpenMDW 1.1 | MLX |
| Qwen3.6 35B-A3B | 35B totales / 3B activos | no disponible | 73,4 | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | 76,0 | no disponible | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B totales / 5B activos | no disponible | 79,2 | no disponible | no disponible |

Frente a los alternativas de la tabla, Cascade-3 queda por encima de Qwen3.6 35B-A3B en SWE Verified (75,7 frente a 73,4) y por debajo de Muse Glimmer-30B (76,0) e Inkling2 Mini (79,2). Las licencias y contextos de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 6 bits introduce una perdida medible de fidelidad: KL medio de 0,0196 y 6,10 % de desacuerdo top-1 frente a BF16, segun los datos del autor.
- No hay informacion sobre idiomas soportados; no se puede garantizar calidad en castellano sin evaluacion propia.
- Longitud de contexto no disponible, lo que impide dimensionar el cache KV y los requisitos de memoria para tareas largas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; en tareas de agentes con ejecucion de comandos conviene validar acciones antes de aplicarlas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia OpenMDW 1.1: es una licencia distinta de Apache-2.0 o MIT; deben revisarse sus terminos exactos antes de uso comercial.
- Es una cuantizacion de terceros (Xylolabs) con codigo personalizado (`custom_code`), no publicada oficialmente por NVIDIA; conviene validar el comportamiento frente al modelo original.
- El recuento de parametros del repositorio no esta verificado, por lo que las cifras de 30B/3B proceden del nombre y de la documentacion del modelo base.
- No se indican cuantizaciones GGUF, por lo que este artefacto no es directamente utilizable en ecosistemas fuera de MLX.
- Las puntuaciones de la tabla de benchmarks proceden del informe oficial de NVIDIA; la tabla incluida en el repositorio aparece truncada y faltan filas.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base de preentrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Guia de ejecucion (model zoo): https://modelzoo.xylolabs.com/m/nemotron-labs-cascade-30b-a3b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante 3 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Coleccion Nemotron Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
