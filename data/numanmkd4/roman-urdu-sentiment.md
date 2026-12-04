# numanmkd4/roman-urdu-sentiment

## Resumen

Jazbaat es un modelo de clasificación de sentimiento especializado en roman urdu (urdu escrito con alfabeto latino), desarrollado por el usuario numanmkd4 y publicado en Hugging Face. Se trata de un fine-tuning de `distilbert-base-multilingual-cased` que clasifica comentarios en tres categorías: negativo, neutro y positivo. El modelo aborda un nicho poco cubierto por los grandes modelos multilingües: el análisis de opiniones en un registro lingüístico informal, con ortografía muy variable y escasos recursos anotados.

Con 135.326.979 parámetros y un tamaño de repositorio de 0,5 GB, es un modelo compacto pensado para inferencia ligera. Su contexto máximo de trabajo es de 128 tokens, suficiente para comentarios cortos de redes sociales o reseñas breves. La licencia Apache 2.0 facilita su integración comercial sin restricciones adicionales.

Es relevante ahora porque demuestra que un DistilBERT multilingüe ajustado con un dataset modesto (17.898 filas) puede superar ampliamente una línea base trivial (78,27 % de accuracy frente a 38,5 % de predecir siempre neutro), y porque ofrece una alternativa práctica y de bajo coste para monitorización de opiniones en comunidades de habla urdu que usan transliteración latina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 135.326.979 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ur (roman urdu, urdu en alfabeto latino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un `DistilBertForSequenceClassification` de 6 capas de encoder, inicializado desde `distilbert-base-multilingual-cased` y con una cabeza de clasificación de 3 etiquetas. DistilBERT reduce el número de capas de BERT-base a la mitad y conserva aproximadamente el 97 % del rendimiento del modelo original según sus autores, lo que se traduce en menor latencia y menor huella de memoria.

El ajuste fino se realizó sobre el dataset `Aimlab/Sentiment-Analysis-Roman-Urdu`, con 17.898 filas tras eliminar una etiqueta vacía. Se aplicó un split estratificado 80/20 con `random_state=42`, longitud máxima de 128 tokens, 3 épocas, batch size 16 y learning rate 2e-5, usando el `Trainer` de Hugging Face sobre una GPU Kaggle T4. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa; es un fine-tuning supervisado estándar de clasificación.

## Capacidades

- Clasificación de sentimiento en tres clases (Negative, Neutral, Positive) sobre texto en roman urdu.
- Procesamiento de comentarios cortos, propios de redes sociales, foros y reseñas.
- Manejo de texto con ortografía variable gracias al tokenizador multilingüe con casing.
- Inferencia rápida en CPU y GPU de gama baja por su tamaño reducido.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el ajuste fino está orientado exclusivamente al roman urdu.

## Casos de uso

- Monitorización de opiniones en redes sociales: el modelo puede clasificar en tiempo real comentarios en roman urdu de plataformas como Facebook o X, agregando el sentimiento por publicación o campaña; su tamaño permite desplegarlo en contenedores pequeños con throughput alto.
- Análisis de reseñas de productos: tiendas online con clientela paquistaní pueden etiquetar automáticamente reseñas breves y priorizar las negativas para atención al cliente.
- Moderación de comunidades: foros y grupos de Discord o Telegram pueden usar el modelo para detectar comentarios negativos y activar revisiones humanas, con la advertencia de que aproximadamente 1 de cada 5 predicciones falla.
- Investigación en PLN de bajo recurso: sirve como línea base reproducible para experimentos sobre roman urdu, con métricas publicadas y dataset de origen identificado.
- Enrutamiento de tickets de soporte: clasificar la tonalidad de las consultas entrantes para derivarlas a equipos de retención o satisfacción según el sentimiento detectado.
- Análisis de campañas de marketing: medir la reacción del público ante lanzamientos o anuncios segmentando comentarios por polaridad, siempre con supervisión humana dada la tasa de error del modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 3.580 comentarios de test reservados:

| Metrica | Valor |
|---|---|
| Accuracy | 78,27 % |
| Baseline (siempre Neutral) | 38,5 % |

| Etiqueta | Precision | Recall | F1 |
|---|---|---|---|
| Negative | 0,74 | 0,68 | 0,71 |
| Neutral | 0,85 | 0,89 | 0,87 |
| Positive | 0,74 | 0,75 | 0,74 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,55 GB (135 M de parámetros × 4 bytes) más overhead de activaciones.
- VRAM estimada en fp16: aproximadamente 0,28 GB, holgadamente dentro de cualquier GPU consumer.
- Cabe en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) y también en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` con PyTorch, `optimum` para exportación a ONNX, `TorchServe`, `FastAPI` con batching, o `text-embeddings-inference` adaptado a clasificación.
- Latencia estimada: del orden de milisegundos por muestra en GPU moderna y decenas de milisegundos en CPU; no se han publicado cifras oficiales de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| numanmkd4/roman-urdu-sentiment | 135 M | 128 tokens | Clasificación de sentimiento en roman urdu | Apache 2.0 | Hugging Face |
| distilbert-base-multilingual-cased (base) | 135 M | 512 tokens | Representaciones multilingües genéricas | Apache 2.0 | Hugging Face |
| bert-base-multilingual-cased | 178 M | 512 tokens | Representaciones multilingües genéricas | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros clasificadores específicos de roman urdu en la informacion disponible. Frente al modelo base, este fine-tuning gana especialización en la tarea pero reduce la longitud de contexto efectiva a 128 tokens por decisión de entrenamiento.

## Limitaciones y advertencias

- Alrededor de 1 de cada 5 predicciones es incorrecta; los comentarios negativos son los que más se escapan (recall 0,68).
- La ortografía variable del roman urdu y los textos cortos o sarcásticos degradan el rendimiento.
- Las etiquetas del dataset de origen son ruidosas, lo que limita el techo de precisión alcanzable.
- El modelo no es adecuado para decisiones de alto impacto (crédito, salud, moderación automatizada sin revisión humana).
- Licencia Apache 2.0 permite uso comercial, pero el dataset de entrenamiento tiene su propia licencia que debe verificarse en su página.
- Contexto limitado a 128 tokens: comentarios largos se truncan y pueden perder información relevante.
- Solo cubre roman urdu; no debe esperarse buen rendimiento en urdu nativo en escritura árabe ni en otros idiomas.
- Riesgo de sesgo heredado del corpus de entrenamiento, sin auditoría documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/numanmkd4/roman-urdu-sentiment
- Dataset de entrenamiento: https://huggingface.co/datasets/Aimlab/Sentiment-Analysis-Roman-Urdu
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
