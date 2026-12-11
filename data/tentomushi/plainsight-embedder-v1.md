# Tentomushi/plainsight-embedder-v1

## Resumen

Plainsight embedder v1 es un modelo de embeddings de frases (sentence transformer) afinado a partir de BAAI/bge-base-en-v1.5 por el desarrollador Tentomushi. Su proposito concreto es la recuperacion densa de pasajes en articulos cientificos sobre exoplanetas y ciencia planetaria (arXiv astro-ph.EP, a partir de 2024) a partir de preguntas formuladas por estudiantes o lectores no expertos. Forma parte de la primera etapa de recuperacion del sistema Plainsight, que combina este modelo con BM25 mediante fusion de rangos recíproca y con un reranker especifico.

Arquitectonicamente es un transformer BERT-base de 12 capas y 109.482.240 parametros, con una longitud maxima de secuencia de 512 tokens durante el entrenamiento. No es un modelo generativo: produce representaciones vectoriales normalizables para similitud coseno. Su relevancia radica en que documenta de forma transparente un caso de ajuste fino de dominio muy estrecho (astrofisica de exoplanetas) con datos sinteticos y una evaluacion honesta de sus limites: la mejora individual sobre el modelo base es marginal y la mayor parte de la ganancia del pipeline proviene del reranker.

El modelo se publica bajo licencia MIT, con pesos en safetensors, y esta etiquetado como compatible con text-embeddings-inference y endpoints de Hugging Face. Es un artefacto de investigacion pequeno (0,4 GB de repositorio) orientado a un unico idioma, el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (encoder), afinado como sentence transformer |
| Parametros totales | 109.482.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en fp32/fp16; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-base-en-v1.5, un encoder BERT-base, y se afina como recuperador denso de una sola etapa. Las consultas se codifican con el prefijo de consulta propio de la familia bge ("Represent this sentence for searching relevant passages: "), mientras que los pasajes se codifican sin prefijo y con la estructura "titulo del articulo + titulo de seccion + texto". La similitud se calcula con producto escalar sobre embeddings normalizados.

Los datos de entrenamiento consisten en 69.317 preguntas sinteticas con estilo de estudiante generadas sobre 30.815 pasajes de 2.106 articulos del split de entrenamiento (particion por articulo 70/10/20, semilla 0). Claude Haiku 5.5 genero tres preguntas por pasaje, una por cada "voz" de estudiante (lego curioso, estudiante confundido, alguien que recuerda a medias un termino), y se aplicaron filtros de forma, duplicados y solapamiento con el conjunto de evaluacion. Se anadio un negativo duro por consulta cuando estaba disponible, extraido de los rangos 10 a 50 del ranking hibrido BM25 + denso base, filtrado con el reranker base. La funcion de perdida es cached multiple-negatives ranking loss (escala 50), con batch 256, learning rate 2e-5 con decaimiento lineal, 3 epocas (810 pasos), fp16, semilla 42 y longitud maxima de 512. La seleccion del checkpoint se hizo por nDCG@10 maximo en un conjunto de desarrollo con preguntas sinteticas sobre articulos del split de validacion; las preguntas de evaluacion nunca se usaron para seleccion ni ajuste.

## Capacidades

- Generacion de embeddings de texto para recuperacion densa (retrieval) y similitud semantica de frases.
- Recuperacion de pasajes cientificos de exoplanetas y ciencia planetaria a partir de preguntas en lenguaje natural no especializado.
- Manejo de consultas coloquiales o incompletas ("alguien que recuerda a medias un termino"), gracias al entrenamiento con preguntas sinteticas de estilo lego.
- Integracion en pipelines hibridos de recuperacion junto a BM25 y a un reranker (Plainsight reranker v1).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es exclusivamente un encoder de embeddings.
- Capacidad multilingue: no. Solo ingles.

## Casos de uso

