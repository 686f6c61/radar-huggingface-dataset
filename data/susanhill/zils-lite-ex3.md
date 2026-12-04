# SusanHill/zils-lite-ex3

## Resumen

zils-lite-ex3 es un ajuste fino mediante LoRA sobre Qwen/Qwen3.5-0.8B, publicado por el usuario SusanHill bajo licencia Apache-2.0. El modelo se presenta como el "cuerpo" de la familia zils d3-lite soup y está especializado en tareas de decisión: tool calling, razonamiento de sentido común, clasificación de emociones y matices del lenguaje, inferencia de lenguaje natural y recuperación de información. Con 852.985.920 parámetros y un repositorio de 1,7 GB en formato safetensors, se posiciona como un modelo ligero pensado para entornos con recursos limitados.

La relevancia de este modelo radica en su enfoque: en lugar de competir en conocimiento general, se entrena sobre conjuntos de datos de decisión muy concretos (Glaive para tool calling, SIQA/PIQA/CSQA/GSM8K/BIG-bench para razonamiento, MNLI/ANLI/RTE/STS-B para lenguaje y 20 Newsgroups/Banking77/QNLI/CLINC para recuperación). Esto lo hace adecuado para pipelines de enrutamiento, clasificación y agentes ligeros donde el coste computacional y la latencia son críticos.

Al tratarse de un derivado de Qwen3.5-0.8B, hereda la arquitectura del modelo base, aunque la model card no detalla la arquitectura interna ni la longitud de contexto. El modelo se distribuye con código personalizado (custom_code), lo que implica que requiere confiar en la implementación del autor para su carga y ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B); detalles internos no disponibles |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantizacion estandar, pero no se confirma) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre Qwen/Qwen3.5-0.8B, un transformer de 0,85 mil millones de parámetros. La model card indica que se entrena sobre "public train-split decision items", es decir, sobre las particiones de entrenamiento de un conjunto de tareas de decisión: tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), artes del lenguaje (emotion, irony, sarcasm, sentiment), lenguaje (MNLI, ANLI, RTE, STS-B) y recuperación (20 Newsgroups, Banking77, QNLI, CLINC).

No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla si el ajuste LoRA se fusionó con los pesos base o se mantiene como adaptador separado. El uso de custom_code sugiere que la carga del modelo requiere código específico del autor, probablemente para gestionar la arquitectura o el adaptador. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento de sentido común, entrenado explícitamente con SIQA, PIQA, CSQA, GSM8K y BIG-bench.
- Tool calling y function calling, con entrenamiento sobre el dataset Glaive.
- Clasificación de matices del lenguaje: emoción, ironía, sarcasmo y sentimiento.
- Inferencia de lenguaje natural (NLI) y similitud semántica, mediante MNLI, ANLI, RTE y STS-B.
- Recuperación y clasificación de intenciones, con 20 Newsgroups, Banking77, QNLI y CLINC.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Modo thinking, visión o audio: no disponibles (no se mencionan en la model card).

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el modelo puede clasificar la intención del usuario (CLINC, Banking77) y decidir si debe invocar una herramienta, derivar a un humano o responder directamente, gracias a su entrenamiento específico en decision items.
- Tool calling en agentes ligeros: integrado en un pipeline de agentes, el modelo puede seleccionar y parametrizar funciones (Glaive) con un coste computacional bajo, adecuado para despliegues en CPU o GPU de gama baja.
- Clasificación de sentimiento y emoción en redes sociales: su entrenamiento en emotion, irony, sarcasm y sentiment permite analizar reseñas o comentarios con matices irónicos, útil para monitorización de marca.
- Detección de contradicciones y similitud semántica: con MNLI, ANLI, RTE y STS-B, puede usarse para verificar consistencia entre documentos, deduplicar contenido o construir sistemas de preguntas y respuestas basados en NLI.
- Filtrado y categorización de noticias: el entrenamiento en 20 Newsgroups permite clasificar documentos en categorías temáticas dentro de pipelines de ingestión de datos.
- Razonamiento aritmético básico en asistentes educativos: GSM8K le aporta capacidad para resolver problemas matemáticos de nivel escolar, adecuado para tutores automáticos ligeros.
- Razonamiento de sentido común en sistemas de decisión: SIQA, PIQA y CSQA permiten abordar preguntas de sentido común en entornos de interacción física o social simulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 852.985.920 parámetros, en fp16 requiere aproximadamente 1,7 GB de VRAM; en int8, unos 0,85 GB; en int4, unos 0,43 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: al usar custom_code, es necesario cargar el modelo con transformers y confiar en el código del autor; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI. La cuantización a GGUF requeriría conversión manual y validación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-ex3 | 852.985.920 | no disponible | apache-2.0 | Hugging Face (26 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible | Hugging Face |
| Modelos de decisión ligeros comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo ni de alternativas comparables en la misma categoría de "decision items" para establecer una comparación cuantitativa. La comparación con el modelo base Qwen3.5-0.8B es la más directa, pero no se han publicado métricas que permitan evaluar la mejora del ajuste fino.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datasets públicos de decisión, puede heredar sesgos de esos corpus (Glaive, SIQA, etc.).
- Riesgo de alucinación: presente, como en cualquier modelo generativo de 0,85B; su tamaño reducido limita la precisión en conocimiento factual.
- Limitaciones de contexto e idioma: no se especifican ni la ventana de contexto ni los idiomas soportados, lo que impide garantizar su comportamiento en castellano o en contextos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso de custom_code obliga a revisar el código del autor y asumir el riesgo de ejecución.
- Caveat para producción: el modelo tiene 26 descargas y 0 likes, sin validación externa ni benchmarks publicados; no se recomienda su uso en producción sin una evaluación propia sobre el dominio objetivo.
- El repositorio se actualizó el mismo día de su creación (2026-11-29), lo que sugiere un artefacto reciente y sin ciclo de mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-lite-ex3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
