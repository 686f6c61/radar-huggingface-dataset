# olaverse/MIST-Embed-VL-1.0

## Resumen

MIST-Embed-VL-1.0 es un modelo de embeddings multimodales para recuperación visual de documentos, desarrollado por el usuario olaverse y publicado en Hugging Face el 23 de diciembre de 2026. Se trata de un ajuste fino (finetune) del modelo Qwen/Qwen3-VL-Embedding-2B, orientado a tareas de feature extraction y búsqueda semántica sobre documentos que combinan texto, tablas y elementos visuales. Su relevancia radica en que ofrece una alternativa ligera (2.127 millones de parámetros) de código abierto para pipelines RAG (generación aumentada por recuperación) sobre documentos escaneados y PDF complejos, un caso de uso creciente en entornos empresariales.

El modelo emplea la arquitectura qwen3_vl del backbone base y se integra con la librería sentence-transformers, lo que facilita su uso en pipelines existentes de recuperación. La model card declara soporte para embeddings con estrategia Matryoshka (dimensiones truncables) y capacidades multilingües, incluyendo lenguas africanas, aunque no se detallan los idiomas concretos ni las dimensiones de embedding disponibles. Con licencia Apache 2.0, permite uso comercial sin restricciones significativas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_vl (transformer multimodal con encoder visual y proyección a espacio de embeddings) |
| Parametros totales | 2.127.532.032 (aproximadamente 2.13 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se indican cuantizaciones GGUF ni otras) |
| Idiomas soportados | multilingüe, con mención específica a lenguas africanas; lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 4.3 GB) |

## Arquitectura y entrenamiento

MIST-Embed-VL-1.0 se construye como un finetune de Qwen/Qwen3-VL-Embedding-2B, un modelo de la familia Qwen3-VL orientado a la generación de embeddings. La arquitectura combina un backbone de lenguaje con un encoder de visión, de modo que el modelo puede proyectar tanto texto como imágenes de documentos a un espacio vectorial común para tareas de recuperación cross-modal (por ejemplo, una pregunta en texto que recupera la página o figura relevante de un PDF escaneado).

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset de ajuste ni el uso de técnicas de alineación como RLHF o DPO. La model card menciona el uso de embeddings con estrategia Matryoshka, lo que permite truncar las dimensiones del vector de salida para reducir costes de almacenamiento e indexación, aunque no se especifican las dimensiones concretas ni los rangos de truncado.

## Capacidades

- Generación de embeddings multimodales: codifica texto e imágenes de documentos en un espacio vectorial compartido para búsqueda semántica y recuperación.
- Recuperación visual de documentos (visual document retrieval): recupera fragmentos relevantes de documentos con tablas, gráficos y maquetación compleja.
- Estrategia Matryoshka: permite truncar las dimensiones del embedding para equilibrar precisión y coste de indexación.
- Soporte multilingüe: la model card declara capacidades multilingües y mención explícita a lenguas africanas.
- Integración con sentence-transformers: compatible con el ecosistema de la librería para pipelines de feature extraction.
- No se declara soporte explícito de tool calling, agentes, razonamiento o modos de thinking, ya que se trata de un modelo de embeddings y no de generación.

## Casos de uso

- Búsqueda en archivos escaneados de empresa: indexar PDFs y documentos escaneados (facturas, contratos) como embeddings vectoriales y recuperar las páginas relevantes ante consultas en lenguaje natural, aprovechando el encoder visual del modelo.
- RAG sobre bases documentales mixtas: actuar como etapa de recuperación en un pipeline RAG donde los documentos contienen tablas, diagramas y texto; el modelo recupera los fragmentos candidatos que después procesa un LLM generador.
- Atención al cliente con base de conocimiento visual: recuperar páginas de manuales o guías con capturas de pantalla para responder consultas técnicas, gracias a la recuperación cross-modal texto-imagen.
- Búsqueda de tablas y figuras en publicaciones técnicas: localizar tablas o figuras específicas dentro de artículos o informes usando la capacidad visual de recuperación documental, tal como evidencian los resultados en el subconjunto Vidore de tablas y TabFQA.
- Sistemas de recuperación multilingüe: construir índices que cubran documentación en varios idiomas, incluidos lenguas africanas, para contextos de cooperación internacional o administración pública.
- Clasificación y deduplicación de documentos: usar los embeddings generados para agrupar documentos similares o detectar duplicados en repositorios documentales, comparando distancias en el espacio vectorial.
- Evaluación rápida de modelos de recuperación: servir como referencia en entornos de investigación donde se requiera un modelo de embeddings multimodal de código abierto para comparar estrategias de recuperación con embeddings Matryoshka.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (todos autodeclarados, sin verificar por entidad independiente):

