# nicomanet/pooh-v2-0.6b

## Resumen
Pooh v2 0.6B es un modelo de reordenamiento (reranker) de tipo cross-encoder desarrollado por NicomaNet, obtenido al fusionar un ajuste fino con LoRA de rango 16 sobre Qwen3-Reranker-0.6B, un modelo base de 596 millones de parametros con arquitectura Qwen3 y licencia Apache 2.0. El modelo puntua pares (consulta, pasaje) devolviendo la probabilidad de que el documento satisfaga los requisitos de la consulta, siguiendo la plantilla oficial de juicio si/no de Qwen3-Reranker.

La especializacion del modelo es el dominio regulatorio de seguridad alimentaria de Estados Unidos, entrenado durante 2 epocas en BF16 con pares de preguntas y respuestas regulatorias y negativos duros. En la particion de prueba de la evaluacion publicada por el autor (814 consultas, mismos pools top-50, NDCG@10), alcanza 0.8300 frente a 0.2480 del modelo base sin ajustar, lo que supone una mejora de 58.2 puntos porcentuales.

Es relevante porque demuestra que un reranker pequeno de 0.6B, tras un ajuste LoRA fusionado, puede superar a rerankers de mayor tamano como BAAI/bge-reranker-v2-m3 (0.8144 sin ajustar, 0.8160 ajustado) en una tarea vertical concreta, con un coste de despliegue muy reducido y sin necesidad de infraestructura de GPU de alta gama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) usado como cross-encoder con juicio si/no |
| Parametros totales | 595.776.512 (aprox. 596M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-Reranker-0.6B, un transformer causal de 596M de parametros que se emplea como puntuador de relevancia: se construye un prompt con instruccion, consulta y documento usando la plantilla de chat de Qwen3 y se lee la probabilidad relativa de los tokens "yes" (id 9693) y "no" (id 2152) en la ultima posicion. La inferencia usa padding a la izquierda y precision BF16.

El ajuste consiste en un LoRA de rango 16 fusionado en los pesos base, entrenado durante 2 epocas en BF16 sobre pares de preguntas y respuestas regulatorias con negativos duros (hard negatives). El autor no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas adicionales de RLHF o DPO; esa informacion no esta disponible. El prompt de inferencia del ejemplo incluye etiquetas think vacias en el sufijo del asistente, conforme a la plantilla oficial de Qwen3-Reranker.

## Capacidades
- Puntuacion de relevancia de pares (consulta, documento) mediante probabilidad de respuesta "yes" frente a "no".
- Reordenamiento de listas de candidatos recuperados por un buscador previo (BM25, embeddings u otro retriever).
- Seguimiento de instrucciones mediante el campo Instruct del prompt, lo que permite adaptar el criterio de relevancia por consulta.
- Especializacion en consultas y pasajes regulatorios de seguridad alimentaria de EE. UU.
- Manejo de negativos duros aprendidos durante el ajuste, lo que mejora la discriminacion en pasajes superficialmente similares.
- Funcionamiento como cross-encoder puro: no genera texto libre ni respuestas, solo puntuaciones.
- Soporte de tool calling, agentes, vision o audio: no disponible (no es un modelo de esas caracteristicas).

## Casos de uso
- Reordenamiento en buscadores regulatorios internos: dado un top-50 recuperado por BM25 o embeddings, el modelo reordena los pasajes y prioriza las normativas que responden a la consulta, con una mejora medida de 58.2 pp en NDCG@10 frente al base.
- Asistencia a equipos de calidad alimentaria: ante consultas como retiradas de productos por Listeria, el modelo puntua fragmentos de normativa oficial y devuelve los mas relevantes para revision humana.
- Sistemas RAG sobre documentacion regulatoria: el modelo actua como etapa de reranking entre la recuperacion y el generador, reduciendo el ruido en el contexto entregado al LLM.
- Clasificacion y triaje de alertas: puntuar pares alerta-normativa para decidir que alertas requieren escalado, aprovechando la calibracion si/no del modelo.
- Evaluacion de calidad de pipelines de recuperacion: usar las puntuaciones como metrica auxiliar para comparar configuraciones de retriever sobre un corpus regulatorio.
- Despliegue en entornos con recursos limitados: con 596M de parametros cabe en GPU de consumo, lo que permite servir reranking en instalaciones locales de plantas o laboratorios sin conexion a la nube.

## Benchmarks y rendimiento
Resultados publicados por el autor en Track 3 (reordenamiento regulatorio de seguridad alimentaria de EE. UU., 814 consultas de prueba, mismos pools top-50, NDCG@10):

| Modelo | NDCG@10 test | Delta frente al base (IC 95%) |
|---|---:|---|
| Sin reranking (EG2 stock top-50) | 0.6907 | - |
| BM25 | 0.7059 | - |
| Qwen/Qwen3-Reranker-0.6B (stock) | 0.2480 | baseline |
| BAAI/bge-reranker-v2-m3 (stock) | 0.8144 | - |
| BAAI/bge-reranker-v2-m3 (ajustado) | 0.8160 | - |
| Pooh v2 0.6B (ajustado) | 0.8300 | +58.2 pp (+55.7 a +60.9) |

En la particion de validacion (922 consultas), Pooh v2 obtiene 0.8345 frente a 0.2824 de Qwen/Qwen3-Reranker-0.6B sin ajustar (+55.3 pp). No se han publicado resultados en benchmarks generales como MMLU, HumanEval o GSM8K; no aplican a un reranker.

## Requisitos de hardware
- VRAM estimada en BF16: en torno a 1.2 GB de pesos mas memoria de activaciones; con cuantizacion de 8 o 4 bits (no publicada por el autor) el consumo seria inferior, pero no hay cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM efectiva para BF16; encajan RTX 3060/4060/4090, A100, H100 y T4/L4 para servicios en la nube.
- Cabe en GPU de consumo: si, en cualquier GPU moderna con 4 GB o mas de VRAM; tambien es viable en CPU para volumenes bajos de consultas.
- Opciones de despliegue: transformers (metodo de referencia del autor); vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput: no disponibles. Al ser un cross-encoder, el coste escala con el numero de candidatos a puntuar por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NDCG@10 (test, misma tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pooh v2 0.6B | 596M | No disponible | 0.8300 | Apache 2.0 | Hugging Face (nicomanet/pooh-v2-0.6b) |
| Qwen/Qwen3-Reranker-0.6B | 596M | No disponible | 0.2480 | Apache 2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | No disponible | No disponible | 0.8144 (0.8160 ajustado) | No disponible en la informacion | Hugging Face |
| BM25 (baseline) | No aplica | No aplica | 0.7059 | No aplica | Implementaciones multiples |

## Limitaciones y advertencias
- Especializacion estrecha: el ajuste se ha realizado sobre consultas regulatorias de seguridad alimentaria de EE. UU. Su rendimiento fuera de ese dominio no esta documentado y el base sin ajustar obtiene 0.2480 en la misma tarea, por lo que no debe usarse como reranker generalista sin evaluacion previa.
- Solo ingles: el modelo declara el idioma "en"; las consultas o documentos en castellano u otros idiomas no estan soportados oficialmente.
- Riesgo de alucinacion de relevancia: al puntuar con la probabilidad del token "yes", pasajes con solapamiento lexico alto pueden recibir puntuaciones altas aunque no respondan a la consulta; se recomienda revisar umbrales.
- No genera texto: es un cross-encoder de puntuacion; no debe usarse como modelo generativo ni de respuestas.
- Licencia Apache 2.0 permits uso comercial, pero hereda las condiciones del modelo base Qwen/Qwen3-Reranker-0.6B; conviene revisar el fichero NOTICE del repositorio.
- Repositorio reciente y sin adopcion publica (0 descargas, 0 likes en el momento de la consulta): la evaluacion proviene unicamente del autor y no cuenta con replicacion independiente.
- Longitud de contexto no documentada: hay que asumir los limites del base Qwen3-Reranker-0.6B y truncar pasajes largos con cuidado, aunque la cifra exacta no esta disponible.
- Si se usa la plantilla de chat de Qwen3, el prompt incluye etiquetas think; un preprocesado incorrecto del sufijo puede alterar la lectura de logits de "yes"/"no".

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nicomanet/pooh-v2-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Reranker comparable citado: https://huggingface.co/BAAI/bge-reranker-v2-m3
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
