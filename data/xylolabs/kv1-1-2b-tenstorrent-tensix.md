# Xylolabs/KV1-1.2B-Tenstorrent-Tensix

## Resumen

KV1-1.2B-Tenstorrent-Tensix es una version cuantizada del modelo de generacion de texto klein-ml/KV1-1.2B (derivado a su vez de LiquidAI/LFM2.5-1.2B-Instruct) preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix mediante la pila tt-metal y TT-NN. El repositorio no contiene un modelo nuevo, sino pesos cuantizados a bloques de coma flotante (`bfloat4_b` y `bfloat8_b`) que se alinean de forma bit-exacta con las rejillas numericas que soporta el hardware Tensix.

El modelo resuelve el problema de desplegar un LLM de 1.200 millones de parametros en hardware de IA no basado en GPU convencional, con dos variantes de precision: una BFP4 de 0,967 GB empaquetados, orientada a maximizar el ahorro de memoria, y una BFP8 de 1,369 GB, con una divergencia KL media de 0,000833 respecto a la referencia BF16 y un 98,18 % de coincidencia top-1. El repo completo ocupa 4,7 GB.

Su relevancia actual es practica: permite inferir un modelo de la familia LFM2 en placas Tenstorrent Blackhole P150 mediante el gestor tt-model, con soporte de tool calling comprobable desde linea de comandos, y sirve como referencia reproducible de cuantizacion BFP para el ecosistema Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (derivada de LiquidAI/LFM2.5-1.2B-Instruct), con capas lineales de atencion y conv1d |
| Parametros totales | 1,2B (segun el identificador KV1-1.2B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (MLP en `bfloat4_b`, lineales de atencion/conv en `bfloat8_b`, normas/embeddings/conv1d en `bf16`); BFP8 (lineales del decoder en `bfloat8_b`, resto en `bf16`) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia de terceros, `lfm1.0`; uso comercial solo con ingresos anuales inferiores a 10 millones de dolares) |
| Formato de pesos | safetensors (BF16 en disco, con matrices cuantizadas bit-exactas sobre la rejilla `ttnn.bfloat4_b` / `ttnn.bfloat8_b`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2 del modelo base LiquidAI/LFM2.5-1.2B-Instruct, segun se desprende de las etiquetas y la model card. Los pesos se organizan en dos carpetas (`bfp4/` y `bfp8/`) que contienen safetensors en BF16 cuyas matrices lineales cuantizadas caen exactamente sobre la rejilla de coma flotante en bloques de Tensix. En la variante BFP4, las capas MLP usan `bfloat4_b`, mientras que las lineales de atencion y convolucion usan `bfloat8_b`; en BFP8 todas las lineales del decoder se llevan a `bfloat8_b`. Normas, embeddings y capas conv1d permanecen en BF16 en ambas variantes.

No se describen en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable del repositorio es la cuantizacion reproducible de bloques BFP mediante las herramientas tensix-bfp-gptq y tensix-runner, y las metricas de fidelidad publicadas frente a la referencia BF16: divergencia KL media de 0,030509 y 89,74 % de coincidencia top-1 para BFP4, y 0,000833 con 98,18 % para BFP8, medidas sobre fragmentos de 512 tokens de WikiText-2 con cache KV en BF16 estándar.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base LFM2.5-1.2B-Instruct.
- Soporte de tool calling / function calling, verificable con el comando `tt-model check --tools`.
- Capacidad de ejecucion como agente mediante el prompt de arranque documentado para agentes de programacion.
- Compatibilidad con dos precisiones de cuantizacion, conmutables segun presupuesto de memoria y tolerancia a perdida de calidad.
- Carga directa con Transformers (`trust_remote_code=True`) gracias a los safetensors en BF16.
- Carga nativa en TT-NN BFP4/BFP8 mediante tensix-bfp-gptq y tensix-runner.
- Integracion con tt-model para despliegue como servidor HTTP en el puerto 20000.
- Cualidades concretas de contexto largo, multilingüismo o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en placa Tenstorrent Blackhole P150: el flujo `tt-model serve Xylolabs/KV1-1.2B-tt-model --port 20000` levanta un endpoint compatible con generacion de texto sin depender de CUDA, útil cuando el equipo dispone de aceleradores Tensix y no de GPUs.
- Prototipado de agentes con tool calling: el comando `tt-model check --tools` permite validar en minutos que el modelo invoca funciones correctamente antes de integrarlo en un agente mayor.
- Integracion en pipelines de CI/CD para pruebas de regresion de cuantizacion: las metricas KL y top-1 frente a BF16 publicadas permiten detectar degradaciones reproducibles por version.
- Evaluacion comparativa de rejillas de coma flotante en bloques: el par de carpetas BFP4/BFP8 sirve para medir el coste de calidad de bajar de 8 a 4 bits en MLP dentro del ecosistema Tensix.
- Investigacion en cuantizacion renovable: el repositorio es un ejemplo verificable de generacion de pesos bit-exactos sobre `ttnn.bfloat4_b` y `ttnn.bfloat8_b` a partir de un checkpoint BF16.
- Asistente local de baja latencia para tareas cortas: con 1,2B de parametros y 0,967 GB empaquetados en BFP4, encaja en entornos con memoria limitada para generacion de texto cotidiana y resumenes breves.
- Demos embebidas en el navegador o en aplicaciones oTensix: el nombre corto `kv1:1.2b` permite referenciar el modelo de forma compacta en herramientas del ecosistema de Xylolabs.

## Benchmarks y rendimiento

Las unicas metricas publicadas son las de fidelidad de la cuantizacion frente a la referencia BF16 (WikiText-2, fragmentos de 512 tokens, cache KV BF16 estandar):

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 | Coincidencia top-1 |
|---|---|---:|---:|---:|
| Xylolabs BFP4 (`bfp4/`) | MLP `bfloat4_b`, atencion/conv `bfloat8_b`, normas/embeddings/conv1d `bf16` | 0,967 | 0,030509 | 89,74 % |
| Xylolabs BFP8 (`bfp8/`) | Lineales del decoder `bfloat8_b`, normas/embeddings/conv1d `bf16` | 1,369 | 0,000833 | 98,18 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente en memoria del acelerador: aproximadamente 0,967 GB empaquetados para BFP4 y 1,369 GB para BFP8, a los que hay que sumar la cache KV en BF16 y los buffers de trabajo de TT-NN.
- Aceleradores objetivo: Tenstorrent Blackhole P150 sobre Linux x86-64, con TT-KMD 2.11 o superior.
- Compatibilidad con GPU consumer (RTX 4090 y similares): no es el objetivo del repositorio, aunque los safetensors en BF16 pueden cargarse con Transformers usando `trust_remote_code=True`.
- Opciones de despliegue documentadas: tt-model (`tt-model pull`, `tt-model serve`, `tt-model check`), TT-NN con tensix-bfp-gptq y tensix-runner, Transformers y la herramienta oTensix.
- Soporte para vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-Tenstorrent-Tensix | 1,2B | no disponible | safetensors BFP4/BFP8 para Tenstorrent Tensix | LFM Open License v1.0 | Cuantizacion bit-exacta para tt-metal/ttnn |
| klein-ml/KV1-1.2B | 1,2B | no disponible | modelo base sin cuantizar | no disponible en esta ficha | Punto de partida de la cuantizacion |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible | pesos BF16 estandar | LFM Open License v1.0 | Modelo original de la familia LFM2, orientado a GPU/CPU convencional |

No se dispone de datos de rendimiento comparativos mas alla de las metricas de fidelidad de cuantizacion de este repositorio.

## Limitaciones y advertencias

- La licencia LFM Open License v1.0 restringe el uso comercial: solo es posible si los ingresos anuales de la entidad son inferiores a 10 millones de dolares. Revisa el fichero LICENSE y el NOTICE antes de cualquier despliegue productivo.
- La variante BFP4 pierde calidad de forma medible: 89,74 % de coincidencia top-1 y una KL media de 0,030509 frente a BF16; para tareas sensibles conviene usar BFP8.
- El modelo esta restringido al hardware Tenstorrent Tensix (Blackhole P150 y TT-KMD 2.11+); no es portable a CUDA sin volver a los pesos BF16 del modelo base.
- Riesgo de alucinacion propio de un modelo de 1,2B: esperable en tareas de conocimiento factual o razonamiento largo.
- No hay informacion publicada sobre sesgos, idiomas soportados ni longitud de contexto efectiva.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio no presenta descargas ni likes en el momento de la consulta, por lo que el soporte comunitario es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo original LFM2.5-1.2B-Instruct: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/kv1-1.2b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Gestor tt-model: https://github.com/tenstorrent/tt-model-manager
