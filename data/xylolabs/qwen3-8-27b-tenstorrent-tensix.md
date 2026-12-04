# Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix

## Resumen

Qwen3.8-27B-Tenstorrent-Tensix es una cuantizacion del modelo multimodal Qwen/Qwen3.8-27B realizada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de un artefacto de despliegue: los pesos originales en BF16 se reconvierten a formatos de coma flotante en bloque (block floating point, BFP) de 4 y 8 bits, empaquetados para su ejecucion sobre el stack tt-metal, ttnn y tt-forge.

El modelo base es un transformer de 27.000 millones de parametros con capas de atencion, capas DeltaNet (atencion lineal) y bloques MLP, y una cabeza de salida (LM head) separada. La cuantizacion preserva la fidelidad numerica respecto al BF16 original con divergencias medidas en KL: 0,02894 para el formato BFP4 y 0,00074 para BFP8, lo que permite elegir entre un perfil de memoria reducido o uno de mayor calidad.

La relevancia actual radica en que abre la inferencia de un modelo de 27B en hardware de aceleracion no-GPU (NPU Tensix) con un peso empaquetado de 17,6 GB en BFP4, frente a los 53,79 GB del BF16, manteniendo una licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion, capas DeltaNet y MLP; LM head separada (arquitectura del base Qwen3.8-27B) |
| Parametros totales | 27.000 millones (segun nomenclatura del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), BF16 (referencia), Q4_K_M (referencia llama.cpp) |
| Idiomas soportados | no disponible (evaluacion KL realizada en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix), con metadatos quant4.json / quant8.json e index de safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B: un transformer con atencion estandar, capas DeltaNet (atencion lineal) y bloques MLP, con una cabeza de lenguaje separada. La model card no detalla el proceso de entrenamiento del base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la documentacion de Qwen. El trabajo de Xylolabs es exclusivamente de cuantizacion y empaquetado, no de entrenamiento.

La innovacion tecnica reside en el uso de block floating point (BFP) en lugar de cuantizacion entera: cada bloque de pesos comparte un exponente, lo que reduce el error frente a esquemas de cuantizacion escalar. Los pesos se empaquetan con `pack_tensix.py` y se verifican con `verify_grid.py`, que permite round-trip de los valores empaquetados con `--device`. La evaluacion de fidelidad usa KL divergence frente al BF16: 16.240 posiciones en cuatro textos (Wikipedia inglesa y coreana, y respuestas del propio modelo en plantilla de chat) para BFP4, y 4.094 posiciones (WikiText-2 y Wikipedia coreana) para BFP8, con un limite de 1,5 veces la KL de referencia de Q4_K_M.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno mediante plantilla de chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base multimodal.
- Capacidades de codigo y matematicas propias del base Qwen3.8-27B (no verificadas en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: evaluado en ingles y coreano; cobertura completa de idiomas no disponible.
- Modo thinking (etiquetas think): no disponible en la informacion proporcionada.
- Despliegue nativo en NPU Tensix (Wormhole/Blackhole) ademas de inferencia estandar en transformers.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar un modelo de 27B en NPU Wormhole o Blackhole usando los pesos empaquetados en BFP4 (17,6 GB) o BFP8 (30,96 GB), evitando depender de GPUs NVIDIA.
- Prototipado con transformers: cargar la carpeta `bfp4/` o `bfp8/` con `AutoModelForCausalLM` y `dtype="bfloat16"` para validar respuestas antes de portar al stack tt-metal.
- Evaluacion de calidad de cuantizacion: comparar la KL de BFP4 (0,02894) y BFP8 (0,00074) frente a Q4_K_M (0,02081) para seleccionar el formato segun tolerancia a degradacion.
- Servicio conversacional multilingue: usar la plantilla de chat del modelo para atender consultas en ingles y coreano, idiomas sobre los que se valido la fidelidad numerica.
- Tareas de imagen-texto: aprovechar el pipeline image-text-to-text del base para descripcion de imagenes o VQA, sujeto a validacion en el hardware destino.
- Benchmarking de stacks: emplear los scripts `pack_tensix.py` y `verify_grid.py` para verificar la integridad del empaquetado en pipelines de CI antes de desplegar en produccion.
- Investigacion en cuantizacion BFP: usar este repo como referencia reproducible para estudiar el impacto de bfloat4_b y bfloat8_b en modelos de gran tamano.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media a BF16 | Referencia KL Q4_K_M | Posiciones evaluadas |
|---|---|---|---|---|
| bfp4 | 17,596 | 0,02894 | 0,02081 (1,39x) | 16.240 |
| bfp8 | 30,963 | 0,00074 | 0,02084 | 4.094 |
| BF16 (base) | 53,79 | 0 | 0 | - |
| Q4_K_M (llama.cpp) | 16,811 | 0,02081 / 0,02084 | - | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: BFP4 requiere 17,6 GB de pesos empaquetados; BFP8, 30,96 GB; BF16, 53,79 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole) con tt-metal v0.81.1 o superior.
- GPU consumer: no es el objetivo del artefacto; el peso BFP4 (17,6 GB) podria caber en GPUs de 24 GB, pero el empaquetado esta pensado para Tensix.
- Despliegue: transformers (carga estandar), tt-metal/ttnn/tt-forge (nativo), scripts `pack_tensix.py` y `verify_grid.py`; demo `models/demos/qwen38_27b_qb2/demo/text_demo.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix | 27B | no disponible | BFP4/BFP8 safetensors | Apache 2.0 | NPU Tensix |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16 safetensors | Apache 2.0 | GPU/CPU |
| Q4_K_M (llama.cpp) del mismo base | 27B | no disponible | GGUF 4-bit | Apache 2.0 | CPU/GPU consumer |

La comparativa con otros modelos de 27B (p. ej. Gemma, Llama) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de cuantizacion, no modelo nuevo: la calidad final depende del base Qwen3.8-27B y de la degradacion introducida por BFP.
- BFP4 presenta una KL de 0,02894, superior a la de Q4_K_M (0,02081); puede degradar tareas sensibles a precision numerica.
- La evaluacion de fidelidad se limita a ingles y coreano; el comportamiento en castellano u otros idiomas no esta validado.
- No hay datos publicados de benchmarks de tareas, sesgos, alucinacion ni rendimiento en produccion.
- El despliegue nativo requiere el stack tt-metal/ttnn/tt-forge y hardware Tensix; en transformers funciona como carga estandar pero sin las optimizaciones de la NPU.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y el aviso NOTICE de Xylolabs.
- La model card no detalla limitaciones de contexto ni de tool calling; verificar en la documentacion del base antes de usar en agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper Qwen3: https://arxiv.org/abs/2505.09388
