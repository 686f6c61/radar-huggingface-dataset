# Xylolabs/GLM-4.7-Flash-Tensix-BFP4

## Resumen

GLM-4.7-Flash-Tensix-BFP4 es una cuantizacion del modelo zai-org/GLM-4.7-Flash realizada por Xylolabs para su ejecucion en las NPU Tensix de Tenstorrent. El modelo base es un transformer de tipo MoE (mezcla de expertos) con arquitectura GLM-4 MoE Lite, 31.221 millones de parametros totales y licencia MIT. Esta version emplea cuantizacion de bloque en coma flotante (block floating point, BFP4) sobre las proyecciones MLA, densas y MLP enrutadas y compartidas, manteniendo el resto en bf16/float32.

El resultado empaquetado ocupa 17,764 GB, frente a los 62,5 GB del repositorio completo con todos los formatos. La divergencia respecto al modelo en BF16 es de una KL media de 0,093059 sobre 16.288 posiciones de texto en ingles y coreano, tanto en texto plano como con plantilla de chat. El objetivo es permitir el despliegue del modelo en hardware Tenstorrent con un coste de memoria notablemente reducido.

La relevancia de esta ficha radica en que combina un modelo MoE de gran tamano con un formato de cuantizacion poco habitual (bfloat4_b nativo de ttnn) y un flujo de empaquetado especifico para las NPU Tensix, lo que lo convierte en una pieza clave para quienes trabajan con aceleradores Tenstorrent en lugar de GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-4 MoE Lite), con atencion MLA |
| Parametros totales | 31.221.488.576 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en MLA, densas y MLP enrutadas/compartidas; resto en bf16/float32 |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetados para ttnn) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash emplea la arquitectura GLM-4 MoE Lite, un transformer con mezcla de expertos y atencion de tipo MLA (multi-head latent attention). La cuantizacion de Xylolabs aplica block floating point de 4 bits (bfloat4_b) a las proyecciones MLA, a las capas densas y a las MLP enrutadas y compartidas, dejando el resto de tensores en bf16 o float32. El repositorio incluye el archivo quant4.json que describe el formato por capa, asi como scripts pack_tensix.py y verify_grid.py (Apache-2.0) para empaquetar y verificar los pesos en ttnn.

Un detalle tecnico relevante es el reordenamiento previo al empaquetado en las 47 capas del decodificador: para cada cabeza de q_b_proj se conservan las primeras 192 filas y se reordenan las ultimas 64 en filas de indice par seguidas de las de indice impar; en kv_a_proj_with_mqa se conservan las primeras 512 filas y se aplica la misma permutacion par/impar a las ultimas 64. Cualquier implementacion debe alinear sus pares rotatorios con este orden de empaquetado. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y codigo, heredados del modelo base GLM-4.7-Flash (familia GLM-4.5 ARC).
- Soporte de plantilla de chat mediante apply_chat_template.
- Capacidades de agente y razonamiento multi-paso segun la familia GLM-4.5 (la model card cita el paper de modelos ARC).
- Ejecucion en NPU Tensix mediante ttnn con dtype bfloat4_b.
- Compatibilidad con Transformers 5.22.2 o superior para el quickstart del decodificador.
- Capacidades multilingues limitadas a en y zh segun la model card.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado especificamente para NPU Tensix, por lo que se usaria con ttnn y tt-metal para inferencia de texto en entornos con aceleradores Tenstorrent en lugar de GPU.
- Reduccion de huella de memoria en produccion: al ocupar 17,764 GB empaquetado frente a los 62,5 GB del repositorio completo, permite servir un MoE de 31.000 millones de parametros en nodos con memoria limitada.
- Generacion de codigo asistida: el modelo base esta orientado a tareas de codigo y razonamiento agentico, por lo que puede integrarse en asistentes de programacion con plantilla de chat.
- Razonamiento multi-paso y agentes: la familia GLM-4.5 esta disenada para tareas ARC (agentic, reasoning, coding), adecuada para pipelines con tool calling si el modelo base lo soporta.
- Investigacion en cuantizacion BFP4: util para estudiar el impacto de bfloat4_b en la calidad del modelo, con una KL media documentada de 0,093059 frente a BF16.
- Evaluacion comparativa de hardware: sirve como banco de pruebas para medir latencia y throughput de un MoE cuantizado en Tensix frente a despliegues en GPU.
- Atencion al cliente en ingles y chino: el modelo soporta ambos idiomas y plantilla de chat, adecuado para conversaciones multi-turno en esos mercados.

## Benchmarks y rendimiento

La model card proporciona unicamente la divergencia KL respecto a BF16, no resultados de benchmarks estandar.

| Metrica | Valor |
|---|---|
| KL media a BF16 (BFP4) | 0,093059 |
| Posiciones evaluadas | 16.288 (WikiText-2 test y Wikipedia en coreano, texto plano y plantilla de chat) |
| Tamano empaquetado | 17,764 GB |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 17,8 GB para los pesos BFP4 empaquetados; el quickstart en Transformers con dtype bfloat16 requiere mas memoria al cargar el modelo completo.
- Hardware objetivo: NPU Tenstorrent Tensix (tt-metal, ttnn, tt-forge).
- GPU convencionales: el quickstart usa device_map="auto" con Transformers, pero no se especifican GPU recomendadas ni si cabe en consumer GPU.
- Opciones de despliegue: Transformers 5.22.2 o superior, ttnn para Tensix; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tensix-BFP4 | 31,2 B | no disponible | BFP4 (bfloat4_b) | MIT | Tenstorrent Tensix |
| zai-org/GLM-4.7-Flash (base) | 31,2 B | no disponible | BF16 | MIT | GPU |
| Alternativas de 30 B clase MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano.
- La cuantizacion BFP4 introduce una divergencia media de KL de 0,093059 frente a BF16, que puede degradar tareas sensibles.
- El empaquetado requiere reordenar q_b_proj y kv_a_proj_with_mqa en las 47 capas; un orden incorrecto de los pares rotatorios produce resultados erroneos.
- Requiere Transformers 5.22.2 o superior para el quickstart del decodificador.
- El hardware objetivo es Tensix; el soporte en GPU convencionales no esta verificado.
- No se dispone de datos sobre sesgos, alucinacion ni contexto maximo del modelo base.
- Licencia MIT permite uso comercial, pero el NOTICE identifica la revision de origen y los cambios; los scripts pack_tensix.py y verify_grid.py son Apache-2.0.
- El modelo base es GLM-4.7-Flash; la citation de la model card referencia el paper GLM-4.5, lo que puede generar confusion sobre la version exacta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper GLM-4.5 (ARC): https://arxiv.org/abs/2508.06471
- Benchmarks del autor: BENCHMARKS.md en el repositorio de Hugging Face
