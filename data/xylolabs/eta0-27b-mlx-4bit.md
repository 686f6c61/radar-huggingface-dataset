# Xylolabs/ETA0-27B-MLX-4bit

## Resumen
ETA0-27B-MLX-4bit es una cuantizacion en 4 bits del checkpoint OpenMOSS-Team/ETA0-27B, un modelo multimodal de tipo image-text-to-text de 27B de parametros (etiqueta de parametros no verificada) desarrollado por el equipo OpenETA de Shanghai Innovation Institute como derivado ajustado de Qwen3.8-27B. El modelo base esta disenado para agentes encarnados (embodied agents): lee multiples vistas de camara y el estado del robot, razona el siguiente paso y emite llamadas a herramientas estructuradas que un bucle de control (OpenETA) ejecuta y devuelve como observaciones para que el modelo corrija su plan.

Esta variante la publica Xylolabs con cuantizacion 4 bits mediante OBS (group_size=64) y pesos en formato MLX safetensors, pensada para ejecutarse con mlx-lm y mlx-vlm en Apple Silicon. Los pesos de vision (model.visual.*), embeddings, normas y lm_head permanecen en BF16, lo que ayuda a preservar la calidad multimodal. El repo ocupa 17,4 GB y la configuracion base admite hasta 262.144 tokens de contexto.

Su relevancia reside en que permite probar localmente un modelo de planificacion para robotica en equipos con memoria limitada, con una degradacion medida (KL medio 0,072 frente a BF16) y un formato que integra vision y texto en el mismo runtime.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration), con pesos de prediccion multi-token (MTP) y vision |
| Parametros totales | 27B (etiqueta de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (maximo de configuracion; el usable depende del runtime y la memoria) |
| Tipos de cuantizacion | 4 bits (OBS, group_size=64); vision, embeddings, normas y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (18 shards numerados + model-mtp.safetensors en el checkpoint base; 17,38 GB en esta variante) |

## Arquitectura y entrenamiento
El checkpoint base es un modelo condicional de generacion de imagen y texto basado en Qwen3.8-27B, con configuracion Qwen3_5ForConditionalGeneration y Transformers 5.12.1. Incorpora un modulo de vision que procesa varias vistas de camara junto al estado del robot, y un cabezal de prediccion multi-token (MTP) entrenado que se distribuye como archivo safetensors independiente. El checkpoint publicado procede del paso JSON Step 2279 del entrenamiento del equipo OpenETA; no se detalla en la informacion disponible el volumen de tokens, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO).

La variante cuantizada aplica cuantizacion OBS en 4 bits con grupo de 64 exclusivamente a los pesos lineales del transformer, dejando en BF16 los parametros sensibles (vision, embeddings, normas y lm_head). Xylolabs reporta la degradacion frente a BF16 medida con MLX CUDA en H200: KL medio de 0,072 y coincidencia top-1 de 94,48% en WikiText-2, 93,16% en chat y 93,95% en texto retenido. Existen ademas variantes de 3, 6 y 8 bits con KL medio de 0,168, 0,018 y 0,011 respectivamente.

## Capacidades
- Entrada multimodal imagen-texto: procesa multiples vistas de camara junto con estado del robot descrito en texto.
- Razonamiento de siguiente paso y planificacion de acciones en bucle con observaciones devueltas.
- Emision de llamadas a herramientas estructuradas (tool calling) que un entorno externo ejecuta.
- Reajuste ante fallo de una accion: el modelo recibe la observacion y propone una nueva accion.
- Generacion de texto y razonamiento conversacional (pipeline image-text-to-text, tag conversational).
- Ventana de contexto muy larga (hasta 262.144 tokens), adecuada para historiales de episodios y observaciones acumuladas.
- Prediccion multi-token (MTP) en el modelo base, util para decodificacion especulativa con DFlash2.
- Capacidades multilingues: no disponible.

## Casos de uso
- Planificacion de manipulacion robotica en simulacion: el modelo consume imagenes de camara y estado de las articulaciones y emite acciones como llamadas a herramientas que OpenETA ejecuta, con resultados medibles en LIBERO (89,75%) y LIBERO-Pro (82,38%).
- Desarrollo de agentes encarnados en Mac Apple Silicon: la cuantizacion 4 bits en MLX permite ejecutar inferencia local de un modelo 27B con vision para prototipar bucles control-agente sin GPU dedicada.
- Evaluacion rapida de checkpoints antes de despliegues largos: el modelo actua como politica de alto nivel en tareas de horizonte corto, util para validar recompensas o prompts de instruccion antes de llevar el sistema a hardware.
- Integracion en pipelines de control con tool calling: el modelo encaja como capa de decision intermedia entre un percepcion basada en reglas y un controlador motorizado, emitiendo acciones estructuradas que el runtime valida.
- Investigacion academica de agentes: al estar bajo Apache 2.0 con pesos abiertos, es util para estudiar planificacion multimodal de largo horizonte en entornos simulados y reproducir benchmark.
- Prototipado de asistentes que combinan vision y acciones: la misma arquitectura puede servir para tareas de escritorio con captura de pantalla y ejecucion de comandos estructurados, bajo un bucle similar al de robotica.
- Formacion o evaluacion de busqueda especulativa: al incluir pesos MTP, funciona como referencia para medir la aceleracion de decodificacion con borradores como DFlash2 (K=7) usados por el equipo.

