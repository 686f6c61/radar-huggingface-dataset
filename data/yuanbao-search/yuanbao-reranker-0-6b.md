# Yuanbao-Search/Yuanbao-Reranker-0.6B

## Resumen

Yuanbao-Reranker-0.6B es un modelo de reranking (segunda fase de recuperación de información) desarrollado por Yuanbao-Search, construido mediante fine-tuning del modelo base Qwen3-0.6B. Forma parte de una familia de tres tamanos (0.6B, 4B y 8B) orientada a puntuar la relevancia entre una consulta y un documento candidato con una probabilidad en el rango [0, 1]. El modelo resuelve el problema clasico de los pipelines RAG y de busqueda: reordenar de forma fina los resultados de un retriever inicial para mejorar la precision del contexto que se entrega a un LLM generador.

Tecnicamente es un modelo transformer decoder-only de aproximadamente 596 millones de parametros, 28 capas y una longitud de contexto de 8.192 tokens, con pesos en Safetensors y BF16. Acepta una instruccion de tarea, una consulta y un documento, y produce una probabilidad de relevancia normalizada sobre los tokens de decision "yes" y "no". Su relevancia actual radica en que ofrece un rendimiento competitivo frente a rerankers de mayor tamano (1B-4B) manteniendo un coste de inferencia muy bajo, lo que lo hace atractivo para despliegues de produccion con requisitos estrictos de latencia.

