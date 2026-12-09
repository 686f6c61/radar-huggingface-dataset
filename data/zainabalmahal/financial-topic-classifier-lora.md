# ZainabAlmahal/financial-topic-classifier-lora

## Resumen

El financial-topic-classifier-lora es un adaptador LoRA sobre el modelo base Qwen2.5-0.5B, desarrollado por ZainabAlmahal, que resuelve una tarea concreta de clasificación de texto: asignar textos financieros cortos en inglés (tuits) a una de 20 categorías temáticas predefinidas, desde resultados empresariales y fusiones hasta política monetaria o movimientos bursátiles. No es un modelo generativo de propósito general, sino un clasificador de una sola etiqueta construido sobre un transformer decoder de 0.5 mil millones de parámetros reconvertido en cabecera de clasificación de secuencias.

La relevancia práctica del modelo reside en su relación entre rendimiento y coste: entrena solo 1.099.264 parámetros (el 0,22 % del modelo base) y alcanza una precisión del 91,11 % y un macro F1 de 0,8996 sobre el split de validación oficial del dataset, superando en más de seis puntos a una línea base clásica de TF-IDF con regresión logística (84,99 % de precisión). El entrenamiento completo cabe en dos GPU Tesla T4 en 26 minutos con un pico de 6,0 GB de memoria, lo que lo hace accesible para equipos con hardware modesto.

El modelo está pensado para flujos de enriquecimiento de noticias financieras y monitorización de redes sociales, no para conversación ni razonamiento abierto. Su contexto útil es corto (96 tokens con truncado) y su dominio está acotado al inglés financiero. La licencia Apache 2.0 y el formato PEFT/safetensors facilitan su integración en producción, siempre que se respete la temperatura de calibración T = 1,6 documentada por el autor para obtener probabilidades fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5-0.5B) con adaptador LoRA en proyecciones de atención y cabecera lineal de clasificación sobre el último token |
| Parametros totales | 0,5 mil millones en el modelo base; 1.099.264 parámetros entrenables en el adaptador (0,22 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 96 tokens con truncado (longitud de entrenamiento); el modelo base Qwen2.5-0.5B soporta contextos mucho mayores, pero el adaptador no fue entrenado para ellos |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantización estándar de transformers, pero no se documenta) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B, un transformer decoder de 0,5 mil millones de parámetros. La configuración LoRA usa r=8, alpha=16, dropout=0,05 y módulos objetivo k_proj, o_proj, q_proj y v_proj; la cabecera de clasificación lineal (20 clases) se entrena por completo. La clasificación se realiza sobre el último token de la secuencia, con longitud máxima de 96 tokens y padding dinámico.

El entrenamiento emplea el dataset zeroshot/twitter-financial-news-topic (licencia MIT), dividiendo el split original de train en 90/10 estratificado por etiqueta (semilla 42): 15.291 ejemplos de entrenamiento y 1.699 de desarrollo. Se realizaron 3 épocas con AdamW, learning rate 0,0002, schedule lineal con 71 pasos de warmup, batch efectivo de 32 (16 por dispositivo en 2 GPU) y precisión mixta fp16. El mejor checkpoint se eligió por macro F1 en dev (época 3). El ratio entre la clase mayoritaria y la minoritaria en train es de 81x, un desbalance considerable. Además, se ajustó una temperatura de calibración T = 1,6 sobre dev mediante temperature scaling, que reduce el error de calibración esperado (ECE) en test de 0,043 a 0,011 sin alterar ninguna predicción.

## Capacidades

- Clasificación de texto financiero corto en inglés en 20 categorías temáticas: Analyst Update, Fed | Central Banks, Company | Product News, Treasuries | Corporate Debt, Dividend, Earnings, Energy | Oil, Financials, Currencies, General News | Opinion, Gold | Metals | Materials, IPO, Legal | Regulation, M&A | Investments, Macro, Markets, Politics, Personnel Change, Stock Commentary y Stock Movement.
- Salida de una única etiqueta por texto, con probabilidades calibradas si se divide el logit entre T = 1,6 antes del softmax.
- Entrada limitada a textos cortos (tuits); no está diseñado para documentos largos ni para generación de texto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidad multilingüe: únicamente inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Enriquecimiento de feeds de noticias financieras: clasificar automáticamente titulares y tuits entrantes en las 20 categorías para etiquetar, agrupar y enrutar contenidos hacia secciones temáticas o alertas específicas, aprovechando la precisión del 91 % sobre textos cortos.
- Monitorización de redes sociales para mesas de trading: detectar en tiempo real mensajes sobre movimientos bursátiles, resultados o política de bancos centrales y priorizar la revisión humana según la categoría asignada.
- Filtrado previo en pipelines de análisis de sentimiento: usar la etiqueta temática como variable de segmentación antes de aplicar modelos de sentimiento específicos por categoría (por ejemplo, Earnings frente a Macro).
- Construcción de datasets etiquetados: aplicar el clasificador a grandes volúmenes de tuits financieros no etiquetados para generar conjuntos de entrenamiento o de evaluación con bajo coste computacional, dado que la inferencia cabe en una GPU de consumo.
- Alertas de cumplimiento normativo: identificar textos clasificados como Legal | Regulation o M&A | Investments para revisión por parte de equipos de compliance, con la advertencia de que las categorías solapadas requieren validación humana.
- Investigación académica en finanzas y NLP: reproducir o comparar líneas base de clasificación temática financiera con un adaptador de 1,1 millones de parámetros entrenable en menos de media hora en dos T4.
- Indexación y búsqueda temática: asignar la etiqueta a cada documento de un archivo histórico para habilitar filtros por tema en motores de búsqueda internos o dashboards.

