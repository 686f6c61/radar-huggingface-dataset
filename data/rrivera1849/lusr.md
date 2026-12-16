# rrivera1849/LUSR

## Resumen

LUSR (Learning Unsupervised Style Representations) es un modelo de extraccion de caracteristicas basado en RoBERTa-base, desarrollado por el usuario rrivera1849, que genera embeddings de estilo (style embeddings) para tareas de estilometria y deteccion de texto generado por IA. A diferencia de aproximaciones supervisadas, se entrena de forma no supervisada, sin etiquetas de autoria, mediante inversion de parafrasis, lo que facilita su aplicacion a dominios y modelos generativos no vistos durante el entrenamiento.

El modelo cuenta con 124,6 millones de parametros, hereda la arquitectura transformer encoder de FacebookAI/roberta-base y se distribuye en formato safetensors bajo licencia MIT. Su relevancia actual radica en que ocupa el primer puesto en el benchmark STEB-Operational y el tercero en STEB-Definitional, un conjunto de evaluacion que abarca 96 conjuntos de datos en 7 idiomas, y logra un AUROC de 96 en deteccion few-shot (k=5) sobre el dataset M4, superando a alternativas como LUAR, CISR o SBERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base, fine-tuning) |
| Parametros totales | 124.645.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de RoBERTa-base, 512 tokens tipicamente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LUSR parte de FacebookAI/roberta-base y se entrena mediante un procedimiento no supervisado de aprendizaje de representaciones de estilo descrito en el paper "Unsupervised Style Representation Learning for AI-Text Detection via Paraphrase Inversion" (arXiv:2606.10099). La idea central es la inversion de parafrasis: el modelo aprende a proyectar textos en un espacio de embeddings donde la variacion estilistica se preserva mientras que el contenido semantico se normaliza, sin necesidad de etiquetas de autoria ni de supervision sobre textos humanos frente a generados.

El objetivo de entrenamiento no utiliza RLHF ni DPO, sino un regimen auto-supervisado basado en pares de parafrasis. El resultado es un extractor de caracteristicas que produce vectores de estilo comparables mediante similitud coseno, adecuados para tareas de deteccion de texto generado por IA, verificacion de autoria e inversion de parafrasis. El pipeline declarado en el Hub es feature-extraction, por lo que el modelo no esta pensado para generacion de texto sino para producir representaciones.

## Capacidades

- Extraccion de embeddings de estilo a partir de texto en ingles.
- Deteccion few-shot de texto generado por IA (k=1 y k=5) mediante comparacion de embeddings.
- Verificacion de autoria (authorship verification) sin entrenamiento especifico sobre etiquetas de autoria.
- Transferencia entre dominios y entre modelos generativos distintos, al no depender de etiquetas supervisadas.
- Soporte de inferencia mediante text-embeddings-inference y endpoints compatibles.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Deteccion de texto generado por IA en plataformas editoriales: el modelo permite clasificar articulos o envios como humanos o generados por IA comparando el embedding del texto con un pequeno conjunto de referencia (k=1 o k=5), alcanzando AUROC de 96 en el dataset M4 con k=5.
- Moderacion de contenido en foros y redes sociales: al ser no supervisado, puede desplegarse sin reentrenamiento cuando aparecen nuevos modelos generativos, usando ejemplos recientes como referencia few-shot.
- Verificacion de autoria en entornos academicos o forenses: comparando embeddings de estilo entre documentos atribuidos y candidatos, con un AUROC medio de 74 en las tareas PAN13/14/15/20/21 sin supervision.
- Deteccion de fraude documental: analisis de correos, contratos o reclamaciones para identificar si el estilo coincide con el de un autor conocido o con texto sintetico.
- Filtrado de datos sinteticos en pipelines de entrenamiento: integrado como etapa de preprocesado para descartar muestras generadas por LLM antes de incorporarlas a un corpus de entrenamiento.
- Analisis de estilo en investigacion linguistica: generacion de representaciones vectoriales para estudios de estilometria, agrupamiento de autores o analisis de variacion estilistica a lo largo del tiempo.
- Integracion en APIs de inferencia: al ser compatible con text-embeddings-inference y endpoints estandar, puede desplegarse como servicio de embeddings detras de un microservicio de clasificacion.

## Benchmarks y rendimiento