## Benchmarks y rendimiento
Resultados de simulacion del checkpoint base (no del 4 bits cuantizado) publicados por el equipo OpenETA:

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Total | 1.307 / 1.638 | 79,79% | no disponible |

Desglose en LIBERO: Spatial 100/100, Object 98/100, Goal 96/100 y LIBERO-10 65/100. Evaluacion realizada con simulacion en CPU e inferencia TP2 usando DFlash2 (K=7); los timeouts cuentan como fallos y se excluyeron dos fallos de compresion de contexto clasificados como errores de infraestructura.

Calidad de la cuantizacion frente a BF16 (medida en H200 con MLX CUDA):

| Variante | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Retenido KL / top-1 | KL medio |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit (este) | 17,38 GB | 0,0169 / 94,48% | 0,1651 / 93,16% | 0,0342 / 93,95% | 0,0721 |
| MLX 3-bit | 14,57 GB | 0,0637 / 89,20% | 0,3323 / 88,61% | 0,1086 / 88,83% | 0,1682 |
| MLX 6-bit | 23,42 GB | 0,0017 / 97,81% | 0,0504 / 97,08% | 0,0028 / 98,05% | 0,0183 |
| MLX 8-bit | 29,70 GB | 0,0007 / 98,39% | 0,0317 / 98,08% | 0,0007 / 98,81% | 0,0110 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) ni metricas de exito en robotica para la variante cuantizada en 4 bits.

## Requisitos de hardware
- VRAM/RAM estimada: aproximadamente 17,4 GB solo para pesos en 4 bits; anadir margen para el KV cache segun la longitud de contexto util y las imagenes.
- Cabe en equipos Apple Silicon con memoria unificada de 24 GB o superior, con 32 GB y 48 GB recomendables si se usan contextos largos.
- No se proporcionan requisitos para GPU CUDA; el formato MLX safetensors esta orientado a Apple Silicon, aunque los benchmarks de calidad se midieron con MLX CUDA en H200.
- Opciones de despliegue: mlx-lm (comando mostrado en la card) y mlx-vlm para el pipeline multimodal. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El tiempo por episodio de LIBERO (6 min 13 s) incluye simulacion e inferencia, por lo que no es una metrica de inferencia aislada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Uso previsto | Licencia | Formato |
|---|---|---:|---|---|---|
| Xylolabs/ETA0-27B-MLX-4bit | 27B (no verificado) | 262.144 | Agente encarnado multimodal | Apache 2.0 | MLX safetensors 4-bit |
| OpenMOSS-Team/ETA0-27B (base) | 27B | 262.144 | Agente encarnado multimodal | Apache 2.0 | Safetensors BF16 |
| Xylolabs/ETA0-27B-MLX-6bit | 27B | 262.144 | Agente encarnado multimodal | Apache 2.0 | MLX safetensors 6-bit (23,4 GB) |
| Xylolabs/ETA0-27B-MLX-8bit | 27B | 262.144 | Agente encarnado multimodal | Apache 2.0 | MLX safetensors 8-bit (29,7 GB) |

No se dispone en la informacion proporcionada de modelos comparables de terceros de misma categoria y tamano.

## Limitaciones y advertencias
- La manipulacion de largo horizonte sigue siendo un reto: LIBERO-10 obtuvo 65/100 y RoboCasa Cosmos 52,30%; los resultados corresponden al checkpoint base bajo una configuracion concreta y no garantizan el comportamiento de la variante cuantizada ni de robots fisicos.
- Riesgo de alucinacion o llamadas a herramientas erroneas en acciones: la propia card recomienda validar tool calls y comportamiento en simulacion antes de usar en hardware, y mantener limites de movimiento independientes y supervision humana.
- La cuantizacion 4 bits introduce degradacion medible (KL medio 0,072 frente a BF16, top-1 93-94%); puede ser insuficiente en tareas que requieran alta precision numerica o control fino.
- La ventana usable de 262.144 tokens depende del runtime y de la memoria disponible; con 17,4 GB de pesos en Apple Silicon el contexto real sera sensiblemente menor.
- Idiomas soportados no documentados; puede presentar comportamiento desigual en castellano.
- Licencia Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; el checkpoint base proviene de Qwen3.8-27B, por lo que conviene revisar tambien las condiciones originales de Qwen.
- El recuento de parametros (27B) no esta verificado y no debe usarse para dimensionar hardware; el dato fiable de memoria es el tamano del repo (17,4 GB).
- La card base menciona variantes de prediccion multi-token y pesos DFlash2/NVFP4 como artefactos separados, no incluidos en este repositorio de 4 bits.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/eta0-27b-mlx-4bit/
- Repo mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit/blob/main/BENCHMARKS.md
