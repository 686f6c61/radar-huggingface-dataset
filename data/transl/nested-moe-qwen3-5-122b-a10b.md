# Transl/Nested-MoE-Qwen3.5-122B-A10B

## Resumen

Nested-MoE-Qwen3.5-122B-A10B es un ajuste fino por destilacion del modelo multimodal Qwen3.5-122B-A10B, publicado por el usuario Transl bajo licencia Apache 2.0. Su propuesta central no es mejorar al profesor, sino hacerlo desplegable: mediante un metodo de "nested MoE" se pueden exportar subconjuntos de entre 16 y 256 expertos por capa enrutada sin reentrenar, manteniendo siempre 8 expertos activos por token. El checkpoint publicado corresponde a la variante de 128 de 256 expertos, que reduce el peso de 228,29 GiB a 120,26 GiB conservando el 96,3 % de la puntuacion media del profesor congelado (73,28 frente a 76,12 en nueve benchmarks).

El modelo se destilo sobre 16 000 pares imagen-pregunta durante aproximadamente una epoca (125 pasos), por lo que hereda la arquitectura MoE multimodal de Qwen3.5 y el pipeline image-text-to-text, pero con un ajuste orientado a tareas de vision y lenguaje. Es relevante ahora porque ofrece una via practica de escalado descendente en modelos MoE: en lugar de elegir entre un modelo grande inmanejable o uno pequeno peor, permite presupuestar el tamano de pesos en funcion de la VRAM disponible (por ejemplo, 52,73 GiB con 48 expertos o 39,23 GiB con 32) y verificar el impacto en calidad antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal (nested MoE) sobre Qwen3.5-122B-A10B; 8 expertos activos por token |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del repo no esta verificado; el checkpoint publicado conserva 128 de 256 expertos por capa) |
| Parametros activos | 8 expertos por token (el nombre del modelo base indica A10B, pero no se confirma en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan formatos GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); exportaciones gestionadas con la herramienta `nmoe` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-122B-A10B, un transformer Mixture-of-Experts con capacidad multimodal (image-text-to-text). La innovacion de Nested-MoE consiste en ordenar los expertos de cada capa enrutada y destilar conjuntamente dos tamanos muestreados por paso durante 125 pasos sobre 16 000 pares imagen-pregunta (aproximadamente una epoca). Las exportaciones mas pequenas conservan los primeros expertos del ranking de cada capa, de modo que un mismo checkpoint permite generar variantes de 16 a 256 expertos por capa sin reentrenar, siempre con 8 expertos activos por token.