| Dataset | Métrica | Valor |
|---|---|---|
| MTEB VidoreArxivQARetrieval | nDCG@5 | 81.78 |
| MTEB VidoreDocVQARetrieval | nDCG@5 | 47.15 |
| MTEB VidoreInfoVQARetrieval | nDCG@5 | 88.44 |
| MTEB VidoreTabfquadRetrieval | nDCG@5 | 95.96 |
| MTEB VidoreTatdqaRetrieval | nDCG@5 | 62.47 |
| MTEB VidoreShiftProjectRetrieval | nDCG@5 | 83.31 |
| MTEB VidoreSyntheticDocQAAIRetrieval | nDCG@5 | 98.02 |
| MTEB VidoreSyntheticDocQAEnergyRetrieval | nDCG@5 | 91.59 |
| MTEB VidoreSyntheticDocQAGovernmentReportsRetrieval | nDCG@5 | 94.36 |
| MTEB VidoreSyntheticDocQAHealthcareIndustryRetrieval | nDCG@5 | 96.72 |
| MTEB Vidore2ESGReportsRetrieval | nDCG@5 | 57.79 |
| MTEB Vidore2EconomicsReportsRetrieval | nDCG@5 | 60.28 |
| MTEB Vidore2BioMedicalLecturesRetrieval | nDCG@5 | 62.21 |
| MTEB Vidore2ESGReportsHLRetrieval | nDCG@5 | 58.74 |

Los resultados en el conjunto Vidore3FinanceEnRetrieval aparecen incompletos en la información proporcionada: no se incluye el valor de la métrica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 2.127 parámetros en precisión completa (fp32) se estiman aproximadamente 8,5 GB de VRAM para los pesos, y alrededor de 4,3 GB en bf16/fp16.
- GPU recomendadas: no disponible. Por tamaño de modelo, es viable en GPU consumer como RTX 4090 (24 GB) en bf16 para inferencia; también en A100 o H100 para procesamiento por lotes a mayor escala.
- Cabe en consumer GPU: sí, previsiblemente en GPUs con 8 GB o más en bf16 para el encoder, aunque no se publican requisitos oficiales ni pruebas específicas.
- Opciones de despliegue: integración nativa con sentence-transformers; al ser un modelo safetensors compatible con transformers, podría usarse también en vLLM o TGI, aunque no se documenta compatibilidad explícita con estas herramientas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Benchmarks disponibles en esta ficha |
|---|---|---|---|---|---|
| MIST-Embed-VL-1.0 | 2.127M | no disponible | apache-2.0 | Hugging Face (olaverse) | Vidore nDCG@5 autodeclarado |
| Qwen/Qwen3-VL-Embedding-2B (base) | 2B aprox. | no disponible | no disponible | Hugging Face (Qwen) | no disponible en esta búsqueda |
| Alternativas de embeddings multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de otros modelos comparables en la información disponible, por lo que la comparativa numérica rigurosa queda pendiente de verificación con las model cards de los modelos alternativos.

## Limitaciones y advertencias

- Los benchmarks son autodeclarados por el autor (verified: false); no han sido verificados de forma independiente por MTEB ni por terceros.
- El modelo tiene solo 38 descargas y 0 likes en el momento de la consulta: es muy reciente y no hay evidencia de adopción ni de robustez en producción.
- No se documenta la longitud de contexto, las dimensiones de embedding concretas ni el rango de truncado Matryoshka, lo que dificulta su integración sin pruebas empíricas.
- Los idiomas soportados no están listados de forma explícita: aunque se mencionan las lenguas africanas y "multilingual", no se especifica qué idiomas concretos están cubiertos.
- Al ser un modelo de embeddings, no genera texto; no debe evaluarse por tareas de razonamiento o generación.
- Aunque la licencia es Apache 2.0, queda la advertencia habitual: la licencia del modelo base (Qwen/Qwen3-VL-Embedding-2B) debería verificarse para confirmar compatibilidad en despliegues comerciales.
- Riesgo de sesgos y alucinaciones de recuperación: no se documentan evaluaciones de sesgo ni de robustez en documentos fuera del dominio de Vidore.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/MIST-Embed-VL-1.0
- Modelo base (referenciado en la model card): https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- MTEB (referenciado como fuente de benchmarks): https://github.com/embeddings-benchmark/mteb
- Librería sentence-transformers (referenciada en tags): https://sbert.net/
