# zooai/zen-guard-stream

## Resumen

zen-guard-stream es un modelo de pesos abiertos de clasificación de texto orientado a moderación de contenido y guardarraíles de seguridad, publicado como edición Zoo dentro de la colección Zen Guard. Lo desarrollan conjuntamente Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (organización 501(c)(3)), y esta ficha corresponde al repositorio derivado `zooai/zen-guard-stream`, un ajuste fino del maestro canónico `zenlm/zen-guard-stream` distribuido para investigación colaborativa y evolución federada en zoo.network.

El modelo se ejecuta con la librería `transformers` mediante código personalizado (`custom_code`) y está etiquetado tanto como `text-classification` como `feature-extraction`. Los metadatos del Hub indican 597.111.296 parámetros en los pesos completos y un tamaño de repositorio de 1,2 GB, con pesos en formato safetensors. Su única lengua declarada es el inglés.

Su relevancia práctica radica en que ofrece un componente de guardarraíl de código abierto bajo licencia Apache-2.0, entrenado sobre una base de la familia Qwen 3 (según las etiquetas del repositorio), que puede integrarse en pipelines de moderación en streaming sobre texto generado o recibido en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen 3 (etiqueta `qwen3`); detalles internos no disponibles |
| Parametros totales | 597.111.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification (tambien etiquetado como feature-extraction) |
| Libreria | transformers, con `custom_code` |
| Modelo base | zenlm/zen-guard-stream (relacion: finetune) |
| Tamano del repositorio | 1,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no documenta en detalle la arquitectura interna. Las etiquetas del Hub apuntan a la familia Qwen 3 con código personalizado en `transformers`, y el pipeline declarado es `text-classification`, lo que indica un uso previsto de puntuación o clasificación de seguridad sobre texto. Con 597 millones de parámetros es un modelo compacto, adecuado para inferencia de baja latencia en entornos de moderación.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El modelo es un ajuste fino (`finetune`) de `zenlm/zen-guard-stream`, y esta edición se describe como una distribución derivada de la edición Zoo Labs Foundation para investigación abierta y evolución federada. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto y extracción de características (`text-classification` y `feature-extraction`).
- Moderación de contenido y guardarraíles de seguridad, según las etiquetas `safety` y `guardrail`.
- Orientado a casos de uso de streaming de texto (por el nombre del modelo), aunque la model card no detalla el mecanismo concreto.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitado al inglés según el campo `language`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Moderación de chat en tiempo real: el modelo puede puntuar mensajes entrantes o salientes en un servicio de conversación y filtrar contenido no seguro antes de mostrarlo al usuario, al ser un clasificador compacto de 597 millones de parámetros.
- Guardarraíl de salidas en aplicaciones LLM: integrado como capa posterior a un modelo generativo, clasifica las respuestas antes de entregarlas para bloquear contenido dañino en inglés.
- Filtrado de comentarios en plataformas UGC: procesa flujos de comentarios o publicaciones de forma continua, aprovechando su tamaño reducido para despliegues con recursos limitados.
- Control de contenido en pipelines de datos de entrenamiento: filtra grandes volúmenes de texto en inglés para retirar muestras no seguras antes de incluirlas en datasets.
- Investigación en seguridad de IA: al ser un peso abierto Apache-2.0 con edición Zoo para investigación, sirve como base para estudios de evaluación de guardarraíles y ajustes específicos.
- Sistema de alertas en atención al cliente: clasifica transcripciones o mensajes de soporte para detectar riesgo o abuso y enrutar casos a revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas como MMLU, HumanEval, GSM8K ni evaluaciones específicas de moderación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 597 millones de parámetros, una inferencia en FP16 requiere aproximadamente 1,2 GB de pesos, y en cuantizaciones de 8 o 4 bits podría bajar bastante de ese valor, aunque no se publican versiones GGUF ni cuantizadas en la información disponible.
- GPU recomendadas: no disponible en la model card. Por tamaño, previsiblemente cabe en GPUs de consumo como RTX 4090 o RTX 3090 en FP16, pero no hay confirmación oficial.
- Cabe en consumer GPU: altamente probable por el tamaño de parámetros, sin datos oficiales de validación.
- Opciones de despliegue: `transformers` (requerido por el `custom_code`); se etiqueta como compatible con `text-embeddings-inference` y `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos comparativos en la información disponible para modelos de guardarraíl comparables; la model card no incluye referencias a alternativas ni métricas que permitan comparar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zooai/zen-guard-stream | 597 M | no disponible | Apache-2.0 | Hugging Face (zooai y zenlm) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: soporta únicamente inglés (`en`); su uso en castellano u otros idiomas no está respaldado por el modelo.
- Sesgos conocidos: no disponibles en la model card.
- Riesgo de alucinación y falsos positivos/negativos en moderación: no se publican métricas de precisión, recall ni calibración, por lo que conviene evaluar su comportamiento antes de producción.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el `LICENSE` y `NOTICE` del repositorio.
- Código personalizado: el requisito de `custom_code` implica ejecución de código del repositorio, lo que recomienda auditar antes de desplegar en producción.
- Contexto: longitud de contexto no disponible, por lo que el tratamiento de entradas largas debe validarse.
- Metadatos del Hub con 0 descargas y 0 likes; el modelo es reciente (creado y actualizado el 2027-01-01) y su edición Zoo llama explícitamente a la evolución federada, de modo que puede existir deriva respecto al maestro canónico `zenlm/zen-guard-stream`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zooai/zen-guard-stream
- Modelo base canónico: https://huggingface.co/zenlm/zen-guard-stream
- Árbol de archivos: https://huggingface.co/zenlm/zen-guard-stream/tree/main
- Colección Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Perfil del CEO: https://www.linkedin.com/in/antje-worring/
- Perfil del CTO fundador: https://www.linkedin.com/in/zeekay/
