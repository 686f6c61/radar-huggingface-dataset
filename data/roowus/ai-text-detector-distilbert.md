# roowus/ai-text-detector-distilbert

## Resumen

El detector de texto generado por IA de roowus es un clasificador binario basado en `distilbert-base-uncased` que distingue texto escrito por humanos de texto generado por modelos de lenguaje. El modelo resuelve un problema muy concreto: filtrar o marcar contenido generado automaticamente en entornos donde la autoria importa, como revistas academicas, plataformas educativas o foros. La propuesta es interesante por su enfoque de evaluacion: en lugar de reportar una unica cifra de precision, prioriza el recall a tasas fijas de falsos positivos, precisamente el parametro que determina si un detector es usable en produccion.

Con solo 66,9 millones de parametros y un peso de 0,3 GB en formato safetensors, el modelo es muy ligero y puede ejecutarse en CPU. Fue entrenado sobre 27.197 pasajes de unas 300 palabras extraidos de fuentes humanas (RAID, HC3, M4, WebText, ELLIPSE, Gutenberg, arXiv, Stack Exchange, Reddit, C4) y de generaciones de seis modelos de chat y varios modelos base. La ventana de entrada esta limitada a 320 tokens y el modelo solo esta entrenado para ingles.

Su relevancia actual es limitada: se trata de una publicacion reciente (diciembre de 2026) con 49 descargas y 2 likes, orientada a investigacion y benchmarking, no a uso productivo sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, `distilbert-base-uncased`) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 320 tokens de entrada maxima |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion generica de DistilBERT aplicable, no documentada) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `distilbert-base-uncased` para clasificacion de secuencias con dos etiquetas (humano / maquina). El ajuste se realizo con lote de 16, tasa de aprendizaje 2e-5, dos epochs y entrenamiento en CPU. La entrada maxima es de 320 tokens, lo que implica que el clasificador solo ve el comienzo de los documentos mas largos.

El conjunto de entrenamiento tiene 27.197 pasajes de unas 300 palabras. La parte de texto generado combina pares espejo generados por seis modelos de chat (Claude Sonnet 5, GPT-4o, GLM 4.6, Qwen 3.8 Max, Kimi K3 y DeepSeek 4.1 Flash) sobre los mismos temas que su texto humano emparejado, junto con texto de modelos base procedente de RAID, del dataset de salidas de OpenAI GPT-2 y de generaciones locales de GPT-2 y Pythia. La parte humana proviene de RAID, HC3, M4, WebText, ensayos estudiantiles de ELLIPSE y 7.906 pasajes de repositorios anteriores a 2022 (Project Gutenberg, una instantanea de Wikipedia del 1 de marzo de 2022, arXiv, Stack Exchange, Reddit y C4). Todo el texto se deduplico frente a los conjuntos de evaluacion mediante shingles normalizados de 8 palabras.

Como control de memorizacion, los autores reentrenaron eliminando una familia de modelos (GLM, Kimi o DeepSeek) y la AUC cambio como maximo 0,02, lo que sugiere que la puntuacion no depende de reconocer la lista concreta de generadores.

## Capacidades