## Benchmarks y rendimiento

Evaluación sobre el split de validación oficial del dataset (4.117 tuits), con margen aproximado del 95 % de ±0,9 puntos en precisión. Los resultados provienen de la model card.

| Modelo | Accuracy | Macro F1 | Weighted F1 |
|---|---|---|---|
| Clase mayoritaria | 0,2069 | 0,0171 | 0,0710 |
| TF-IDF + LogReg (C=16, class_weight=balanced) | 0,8499 | 0,8284 | 0,8502 |
| Qwen2.5-0.5B + LoRA | 0,9111 | 0,8996 | 0,9110 |

Sobre los 3.439 tuits de test cuyo texto no aparece en el conjunto de entrenamiento: accuracy 0,9023 y macro F1 0,8842.

Evolución durante el entrenamiento:

| Época | Train loss | Dev loss | Dev accuracy | Dev macro F1 |
|---|---|---|---|---|
| 1 | 2,5867 | 0,6289 | 0,8946 | 0,8599 |
| 2 | 0,5215 | 0,5595 | 0,9123 | 0,8758 |
| 3 | 0,2281 | 0,5911 | 0,9264 | 0,9005 |

Pares de clases más confundidos en test:

| Clase A | Clase B | A predicha como B | B predicha como A | Total |
|---|---|---|---|---|
| Company \| Product News | Stock Commentary | 14 | 14 | 28 |
| General News \| Opinion | Macro | 14 | 12 | 26 |
| Company \| Product News | General News \| Opinion | 9 | 10 | 19 |
| General News \| Opinion | Politics | 5 | 11 | 16 |
| Fed \| Central Banks | Macro | 10 | 5 | 15 |
| Company \| Product News | M&A \| Investments | 6 | 9 | 15 |
| Energy \| Oil | Macro | 6 | 7 | 13 |
| General News \| Opinion | Legal \| Regulation | 4 | 7 | 11 |

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento usó un pico de 6,0 GB en fp16 sobre Tesla T4; la inferencia con el adaptador fusionado en fp16 debería situarse en el rango de 1 a 2 GB, aunque el autor no publica una cifra específica.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; Tesla T4, RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: transformers con PEFT (merge_and_unload), vLLM (si se exporta como modelo de clasificación de secuencias), TGI y ONNX Runtime; llama.cpp y Ollama no están documentados para esta tarea de clasificación.
- Latencia y throughput: no disponibles. El entrenamiento completo requirió 26 minutos en 2 T4, lo que da una idea del reducido coste computacional del adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (mismo dataset) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B + LoRA (este modelo) | 0,5 B base, 1,1 M entrenables | 96 tokens | 0,9111 | Apache 2.0 | Hugging Face |
| TF-IDF + LogReg (línea base del autor) | No aplica | No aplica | 0,8499 | No aplica | Implementación propia |
| Clase mayoritaria (referencia) | No aplica | No aplica | 0,2069 | No aplica | No aplica |

No se dispone de comparaciones con otros clasificadores financieros publicados sobre el mismo dataset en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con tuits financieros en inglés; otros dominios, idiomas y documentos largos no han sido evaluados.
- Varias categorías se solapan semánticamente (Company | Product News frente a Stock Commentary, General News | Opinion frente a Macro, Fed | Central Banks frente a Macro), y cada tuit recibe una sola etiqueta aunque cubra dos temas.
- Las clases raras tienen pocos ejemplos en test (por ejemplo, Gold | Metals | Materials con 13), por lo que sus métricas por clase son ruidosas.
- Las etiquetas provienen del dataset original y algunas presentan ruido según el propio autor.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos o fuera de distribución.
- Sesgos conocidos: no documentados explícitamente; el desbalance de 81x entre clase mayoritaria y minoritaria puede sesgar las predicciones hacia las clases frecuentes.
- Para uso en producción con probabilidades fiables es imprescindible dividir los logits entre T = 1,6 antes del softmax; omitir la calibración degrada la calidad de las confidencias (ECE 0,043 frente a 0,011).
- Licencia Apache 2.0, que permite uso comercial, pero el dataset subyacente tiene licencia MIT y conviene verificar sus condiciones de atribución.
- El modelo base Qwen2.5-0.5B tiene su propia licencia Apache 2.0, compatible con este uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZainabAlmahal/financial-topic-classifier-lora
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/zeroshot/twitter-financial-news-topic
- Librería PEFT: https://github.com/huggingface/peft