Deteccion few-shot de texto generado por IA en el dataset M4 (AUROC):

| Enfoque | k=1 | k=5 |
|---|---|---|
| LUAR CRUD | 60 | 87 |
| LUAR Multi-LLM | 61 | 88 |
| LUAR Multidomain | 60 | 89 |
| CISR | 58 | 84 |
| ProtoNet | 61 | 87 |
| SBERT | 52 | 62 |
| LUSR | 69 | 96 |

Referencia zero-shot y clasificadores supervisados en M4 (AUROC):

| Enfoque | AUROC |
|---|---|
| Binoculars (zero-shot) | 69 |
| FastDetectGPT | 65 |
| Revise-Detect | 60 |
| RemoDetect (supervisado) | 64 |
| Longformer (supervisado) | 58 |
| Rank, LogRank, LRR, DNA-GPT, RADAR | 50-51 |

Verificacion de autoria (AUROC medio en PAN13/14/15/20/21):

| Modelo | Tipo | AUROC |
|---|---|---|
| LUAR | Supervisado | 78 |
| MSR | Supervisado | 73 |
| StyleDistance | Supervisado | 73 |
| CISR | Supervisado | 70 |
| LUSR | No supervisado | 74 |

Resultados en el benchmark STEB (96 datasets, 7 idiomas): primer puesto en STEB-Operational y tercer puesto en STEB-Definitional.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 500 MB para los pesos (124,6 M de parametros) mas el overhead de activaciones, en torno a 1-2 GB segun la longitud de la secuencia.
- En fp16 o bf16: aproximadamente 250 MB de pesos, inferior a 1 GB de VRAM total en la mayoria de configuraciones.
- Cabe en cualquier GPU consumer, incluidas GTX 1060, RTX 3060, RTX 4090 y GPUs integradas con al menos 2 GB de memoria disponible.
- Tambien puede ejecutarse en CPU con latencias de decenas de milisegundos por texto corto.
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints compatibles, ONNX Runtime y servidores de embeddings genericos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deteccion M4 (k=5) | Verificacion autoria (AUROC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LUSR | 124,6 M | no disponible | 96 | 74 | MIT | Hugging Face |
| LUAR | no disponible | no disponible | 87-89 | 78 | no disponible | Hugging Face |
| CISR | no disponible | no disponible | 84 | 70 | no disponible | Hugging Face |
| SBERT | no disponible | no disponible | 62 | no disponible | no disponible | Hugging Face |
| ProtoNet | no disponible | no disponible | 87 | no disponible | no disponible | Hugging Face |

LUSR destaca en deteccion few-shot de texto generado por IA, superando a LUAR y CISR, mientras que LUAR mantiene una ligera ventaja en verificacion de autoria (78 frente a 74) a costa de requerir supervision.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado en la informacion disponible, aunque el benchmark STEB cubre 7 idiomas.
- La longitud de contexto efectiva no se especifica y, al heredar RoBERTa-base, es probable que este limitada a 512 tokens, lo que restringe el analisis de documentos largos sin troceado.
- El modelo no genera texto ni soporta tool calling, agentes o razonamiento; es exclusivamente un extractor de caracteristicas.
- La deteccion de texto generado por IA puede degradarse frente a modelos generativos nuevos o tecnicas de evasion estilistica no representadas en el entrenamiento.
- La evaluacion few-shot depende de la calidad y representatividad del conjunto de referencia; con k=1 el AUROC baja a 69.
- El modelo se distribuye bajo licencia MIT, permisiva para uso comercial, pero el autor no ofrece garantias sobre sesgos ni robustez en produccion.
- El autor indica que espera publicar versiones mas performantes de LUSR en el futuro, por lo que esta version podria quedar desactualizada.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la clasificacion derivada de sus representaciones puede producir falsos positivos en textos humanos con estilos atipicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rrivera1849/LUSR
- Paper principal (paraphrase inversion): https://arxiv.org/abs/2606.10099
- Paper del benchmark STEB: https://arxiv.org/abs/2606.31741
- Paper de deteccion few-shot con style representations: https://arxiv.org/abs/2401.06712
- Leaderboard STEB: https://rrivera1849.github.io/STEB/leaderboard/
- Codigo STEB: https://github.com/rrivera1849/STEB
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
