# Tonic/halo-ws-f-materialized-gptoss20b

## Resumen

`Tonic/halo-ws-f-materialized-gptoss20b` es un checkpoint derivado de `openai/gpt-oss-20b` obtenido mediante una tecnicа experimental de "weight-space writing": un adaptador LoRA entrenado para emitir los bits crudos de bloques de pesos cuantizados en formato mxfp4, que luego se materializan en un checkpoint completo. El autor lo publica como parte de la coleccion EuskalQuant y de la competicion Halo, en la pista "ft-hf weight-space".

El resultado es un modelo con la misma arquitectura que el original (24 capas, dimension oculta 2880) pero con un fichero de pesos de 13,761 GB frente a los 41,274 GB del checkpoint de origen (3,0x mas pequeno), manteniendo una perplejidad identica de 1,6748 en la evaluacion head-to-head del autor. No es un modelo nuevo entrenado desde cero: es una reescritura cuantizada del checkpoint original generada por un modelo escritor de pesos.

Su relevancia es metodologica: demuestra que un adaptador SFT puede generar bloques de pesos cuantizados bien formados y materializarlos en un checkpoint funcional con degradacion nula segun la metrica reportada. El campo "modelo base" del repositorio apunta a `Qwen/Qwen3-4B-Instruct-2507`, lo que contradice la model card (que describe `openai/gpt-oss-20b` como base); esta discrepancia debe tenerse en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gpt-oss-20b): 24 capas x 2880 de dimension oculta |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mxfp4 (bloques cuantizados de 8 bits generados y materializados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura MoE de `openai/gpt-oss-20b` (24 capas, 2880 de dimension oculta). El proceso de creacion no es un entrenamiento clasico del modelo completo, sino un pipeline en dos fases: primero se entrena un adaptador LoRA "F" (weight-bit-writer) con SFT sobre trayectorias generadas, pidiendole que emita los bits crudos de un bloque de pesos a partir de sus coordenadas y estadisticas (modo "stats-prompt", con ~100 % de tasa de parseo segun la model card); despues esos bloques se parsean y se materializan en un checkpoint completo. Existe tambien un adaptador "W" (kernel-writer) orientado a generar kernels CUDA, pero no es el que produce este checkpoint.

No se documentan datos de entrenamiento del modelo base, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; la model card solo describe el SFT del adaptador escritor sobre trayectorias generadas. La innovacion tecnica destacable es precisamente el mecanismo de materializacion de pesos cuantizados generados por un modelo, que reduce el fichero de pesos de 41,274 GB a 13,761 GB sin cambio observable en perplejidad (ratio 1,0000) bajo el mismo harness y conjunto de semillas.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base gpt-oss-20b, aunque no se documentan evaluaciones especificas en este repositorio.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del repositorio).
- Capacidad de escritura de pesos como artefacto: el adaptador asociado puede materializar variantes cuantizadas mediante el Space EuskalQuant.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Despliegue de bajo coste de un MoE de ~20B: al ocupar 13,761 GB en disco frente a 41,274 GB del original, el checkpoint cabe en GPUs de menor VRAM y reduce el coste de almacenamiento y de carga en frio en entornos de inferencia.
- Investigacion en cuantizacion generativa: sirve como referencia reproducible para estudiar si un adaptador SFT puede emitir bloques de pesos cuantizados validos y si la materializacion degrada la perplejidad, comparando contra el ancestro con el mismo harness.
- Evaluacion de pipelines de materializacion: util para validar herramientas como `daytona_materialize.py` y `daytona_eval_h2h.py` del repositorio halo-1 sobre un caso real de 20B.
- Prototipado de asistentes conversacionales: el pipeline `text-generation` y la etiqueta `conversational` permiten usarlo como base para demos de chat en entornos con presupuesto de memoria limitado.
- Experimentos de compresion extrema: como punto de partida para comparar mxfp4 generado frente a cuantizaciones clasicas (GPTQ, AWQ, GGUF) en terminos de perplejidad y tamano.
- Reproduccion academica: el checkpoint y los JSON de evaluacion publicados en `Tonic/halo-demo-v1` permiten replicar la comparacion head-to-head contra `openai/gpt-oss-20b` con las mismas semillas.

## Benchmarks y rendimiento

| Metrica | Materializado (este repo) | Origen (openai/gpt-oss-20b) | Ratio |
|---|---|---|---|
| Perplejidad | 1,6748 | 1,6748 | 1,0000 |
| Tamano de fichero de pesos | 13,761 GB | 41,274 GB | 3,0x menor |
| MMLU val QA | ejecucion `h2h-mat-gptoss20b` (ver RESULTS.md) | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks con cifras concretas; la unica metrica numerica completa es la perplejidad head-to-head. Los JSON de evaluacion estan en el dataset `Tonic/halo-demo-v1`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 13,8 GB en disco y la model card indica que el recuento de parametros no esta verificado, por lo que no se debe inferir VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el tamano de pesos (13,761 GB) sugiere que requeriria GPUs con al menos 16 GB en cuantizacion mxfp4, pero no hay confirmacion del autor.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"` (unico metodo documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-ws-f-materialized-gptoss20b | no disponible (MoE 24x2880) | no disponible | ppl 1,6748 | apache-2.0 | Hugging Face, 212 descargas |
| openai/gpt-oss-20b (ancestro) | ~20B (MoE) | no disponible | ppl 1,6748 | no disponible en la informacion | checkpoint de origen |
| Qwen/Qwen3-4B-Instruct-2507 (campo "modelo base" del repo) | 4B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa relevante es contra el ancestro `openai/gpt-oss-20b`: misma arquitectura y misma perplejidad, con un fichero de pesos 3,0x menor. La discrepancia entre el campo "modelo base" (`Qwen/Qwen3-4B-Instruct-2507`) y la model card (`openai/gpt-oss-20b`) impide una comparacion fiable con modelos Qwen3 de 4B.

## Limitaciones y advertencias

- Discrepancia de procedencia: el campo "modelo base" del repositorio apunta a `Qwen/Qwen3-4B-Instruct-2507` mientras la model card describe `openai/gpt-oss-20b` como base; conviene verificar el linaje antes de usarlo en produccion.
- Recuento de parametros sin verificar: la propia plataforma advierte que no se infiera tamano de pesos ni VRAM a partir de el.
- Evaluacion limitada: solo se reporta perplejidad head-to-head; no hay MMLU, HumanEval ni GSM8K con cifras, por lo que el rendimiento en tareas reales no esta demostrado.
- Riesgo de alucinacion: heredado del modelo base; no se documentan mitigaciones.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Contexto no disponible: no se conoce la ventana maxima, lo que limita el diseno de aplicaciones con contexto largo.
- Restricciones de licencia: apache-2.0 en este repositorio, pero la licencia del modelo base gpt-oss-20b no se detalla en la informacion proporcionada; verificar antes de uso comercial.
- Naturaleza experimental: el checkpoint procede de una competicion (Halo) y de un pipeline de materializacion de pesos; no hay evidencia de validacion en produccion.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tonic/halo-ws-f-materialized-gptoss20b
- Dataset de evaluacion: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Coleccion EuskalQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Space EuskalQuant: https://huggingface.co/spaces/Tonic/euskalquant
- Codigo y explicacion (repositorio halo-1): https://github.com/Josephrp/halo-1/tree/submission
- Narrativa completa (EXPLAINER.md): https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
- Adaptador escritor F: Tonic/halo-ws-f-sft-gptoss20b (referenciado en la model card, sin URL directa en la informacion disponible)