- Buscador semantico de literatura cientifica sobre exoplanetas: indexar pasajes de articulos arXiv astro-ph.EP y responder a preguntas de usuarios no expertos recuperando los fragmentos relevantes, usando el prefijo de consulta y la concatenacion titulo + seccion + texto en los pasajes.
- Asistente educativo de astrofisica: un sistema de preguntas y respuestas que recupera pasajes con este modelo y los pasa a un LLM generador, pensado para estudiantes que formulan preguntas de forma imprecisa.
- Primera etapa de un pipeline RAG hibrido: combinar los rankings de este modelo con BM25 mediante fusion de rangos recíproca y aplicar despues el reranker Plainsight, que es donde se concentra la mayor parte de la ganancia medida.
- Deduplicacion y agrupacion tematica de pasajes: usar los embeddings normalizados para agrupar fragmentos de articulos por similitud coseno y detectar contenido redundante en una base documental.
- Enrutamiento de consultas a secciones concretas de un corpus: dado que los pasajes incluyen el titulo de seccion, el modelo puede servir para localizar que seccion de un articulo trata un tema determinado.
- Prototipado rapido de recuperacion en dominios cientificos afines: al ser un modelo de 109 millones de parametros y 0,4 GB, se puede desplegar en una sola GPU o incluso en CPU para pruebas de concepto antes de invertir en un recuperador mayor.

## Benchmarks y rendimiento

Evaluacion sobre un benchmark escrito a mano de 111 preguntas de estudiantes (con al menos un pasaje plenamente relevante), etiquetas de relevancia de un evaluador LLM revisadas por un humano (kappa de Cohen 0,604). Indice de 116.356 pasajes de 3.008 articulos. nDCG@10 con intervalos de confianza bootstrap del 95 por ciento:

| Sistema | nDCG@10 |
|---|---|
| bge-base-en-v1.5 solo | 0,538 (0,497 a 0,579) |
| Este modelo solo | 0,546 (0,510 a 0,581) |
| Pipeline base: BM25 + bge-base, bge-reranker-base | 0,607 (0,571 a 0,643) |
| Pipeline afinado: BM25 + este modelo, reranker Plainsight | 0,657 (0,626 a 0,687) |

El propio autor senala que, de forma aislada, este modelo no muestra una ganancia medible sobre el base (+0,008; IC de -0,041 a +0,057). En preguntas con poco solapamiento lexico con el pasaje relevante gana +0,078 sobre el base; en preguntas con alto solapamiento pierde 0,051.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 a 1 GB en fp16 para los 109 millones de parametros, mas el espacio de activaciones segun el tamano de batch y la longitud de secuencia (hasta 512 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo y solo se justifican por volumen de indexacion.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660 o superiores; tambien es viable en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers (referencia), text-embeddings-inference (etiquetado como compatible), endpoints de Hugging Face, y servidores de embeddings compatibles con la API de sentence-transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 en el benchmark Plainsight | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plainsight embedder v1 | 109,5 M | 512 | 0,546 (solo) | MIT | Hugging Face |
| BAAI/bge-base-en-v1.5 | 109,5 M | 512 | 0,538 (solo) | MIT | Hugging Face |
| bge-reranker-base (como reranker del pipeline base) | No disponible | No disponible | 0,607 en pipeline con BM25 + bge-base | MIT | Hugging Face |

La comparacion directa solo es posible con el modelo base y con el pipeline en el que se integra; no se dispone de resultados de otros recuperadores de dominio cientifico en este benchmark.

## Limitaciones y advertencias

- Las preguntas de entrenamiento son sinteticas y provienen de un unico generador (Claude Haiku 5.5); la ganancia sobre preguntas sinteticas de desarrollo es mucho mayor que sobre preguntas reales de estudiantes.
- El benchmark tiene un solo autor de preguntas y 111 preguntas puntuadas, por lo que los intervalos de confianza son amplios.
- De forma aislada no supera de manera medible al modelo base; la mejora del pipeline depende en gran medida del reranker.
- Esta construido para texto en ingles sobre exoplanetas y ciencia planetaria; no se ha medido su comportamiento en otros dominios.
- El texto de los pasajes y las preguntas de evaluacion no se distribuyen con el modelo.
- Riesgo de alucinacion: no aplica directamente porque no genera texto, pero un sistema RAG construido sobre el hereda los riesgos del generador.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene verificar las condiciones de los datos de origen (articulos arXiv) si se redistribuyen pasajes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tentomushi/plainsight-embedder-v1
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Reranker Plainsight: https://huggingface.co/Tentomushi/plainsight-reranker-v1
- Repositorio del proyecto Plainsight: https://github.com/Roh-Patel/plainsight
