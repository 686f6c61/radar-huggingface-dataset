# sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v7

## Resumen

Qwen3-4B-2507-Turkish-Legal-QA-v7 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario sinanelms y publicado en Hugging Face. El modelo está especializado en preguntas y respuestas de ámbito jurídico en turco (hukuk), partiendo de una base instructiva de 4.022 millones de parámetros con licencia Apache 2.0. Su propósito es ofrecer respuestas legales en turco con mayor precisión que el modelo base, combinando datos de instrucción supervisada (SFT), datos sintéticos tipo RAFT y optimización por preferencias (DPO).

La relevancia del modelo radica en su enfoque de entrenamiento con "cero filtración de test" (sıfır test sızıntılı), es decir, un conjunto de datos de aproximadamente 45.000 ejemplos limpios que incluye 24.000 de la etapa 2, 12.000 de RAFT, 6.000 de QA sobre leyes con GRPO, 800x2 de Open-QA, 700 de Legal-NLI y datos de legislación actualizada y adversarial. Además, se aplicó enmascaramiento de pérdida basado en la respuesta (response-based loss masking) y LoRA con r=64, seguido de 3.500 pares DPO con lr=1.5e-6 y beta=0.15.

El modelo se distribuye en formato safetensors (8,1 GB de repositorio) y cuenta con una versión GGUF publicada por el mismo autor. Está orientado a conversación y generación de texto en turco, con soporte para text-generation-inference y endpoints compatibles. Su tamaño compacto (4B) lo hace desplegable en hardware de consumo, lo que resulta práctico para prototipos y aplicaciones de asistencia legal en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, basado en Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (version Q5_K_M evaluada); otros no disponibles |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3 en su variante Instruct-2507 de 4B parámetros, un transformer denso (no MoE) con 4.022 millones de parámetros totales. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con aproximadamente 45.000 ejemplos limpios, estructurados en varias etapas: 24.000 de la etapa 2, 12.000 de RAFT (Retrieval-Augmented Fine-Tuning), 6.000 de QA sobre leyes generados con GRPO, 800x2 de Open-QA, 700 de Legal-NLI y datos de legislación actualizada y adversariales. Se empleó enmascaramiento de pérdida basado en la respuesta, de modo que el entrenamiento se centra en los tokens de la respuesta y no en el contexto de entrada.

Posteriormente se realizó una alineación con DPO (Direct Preference Optimization) sobre 3.500 pares de correcciones jurídicas reales, con tasa de aprendizaje 1.5e-6 y beta 0.15. El ajuste se implementó mediante LoRA con rango r=64. El autor declara un diseño de "cero filtración de test", lo que sugiere que los conjuntos de evaluación se mantuvieron separados de los datos de entrenamiento. No se especifican en la información disponible detalles sobre el número total de tokens de entrenamiento ni la composición completa del corpus más allá de los recuentos por etapa.

## Capacidades

- Generación de texto y respuesta a preguntas en turco, con especialización en dominio jurídico (hukuk).
- Respuesta conversacional multi-turno (etiqueta conversational).
- Razonamiento sobre legislación y normativa turca actualizada, según los datos de entrenamiento declarados.
- Clasificación e inferencia de relaciones jurídicas (Legal-NLI) a partir de los datos de entrenamiento.
- Recuperación aumentada (RAFT) integrada en el proceso de entrenamiento, orientada a responder con contexto documental.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se documenta un modo de razonamiento explícito (thinking mode) ni etiquetas think en la información disponible.

## Casos de uso

- Asistencia en consultas legales en turco: el modelo puede responder preguntas sobre normativa y procedimientos jurídicos turcos, aprovechando su ajuste sobre legislación actualizada y su entrenamiento con QA legal.
- Clasificación de relaciones jurídicas (Legal-NLI): útil para tareas de análisis documental donde se requiere determinar la relación entre entidades o cláusulas legales en textos turcos.
- Generación de borradores de respuestas jurídicas: el modelo puede producir textos preliminares que un profesional revise, gracias a su entrenamiento con pares de corrección DPO orientados a respuestas jurídicas de calidad.
- Sistemas de recuperación aumentada (RAG) sobre corpus legales: al haber sido entrenado con RAFT, el modelo está preparado para integrarse en pipelines que inyectan fragmentos de leyes y normativa como contexto.
- Atención al ciudadano en portales jurídicos: puede gestionar conversaciones multi-turno en turco para orientar sobre trámites y normativa, con la salvedad de que requiere supervisión humana.
- Evaluación y anotación de datasets legales: su capacidad de Legal-NLI y QA puede emplearse para preetiquetar datos jurídicos en turco antes de la revisión experta.
- Despliegue en entornos con recursos limitados: con 4B parámetros y versión GGUF Q5_K_M, puede ejecutarse en hardware de consumo para prototipos y demos de asistencia legal.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 649 preguntas ÖSYM dışı (no oficiales), en cuantización Q5_K_M y sin RAG:

| Benchmark | Muestras | Resultado |
|---|---|---|
| Enes Bilgi | 100 | 79,00 % |
| Enes Vaka | 100 | 94,00 % |
| Ticari Legal-NLI | 150 | 73,33 % |
| MMLU Hukuk | 227 | 66,52 % |
| Promedio general | 649 | 64,18 % |

El autor indica además un rendimiento de 62,1 tok/s en la configuración evaluada. No se han publicado en la información disponible comparaciones con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 4B parámetros, la versión Q5_K_M en GGUF requiere aproximadamente 3-4 GB de VRAM, y en precisión completa (safetensors, 8,1 GB de repositorio) se necesitan del orden de 8-10 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, especialmente en cuantización GGUF Q5_K_M.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp/Ollama mediante la versión GGUF; endpoints compatibles.
- Latencia y throughput: 62,1 tok/s reportados por el autor en la evaluación con Q5_K_M y sin RAG; no se dispone de más datos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-2507-Turkish-Legal-QA-v7 | 4.022 M | no disponible | Apache 2.0 | Jurídico en turco | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Apache 2.0 | Generalista instructivo | Hugging Face |
| Modelos legales en turco comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos especializados en derecho turco con los que establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Especialización limitada al turco: el modelo declara únicamente el idioma tr, por lo que su rendimiento en otros idiomas no está garantizado.
- Dominio restringido: su ajuste está orientado a derecho turco; preguntas fuera de ese ámbito pueden producir respuestas menos fiables.
- Riesgo de alucinación: como todo modelo generativo, puede inventar referencias normativas o jurisprudencia; no debe usarse como fuente jurídica definitiva sin verificación profesional.
- Sesgos: no se documentan análisis de sesgo en la información disponible; los datos de entrenamiento pueden introducir sesgos propios del corpus legal turco.
- Longitud de contexto no especificada: no se indica la ventana de contexto, lo que limita la planificación de aplicaciones con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-4B-Instruct-2507 y de los datos de entrenamiento.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un modelo reciente y sin validación comunitaria amplia.
- Los benchmarks son autoinformados por el autor y sobre un conjunto no oficial (ÖSYM dışı), por lo que deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v7
- Repositorio GGUF: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v7-GGUF
- Reranker de leyes turcas: https://huggingface.co/sinanelms/bge-reranker-v2-m3-turkish-statutes-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
