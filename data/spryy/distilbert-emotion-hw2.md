# spryy/distilbert-emotion-hw2

## Resumen

`distilbert-emotion-hw2` es un modelo de clasificación de emociones en inglés, desarrollado por el usuario `spryy` como trabajo académico (HW2), obtenido mediante fine-tuning de `distilbert-base-uncased` sobre la tarea de clasificación de emociones en seis clases (`sadness`, `joy`, `love`, `anger`, `fear`, `surprise`). Se trata de un modelo encoder-only compacto orientado a clasificación de texto, no a generación, con 66,9 millones de parámetros y un repositorio de 0,3 GB.

El problema que resuelve es el etiquetado automático de emociones en textos cortos en inglés, una tarea habitual en análisis de opiniones, moderación de contenido y estudios de experiencia de usuario. Es relevante porque, pese a su tamaño reducido y a su entrenamiento académico, alcanza un 92,4 % de exactitud y un F1 macro de 0,8732 en el conjunto de test, lo que lo hace utilizable en entornos con recursos limitados o como componente de pipelines de análisis de sentimiento más amplios.

El modelo se distribuye en formato `safetensors` con licencia Apache 2.0, está soportado por `transformers` y por `text-embeddings-inference`, y expone una interfaz de clasificación estándar compatible con `pipeline` de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder-only, 6 capas, destilado de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (estandar de DistilBERT; no especificado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 segun el checkpoint) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Numero de clases | 6 (sadness, joy, love, anger, fear, surprise) |
| Modelo base | distilbert-base-uncased |
| Libreria | transformers |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `distilbert-base-uncased`, un transformer encoder-only de 6 capas obtenido por destilación de conocimiento de BERT-base. Se añade una cabeza de clasificación de secuencias con 6 salidas, correspondientes a las etiquetas `0: sadness`, `1: joy`, `2: love`, `3: anger`, `4: fear`, `5: surprise`.

El entrenamiento se realizó sobre el dataset `emotion` (16.000 ejemplos de entrenamiento, 2.000 de validación y 2.000 de test) con la configuración: learning rate `2e-5`, 4 épocas, batch size 8, weight decay 0,01 y semilla 42. El split de test no se utilizó para seleccionar hiperparámetros, lo que da validez a las métricas reportadas. No se documentan técnicas de RLHF, DPO ni innovaciones arquitectónicas adicionales; es un fine-tuning supervisado clásico de clasificación.

## Capacidades

- Clasificación de emociones en inglés en seis categorías: tristeza, alegría, amor, ira, miedo y sorpresa.
- Salida de probabilidades por clase mediante `top_k=None` en el pipeline, lo que permite umbrales personalizados y análisis de confianza.
- Procesamiento de textos cortos (frases, reseñas, titulares, mensajes), con ventana estándar de 512 tokens.
- Integración directa con `transformers` (`AutoTokenizer`, `AutoModelForSequenceClassification`) y con `text-embeddings-inference`.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente.
- No soporta visión, audio ni multimodalidad.
- Capacidad multilingüe: limitada al inglés (modelo base `uncased` en inglés).

## Casos de uso

- Análisis de sentimiento y emoción en reseñas de producto: el modelo clasifica cada reseña en una de las seis emociones, permitiendo agregar distribuciones emocionales por producto o categoría con un coste de inferencia muy bajo (66,9 M de parámetros).
- Moderación de contenido en foros y redes: detección de mensajes con carga de ira o miedo para priorizar revisiones humanas, aprovechando la salida de probabilidades por clase.
- Monitorización de experiencia de usuario en encuestas abiertas: clasificación automática de respuestas de texto libre en encuestas NPS o CSAT para segmentar por emoción dominante.
- Investigación en psicología computacional o análisis de discurso: etiquetado masivo de corpus en inglés con un modelo ligero y reproducible (semilla fija, hiperparámetros documentados).
- Enrutamiento de tickets de soporte: clasificar el tono emocional de un ticket entrante para asignarlo a un equipo o prioridad según la emoción detectada (por ejemplo, ira o miedo a prioridad alta).
- Componente de un pipeline de análisis de opiniones más amplio: usar la emoción como feature adicional junto a sentimiento, temas o entidades extraídas por otros modelos.
- Filtrado previo en datasets de entrenamiento: detectar y etiquetar emociones en corpus de texto para construir conjuntos de datos balanceados por emoción.

## Benchmarks y rendimiento

| Split | Accuracy | Weighted F1 | Macro F1 |
|---|---:|---:|---:|
| Validation | 0,9460 | 0,9459 | 0,9242 |
| Test | 0,9240 | 0,9237 | 0,8732 |

Los datos proceden de la model card del autor. No se proporcionan resultados comparativos con otros modelos en la información disponible. La diferencia entre F1 ponderado (0,9237) y F1 macro (0,8732) en test indica un rendimiento claramente inferior en las clases minoritarias, en particular `surprise`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 para los pesos; en la práctica, menos de 1 GB de VRAM total incluyendo activaciones y buffers para lotes pequeños.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU con latencias de milisegundos por frase.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline), `text-embeddings-inference` (soportado según los tags), exportación a ONNX o cuantización a int8 mediante `optimum` si se requiere menor huella.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera inferencia en el orden de milisegundos por ejemplo en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `spryy/distilbert-emotion-hw2` | 66,9 M | 512 tokens | Clasificacion de emociones (6 clases, en) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` (base sin fine-tuning) | 66,9 M | 512 tokens | Representaciones generales; requiere cabeza | Apache 2.0 | Hugging Face |
| `j-hartmann/emotion-english-distilroberta-base` | ~82 M | 512 tokens | Clasificacion de emociones (7 clases, en) | MIT | Hugging Face |
| `bhadresh-savani/distilbert-base-uncased-emotion` | 66,9 M | 512 tokens | Clasificacion de emociones (6 clases, en) | Apache 2.0 | Hugging Face |

Nota: los datos de los modelos comparables son de referencia general y no se han verificado en la información proporcionada; se incluyen para contextualizar la categoría. El modelo de `j-hartmann` emplea RoBERTa destilado y siete clases (incluye `neutral`), mientras que este checkpoint usa seis clases sobre DistilBERT.

## Limitaciones y advertencias

- Rendimiento desigual entre clases: el F1 macro en test (0,8732) es notablemente inferior al ponderado (0,9237), con debilidad documentada en `surprise` y en clases poco frecuentes.
- Errores documentados en textos sarcásticos, con negación o dependientes del contexto; la clasificación de emociones en frases ambiguas es poco fiable.
- Solo inglés: no debe usarse con textos en castellano u otros idiomas sin reentrenamiento.
- Ventana de contexto estándar de 512 tokens; textos más largos se truncan, lo que puede perder la emoción dominante en documentos extensos.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de etiquetas erróneas con alta confianza en casos ambiguos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el modelo se distribuye "tal cual".
- Modelo académico (HW2) con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de validación en producción ni mantenimiento continuado.
- No se documentan sesgos específicos del dataset `emotion`, pero al ser un dataset académico en inglés conviene auditar el comportamiento en dominios distintos (redes sociales, texto técnico).

## Enlaces

- Hugging Face: https://huggingface.co/spryy/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset `emotion` (referenciado en la model card): no disponible como enlace directo en la información proporcionada.
