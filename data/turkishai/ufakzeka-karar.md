# turkishai/ufakzeka-karar

## Resumen

ufakzeka-karar es un modelo turco de clasificación de texto desarrollado por el laboratorio ufak AI, publicado en el Hub bajo el espacio turkishai como réplica de la versión original. No es un modelo generativo: recibe un texto en turco y responde a preguntas tipadas sobre él, bien sea eligiendo entre un conjunto de opciones (hasta diez por pregunta), asignando un nivel en una escala ordenada o emitiendo un sí/no. Para cada opción devuelve una probabilidad calibrada con escalado de temperatura y, junto a cada respuesta, un error esperado que el llamador puede emplear como señal de "no estoy seguro" (predicción selectiva).

El modelo tiene 182.494.466 parámetros (151.037.186 sin la matriz de embeddings de 31.457.280 parámetros) y está afinado sobre el backbone propio del laboratorio, ufakzeka-1-base. Cada pregunta se resuelve en una única pasada hacia delante sobre CPU, sin generación autoregresiva, lo que reduce latencia y coste frente a los modelos de chat usados como evaluadores.

Su relevancia actual radica en que propone una alternativa especializada y ligera a los LLM de propósito general para tareas de decisión estructurada en turco (triaje de verificaciones, moderación, enrutado legal, guardrails y soporte al cliente), con métricas explícitas de calibración y selectividad y una evaluación pública en HakemBench v1.0, donde ocupa la séptima posición de 16 filas con un compuesto de 0,660.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ufakzeka-1-base (arquitectura detallada no disponible) con cabeza de decisión tipada |
| Parametros totales | 182.494.466 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; orientado a ejecución en CPU) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ufakzeka-1-base, el backbone propio de ufak AI, y se afina para emitir decisiones tipadas: elección entre opciones, nivel en escala ordenada o sí/no. La cabeza produce una distribución de probabilidad sobre las opciones de cada pregunta, aplicando escalado de temperatura ajustado sobre datos de validación. Cada pregunta se procesa en una sola pasada hacia delante, incluso con hasta diez opciones, y no hay etapa de generación. Los 182,5 millones de parámetros incluyen una matriz de embeddings de 31,5 millones.

Los datos de entrenamiento provienen de una mezcla de conjuntos turcos: detección de noticias falsas (ogozcelik/turkish-fake-news-detection), preguntas de opción múltiple (clips/mqa), sentencias del Tribunal Constitucional turco (icgcihan/Turkish_Constutional_Court_Decisions), inyección de prompts y negativos duros de guardrails (3nesdeniz/turkish-prompt-injection-1k, 3nesdeniz/turkish-conversation-prompt-injection, 3nesdeniz/guardrail-hard-negatives, beratcmn/turkish-prompt-injections), FAQ web y recuperación (PaDaS-Lab/webfaq, PaDaS-Lab/webfaq-retrieval), MASSIVE de Amazon Science y offenseval2020_tr de coltekin. No se informa del número de tokens ni de si hubo RLHF o DPO.

El prototipo de evaluación es destacable por su transparencia metodológica: el modelo publicado es el tercero de tres ejecuciones puntuadas en HakemBench, y su entrenamiento se ajustó leyendo resultados previos sobre el conjunto de test completo en guardrails, moderación y soporte al cliente. Por ello, las cifras de esas tres pistas llevan la etiqueta "shaped by reading the test results" y no constituyen una evaluación ciega. Además, en 209 preguntas (181 de juzgados y 28 de guardrails) el modelo no es zero-shot, ya que entrenó con los splits de train de sus datasets fuente.

## Capacidades

- Clasificación de texto en turco con salida estructurada: elección entre opciones, nivel en escala ordenada y sí/no.
- Puntuación de probabilidad por opción, con escalado de temperatura ajustado en validación.
- Señal de incertidumbre (error esperado) utilizable como criterio de abstención o "no estoy seguro".
- Predicción selectiva: el llamador puede fijar umbrales de confianza para derivar casos ambiguos a revisión humana.
- Evaluación de hasta diez opciones por pregunta en una única pasada hacia delante.
- Ejecución en CPU sin generación autoregresiva.
- Especialización por dominios detectada en el benchmark: moderación, spam/phishing, guardrails, enrutado legal, educación y triaje de verificación.
- No soporta tool calling, agentes ni razonamiento multi-turno; no es un modelo generativo.

