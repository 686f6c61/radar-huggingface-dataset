# queelius/nemotron-3.5-lightning-groundcheck-grpo

## Resumen

`queelius/nemotron-3.5-lightning-groundcheck-grpo` es un ajuste fino del modelo `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` de NVIDIA, desarrollado por Alexander Richard Towell (usuario `queelius`) en el marco de la competición White Circle Halo (`ft-nemotron`). El modelo está especializado en una tarea concreta: verificar afirmaciones (claims) contra documentación técnica y emitir un veredicto acompañado de evidencia citada literalmente del documento fuente.

El problema que aborda es la verificación de citas: el modelo base, al responder si una afirmación está respaldada por un documento, tiende a parafrasear o inventar fragmentos que no aparecen literalmente en la página. Según la model card, sobre 360 afirmaciones el modelo base produjo 131 respuestas con citas no localizables palabra por palabra; tras el entrenamiento esa cifra bajó a 29.

El ajuste se realizó con la herramienta White Circle Halo 1.3.0 combinando SFT (656 ejemplos de tarea y 164 turnos de UltraChat) y GRPO offline (90 pasos, con penalización de −0,25 por cita inválida). Los pesos completos del checkpoint suman 31.577.940.288 parámetros y el repositorio ocupa 63,2 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (según tag de la librería transformers; detalles internos no disponibles) |
| Parametros totales | 31.577.940.288 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo base sugiere configuración A3B, pero no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`, etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` (commit `a9904d24bc`) y se ajusta mediante la herramienta White Circle Halo 1.3.0. El pipeline de entrenamiento combina dos fases: SFT sobre 656 ejemplos de tarea más 164 turnos de UltraChat, y GRPO offline durante 90 pasos. Para el GRPO se muestrearon 3.664 completiones y se retuvieron 169 grupos con variación de recompensa; la función de recompensa aplica una penalización de −0,25 cuando la cita emitida es inválida. Los adaptadores resultantes se fusionaron en el checkpoint final (`14f46f0a88`).

Los datos de entrenamiento provienen de documentación técnica pública recopilada con Firecrawl y se publican en el dataset `queelius/groundcheck-firecrawl-2026` (commit `564e7a7679`). Los ejemplos de entrenamiento se generaron con el modelo `nvidia/Nemotron-3-Ultra-550b-a55b` servido a través de Nebius Token Factory. La model card no detalla la arquitectura interna del modelo base ni el número de tokens de entrenamiento originales.

## Capacidades

- Verificación de afirmaciones contra documentos: emite un veredicto (respaldada, refutada o no verificable) junto con evidencia citada.
- Citación literal: el ajuste busca que los fragmentos de evidencia aparezcan palabra por palabra en el documento fuente.
- Generación de texto conversacional (pipeline `text-generation`, formato conversacional).
- Modo sin razonamiento explícito: la evaluación se ejecuta con `--mode nothink`, lo que indica soporte para operar sin etiquetas think.
- Integración con vLLM a través de la imagen Halo 1.3.0.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y uso de agentes: no documentado en la información proporcionada.

## Casos de uso

- Verificación de citas en asistentes de documentación técnica: el modelo recibe un documento y una afirmación, y devuelve un veredicto con el fragmento exacto que lo respalda. Es adecuado porque el ajuste con GRPO penaliza explícitamente las citas no localizables (de 131 a 29 respuestas con citas inválidas sobre 360 afirmaciones).
- Control de calidad de respuestas RAG: antes de mostrar una respuesta generada por otro sistema, se pasa por este modelo para comprobar que la evidencia citada existe literalmente en el documento recuperado.
- Auditoría de informes y documentación regulatoria: contrastar afirmaciones de un borrador contra la normativa o documentación oficial y obtener la cita textual que las respalda o refuta.
- Generación de resúmenes con trazabilidad: producir resúmenes de documentos técnicos donde cada punto incluya una cita verificable del original.
- Evaluación automatizada de datasets de QA documental: usar el modelo como juez para comprobar si las respuestas de referencia están respaldadas por el corpus.
- Detección de alucinaciones en pipelines de contenido: marcar afirmaciones no verificables antes de publicar material técnico generado automáticamente.

