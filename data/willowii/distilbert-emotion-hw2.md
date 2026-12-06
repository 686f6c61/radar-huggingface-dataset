# willowii/distilbert-emotion-hw2

## Resumen

distilbert-emotion-hw2 es un modelo de clasificación de texto publicado en Hugging Face por el usuario willowii bajo licencia Apache 2.0. Se trata de un fine-tuning de DistilBERT, la variante destilada de BERT desarrollada originalmente por Hugging Face, orientada presumiblemente a la detección de emociones en texto, a juzgar por el sufijo "emotion" de su identificador. El repositorio contiene únicamente pesos en formato safetensors y una model card mínima que no aporta información sobre el conjunto de entrenamiento, el etiquetado ni los resultados obtenidos.

El modelo cuenta con 66.958.086 parámetros, lo que coincide con la configuración estándar de DistilBERT (6 capas, 12 cabezas de atención, dimensión oculta 768) más una cabeza de clasificación. Con un tamaño de repositorio de 0,3 GB, está pensado para inferencia ligera en CPU o GPU de consumo, no para generación de texto ni tareas generativas.

Su relevancia actual es limitada: se trata de un experimento académico o de un trabajo de curso (el sufijo "hw2" sugiere "homework 2") sin descargas ni interacciones registradas. Resulta útil como ejemplo de fine-tuning de bajo coste para clasificación de emociones, pero no debe considerarse un modelo listo para producción sin una evaluación independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT estándar admite 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización dinámica posible vía PyTorch/ONNX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT, un transformer encoder de 6 capas obtenido mediante destilación de conocimiento de BERT-base. DistilBERT reduce el número de capas a la mitad y conserva aproximadamente el 97 % del rendimiento de BERT en tareas de comprensión del lenguaje, con una velocidad de inferencia notablemente superior. Sobre esta base se ha añadido una cabeza de clasificación, presumiblemente con un número de etiquetas relacionado con categorías emocionales, aunque la model card no especifica cuántas ni cuáles.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del corpus, el proceso de anotación ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO. Tampoco se documentan hiperparámetros, epochs, métricas de validación ni innovaciones técnicas adicionales. La única información verificable es el recuento de parámetros y el formato de pesos.

## Capacidades

- Clasificación de texto: el modelo está diseñado para asignar una etiqueta categórica a una secuencia de entrada, presumiblemente una emoción.
- Detección de emociones: el nombre del modelo sugiere esta tarea específica, aunque no se documentan las etiquetas exactas.
- Inferencia ligera: con 67 M de parámetros, puede ejecutarse en CPU con latencias bajas para textos cortos.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No se documentan capacidades multilingües; el vocabulario heredado de DistilBERT es mayoritariamente inglés.
- No dispone de modo thinking, visión, audio ni capacidades de agente.

## Casos de uso

- Análisis de sentimiento y emociones en reseñas: clasificar opiniones de usuarios en categorías emocionales para agregar métricas de satisfacción, aprovechando el bajo coste computacional del modelo.
- Moderación de comentarios: detectar tono emocional negativo o agresivo en foros y secciones de comentarios, con un filtro previo rápido antes de modelos más grandes.
- Investigación académica en NLP: servir como línea base de clasificación de emociones para comparar con modelos mayores o con arquitecturas más recientes.
- Enriquecimiento de datasets: etiquetar automáticamente grandes volúmenes de texto con categorías emocionales para su posterior análisis estadístico.
- Clasificación en dispositivos con recursos limitados: al caber en CPU y ocupar menos de 300 MB, puede desplegarse en entornos edge o en contenedores pequeños.
- Prototipado rápido de pipelines de clasificación: integrarse en un flujo de Hugging Face Transformers para validar una idea de producto antes de invertir en un modelo mayor.
- Filtrado previo en sistemas de atención al cliente: priorizar tickets según la emoción detectada en el primer mensaje del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 270 MB de pesos, más activaciones; en la práctica cabe en cualquier GPU con 1 GB o más.
- VRAM estimada en FP16: alrededor de 135 MB de pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) es sobradamente suficiente.
- Cabe en GPU de consumo: sí, en todas las GPU modernas e incluso en iGPU.
- Opciones de despliegue: Hugging Face Transformers (PyTorch), ONNX Runtime, TorchScript, FastAPI con transformers pipeline. No se han publicado pesos GGUF, por lo que llama.cpp y Ollama no están soportados de forma nativa.
- Latencia y throughput estimados: no disponibles; para un modelo de 67 M de parámetros en CPU se esperan decenas de milisegundos por secuencia corta, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| willowii/distilbert-emotion-hw2 | 66,9 M | no disponible | Clasificación de emociones | Apache 2.0 | Hugging Face |
| distilbert-base-uncased (Hugging Face) | 66,9 M | 512 tokens | Modelo base preentrenado | Apache 2.0 | Hugging Face |
| bhadresh-savani/distilbert-base-uncased-emotion | 66,9 M | 512 tokens | Clasificación de emociones (6 clases) | Apache 2.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | 82,1 M | 512 tokens | Clasificación de emociones (7 clases) | MIT | Hugging Face |

La comparación con alternativas consolidadas es desfavorable en términos de documentación y validación: los modelos de bhadresh-savani y j-hartmann incluyen métricas publicadas y etiquetas definidas, mientras que este repositorio no aporta ninguna de las dos cosas.

## Limitaciones y advertencias

- Ausencia total de documentación: no se especifican etiquetas, dataset, métricas ni proceso de entrenamiento, lo que impide evaluar su calidad.
- Riesgo elevado de sesgos: al desconocerse el corpus de entrenamiento, no puede descartarse un sesgo de dominio, de género o cultural en las predicciones.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas sin calibración conocida.
- Limitación de idioma: el vocabulario de DistilBERT está centrado en inglés; el rendimiento en castellano es presumiblemente bajo y no está medido.
- Limitación de contexto: DistilBERT estándar admite 512 tokens; textos más largos requerirán truncamiento, con pérdida de información.
- Licencia Apache 2.0: permite uso comercial, pero al no haber evaluación publicada, el usuario asume todo el riesgo de calidad.
- Sin descargas ni validación comunitaria: no hay evidencia de uso en producción ni de revisión por terceros.
- No apto para producción sin una evaluación previa sobre un conjunto de validación propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willowii/distilbert-emotion-hw2
- DistilBERT (paper original): https://arxiv.org/abs/1910.01108
- Documentación de DistilBERT en Hugging Face: https://huggingface.co/docs/transformers/model_doc/distilbert
- Modelo base distilbert-base-uncased: https://huggingface.co/distilbert-base-uncased