## Casos de uso

- Moderación de contenidos en plataformas turcas: el modelo asignó una precisión de 0,952 y un F1 macro de 0,951 en la pista de moderación de HakemBench, de modo que puede clasificar comentarios o publicaciones en categorías de política de la comunidad directamente en CPU.
- Filtrado de spam y phishing: en la pista de spam, precisión 0,806 y F1 macro de 0,746, sirve como primera capa de un pipeline de correo o mensajería que descarta mensajes sospechosos antes de análisis más costosos.
- Detección de inyección de prompts en aplicaciones turcas: con 0,770 de precisión y 0,764 de F1 macro en guardrails, puede actuar como clasificador previo al LLM principal para bloquear instrucciones maliciosas en entradas de usuario.
- Triaje de verificación de hechos: ante una afirmación turca se le pide una decisión sí/no o de nivel, y el error esperado devuelto permite enviar a un verificador humano los casos con baja confianza; su F1 macro de 0,437 en esta pista indica que funciona mejor como filtro que como dictamen final.
- Enrutado de consultas legales: puede asignar una petición a la categoría o jurisdicción adecuada (0,782 de precisión y 0,754 de F1 macro en hukuk), reduciendo el trabajo manual en una primera fase de atención legal.
- Clasificación de preguntas educativas o por dificultad: el modelo obtiene 0,787 de precisión y 0,802 de F1 macro en la pista de educación, apto para etiquetar ejercicios y respuestas en plataformas de aprendizaje turco.
- Soporte al cliente de bajo riesgo: la pista sss (customer support) arroja solo 0,569 de precisión y 0,479 de F1 macro, por lo que solo es recomendable con umbrales de abstención estrictos o como clasificador auxiliar, no como decisor autónomo.
- Filtrado de noticias falsas como señal complementaria: dado que uno de sus datasets de entrenamiento es detección de noticias falsas, puede usarse como etiquetador auxiliar, pero sin métricas específicas publicadas para esa tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor en HakemBench v1.0 (configuración items, split test). Todas las cifras tienen `verified: false` y proceden del tercer run de tres, con ajustes derivados de lecturas previas del test set en guardrails, moderación y soporte al cliente.

| Metrica | Valor |
|---|---|
| Compuesto (media geométrica de calidad de decisión, calibración y selectividad) | 0,660 |
| Eje de calidad de decisión (F1 macro medio por pistas) | 0,705 |
| Eje de calibración (1 menos Brier normalizado) | 0,482 |
| Eje de selectividad (1 menos AUGRC normalizado) | 0,848 |
| Posición en el tablero público | 7ª de 16 filas |
| Compuesto excluyendo las tres pistas ajustadas | 0,678 (6ª de 16) |

Desglose por pista:

| Pista | Accuracy | F1 macro | Observación |
|---|---|---|---|
| dogrulama (triaje de verificación) | 0,640 | 0,437 | — |
| egitim (educación) | 0,787 | 0,802 | — |
| guvenlik (guardrails) | 0,770 | 0,764 | Ajustada leyendo resultados de test |
| hukuk (enrutado legal) | 0,782 | 0,754 | No zero-shot en 209 preguntas |
| moderacion (moderación) | 0,952 | 0,951 | Ajustada leyendo resultados de test |
| spam (spam y phishing) | 0,806 | 0,746 | — |
| sss (soporte al cliente) | 0,569 | 0,479 | Ajustada leyendo resultados de test |

No hay en la información disponible resultados publicados de MMLU, HumanEval, GSM8K ni de otras suites estándar distintas de HakemBench.

## Requisitos de hardware

- Con 182,5 millones de parámetros en precisión completa (float32) necesita aproximadamente 0,73 GB de pesos; en float16, unos 0,36 GB. El repositorio ocupa 0,7 GB.
- Cabe holgadamente en cualquier GPU de consumo: GTX 1650, RTX 3050, RTX 4060, RTX 4090, incluso en tarjetas con 4 GB de VRAM.
- Diseñado para inferencia en CPU: una pasada hacia delante por pregunta, sin generación, con lo que funciona en portátiles y entornos sin GPU.
- Recomendado para escalado: A100, H100 o T4 si se procesa por lotes en un servicio de alto volumen.
- Formatos y despliegue: safetensors; para CPU puede cargarse con PyTorch o convertirse a GGUF/ONNX. No hay tarjeta de cuantización publicada ni instrucciones específicas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput exactos: no disponibles; el autor solo afirma que cada pregunta con hasta diez opciones se resuelve en una pasada sobre CPU.

