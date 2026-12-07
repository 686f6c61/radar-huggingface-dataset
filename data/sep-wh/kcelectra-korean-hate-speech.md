# Sep-WH/kcelectra-korean-hate-speech

## Resumen

KcELECTRA Korean Hate Speech es un modelo de clasificación de texto en coreano desarrollado por el usuario Sep-WH como proyecto de fin de curso universitario. Se trata de un fine-tuning del encoder KcELECTRA-base-v2022 (12 capas, dimensión oculta 768) para clasificar comentarios de noticias de entretenimiento surcoreanas en tres categorías: `none` (normal), `offensive` (ofensivo) y `hate` (discurso de odio). El modelo devuelve las probabilidades softmax de las tres clases y aplica una regla de decisión calibrada con un umbral específico de 0,44 para la clase `hate`.

El modelo está diseñado con una prioridad explícita: no dejar pasar casos de odio. Para ello se entrenó con ponderación de la clase `hate` en la función de pérdida, label smoothing y R-Drop, y se seleccionó el umbral de decisión maximizando el recall de `hate` sujeto a una precisión mínima de 0,70. El resultado es un clasificador con un recall de `hate` de 0,762 y una precisión de 0,715 sobre un conjunto de evaluación de 471 ejemplos, a costa de degradar notablemente la detección de la clase `offensive` (recall de 0,339).

Es relevante como ejemplo de fine-tuning especializado en una tarea sensible con decisiones de compromiso explícitas entre precisión y recall, y como referencia práctica de cómo integrar reglas de umbral personalizadas en un pipeline de `transformers`. No obstante, es un prototipo académico, no un sistema listo para producción: el propio autor advierte que no debe usarse como único criterio de bloqueo automático en un servicio real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ELECTRA), base KcELECTRA-base-v2022, 12 capas, hidden 768 |
| Parametros totales | 127.779.075 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como ventana formal; entrenado con max length 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | coreano (ko) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder ELECTRA de 12 capas y dimensión oculta 768, partiendo del checkpoint `beomi/KcELECTRA-base-v2022`, adaptado a clasificación de secuencias con tres etiquetas de salida. La entrada es un único comentario, con solo los espacios iniciales y finales eliminados, truncado a 128 tokens.

El fine-tuning se realizó sobre el split `labeled train` del dataset `kocohub/korean-hate-speech` (7.896 ejemplos, CC BY-SA 4.0), dividido en 7.106 para entrenamiento, 790 para validación (10 % estratificado, seed 42) y 471 para evaluación final (`dev`, usado una sola vez). Se usó AdamW, batch de 32, 3 épocas, learning rate 3e-5, warmup del 10 % y weight decay 0,01. Para reforzar la clase `hate` se aplicó una ponderación de 2x en la pérdida, label smoothing de 0,1 y regularización R-Drop con α=1. Se compararon seis configuraciones de entrenamiento en validación; la época se eligió por average precision de `hate` en validación y el umbral de decisión se fijó como el mayor recall con precisión de `hate` ≥ 0,70. El umbral resultante (`hate_threshold: 0.44`) se guarda en `config.json`, pero el `pipeline` de `transformers` no lo aplica automáticamente: hay que leerlo y aplicar la regla manualmente.

## Capacidades

- Clasificación de texto en coreano en tres clases: `none`, `offensive` y `hate`.
- Salida de probabilidades softmax por clase, lo que permite ajustar el umbral según la política de moderación.
- Regla de decisión calibrada para priorizar el recall de `hate` (umbral 0,44).
- Procesamiento de comentarios individuales de hasta 128 tokens.
- Integración directa con el pipeline `text-classification` de `transformers`.
- No soporta tool calling, agentes, visión, audio ni generación de texto.
- No dispone de modo de razonamiento ni de capacidades multilingües más allá del coreano.

## Casos de uso

