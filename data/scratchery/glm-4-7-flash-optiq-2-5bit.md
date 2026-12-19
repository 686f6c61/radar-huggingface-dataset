# scratchery/GLM-4.7-Flash-OptiQ-2.5bit

## Resumen

GLM-4.7-Flash-OptiQ-2.5bit es una cuantizacion mixta de precision variable del modelo zai-org/GLM-4.7-Flash (base en bf16), publicada por el usuario scratchery. El checkpoint emplea la herramienta OptiQ (mlx-optiq 0.8.6) para asignar bits por modulo de forma guiada por calibracion, eligiendo entre candidatos {2, 3, 4, 8} bits con tamano de grupo 64, y logra un promedio de 3,10 bits por peso (11,6 GB de cuerpo + 362 MB de cabeza). El formato es MLX affine, con el router MoE mantenido en bf16.

La relevancia de este checkpoint es que permite ejecutar un modelo MoE de gran tamano en hardware Apple Silicon con memoria unificada moderada, manteniendo una calidad medida de 76,0% en GSM8K-50, muy superior al 46,0% de una cuantizacion uniforme de 3 bits (12,4 GB) y cercana al 78,0% de la variante OptiQ de 3 bits (14,2 GB). El modelo base pertenece a la familia GLM-4.7-Flash de zai-org, con arquitectura glm4_moe_lite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (MoE, transformer) |
| Parametros totales | no disponible (recuento sin verificar; no se infiere tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta por modulo, candidatos {2, 3, 4, 8} bits, grupo 64; promedio 3,10 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX affine (safetensors) + sidecar `mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts (glm4_moe_lite) con 47 capas de cuerpo y una cabeza MTP (multi-token prediction) de una capa (`num_nextn_predict_layers: 1`, en `model.layers.47`). Esta cuantizacion conserva la cabeza MTP en un archivo sidecar `mtp.safetensors`, referenciado por `mtp_file` en `config.json` bajo el prefijo `mtp.layers.0.*`. Las hojas de la cabeza se cuantizan con los anchos asignados a la capa 46 del cuerpo (todas 8 bits), `eh_proj` a 4 bits (base del config) y las normas y el router permanecen en bf16. Se omiten `embed_tokens` y `shared_head.head` de la cabeza porque son identicos byte a byte a los del cuerpo.

El proceso de conversion se realizo con `optiq convert zai-org/GLM-4.7-Flash --target-bits 2.5 --candidate-bits 2,3,4,8 --group-size 64` (busqueda de rango bajo activada por defecto); la cabeza se extrajo del mismo base bf16 con el flujo sanitize + quantize de mlx-lm a los anchos de la capa 46. El censo de anchos por capa indica: `embed_q`/`unembed_out` uniformes a 8 bits; `q_a_proj` a 8 bits con una capa outlier a 2 bits; `o_proj` mixto 8/4; bancos de expertos enrutados mayoritariamente a 2 bits con dispersos 3/4/8; expertos compartidos y embeddings a 8 bits. El mapa de bits por modulo esta en el bloque `quantization` de `config.json`, y los metadatos del asignador en `optiq/`.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: el checkpoint produce texto de razonamiento coherente y limpio en pruebas greedy (temperatura 0) con el prompt de secuencia de Fibonacci a traves de mlx-lm, con 11,7 GB de memoria pico.
- Razonamiento matematico: calidad medida de 76,0% en GSM8K-50 (3-shot, plantilla de chat, greedy, ajustes concisos/bajo razonamiento).
- Cabeza MTP preservada: soporte de prediccion multi-token (multi-token prediction) mediante el sidecar `mtp.safetensors`, util para decodificacion especulativa o aceleracion de generacion.
- Arquitectura MoE con router en bf16: el enrutamiento de expertos se mantiene en precision completa para preservar la seleccion de expertos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada; la model card menciona "concise/low-reasoning settings" en la evaluacion, lo que sugiere un modo de razonamiento configurable, pero no se detalla.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint ocupa 11,4 GB (11,6 GB de cuerpo + 362 MB de cabeza) y se ejecuta con mlx-lm en un M5 Max con 11,7 GB de memoria pico, lo que permite correr un MoE grande en portatiles y equipos de sobremesa con memoria unificada de 16 GB o superior.
- Evaluacion de matematicas y razonamiento en local: con 76,0% en GSM8K-50 bajo ajustes concisos, es adecuado para prototipar asistentes de resolucion de problemas matematicos sin depender de la nube.
- Decodificacion especulativa con MTP: la cabeza MTP preservada en `mtp.safetensors` permite acelerar la generacion mediante prediccion multi-token, reduciendo la latencia en aplicaciones interactivas de chat.
- Experimentacion con cuantizacion mixta: sirve como referencia reproducible para investigadores que comparan asignacion de bits por modulo (OptiQ) frente a cuantizacion uniforme, con el mapa de bits documentado en `config.json` y `optiq/`.
- Despliegue en entornos con restricciones de memoria: al reducir el peso a 3,10 bpw frente a los ~16 bpw del base (~62 GB), habilita el uso del modelo en maquinas donde el bf16 no cabe.
- Generacion de codigo y texto general: aunque no hay benchmarks de codigo publicados, el modelo base es un LLM de proposito general y el checkpoint mantiene coherencia en generacion greedy; util para tareas de generacion de texto en local con licencia MIT.

## Benchmarks y rendimiento

Resultados de GSM8K-50 (OptiQ smoketest: 50 muestras, 3-shot, plantilla de chat, greedy, ajustes concisos/bajo razonamiento), ejecutados de forma identica en un M5 Max:

| Checkpoint | ~bpw | Tamano | GSM8K-50 |
|---|---|---|---|
| zai-org/GLM-4.7-Flash (base bf16) | 16 | ~62 GB | no ejecutado (no cabe) |
| mlx-community/GLM-4.7-Flash-4bit | ~4,5 | ~16 GB | 68,0% |
| scratchery/GLM-4.7-Flash-3bit (3-bit uniforme mlx-lm, eliminado) | ~3,4 | 12,4 GB | 46,0% |
| scratchery/GLM-4.7-Flash-OptiQ-3bit | 3,99 | 14,2 GB | 78,0% |
| **este repo** | **3,10** | **11,4 GB** | **76,0%** |
| scratchery GLM-4.7-Flash-OptiQ-2bit (no publicado) | ~2,5 | 9,0 GB | 4,0% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 11,4 GB de pesos; 11,7 GB de memoria pico medida en un M5 Max con mlx-lm.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (el formato MLX affine requiere el ecosistema MLX de Apple); no se indica compatibilidad con CUDA.
- Cabe en consumer GPU: si, en equipos Apple Silicon con 16 GB de memoria unificada o superior; no se dispone de datos para GPUs NVIDIA.
- Opciones de despliegue: mlx-lm (libreria declarada en el repo); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el unico dato de rendimiento es el 76,0% en GSM8K-50 y la memoria pico de 11,7 GB.

## Comparativa con modelos similares

| Modelo | ~bpw | Tamano | GSM8K-50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zai-org/GLM-4.7-Flash (base bf16) | 16 | ~62 GB | no ejecutado | no disponible | Hugging Face |
| mlx-community/GLM-4.7-Flash-4bit | ~4,5 | ~16 GB | 68,0% | no disponible | Hugging Face |
| scratchery/GLM-4.7-Flash-OptiQ-3bit | 3,99 | 14,2 GB | 78,0% | no disponible | Hugging Face |
| **este repo (OptiQ 2.5bit)** | **3,10** | **11,4 GB** | **76,0%** | **MIT** | **Hugging Face** |
| scratchery/GLM-4.7-Flash-3bit (uniforme, eliminado) | ~3,4 | 12,4 GB | 46,0% | no disponible | eliminado |
| scratchery GLM-4.7-Flash-OptiQ-2bit (no publicado) | ~2,5 | 9,0 GB | 4,0% | no disponible | no publicado |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits objetivo (3,10 bpw promedio) degrada la calidad frente al base bf16 y frente a la variante OptiQ-3bit (76,0% frente a 78,0% en GSM8K-50); el salto a 2 bits colapsa la calidad (4,0%), por lo que este checkpoint esta cerca del limite util de compresion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Algunos modulos quedan a 2 bits (bancos de expertos enrutados y una capa outlier de `q_a_proj`), lo que puede afectar a tareas sensibles a la precision en esos modulos.
- Riesgo de alucinacion: no se dispone de evaluaciones especificas; el modelo base es un LLM de proposito general y la cuantizacion agresiva puede aumentar el riesgo.
- Idiomas soportados: no disponible; no se puede garantizar rendimiento multilingue.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero la licencia del modelo base zai-org/GLM-4.7-Flash no se detalla en la informacion proporcionada y conviene verificarla.
- El formato MLX affine limita el despliegue a hardware Apple Silicon; no se indica compatibilidad con CUDA ni con motores de inferencia de servidor.
- La cabeza MTP depende del sidecar `mtp.safetensors`; si no se carga, se pierde la capacidad de prediccion multi-token.
- El checkpoint tiene 281 descargas y 0 likes; es un artefacto reciente (creado el 2026-11-29) sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/scratchery/GLM-4.7-Flash-OptiQ-2.5bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante 4-bit: https://huggingface.co/mlx-community/GLM-4.7-Flash-4bit
- Variante OptiQ 3-bit: https://huggingface.co/scratchery/GLM-4.7-Flash-OptiQ-3bit
