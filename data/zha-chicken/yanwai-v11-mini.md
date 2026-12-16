# zha-chicken/yanwai-v11-mini

## Resumen

Yanwai v11 Mini (言外) es un modelo de clasificación de texto en chino desarrollado por el usuario zha-chicken, orientado a la detección de sarcasmo, hostilidad implícita y explícita, acoso escolar y clasificación emocional en contextos de mensajería instantánea y comunidades infantiles y juveniles. Deriva del modelo base hfl/rbt4 de HFL (licencia Apache-2.0) y cuenta con 59,2 millones de parámetros en una arquitectura de 4 capas con dimensión oculta de 768.

El modelo predice de forma conjunta cuatro dimensiones pragmáticas desacopladas: emoción subyacente en 7 clases, sarcasmo o ironía, hostilidad implícita (manipulación encubierta, agresión pasiva, gaslighting) y hostilidad superficial (insultos directos, amenazas, abreviaturas y sustituciones de glifos). Incorpora un codificador de glifos IDS (Ideographic Description Sequences) para detectar sustituciones visuales, caracteres partidos y homófonos, así como un mecanismo de modulación FiLM condicionada por contexto.

Su relevancia radica en que se distribuye con licencia Apache-2.0 sin datos de entrenamiento con licencia CC BY-NC, incluye variantes ONNX cuantizadas en INT8 para despliegue en CPU y dispositivos edge, y está diseñado específicamente para protección de menores en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (4 capas, h=768), derivado de hfl/rbt4 |
| Parametros totales | 59.321.128 (59,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX dual: 106,36 MB sin pérdida y 65,92 MB compacto) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte del checkpoint preentrenado hfl/rbt4 (Apache-2.0) y se afina como clasificador multi-cabeza para cuatro tareas pragmáticas desacopladas. La arquitectura incluye un codificador estático de glifos IDS (BabelStone, dominio público) y búferes fonéticos de mandarín embebidos directamente en `model.safetensors`, de modo que la inferencia no requiere dependencias externas como pypinyin ni parsers IDS. La versión de características es `feature_version=12`.

El entrenamiento emplea destilación de conocimiento entre tres profesores (3-Teacher TAKD) y destilación cruzada de 4 vistas (Clean-to-Cloaked Cross-View KD), con el objetivo de mantener el rendimiento cuando la entrada contiene ofuscaciones como sustituciones de glifos, caracteres partidos, homófonos o emojis encubridores. Según la model card, no se utilizaron datos de entrenamiento con licencia CC BY-NC (`--no-nc-corpora`) y se auditó la ausencia de solapamiento con los conjuntos de evaluación SCCD, ToxiCloakCN y COLD (0/0 de solapamiento). No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Clasificación de emoción subyacente en 7 clases: neutral, alegría, tristeza, ira, miedo, asco y sorpresa.
- Detección de sarcasmo e ironía dependiente del contexto, incluyendo ironía en respuestas, sarcasmo de internet en chino moderno e inversión de hechos en frases cortas.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con pivote concesivo, cumplidos con doble filo, agresión pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: insultos directos, amenazas, abreviaturas ASCII o en pinyin (cnm, nmsl, sb), sustituciones de glifos visualmente similares (傻福, 傻副, 脑钱), caracteres partidos (父巴女马), homófonos y emojis encubridores (天🐶).
- Modulación FiLM condicionada por contexto para desambiguar la misma frase en función del contexto precedente.
- Capacidad multilingüe: no disponible; el modelo está orientado exclusivamente al chino.
- No dispone de tool calling, function calling, modo de razonamiento extendido ni capacidades de visión o audio como tareas generativas.

## Casos de uso

