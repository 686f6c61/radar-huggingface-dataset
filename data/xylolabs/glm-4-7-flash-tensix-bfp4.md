# Xylolabs/GLM-4.7-Flash-Tensix-BFP4

## Resumen

GLM-4.7-Flash-Tensix-BFP4 es una cuantizacion del modelo zai-org/GLM-4.7-Flash realizada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (NPUs). El modelo base es un transformer de tipo MoE (mezcla de expertos) de la familia GLM-4.5/4.6/4.7, con 31.221.488.576 parametros totales y arquitectura glm4_moe_lite, orientado a generacion de texto, razonamiento, codigo y uso agentico.

El problema que resuelve esta version concreta es el despliegue en hardware Tenstorrent: los pesos se empaquetan en formato block-floating-point de 4 bits (bfloat4_b) para las proyecciones MLA, MLP densas, enrutadas y compartidas, manteniendo el resto en bf16/float32. El repositorio ocupa 62,5 GB, pero la carpeta `bfp4/` empaquetada ocupa 17,764 GB, lo que reduce aproximadamente un 70 % el espacio frente a los 59,89 GB del BF16 original.

Es relevante para desarrolladores que trabajan con NPUs Tenstorrent (tt-metal, ttnn, tt-forge) y necesitan ejecutar un modelo de ~31B parametros con calidad cercana al original. La divergencia medida es una KL media de 0,093059 frente a BF16 sobre 16.288 posiciones de texto en ingles y coreano, ligeramente peor que la cuantizacion Q4_K_M de llama.cpp (0,075853) pero en el mismo orden de magnitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (transformer MoE, con atencion MLA) |
| Parametros totales | 31.221.488.576 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block-floating-point bfloat4_b (BFP4) para MLA, MLP densas, enrutadas y compartidas; resto bf16/float32 |
| Idiomas soportados | en, zh (la evaluacion KL incluye tambien coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (carpeta `bfp4/`, con `quant4.json` e indice de pesos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con atencion multi-cabeza latente (MLA), identificado en los tags como `glm4_moe_lite`. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; esos datos pertenecen a la model card del modelo base zai-org/GLM-4.7-Flash, no incluida en la informacion proporcionada. La cita biblica incluida referencia el paper GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models (arXiv:2508.06471).

La innovacion tecnica de esta ficha es el empaquetado para Tensix: las matrices se almacenan en formato bfloat4_b, un block-floating-point de 4 bits que comparte exponente por bloque. Antes del empaquetado es necesario reordenar `q_b_proj` y `kv_a_proj_with_mqa` en cada una de las 47 capas del decodificador: para cada cabeza de `q_b_proj` se conservan las primeras 192 filas y se reordenan las ultimas 64 a filas pares seguidas de impares; para `kv_a_proj_with_mqa` se conservan las primeras 512 filas y se aplica la misma permutacion par/impar a las ultimas 64. Cualquier implementacion debe organizar sus pares rotatorios de forma consistente con este orden de empaquetado. El repositorio incluye los scripts `pack_tensix.py` y `verify_grid.py` (Apache-2.0) para empaquetar y verificar la ida y vuelta de valores.

## Capacidades

- Generacion de texto en ingles y chino, con soporte de plantilla de chat (`apply_chat_template`).
- Razonamiento y codigo, heredados del modelo base GLM-4.7-Flash de la familia ARC (Agentic, Reasoning, and Coding).
- Uso agentico y razonamiento multi-paso, segun la orientacion declarada del modelo base.
- Inferencia en hardware Tenstorrent Tensix mediante ttnn (bfloat4_b, TILE_LAYOUT, DRAM_MEMORY_CONFIG).
- Compatibilidad con Transformers 5.22.2 o superior para el quickstart del decodificador en bf16.
- Capacidades especificas del modelo base (tool calling, thinking mode, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en NPUs Tenstorrent: empaquetar los pesos con `pack_tensix.py` y cargarlos en ttnn para ejecutar inferencia en Tensix, aprovechando la reduccion de 59,89 GB a 17,764 GB en la carpeta `bfp4/`.
- Servicio de generacion de texto en ingles y chino: usar la plantilla de chat con Transformers 5.22.2+ para tareas conversacionales y de completado sobre el modelo cuantizado.
- Prototipado de pipelines de razonamiento y codigo: el modelo base esta orientado a tareas ARC (agentic, reasoning, coding), por lo que resulta adecuado para asistentes de programacion y resolucion de problemas multi-paso.
- Verificacion de calidad de cuantizacion: emplear `verify_grid.py` con `--device` para comprobar la ida y vuelta de valores empaquetados antes de desplegar en produccion.
- Evaluacion comparativa de cuantizaciones: comparar la KL media (0,093059) frente a Q4_K_M (0,075853) para decidir el formato segun tolerancia a divergencia y hardware disponible.
- Investigacion en hardware alternativo: estudiar el comportamiento de block-floating-point de 4 bits en aceleradores Tensix frente a GPU convencionales, usando la metrica KL sobre WikiText-2 y Wikipedia en coreano.

## Benchmarks y rendimiento

| Metrica | bfp4/ (Tensix) | BF16 (original) | Q4_K_M (llama.cpp) |
|---|---|---|---|
| Tamano empaquetado (GB) | 17,764 | 59,89 | 18,123 |
| KL media vs BF16 | 0,093059 | 0 | 0,075853 |

La KL se calcula sobre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con la plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la carpeta `bfp4/` empaquetada ocupa 17,764 GB, frente a 59,89 GB en BF16 y 18,123 GB en Q4_K_M.
- Hardware objetivo: NPUs Tenstorrent Tensix (tt-metal, ttnn, tt-forge), no GPU convencionales.
- GPU recomendadas: no disponible; el quickstart de Transformers usa `device_map="auto"` con dtype bfloat16, lo que requiere memoria suficiente para el modelo en bf16.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Transformers 5.22.2+ (decoder quickstart), ttnn sobre Tensix, scripts `pack_tensix.py` y `verify_grid.py`; llama.cpp solo aparece como referencia de cuantizacion Q4_K_M, no como via de despliegue de estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tensix-BFP4 | 31.221.488.576 | no disponible | safetensors BFP4 | MIT | Hugging Face (200 descargas) |
| zai-org/GLM-4.7-Flash (BF16) | no disponible | no disponible | safetensors BF16 | MIT | Hugging Face |
| GLM-4.7-Flash Q4_K_M (llama.cpp) | no disponible | no disponible | GGUF Q4_K_M | MIT (heredada) | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar mas alla de la KL frente a BF16 y Q4_K_M.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce divergencia respecto a BF16 (KL media 0,093059), superior a la de Q4_K_M (0,075853); puede afectar a tareas sensibles a precision.
- El modelo esta disenado para Tensix; el quickstart de Transformers en bf16 no aprovecha el formato bfloat4_b y requiere Transformers 5.22.2 o superior.
- El reordenamiento obligatorio de `q_b_proj` y `kv_a_proj_with_mqa` en las 47 capas es un paso propenso a errores si no se respeta el orden par/impar de los pares rotatorios.
- Idiomas declarados limitados a ingles y chino; el castellano no figura entre los idiomas soportados.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion proporcionada.
- Licencia MIT declarada por la model card original; `pack_tensix.py` y `verify_grid.py` estan bajo Apache-2.0 (`LICENSE-CODE`), lo que conviene revisar para uso comercial.
- El repositorio se renombro el 2026-11-27 desde GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 y los archivos se movieron a `bfp4/`; verificar rutas en scripts existentes.
- La model card fue recortada el 2026-11-28, por lo que parte de la documentacion original puede no estar disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Revision del modelo base citada: https://huggingface.co/zai-org/GLM-4.7-Flash/tree/7dd20894a642a0aa287e9827cb1a1f7f91386b67
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper GLM-4.5 ARC: https://arxiv.org/abs/2508.06471
- Licencia: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix/blob/main/LICENSE