## Comparativa con modelos similares

No hay información detallada de los otros modelos del tablero HakemBench salvo el recuento. Según la model card, en el tablero público lo superan tres modelos de chat alojados (Gemini 3.8 Flash, GPT-5.6 Sol, GLM 5.3), la API de decisión Jev 1.13 y dos modelos Kev. No se detallan sus parámetros, contexto ni licencias.

| Modelo | Tipo | Labor | Licencia | Disponibilidad | Posición en HakemBench |
|---|---|---|---|---|---|
| ufakzeka-karar | Clasificador turco de decisiones | ufak AI | Apache 2.0 | Hugging Face (open weights) | 7ª de 16 |
| Gemini 3.8 Flash | Chat alojado | Google | No disponible | API | Por encima de ufakzeka-karar |
| GPT-5.6 Sol | Chat alojado | OpenAI | No disponible | API | Por encima de ufakzeka-karar |
| GLM 5.3 | Chat alojado | Zhipu | No disponible | API | Por encima de ufakzeka-karar |
| Jev 1.13 | API de decisión | No disponible | No disponible | API | Por encima de ufakzeka-karar |
| Modelos Kev (x2) | API de decisión | No disponible | No disponible | API | Por encima de ufakzeka-karar |

Para alternativas comparables en clasificación turca de código abierto especializadas en las mismas tareas concretas, no hay datos en la información proporcionada.

## Limitaciones y advertencias

- El modelo publicado es el tercero de tres ejecuciones y se entrenó tras leer resultados del test set en guardrails, moderación y soporte al cliente; esas tres pistas no son una evaluación ciega y sus cifras están sesgadas al alza ("shaped by reading the test results").
- En 209 preguntas (181 de juzgados y 28 de guardrails) no es zero-shot: participó en los splits de train de los datasets fuente.
- El escalado de temperatura empeora la calibración en preguntas de soporte fuera de muestra (de 0,036 a 0,064); en HakemBench el modelo está algo sobreconfiado.
- El F1 macro en verificación es 0,437 o en soporte al cliente 0,479: son pistas de baja precisión y no aptas para decisión automática sin revisión humana.
- Solo soporta turco; no es un modelo multilingüe.
- No es generativo: no sirve para redacción, resúmenes, código ni agentes.
- No se han publicado detalles sobre sesgos, composición demográfica del dataset ni comportamiento ante entradas adversariales fuera de las de guardrails.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de notificación y atribución. El repositorio turkishai/ufakzeka-karar es una réplica de ufakai/ufakzeka-karar y recuerda citar a los autores originales.
- Aspectos de producción: parámetros totales y matriz de embeddings proceden de los metadatos del Hub; la arquitectura interna del backbone no está detallada.

## Enlaces

- Modelo en Hugging Face (réplica): https://huggingface.co/turkishai/ufakzeka-karar
- Modelo original: https://huggingface.co/ufakai/ufakzeka-karar
- Revisión citada: https://huggingface.co/ufakai/ufakzeka-karar/tree/94e20d3be85bf2cfc1abb56717d0807d996881dd
- Backbone base: ufakai/ufakzeka-1-base
- Benchmark: https://huggingface.co/datasets/ufakai/HakemBench
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Artículos referenciados en los metadatos: arxiv:2610.06744, arxiv:2610.02293
- Datasets de entrenamiento: ogozcelik/turkish-fake-news-detection, clips/mqa, icgcihan/Turkish_Constutional_Court_Decisions, 3nesdeniz/turkish-prompt-injection-1k, 3nesdeniz/turkish-conversation-prompt-injection, 3nesdeniz/guardrail-hard-negatives, beratcmn/turkish-prompt-injections, PaDaS-Lab/webfaq, PaDaS-Lab/webfaq-retrieval, AmazonScience/massive, coltekin/offenseval2020_tr
