# Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tensix-BFP4 es una cuantizacion del modelo Qwen3.6-35B-A3B (desarrollado por el equipo Qwen de Alibaba) realizada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base es un transformer de tipo MoE con 35.951.822.704 parametros totales y 3B parametros activos (segun la nomenclatura A3B del nombre), disenado por Qwen para tareas de codigo agentico y generacion de texto, con pipeline image-text-to-text.

El problema que resuelve esta variante concreta es el despliegue eficiente del modelo en hardware NPU de Tenstorrent: los pesos se empaquetan en formato block-floating-point bfloat4_b (BFP4) para las capas de atencion, DeltaNet y expertos enrutados/compartidos, manteniendo el resto en bf16. El resultado es un paquete de 20,991 GB frente a los 69,32 GB del BF16 original, con una divergencia media de KL de 0,05013 respecto a BF16 medida sobre 8.188 posiciones de texto en ingles y coreano.

Es relevante ahora porque permite ejecutar un modelo de 35B en NPUs Tensix con una perdida de calidad controlada (el limite declarado es 1,5 veces el KL de la referencia Q4_K_M de llama.cpp, que es 0,0404). La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (con capas de atencion lineal tipo DeltaNet, segun nombres de pesos del model card) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion, DeltaNet y expertos enrutados/compartidos; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (organizados en carpeta `bfp4/`), con `quant4.json` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos (MoE) de 35.951.822.704 parametros totales y aproximadamente 3B activos por token. Los nombres de pesos del paquete cuantizado (`linear_attn.in_proj_a`, etc.) indican la presencia de capas de atencion lineal basadas en DeltaNet junto con atencion estandar, lo que sugiere una arquitectura hibrida. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no aparecen en la model card proporcionada.

La innovacion tecnica de esta ficha es el esquema de cuantizacion block-floating-point bfloat4_b implementado por Xylolabs (repositorio `tensix-bfp-gptq`). Se aplica a las matrices de atencion, DeltaNet y a los expertos enrutados y compartidos, dejando el resto de pesos en bf16. El paquete incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los tensores en el formato nativo de tt-metal/ttnn, y se ejecuta sobre tt-metal v0.81.1 con el demo `models/demos/blackhole/qwen36/demo/text_demo.py`. La verificacion KL se realizo sobre 8.188 posiciones de WikiText-2 (test) y Wikipedia en coreano.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.6-35B-A3B.
- Capacidades de codificacion agentica (el blog del modelo base se titula "Agentic Coding Power, Now Open to All").
- Procesamiento image-text-to-text segun el pipeline_tag declarado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (heredado del modelo base, pero no confirmado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no confirmadas; la evaluacion KL incluye ingles y coreano, pero no se declara la lista de idiomas.
- Modo thinking: no disponible en la informacion proporcionada.
- Inferencia sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. El paquete BFP4 permite ejecutar un modelo de 35B en NPUs Wormhole o Blackhole con 20,991 GB de pesos, reduciendo la huella de memoria frente a los 69,32 GB de BF16 y liberando DRAM para el contexto y el estado de inferencia.
- Servicio de generacion de texto en ingles y coreano: la evaluacion KL se realizo sobre estos dos idiomas, por lo que son los escenarios con calidad validada respecto a BF16.
- Investigacion en cuantizacion block-floating-point: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y verificar la fidelidad de los tensores, util para estudiar el impacto de BFP4 en modelos MoE.
- Prototipado de aplicaciones de codigo agentico: el modelo base esta orientado a coding agentico; esta variante permite probar esos flujos en infraestructura Tensix sin depender de GPUs.
- Evaluacion comparativa de backends: al existir una referencia Q4_K_M de llama.cpp con KL 0,0404, este paquete sirve para comparar la calidad de la cuantizacion nativa Tensix frente a la ruta GGUF en el mismo modelo base.
- Integracion en pipelines de transformers: la model card incluye un ejemplo con `AutoModelForCausalLM` y `apply_chat_template`, lo que permite usar la variante en entornos Python estandar ademas de en Tensix.

## Benchmarks y rendimiento

| Metrica | BFP4 (Tensix) | BF16 (base) | Q4_K_M (llama.cpp) |
|---|---|---|---|
| Tamano empaquetado (GB) | 20,991 | 69,32 | 21,713 |
| KL medio vs BF16 | 0,05013 | 0 | 0,0404 |

La evaluacion KL cubre 8.188 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia), en texto plano. El autor fija como limite un KL medio de 1,5 veces el de la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: aproximadamente 21 GB para los pesos BFP4 empaquetados; el BF16 equivalente requiere 69,32 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix Wormhole y Blackhole (el demo de referencia es `models/demos/blackhole/qwen36/demo/text_demo.py`).
- GPU consumer: no es el objetivo del paquete; no se documenta soporte en GPUs consumer. El ejemplo de transformers con `device_map="auto"` podria ejecutarse en GPU con suficiente memoria, pero no esta validado en la model card.
- Despliegue: tt-metal v0.81.1 con tt-forge/ttnn; tambien se documenta carga via `transformers` (`AutoModelForCausalLM`) y descarga con `hf download`.
- Variables de entorno: `MESH_DEVICE` para el entorno Tensix y `WEIGHTS_DIR` para apuntar a la carpeta `bfp4/`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4 | 35,95B totales / 3B activos | no disponible | BFP4 + bf16 | Apache 2.0 | Hugging Face, 305 descargas |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35,95B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B Q4_K_M (llama.cpp) | 35,95B totales / 3B activos | no disponible | Q4_K_M | Apache 2.0 | via llama.cpp |

La comparativa se limita al mismo modelo base en distintas precisiones, ya que no se dispone de datos de benchmarks de tareas para contrastar con modelos alternativos de tamano similar.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible: KL medio de 0,05013 frente a BF16, superior al 0,0404 de Q4_K_M. Aunque el autor lo situa dentro de su limite (1,5x Q4_K_M), la perdida de calidad es real y debe validarse en la tarea concreta.
- La evaluacion KL solo cubre ingles y coreano; el comportamiento en otros idiomas no esta validado.
- El paquete esta optimizado para Tensix; el soporte en GPU u otros aceleradores no esta documentado ni validado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base en la model card proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base y el fichero `NOTICE` con los cambios realizados.
- El repositorio tiene muy poca traccion (305 descargas, 1 like) y fue renombrado el 2026-11-27, con los ficheros movidos a `bfp4/`; versiones anteriores pueden tener rutas distintas.
- Requiere tt-metal v0.81.1 y el demo especifico de Blackhole; no se documenta compatibilidad con otras versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
