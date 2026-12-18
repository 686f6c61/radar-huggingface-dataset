# SeniorGrandMaster/bge-m3-turkish-legal

## Resumen

BGE-M3 Turkish Legal es un modelo de embeddings de frases derivado de BAAI/bge-m3, ajustado por Selim Keskin (KOMPUTEK) sobre legislacion turca para recuperacion a nivel de articulo. El modelo transforma consultas y articulos legales en vectores de 1024 dimensiones con similitud coseno, disenado para tareas de dense retrieval en el dominio juridico turco.

El problema que resuelve es la recuperacion precisa del articulo de ley aplicable dentro de un corpus de 90.721 articulos: el modelo base bge-m3 a menudo confunde articulos "cercanos pero incorrectos", y este ajuste aprende esa distincion. Segun la model card, mejora el Recall@1 en 10,1 puntos sobre el modelo base (0,294 a 0,395) y situa el articulo correcto en rango mediano 1.

Es relevante porque cubre una necesidad concreta de RAG juridico en turco, un idioma con menos recursos que el ingles, y lo hace con contexto largo de hasta 8.192 tokens. Sin embargo, la licencia es CC BY-NC 4.0, lo que restringe el uso comercial sin licencia adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (24 capas, 1024 hidden, 16 cabezas), fine-tune de BAAI/bge-m3 |
| Parametros totales | 567.754.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (dominio legal) |
| Licencia | CC BY-NC 4.0 (uso comercial requiere licencia separada; el modelo base es MIT) |
| Formato de pesos | safetensors |
| Dimension de salida | 1024 |
| Pooling | CLS + normalizacion L2 |
| Tamano del repo | 1,2 GB |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3, un transformer multilingue basado en XLM-RoBERTa con 24 capas, 1024 dimensiones ocultas y 16 cabezas de atencion, y lo ajusta (finetune) para recuperacion densa a nivel de articulo en legislacion turca. La salida es un vector de 1024 dimensiones con pooling sobre el token CLS y normalizacion L2, comparable mediante similitud coseno.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (en un modelo de embeddings no son habituales). La evaluacion se realizo con el protocolo FREEZE-400: un conjunto de 400 consultas reservadas frente a un pool de 90.721 articulos de ley, con split a nivel de ley para que ningun paso de preprocesado toque el corpus de test. La innovacion principal es el ajuste especifico para distinguir articulos "cercanos pero incorrectos", algo que el modelo base suele fallar.

## Capacidades

- Generacion de embeddings de frases y articulos legales en turco (1024 dimensiones, similitud coseno).
- Recuperacion densa (dense retrieval) de articulos de ley a partir de una consulta en lenguaje natural.
- Manejo de articulos y textos legales largos de hasta 8.192 tokens.
- Distincion entre articulos similares pero incorrectos, mejorada respecto al modelo base.
- Compatibilidad con sentence-transformers y text-embeddings-inference.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No soporta vision ni audio.

## Casos de uso

- Asistente juridico con RAG: dado un pool de articulos de ley, el modelo recupera los candidatos relevantes para una consulta y los pasa a un LLM que redacta la respuesta. Es adecuado porque su Hit@200 alcanza 0,9150 sobre 90.721 articulos.
- Busqueda semantica sobre legislacion turca: indexar articulos de ley y permitir consultas en lenguaje natural, aprovechando que el articulo correcto aparece en rango mediano 1.
- Recuperacion de candidatos en productos de asistencia legal: primera fase de un pipeline de recuperacion que filtra el corpus antes de un reranker o de un LLM generativo.
- Procesamiento de articulos largos y textos multiseccion: gracias a la ventana de 8.192 tokens se pueden codificar articulos extensos sin truncar.
- Clasificacion y agrupacion de consultas legales: agrupar preguntas por articulo de ley probable mediante similitud coseno de embeddings.
- Integracion en pipelines de text-embeddings-inference: el tag endpoints_compatible indica que puede desplegarse en infraestructura de inferencia de embeddings estandarizada.