- Moderación de comentarios en medios de entretenimiento coreanos: el modelo clasifica cada comentario y, con el umbral de 0,44, marca como `hate` los casos que deben revisarse prioritariamente, reduciendo el coste de revisión manual.
- Filtrado previo en pipelines de anotación humana: se usa como primera pasada para enrutar comentarios sospechosos a revisores, ya que el recall de `hate` (0,762) es razonablemente alto aunque la precisión (0,715) exija confirmación humana.
- Investigación académica sobre discurso de odio en coreano: sirve como baseline reproducible para comparar estrategias de ponderación de clases, R-Drop o calibración de umbrales.
- Análisis de toxicidad en datasets de comentarios: permite etiquetar grandes volúmenes de texto coreano con probabilidades por clase para estudios cuantitativos.
- Sistemas de alerta temprana en comunidades online: combinado con reglas de negocio, puede priorizar la revisión de hilos con alta concentración de mensajes clasificados como `hate`.
- Docencia y demostración de fine-tuning de encoders para NLP en coreano: el repositorio documenta con detalle decisiones de entrenamiento, selección de umbral y métricas, lo que lo hace útil como material didáctico.
- Evaluación comparativa de modelos de moderación: al publicar métricas de precisión y recall por clase, permite contrastar con otros clasificadores coreanos en tareas de hate speech.

## Benchmarks y rendimiento

Evaluación sobre `dev` (471 ejemplos), realizada una sola vez por el autor:

| Metrica | Version anterior | Version actual |
|---|---|---|
| Recall hate | 0,705 (86/122) | 0,762 (93/122) |
| Precision hate | 0,796 | 0,715 |
| Falsos positivos de hate | 22 | 37 (36 de ellos `offensive`, 1 `none`) |
| Exactitud (3 clases) | 0,705 | 0,660 |
| Macro F1 (3 clases) | 0,706 | 0,649 |
| Recall none / offensive / hate | 0,919 / 0,524 / 0,705 | 0,962 / 0,339 / 0,762 |

No se han publicado resultados en benchmarks estándar (MMLU, GLUE, KLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB para los pesos (127,8 M de parámetros) más overhead de activaciones y tokenizador; cómodo en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: aproximadamente 0,25-0,3 GB, con margen amplio incluso en GPUs integradas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). También funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer sin problema; incluso en CPU la latencia por comentario de 128 tokens es baja.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` o servidores propios con PyTorch. No se han publicado pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sep-WH/kcelectra-korean-hate-speech | 127,8 M | 128 tokens (entrenamiento) | Clasificación hate speech coreano (3 clases) | CC BY-SA 4.0 | Hugging Face |
| beomi/KcELECTRA-base-v2022 | ~110-130 M (base) | 512 tokens típicos | Modelo base coreano (MLM) | no disponible en la información | Hugging Face |
| kocohub/korean-hate-speech (dataset) | no aplica | no aplica | Dataset etiquetado de hate speech coreano | CC BY-SA 4.0 | GitHub / Hugging Face |

No se dispone de datos de benchmarks comparativos con otros clasificadores de hate speech coreano en la información proporcionada, por lo que la comparación de rendimiento entre modelos no está disponible.

## Limitaciones y advertencias

- El recall de `hate` (0,762) queda por debajo del objetivo del proyecto (0,85); la mayoría de los `hate` no detectados se clasifican como `offensive`.
- El recall de `offensive` es muy bajo (0,339): muchos comentarios ofensivos se etiquetan como `none`, lo que limita su utilidad si se necesita distinguir finamente entre ofensivo y normal.
- El modelo se entrenó solo con comentarios de noticias de entretenimiento coreanas; su rendimiento en otros dominios, plataformas o registros puede degradarse.
- El umbral de decisión (0,44) no se aplica automáticamente con el pipeline de `transformers`; hay que implementar la regla manualmente o los resultados diferirán.
- El autor advierte explícitamente que la precisión no es suficiente para usar el modelo como único criterio de bloqueo automático en producción.
- Riesgo de sesgos derivados del dataset original, cuyas etiquetas de `hate` son amplias y en ocasiones ambiguas incluso para anotadores humanos.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir obras derivadas bajo la misma licencia y a atribuir; conviene revisar implicaciones si se integra en productos propietarios.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí de falsos positivos y negativos en la clasificación.
- No hay soporte multilingüe: solo coreano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sep-WH/kcelectra-korean-hate-speech
- Modelo base: https://huggingface.co/beomi/KcELECTRA-base-v2022
- Dataset de entrenamiento: https://github.com/kocohub/korean-hate-speech