## Benchmarks y rendimiento

La model card reporta la siguiente evaluación sobre 360 afirmaciones procedentes de 21 sitios fuera del conjunto de entrenamiento, con cada afirmación evaluada tres veces (1.080 respuestas en total):

| Metrica | Base | Entrenado |
|---|---:|---:|
| Respuestas con veredicto y evidencia correctos | 504 / 1.080 | 769 / 1.080 |
| Veredictos correctos en afirmaciones verificables o refutables | 693 / 768 | 677 / 768 |
| Respuestas con citas no localizables palabra por palabra (360 afirmaciones) | 131 | 29 |

La model card señala que una reparación posterior sobre las respuestas guardadas (si la cita falla, el modelo elige un pasaje y el software copia las palabras) llevó al modelo base a 769 aciertos con 458 llamadas adicionales, y advierte de que una coincidencia literal de palabras no garantiza que la evidencia respalde la afirmación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 63,2 GB en safetensors (BF16), por lo que la inferencia completa requiere al menos ~64 GB de VRAM más overhead de activaciones y KV cache.
- La model card indica que la evaluación se ejecutó con la imagen vLLM de Halo 1.3.0 sobre una única GPU H200.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) sin cuantización; no se documentan variantes cuantizadas en la información proporcionada.
- Opciones de despliegue documentadas: vLLM mediante la imagen Halo 1.3.0 (rama `work-nemotron`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `queelius/nemotron-3.5-lightning-groundcheck-grpo` | 31,58B | no disponible | Verificación de claims con citas literales | OpenMDW 1.1 | Hugging Face (107 descargas) |
| `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` | 30B (A3B según nombre) | no disponible | Modelo base generalista | OpenMDW 1.1 | Hugging Face |
| `nvidia/Nemotron-3-Ultra-550b-a55b` | 550B (A55B según nombre) | no disponible | Modelo generalista usado para generar datos de entrenamiento | no disponible | Nebius Token Factory |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y propósito.

## Limitaciones y advertencias

- Riesgo de alucinación en citas: aunque el ajuste reduce las citas no localizables, el propio autor reporta 29 respuestas con citas inválidas de 360 afirmaciones tras el entrenamiento.
- Una coincidencia literal de palabras no garantiza que la evidencia respalde la afirmación; la verificación semántica sigue siendo necesaria.
- Ligeramente peor rendimiento en veredictos sobre afirmaciones verificables o refutables (677/768 frente a 693/768 del modelo base): el ajuste mejora la citación a costa de algo de precisión en el veredicto.
- Licencia OpenMDW 1.1: es una licencia de pesos abiertos de NVIDIA; conviene revisar sus términos antes de uso comercial. El modelo es una versión modificada de NVIDIA y conserva su copyright.
- No se documentan idiomas soportados ni longitud de contexto, lo que limita la evaluación para despliegues multilingües o con documentos largos.
- El modelo está especializado en verificación de claims; su uso como modelo generalista no está evaluado en la información disponible.
- La evaluación se realizó con la herramienta y el entorno específicos de Halo 1.3.0; los resultados pueden no transferirse a otros pipelines.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/nemotron-3.5-lightning-groundcheck-grpo
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/queelius/groundcheck-firecrawl-2026
- Writeup / arena: https://huggingface.co/spaces/queelius/nemotron-groundcheck-arena
- Código: https://github.com/queelius/halo/tree/work-nemotron/groundcheck
- Receta de entrenamiento: https://github.com/queelius/halo/blob/work-nemotron/groundcheck/configs/offline_grpo_aws_retrain.yaml
- Manifiesto de envío: https://github.com/queelius/halo/blob/work-nemotron/competition/submission.yaml
- Instrucciones de reproducción: https://github.com/queelius/halo/blob/work-nemotron/competition/SUBMISSION.md
- Herramienta White Circle Halo: https://github.com/whitecircle/halo/tree/d18283633f241412d888c2d9a3c3858698be38bd
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