- Moderación en mensajería instantánea para menores: el modelo clasifica en tiempo real mensajes de chat y activa alertas cuando detecta hostilidad implícita o superficial, con variantes ONNX INT8 que permiten inferencia en CPU a 2,36-10,99 ms por petición.
- Protección en relojes inteligentes infantiles: la variante compacta de 65,92 MB en INT8 está pensada para dispositivos edge con recursos limitados, donde el modelo filtra mensajes entrantes antes de mostrarlos al menor.
- Detección de ciberacoso en comunidades escolares: el modelo identifica patrones de exclusión, agresión pasiva y victim blaming en hilos sociales, diferenciando insultos afectuosos (小笨蛋) de insultos reales.
- Análisis de sarcasmo en redes sociales chinas: útil para investigaciones sobre pragmática y análisis de sentimiento en Weibo, donde la ironía y la inversión de hechos son frecuentes.
- Filtrado de contenido en plataformas UGC: el modelo puede integrarse en pipelines de moderación para marcar mensajes con hostilidad encubierta que los filtros léxicos convencionales no detectan, como sustituciones de glifos o caracteres partidos.
- Investigación en pragmática computacional: el modelo sirve como herramienta de anotación automática para estudios sobre emoción subyacente, sarcasmo y hostilidad en corpus chinos.
- Detección de discurso de odio ofuscado: el codificador de glifos IDS permite detectar variantes evasivas de insultos y amenazas que eluden listas de palabras prohibidas.

## Benchmarks y rendimiento

La model card incluye resultados parciales en la tabla comparativa de la familia yanwai-v11. Los datos disponibles para esta variante concreta son:

| Benchmark | Resultado |
|---|---|
| Suite H (22 pares) | 22/22 TP, 22/22 victorias por pares, ROC AUC = 1,000 |
| Suite H sarcasmo | 14/14, Ironic AUC = 1,000, 0/22 falsos positivos de sarcasmo |
| IM 8 | 8/8 con 0 falsos positivos |
| SCCD social (38.999) | 0,8119 (Bal FPR 2,7 %, Con FPR 1,6 %) |
| ToxiCloakCN 0-shot | 0,7825 |
| COLD test (Tsinghua) | Bal FPR 7,4 %, Con FPR 3,2 % |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, ya que el modelo no está orientado a tareas generativas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (59,2 M de parámetros); aproximadamente 106,4 MB o 65,9 MB en las variantes ONNX INT8.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo está diseñado para ejecución en CPU.
- Cabe en cualquier GPU consumer y también en dispositivos edge sin GPU.
- Opciones de despliegue: transformers (4.x y 5.x) con `trust_remote_code=True`, ONNX Runtime para las variantes INT8, y despliegue en navegador mediante WASM (demo local de 16,09 MB).
- Latencia estimada: 2,81-10,99 ms para la variante INT8 sin pérdida y 2,36-10,37 ms para la compacta, medidas en CPU con 4 hilos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card menciona una familia de 5 niveles (yanwai-v11) con variantes de mayor tamaño, pero no se incluyen especificaciones detalladas de esos modelos en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en chino; su uso en otros idiomas no está soportado.
- Al ser un clasificador, puede generar falsos positivos y falsos negativos; los FPR reportados (Bal FPR 2,7 % en SCCD, 7,4 % en COLD) indican que la moderación automática debe combinarse con revisión humana.
- La longitud máxima de contexto no está documentada, lo que limita su uso en conversaciones muy largas sin truncamiento previo.
- Aunque la licencia Apache-2.0 permite uso comercial, la model card declara que el entrenamiento excluyó datos CC BY-NC; los usuarios deben verificar que sus propios datos de despliegue cumplen requisitos legales.
- El modelo depende de `trust_remote_code=True` para cargar código personalizado, lo que introduce un riesgo de seguridad que debe evaluarse en entornos de producción.
- No se han publicado evaluaciones independientes ni auditorías de sesgo más allá de las métricas declaradas por el autor.
- El modelo no genera texto ni razona; es exclusivamente un clasificador de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v11-mini
- Modelo base hfl/rbt4: https://huggingface.co/hfl/rbt4
- Demo WASM en navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Colección yanwai-v11: https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
