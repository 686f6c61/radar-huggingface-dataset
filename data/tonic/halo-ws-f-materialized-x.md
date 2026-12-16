# Tonic/halo-ws-f-materialized-x

## Resumen

`halo-ws-f-materialized-x` es un checkpoint derivado de Qwen/Qwen3-4B-Instruct-2507 obtenido mediante una tecnica de edicion en espacio de pesos ("weight-space") desarrollada en el marco de la competicion Halo (track `ft-hf`). El autor, Tonic, entrena un adaptador LoRA denominado "F (weight-bit-writer)" que, a partir de coordenadas de bloque y estadisticas del tensor, emite los bits crudos de un bloque de pesos; esos bloques se parsean y se materializan en un checkpoint completo del modelo base.

El resultado es un modelo de generacion de texto de 4.022.468.096 parametros (4,02 mil millones) con la misma arquitectura que Qwen3-4B-Instruct-2507 (36 capas, dimension oculta 2560), mismo tamano de fichero de pesos (8,045 GB) y rendimiento practicamente identico: ratio de perplejidad 1,0001 y una mejora de +0,010 en MMLU (0,423 frente a 0,413, n=300). Su relevancia es metodologica: demuestra que un LoRA puede reescribir los pesos completos de un modelo de 4B con degradacion despreciable, lo que abre la puerta a tecnicas de compresion, edicion y personalizacion de modelos sin reentrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), 36 capas x 2560 de dimension oculta |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-4B-Instruct-2507: 36 capas con dimension oculta de 2560 y 4,02 mil millones de parametros. No se trata de un modelo entrenado desde cero, sino de un checkpoint materializado: se entreno un adaptador LoRA "F (weight-bit-writer)" sobre el modelo base con Halo SFT sobre trayectorias generadas. En modo "stats-prompt", el adaptador recibe coordenadas de bloque y estadisticas del tensor y emite los bits crudos de un bloque de pesos; la tasa de parseo correcto es cercana al 100 %. Los bloques se parsean y se materializan en un checkpoint completo, que es el que se publica en este repositorio.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplico RLHF o DPO en este checkpoint concreto. La innovacion tecnica destacable es precisamente el pipeline de materializacion en espacio de pesos: un adaptador LoRA de bajo rango actua como "escritor" de bits de los pesos, lo que permite generar variantes del modelo sin reentrenar. El mismo proyecto incluye un adaptador "W (kernel-writer)" orientado a emitir kernels CUDA para primitivas de GPU, entrenado con pares (prompt, kernel de referencia + benchmark), aunque ese adaptador no forma parte de este checkpoint.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas basicas, segun las capacidades del modelo base (no se detallan en la informacion proporcionada).
- Generacion de codigo, segun las capacidades del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (dependera del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en edicion de pesos y compresion: el modelo sirve como caso de estudio reproducible para validar pipelines de materializacion de pesos generados por LoRA, comparando directamente contra el ancestro Qwen3-4B-Instruct-2507 con el mismo harness de evaluacion.
- Generacion de texto conversacional general: al mantener el rendimiento del modelo base (perplejidad 1,0001 y MMLU +0,010), puede usarse como sustituto directo en aplicaciones de chat y asistencia textual que ya empleen Qwen3-4B-Instruct-2507.
- Experimentos de destilacion y cuantizacion: al ser un checkpoint materializado con licencia Apache 2.0, es un punto de partida para probar cuantizaciones posteriores (GGUF, AWQ, GPTQ) y medir su impacto frente al original.
- Reproduccion de la competicion Halo: el repositorio y el codigo asociado (`daytona_multimodel.py`, `daytona_fullgen.py`, `daytona_materialize.py`, `daytona_eval_h2h.py`) permiten reproducir el track `ft-hf` y comparar variantes F/W sobre el mismo base.
- Generacion de variantes personalizadas: mediante el Space EuskalQuant el usuario puede materializar sus propias variantes con el escritor F, util para prototipar modelos ajustados sin reentrenamiento completo.
- Evaluacion comparativa de metodos de edicion: el conjunto de datos `Tonic/halo-demo-v1` incluye los JSON de evaluacion head-to-head, util para benchmarks reproducibles de tecnicas de weight-space editing.

## Benchmarks y rendimiento

| Benchmark | Materializado (este repo) | Qwen/Qwen3-4B-Instruct-2507 | Delta |
|---|---|---|---|
| Perplejidad (ratio) | 1,0001 | 1,0 | - |
| MMLU val QA (n=300) | 0,423 | 0,413 | +0,010 |

Condiciones de evaluacion: mismo harness, mismo conjunto de semillas, comparacion head-to-head contra el ancestro de la familia. Los JSON estan en `Tonic/halo-demo-v1`. No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 8 GB de pesos mas overhead de activaciones y KV cache; en la practica, entre 9 y 12 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB; en 4 bits: alrededor de 2,5-3,5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en precision completa con comodidad.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16/fp16 (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090); en 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: transformers (snippet oficial del autor con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se mencionan integraciones especificas con vLLM, llama.cpp u Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-ws-f-materialized-x | 4,02 B | no disponible | MMLU 0,423 (n=300), ppl ratio 1,0001 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | no disponible | MMLU 0,413 (n=300), ppl 1,0 | apache-2.0 | Hugging Face |
| Tonic/halo-ws-f-sft-v2 (adaptador F) | LoRA sobre Qwen3-4B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa natural es contra el propio ancestro Qwen/Qwen3-4B-Instruct-2507, del que solo difiere en los pesos materializados (misma forma, mismo tamano de fichero, delta de MMLU +0,010). No se dispone de datos de otros modelos de 4B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un checkpoint derivado experimental de una competicion (Halo, track `ft-hf`); no es un modelo entrenado con un pipeline de produccion estandar y su robustez fuera del harness de evaluacion no esta documentada.
- Los datos de evaluacion son limitados: MMLU con n=300 y perplejidad; no hay benchmarks de codigo, matematicas, tool calling ni agentes.
- No se especifican los idiomas soportados; las capacidades multilingues dependen del modelo base y no estan verificadas en este checkpoint.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al heredar los pesos del base Qwen3-4B-Instruct-2507, cabe esperar los sesgos del modelo original, pero no hay analisis especifico.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del checkpoint materializado en produccion.
- El proceso de materializacion depende de un adaptador LoRA "F" entrenado en modo stats-prompt; variaciones en el parseo de bloques podrian introducir artefactos no detectados por las metricas agregadas.
- No hay informacion sobre cuantizaciones publicadas ni sobre el comportamiento en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-ws-f-materialized-x
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Adaptador F (writer): https://huggingface.co/Tonic/halo-ws-f-sft-v2
- Dataset de evaluacion: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Space EuskalQuant: https://huggingface.co/spaces/Tonic/euskalquant
- Coleccion EuskalQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Codigo (repositorio Halo, rama submission): https://github.com/Josephrp/halo-1/tree/submission
- Explicacion detallada: https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