La familia se entrena con un pipeline de sintesis de datos document-grounded, curacion estratificada de grupos de ranking y destilacion de preferencias con margen minimo acotado. El modelo esta publicado bajo licencia Apache 2.0 y soporta chino, ingles y escenarios multilingues, ademas de recuperacion de codigo y documentos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) adaptado a reranking con cabeza de decision yes/no |
| Parametros totales | 595.776.512 (~0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16 en pesos originales; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | Chino (zh), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de 28 capas, y se adapta a la tarea de ranking mediante una formulacion generativa: se construye un prompt con un bloque de sistema, la instruccion de tarea, la consulta y el documento, y se calcula la probabilidad de relevancia normalizando las logits de los tokens "yes" y "no" en la posicion del asistente. La salida es un escalar continuo en [0, 1] interpretable como score de relevancia.

El entrenamiento se apoya en tres pilares descritos en la model card. Primero, la sintesis document-grounded con estrategias *answer-first* y *query-type-guided* genera 2,75 millones de grupos de ranking con proporcion 1:3 (un positivo por cada tres negativos). Segundo, un embudo de curacion en tres etapas (verificacion por profesor, deduplicacion semantica y asignacion de cuotas por fuente y longitud) filtra y equilibra los datos. Tercero, se aplica mineria de negativos dificiles estratificada por dificultad (*Hard*, *Medium*, *Moderate*) con cribado del profesor (Δ > 1). La funcion de perdida combina entropia cruzada puntual sobre "yes"/"no" con un objetivo hinge pairwise acotado (minimum-gap preference distillation) sobre pares positivo-negativo y negativo-negativo. Finalmente, se realiza un model merging layerwise con Adaptive LERP que no anade coste en inferencia.

## Capacidades

- Puntuacion de relevancia consulta-documento con salida calibrada en [0, 1].
- Reranking en escenarios de busqueda web, recuperacion de pasajes y RAG.
- Recuperacion de codigo (code retrieval) con instrucciones de tarea especificas.
- Manejo de documentos largos de hasta 8.192 tokens.
- Soporte multilingue con enfasis en chino e ingles.
- Instrucciones de tarea intercambiables mediante `prompt_name` o prompt personalizado.
- Integracion con Sentence Transformers (CrossEncoder), Hugging Face Transformers y vLLM sin wrapper externo.
- No es un modelo generativo de proposito general: su uso previsto es el ranking.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial densa o hibrida, el modelo reordena los candidatos para entregar al LLM generador solo los pasajes mas relevantes, reduciendo ruido y coste de contexto.
- Busqueda web empresarial: reordenar resultados de un motor interno con instruccion de tarea adaptada al dominio, mejorando la precision de los primeros puestos.
- Recuperacion de codigo en asistentes de desarrollo: usar el prompt de code search para priorizar fragmentos de codigo relevantes a una consulta tecnica antes de pasarlos a un modelo generador.
- Atencion al cliente sobre base documental: reranking de articulos de ayuda o FAQs multilingues para seleccionar la respuesta correcta antes de la generacion.
- Busqueda legal o documental con pasajes largos: aprovechar la ventana de 8.192 tokens para puntuar documentos extensos sin truncado agresivo.
- Filtrado de candidatos en sistemas de recomendacion de contenido: puntuar pares consulta-documento para descartar resultados de baja relevancia antes de etapas costosas.
- Evaluacion offline de retrievers: usar el score como metrica de calidad para comparar configuraciones de recuperacion en experimentos.

## Benchmarks y rendimiento

La model card reporta un promedio de 70,96 en cinco paneles (CMTEB-R, MMTEB-R, BEIR, MLDR y MTEB-Code). A continuacion se presentan los datos comparativos disponibles:

| Modelo | Parametros | Promedio cinco paneles |
|---|---|---|
| Yuanbao-Reranker-0.6B | 0.6B | 70,96 |
| Qwen3-Reranker-0.6B | 0.6B | 67,32 (inferido de +3,64) |
| jina-reranker-v3.5 | no disponible | 68,18 (inferido de +2,78) |
| KaLM-Reranker-Large-R2 | 1B-4B activos | 69,73 |
| Yuanbao-Reranker-4B | 4B | 73,63 |
| Yuanbao-Reranker-8B | 8B | 74,21 |

No se han publicado en la informacion disponible los desgloses por benchmark individual (MMLU, HumanEval u otros no aplican a un reranker).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,2 GB de pesos mas overhead de activaciones y cache KV; en la practica cabe en GPUs con 4 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,6-0,8 GB; en 4 bits, en torno a 0,4 GB (no hay pesos cuantizados oficiales, requeriria conversion propia).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para alto throughput, A100 o H100 con batching.
- Cabe holgadamente en GPU consumer, incluso en iGPU con suficiente memoria compartida o en CPU para cargas bajas.
- Opciones de despliegue: Sentence Transformers (CrossEncoder), Transformers con `AutoModelForCausalLM`, vLLM y el paquete `yuanbao-reranker`.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto con batching en vLLM, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Promedio cinco paneles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yuanbao-Reranker-0.6B | 0.6B | 8.192 | 70,96 | Apache 2.0 | Hugging Face |
| Qwen3-Reranker-0.6B | 0.6B | no disponible | 67,32 (inferido) | no disponible | Hugging Face |
| jina-reranker-v3.5 | no disponible | no disponible | 68,18 (inferido) | no disponible | Hugging Face |
| KaLM-Reranker-Large-R2 | 1B-4B activos | no disponible | 69,73 | no disponible | Hugging Face |

Los valores de los competidores se derivan de las diferencias citadas en la model card; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para producir texto, solo para puntuar relevancia.
- Riesgo de alucinacion no aplica en el sentido generativo, pero el score puede estar mal calibrado en dominios muy alejados de los datos de entrenamiento.
- Sesgos potenciales heredados del modelo base Qwen3-0.6B y de la composicion del dataset de sintesis; no se documentan evaluaciones de sesgo.
- Cobertura idiomatica declarada limitada a chino, ingles y multilingue generico; el rendimiento en idiomas distintos del chino y el ingles no esta cuantificado.
- La ventana de 8.192 tokens puede truncar documentos muy largos; requiere troceado previo en esos casos.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3-0.6B para usos comerciales especificos.
- El modelo depende de instrucciones de tarea bien formuladas; instrucciones pobres pueden degradar el ranking.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks por tarea individual.

## Enlaces

- Hugging Face: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-0.6B
- Repositorio GitHub: https://github.com/Yuanbao-Search/Yuanbao-Reranker
- Coleccion Hugging Face: https://huggingface.co/collections/Yuanbao-Search/yuanbao-reranker-6aeda9e8d327ee5c9b20c9d6
- Modelo 4B: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-4B
- Modelo 8B: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
