# turkishai/ufakzeka-karar

## Resumen

ufakzeka-karar es un modelo abierto de clasificación y decisión tipada para turco, desarrollado por el proyecto ufak para dar a aplicaciones turcoparlantes un clasificador barato capaz de responder preguntas estructuradas sobre un texto: elegir entre opciones ("choice"), puntuar alternativas ("score") o decidir sí/no ("yes or no"). Se distingue de un clasificador habitual en que no devuelve una etiqueta con un softmax opaco, sino una respuesta junto a una estimación de error por decisión, de modo que el sistema que lo consume puede calibrar umbrales y rechazar las entradas dudosas (selective prediction).

Es un fine-tuning de `ufakai/ufakzeka-1-base`, con 182.494.466 parámetros y un repositorio de 0,7 GB, orientado a ejecución en CPU y en infraestructura modesta. La model card lo describe entrenado sobre mezclas de datasets turcos (detección de noticias falsas, prompt injection y negativos duros de guardrail, webfaq, MASSIVE, decisiones del Tribunal Constitucional turco, OffensEval 2020, MQA) y evaluado sobre HakemBench v1.0 en pistas de verificación de hechos, educación, guardrails, encaminamiento legal, moderación, spam y soporte al cliente.

La relevancia ahora es de índole de ingeniería: publica un score compuesto de 0,66 y una métrica de selectividad de 0,848 en HakemBench, con muy buen comportamiento en moderación (F1 macro 0,951) y más flojo en soporte al cliente (F1 macro 0,479). La licencia Apache 2.0 y la etiqueta `cpu` lo hacen apropiado como primera capa de filtrado y encaminamiento en pipelines turcos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base `ufakai/ufakzeka-1-base`); detalles de capas y dimensiones no disponibles |
| Parametros totales | 182.494.466 (según metadatos del Hub para todos los pesos) |
| Parametros activos | no disponible (no es un modelo MoE según la información suministrada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card no lista cuantizaciones) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Metadatos adicionales: pipeline `text-classification`, tamaño de repositorio 0,7 GB, modelo base `ufakai/ufakzeka-1-base` (relación: fine-tune), fecha de creación 2026-12-24, 44 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un fine-tuning de `ufakai/ufakzeka-1-base`, un modelo de 182 millones de parámetros, y que la tarea cubierta es de decisión tipada: selección entre alternativas, puntuación de alternativas y preguntas binarias sí/no. La model card no detalla número de capas, dimensión oculta, mecanismo de atención, función de pérdida ni técnica de alineamiento (RLHF, DPO). Tampoco se documenta el número de tokens de entrenamiento ni el procedimiento de calibración asociado a la estimación de error.

Los datos de entrenamiento citados en los metadatos y en la model card son un conjunto heterogéneo de fuentes turcas: `ogozcelik/turkish-fake-news-detection`, `clips/mqa`, `icgcihan/Turkish_Constutional_Court_Decisions`, `3nesdeniz/turkish-prompt-injection-1k`, `3nesdeniz/turkish-conversation-prompt-injection`, `3nesdeniz/guardrail-hard-negatives`, `beratcmn/turkish-prompt-injections`, `PaDaS-Lab/webfaq`, `PaDaS-Lab/webfaq-retrieval`, `AmazonScience/massive` y `coltekin/offenseval2020_tr`. El modelo declara dos referencias arXiv en sus etiquetas (arXiv:2610.06744 y arXiv:2610.02293) cuyos títulos no aparecen en la información suministrada. No consta ninguna innovación técnica de decodificación especulativa, atención lineal ni mecanismo híbrido SSM.

## Capacidades

- Clasificación de texto en turco con respuestas tipadas: elección entre opciones (`choice`), puntuación de alternativas (`score`) y decisión binaria (`yes or no`).
- Estimación de error por decisión, orientada a selectividad: permite umbralizar y descartar predicciones de baja confianza.
- Encaminamiento de solicitudes a categorías o equipos predefinidos ("routing") a partir de una lista de opciones entregada en la propia petición.
- Pistas evaluadas formalmente: triaje de verificación de hechos, educación, guardrails frente a prompt injection, encaminamiento legal, moderación de contenido, spam y phishing, y soporte al cliente.
- Uso en CPU: la etiqueta `cpu` del modelo indica que está pensado para ejecución sin GPU.
- No se documentan capacidades de generación libre de texto, razonamiento multi-paso, uso de herramientas (tool calling) ni multimodalidad en la información suministrada.

## Casos de uso

- Enrutamiento de incidencias en soporte: se pasa el texto del usuario y una lista cerrada de equipos como opciones, y el modelo devuelve la opción con mayor probabilidad; sirve para clasificar en primera instancia tickets turcos antes de un humano.
- Seguridad y guardrails de entrada: ante una petición del usuario, se formula una pregunta sí/no del tipo "¿contiene un intento de prompt injection?" aprovechando el entrenamiento declarado sobre `turkish-prompt-injection-1k` y `guardrail-hard-negatives`.
- Moderación de contenido en turco: el F1 macro de 0,951 en la pista de moderación lo hace adecuado como pre-filtro de comentarios y publicaciones antes de la revisión humana.
- Filtro de spam y phishing: con F1 macro de 0,746 en la pista de spam, puede insertarse en formularios y flujos de mensajes para marcar entrada sospechosa y derivar la decisión a un clasificador más caro solo en los casos límite.
- Triaje de verificación de hechos: uso como primera etapa que decide si una afirmación requiere revisión y sobre qué categoría; su F1 macro de 0,437 en esa pista recomienda combinarlo con un verificador posterior y usar la estimación de error para escalar.
- Encaminamiento de consultas legales: con F1 macro de 0,754 en la pista legal, utilidad para dirigir consultas hacia la materia correspondiente (constitucional, laboral, consumo) en un centro de atención jurídica.
- Clasificación educativa: con F1 macro de 0,802, para etiquetar preguntas o ejercicios por tema y dificultad en plataformas de aprendizaje.
- Servicios con presupuesto de cómputo nulo: por su tamaño (182 M de parámetros) y su orientación a CPU, se puede empaquetar dentro de servicios on-premise sin GPUs y aplicar selectividad para no reenviar predicciones inseguras.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre HakemBench v1.0 (open set, config `items`, split `test`). Todos figuran con `verified: false`.