## Benchmarks y rendimiento

Protocolo FREEZE-400: 400 consultas reservadas, pool de 90.721 articulos, split a nivel de ley.

Recall@k (mayor es mejor):

| Modelo | R@1 | R@5 | R@10 | R@50 | Delta R@1 |
|---|---|---|---|---|---|
| Selim Keskin-Türkçe Hukuk | 0,3948 | 0,5805 | 0,6524 | 0,7679 | +10,1 |
| Whis29 (TR legal) | 0,3140 | 0,5403 | 0,6194 | 0,7568 | +2,0 |
| BAAI/bge-m3 (base) | 0,2936 | 0,5085 | 0,6006 | 0,7371 | — |

Hit@k (probabilidad de que el articulo correcto aparezca en el top k):

| Modelo | Hit@1 | Hit@5 | Hit@10 | Hit@50 |
|---|---|---|---|---|
| Selim Keskin-Türkçe Hukuk | 0,4725 | 0,6675 | 0,7350 | 0,8525 |
| Whis29 (TR legal) | 0,3925 | 0,6175 | 0,6975 | 0,8300 |
| BAAI/bge-m3 (base) | 0,3725 | 0,5850 | 0,6800 | 0,8100 |

Techo de recuperacion:

| Metrica | Valor |
|---|---|
| Recall@100 / @200 | 0,8083 / 0,8418 |
| Hit@100 / @200 | 0,8850 / 0,9150 |
| Rango del articulo correcto (mediana / media / p90) | 1 / 11,97 / 31 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 568 millones de parametros, en precision fp32 ocupa aproximadamente 2,3 GB de pesos; en fp16/bf16 alrededor de 1,1 GB; en int8 cerca de 0,6 GB. El consumo de memoria de activaciones depende de la longitud de secuencia (hasta 8.192 tokens), por lo que secuencias largas incrementan la VRAM necesaria.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para secuencias cortas; para lotes grandes o secuencias de 8.192 tokens conviene una GPU de 16 GB o superior (RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores para inferencia de una sola frase; para indexar corpus grandes en lotes se recomienda 16 GB o mas.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (tag endpoints_compatible), y servidores de embeddings compatibles con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@1 (FREEZE-400) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selim Keskin-Türkçe Hukuk | 567,75 M | 8.192 | 0,3948 | CC BY-NC 4.0 | Hugging Face |
| Whis29 (TR legal) | no disponible | no disponible | 0,3140 | no disponible | Hugging Face |
| BAAI/bge-m3 (base) | 567,75 M | 8.192 | 0,2936 | MIT | Hugging Face |

## Limitaciones y advertencias

- Entrenado solo sobre legislacion (articulos de ley); no cubre jurisprudencia ni precedentes (Tribunal de Casacion, Consejo de Estado).
- Optimizado para recuperacion, no para tareas de similitud textual semantica (STS).
- Ajustado para jerga legal turca; el rendimiento en turco general es equivalente al del modelo base.
- Licencia CC BY-NC 4.0: el uso comercial requiere licencia separada, a diferencia del modelo base BAAI/bge-m3 que es MIT.
- Riesgo de alucinacion no aplica directamente por ser un modelo de embeddings, pero la recuperacion puede devolver articulos incorrectos; el Hit@1 es 0,4725, por lo que no debe usarse como unica fuente de verdad legal.
- No debe emplearse para asesoramiento legal sin revision humana.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Modelo con muy pocas descargas (10) y sin likes en el momento de la consulta, lo que implica poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/SeniorGrandMaster/bge-m3-turkish-legal
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Web del autor: https://komputek.com.tr
- GitHub del autor: https://github.com/selimkeskin
- LinkedIn del autor: https://www.linkedin.com/in/selim-keskin-9821833a0/