- Clasificacion binaria de texto en ingles: humano frente a generado por maquina.
- Evaluacion calibrada por tasas fijas de falsos positivos (1% y 5%), con umbrales publicados en espacio logit (7,13 para 1% de FPR y 6,16 para 5%).
- Deteccion de texto de modelos de chat (AUC 0,956) y de modelos base (AUC 0,87 a 0,96).
- Generalizacion a proveedores no vistos en entrenamiento: Gemini 3.5 obtiene AUC 0,989.
- Evaluada sobre 14 generos textuales y 11 o mas generadores.
- Compatible con Text Embeddings Inference y con `endpoints_compatible` del Hub.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Revision editorial de articulos y ensayos: aplicar el clasificador como filtro previo para marcar envios sospechosos a un comite editorial, usando el umbral de 5% de FPR (recall 64%, precision 92,7%) y derivando a revision humana todo lo que supere el umbral.
- Deteccion en plataformas academicas de trabajos de estudiantes: el modelo fue evaluado con ensayos de ELLIPSE y reporta entre 0% y 0,6% de ensayos de estudiantes no nativos marcados, lo que lo hace adecuado como primera criba en contextos donde el sesgo contra escritores ESL es un riesgo documentado.
- Filtrado de contenido en foros y secciones de comentarios: por su peso de 0,3 GB y ejecucion en CPU, puede desplegarse como servicio ligero que puntua cada publicacion antes de la moderacion humana.
- Investigacion sobre detectores: el repositorio incluye harness de evaluacion y scripts de entrenamiento, lo que permite reproducir metricas, probar umbrales en espacio logit y comparar con otros detectores bajo las mismas condiciones.
- Auditoria de corpus de entrenamiento: clasificar grandes volumenes de texto raspado en ingles para estimar que proporcion es generada por LLM y depurar conjuntos antes de usarlos para entrenar otros modelos.
- Monitorizacion de contenidos en medios: evaluar textos de noticias o informes con un umbral conservador para detectar contenido sintetico no declarado, teniendo en cuenta que el recall a 5% de FPR baja hasta el 61% en noticias y el 16% en textos de tipo "how-to".
- Clasificacion por lotes en pipelines de datos: al ser un DistilBERT de 66,9 millones de parametros, encaja en procesos de etiquetado masivo en CPU sin necesidad de GPUs.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| ROC-AUC agregada | 0,936 |
| Recall a 1% de FPR | 8,0% (precision 88,8%) |
| Recall a 5% de FPR | 64,0% (precision 92,7%) |
| AUC en generadores de chat | 0,956 |
| AUC en generadores base | 0,87 - 0,96 |
| AUC en Gemini 3.5 (proveedor no visto) | 0,989 |
| Ensayos de estudiantes ESL marcados | 0% - 0,6% |
| Texto de IA "humanizado", puntuacion media (referencia humana 0,35) | 0,83 |
| Cambio de AUC al eliminar una familia del entrenamiento | maximo 0,02 |

Los resultados provienen del conjunto de evaluacion publicado por el autor (14 generos, 11 o mas generadores, sin solapamiento con el entrenamiento). No se ofrecen comparaciones con otros detectores en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: viable, dado que el modelo pesa 0,3 GB y admite lotes de 16 durante el entrenamiento; no se han publicado cifras de latencia ni throughput.
- VRAM estimada: aproximadamente 0,3 GB en FP32 para los pesos; la activacion es minima al procesar como maximo 320 tokens.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria. No hay necesidad de A100, H100 ni de tarjetas de consumo como la RTX 4090; el propio autor lo entreno en CPU.
- Cabe en cualquier GPU de consumo y en la mayoria de equipos solo con CPU.
- Opciones de despliegue: transformers (libreria de origen), Text Embeddings Inference y endpoints compatibles del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | roowus/ai-text-detector-distilbert | Detectores comerciales cerrados (tipo GPTZero, Originality.ai) |
|---|---|---|
| Tamano | 66,9 M parametros | no disponible |
| Contexto de entrada | 320 tokens | no disponible |
| Licencia | Apache 2.0 | propietaria |
| Pesos abiertos | si | no |
| Idiomas | ingles | multilingue en algunos productos |
| Evaluacion publicada | ROC-AUC 0,936, recall 64% a 5% FPR | no disponible |
| Coste | gratuito (autoalojado) | por suscripcion o API |

No se dispone en la informacion proporcionada de datos comparativos contra otros detectores open source como los basados en RoBERTa de OpenAI o clasificadores de la familia de DetectGPT, por lo que la comparativa se limita a senalar que el modelo es abierto, gratuito y replicable frente a los servicios cerrados.

## Limitaciones y advertencias

- Las puntuaciones se saturan cerca de 1,0; los umbrales deben fijarse en espacio logit (aproximadamente 7,13 para 1% de FPR y 6,16 para 5%) en lugar de en probabilidad.
- El recall a 5% de FPR varia mucho por genero: 16% en textos tipo "how-to" y 61% en noticias. El detector falla especialmente en AI que imita estilo humano informal, donde la AUC baja a 0,86-0,90.
- Los abstracts cientificos "humanizados" con citas pasan el filtro aproximadamente el 31% de las veces.
- El modelo es solo en ingles; el entrenamiento se realizo sobre unos 27.000 pasajes, un volumen pequeno frente a sistemas de produccion.
- Un unico score no prueba la autoria: los autores advierten explicitamente de que los detectores se equivocan tanto marcando texto humano como dejando pasar texto de IA.
- Uso previsto declarado: investigacion y benchmarking. No se recomienda como evidencia automatica de fraude o plagio.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre falsos positivos en contextos como evaluacion academica recae en quien despliega el modelo.
- La ventana de 320 tokens limita el analisis a un fragmento inicial, por lo que documentos largos pueden quedar mal clasificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roowus/ai-text-detector-distilbert
- Repositorio del proyecto (scripts de entrenamiento, evaluacion, datasets y reportes): https://github.com/fullwizard/ai-humanizer-and-detection-test
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