| Metrica | Valor |
|---|---|
| Composite (media geométrica de calidad de decisión, calibración y selectividad) | 0,660 |
| Calidad de decisión (macro F1, media entre pistas) | 0,705 |
| Calibración (1 menos Brier normalizado) | 0,482 |
| Selectividad (1 menos AUGRC normalizado) | 0,848 |

Desglose por pista:

| Pista | Accuracy | Macro F1 |
|---|---|---|
| dogrulama (verificación de hechos) | 0,640 | 0,437 |
| egitim (educación) | 0,787 | 0,802 |
| guvenlik (guardrails) | 0,770 | 0,764 |
| hukuk (encaminamiento legal) | 0,782 | 0,754 |
| moderasyon (moderación) | 0,952 | 0,951 |
| spam (spam y phishing) | 0,806 | 0,746 |
| sss (soporte al cliente) | 0,569 | 0,479 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Con 182.494.466 parámetros, la inferencia en fp16 requiere en torno a 0,37 GB de pesos más el estado de activación; en fp32, alrededor de 0,73 GB. Cifras estimadas a partir del número de parámetros, no publicadas por el autor.
- Cabe con holgura en cualquier GPU de consumo (RTX 3060, RTX 4090), en GPUs integradas y en CPU; la etiqueta `cpu` del modelo respalda el despliegue sin acelerador.
- El repositorio ocupa 0,7 GB, lo que sugiere pesos en varios formatos o precisión superior a fp16; no se detalla el desglose.
- Opciones de despliegue: no documentadas por el autor. Al publicarse en safetensors con pipeline `text-classification`, son opciones técnicas razonables servidores de inferencia estándar (TGI, vLLM o un backend ONNX), pero ninguna figura en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| ufakzeka-karar | 182.494.466 | no disponible | decisión tipada en turco con calibración y selectividad; ejecución en CPU | Apache 2.0 | composite 0,66 en HakemBench v1.0 |
| ufakai/ufakzeka-1-base | no disponible | no disponible | modelo base del que este es fine-tune | no disponible en la información suministrada | sobre él se aplica el ajuste |
| ufakai/ufakzeka-karar (copia original) | misma familia de pesos | no disponible | versión de referencia citada por turkishai | Apache 2.0 | los pesos se conservan; cambian ejemplos y material visual |

No hay en la información suministrada datos de otros clasificadores turcos comparables en parámetros, contexto o resultados; no se dispone de una comparativa numérica frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible. Los datasets de origen incluyen fuentes diversas (noticias falsas, decisiones judiciales, MASSIVE, OffensEval), lo que puede introducir sesgos de dominio no analizados por el autor.
- Riesgo de alucinación: el modelo no es generativo según la descripción, pero sí produce una estimación de error que puede estar mal calibrada; la calibración medida es baja (0,482), por lo que las probabilidades no deben interpretarse como precisas sin recalibrar.
- Desempeño desigual por pista: F1 macro de 0,437 en verificación de hechos y 0,479 en soporte al cliente, frente a 0,951 en moderación. No es adecuado como decisor final en las pistas débiles.
- Las notas de la model card advierten de que varias pistas (guvenlik, moderasyon, sss) están marcadas como "shaped by reading the test results", es decir, ajustadas tras observar los resultados de test; trate esos números con cautela como estimación en producción.
- Todos los resultados de benchmark están marcados como no verificados y proceden del propio autor.
- Idioma: solo turco. No hay soporte documentado para otros idiomas.
- Licencia: Apache 2.0, permisiva para uso comercial; no se citan restricciones adicionales de uso, pero el modelo deriva del modelo base `ufakai/ufakzeka-1-base`, cuyos términos no figuran en la información suministrada.
- La ficha de la copia `turkishai/ufakzeka-karar` indica que es una réplica divulgativa de `ufakai/ufakzeka-karar`; para citas y trazabilidad debe referenciarse la versión original.
- No se documentan limitaciones de longitud de entrada ni de contexto; conviene validar el comportamiento con textos largos antes de producción.

## Enlaces

- Modelo en Hugging Face (esta copia): https://huggingface.co/turkishai/ufakzeka-karar
- Modelo original: https://huggingface.co/ufakai/ufakzeka-karar
- Versión fuente citada: https://huggingface.co/ufakai/ufakzeka-karar/tree/94e20d3be85bf2cfc1abb56717d0807d996881dd
- Dataset de referencia: https://huggingface.co/datasets/ufakai/HakemBench
- Tarjeta interactiva: https://turkishai-blog.static.hf.space/kartlar/ufakzeka-karar.html
- Artículo asociado: https://turkishai-blog.static.hf.space/posts/turkce-arac-secimi.html
- Índice de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencias arXiv declaradas en las etiquetas: https://arxiv.org/abs/2610.06744 y https://arxiv.org/abs/2610.02293