El resultado es una curva de compromiso tamano-calidad medida en nueve benchmarks: 16 expertos (25,73 GiB, 44,16), 32 (39,23 GiB, 56,54), 48 (52,73 GiB, 61,52), 64 (66,24 GiB, 63,63), 96 (93,25 GiB, 68,76), 128 (120,26 GiB, 73,28), 192 (174,27 GiB, 74,87) y 256 (228,29 GiB, 75,76). El profesor congelado obtiene 76,12 de media. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni la composicion completa del dataset de destilacion.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text): el ejemplo oficial responde a preguntas sobre un grafico de barras.
- Razonamiento multimodal de un solo turno y conversacional (tag `conversational`).
- Exportacion configurable de expertos por capa (16-256) para ajustar el modelo al presupuesto de memoria.
- Ejecucion en CPU mediante la herramienta `nmoe` (se documenta una comprobacion de inferencia en CPU con `--device cpu`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con la libreria transformers.
- Soporte de tool calling, agentes, modo de razonamiento o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de graficos y documentos visuales: el modelo responde preguntas concretas sobre imagenes (el ejemplo oficial pide identificar la barra mas alta de un grafico); util en pipelines de extraccion de datos de informes.
- Despliegue con presupuesto de VRAM ajustado: exportando 48 expertos (52,73 GiB) o 32 (39,23 GiB) se obtiene una variante que cabe en un nodo de 64 GiB, con calidad conocida de antemano (61,52 y 56,54 de media).
- Evaluacion comparativa de presupuestos MoE: la curva de ocho tamanos permite medir en tareas propias cuanto se pierde al recortar expertos antes de fijar una configuracion de produccion.
- Investigacion sobre destilacion de MoE: el codigo y la documentacion de metodos permiten reproducir el entrenamiento sobre datos propios (docs/TRAINING.md).
- Prototipado en CPU: la comprobacion de inferencia en CPU con `nmoe run --device cpu` sirve para validar prompts y respuestas sin GPU.
- Integracion en transformers: al usar safetensors y la libreria transformers, puede cargarse en stacks existentes compatibles con Qwen3.5 para tareas de imagen-texto.

## Benchmarks y rendimiento

La model card publica la media no ponderada de nueve benchmarks (escala 0-100) para cada tamano de exportacion:

| Expertos por capa | Pesos (GiB) | Puntuacion media |
|---:|---:|---:|
| 16 | 25,73 | 44,16 |
| 32 | 39,23 | 56,54 |
| 48 | 52,73 | 61,52 |
| 64 | 66,24 | 63,63 |
| 96 | 93,25 | 68,76 |
| 128 | 120,26 | 73,28 |
| 192 | 174,27 | 74,87 |
| 256 | 228,29 | 75,76 |
| Profesor congelado | No disponible | 76,12 |

No se detallan en la informacion disponible los nombres individuales de los nueve benchmarks ni resultados por tarea (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM/peso en disco segun exportacion: 25,73 GiB (16 expertos), 39,23 GiB (32), 52,73 GiB (48), 66,24 GiB (64), 93,25 GiB (96), 120,26 GiB (128, checkpoint publicado), 174,27 GiB (192) y 228,29 GiB (256).
- La descarga inicial del modelo base requiere 228,31 GiB, un shard a la vez, con hasta 4,68 GiB temporales por shard.
- Con 64 GiB disponibles para pesos, el mayor tamano probado que cabe es 48 expertos por capa (52,73 GiB).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de pesos, las variantes de 32-48 expertos encajan en nodos de 64 GiB (por ejemplo, A100/H100 de 80 GB), pero no se confirma oficialmente.
- GPU de consumo: no disponible; ninguna variante documentada cabe en una GPU consumer de 24 GB.
- Despliegue: herramienta propia `nmoe` (plan, download, verify, run, export) con soporte de CPU; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nested-MoE-Qwen3.5-122B-A10B (128 expertos) | 128/256 expertos, 8 activos | No disponible | 73,28 de media en 9 benchmarks | Apache 2.0 | Hugging Face, transformers |
| Qwen3.5-122B-A10B (profesor) | 256 expertos, 8 activos | No disponible | 76,12 de media en 9 benchmarks | No disponible en la informacion | Hugging Face |
| Nested-MoE-Qwen3.5-122B-A10B (48 expertos) | 48/256 expertos, 8 activos | No disponible | 61,52 de media en 9 benchmarks | Apache 2.0 | Exportacion con `nmoe` |

No se dispone de datos de otros modelos comparables (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- La precision cae de forma marcada al reducir expertos: de 76,12 (profesor) a 44,16 con 16 expertos; hay que validar cada exportacion en las tareas propias.
- El ajuste se hizo sobre 16 000 pares imagen-pregunta durante una epoca (125 pasos), un entrenamiento corto que puede limitar la generalizacion fuera del dominio de destilacion.
- No se documentan idiomas soportados; no se puede asumir un buen rendimiento multilingue.
- No hay datos de sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse el archivo NOTICE por las modificaciones declaradas.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: es un lanzamiento reciente sin validacion comunitaria.
- La descarga inicial exige 228,31 GiB de espacio y tiempo considerable.

## Enlaces

- Hugging Face: https://huggingface.co/Transl/Nested-MoE-Qwen3.5-122B-A10B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Codigo: https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Guia de despliegue: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guia de despliegue en chino: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Metodo: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Entrenamiento con datos propios: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Memoria GPU: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Validacion: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md
- Resultados por presupuesto: https://github.com/Transl9/Nested-MoE/blob/main/results/budgets.csv
