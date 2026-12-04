# Zapl1n/distilbert-emotion-hw2

## Resumen

distilbert-emotion-hw2 es un modelo de clasificación de texto en inglés especializado en reconocimiento de emociones en textos cortos, con seis categorías posibles: tristeza, alegría, amor, ira, miedo y sorpresa. Lo desarrolla el usuario Zapl1n como proyecto de curso para la asignatura Fundamentos de Inteligencia Artificial (asignación 2), y parte del modelo base distilbert-base-uncased, una versión destilada de BERT con 66,96 millones de parámetros.

El modelo resuelve una tarea concreta y acotada: asignar una etiqueta emocional a una frase corta en inglés. No es un modelo generativo ni un asistente conversacional, sino un clasificador de secuencia que devuelve una distribución de probabilidad sobre las seis clases. Su relevancia es práctica para tareas de análisis de sentimiento fino, moderación de contenido o enriquecimiento de datos textuales donde se necesita inferencia rápida y ligera.

Con un tamaño de repositorio de 0,3 GB y pesos en safetensors, está pensado para ejecutarse en hardware modesto, incluida una GPU de consumo. La licencia MIT facilita su uso comercial, aunque el alcance limitado a inglés y a textos cortos condiciona su aplicabilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parámetros totales | 66.958.086 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de distilbert-base-uncased, típicamente 512 tokens; no confirmado en la información) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión completa; cuantización no documentada) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en distilbert-base-uncased, un transformer encoder de 6 capas y 66,96 millones de parámetros obtenido por destilación de BERT. Sobre esa base se añade una cabeza de clasificación para seis clases. El ajuste fino se realizó sobre el dataset dair-ai/emotion (CARER), con 16.000 ejemplos de entrenamiento, 2.000 de validación y 2.000 de test, todos en inglés y de texto corto.

La configuración de entrenamiento documentada es: learning rate 5e-5, 2 épocas, batch size 16, weight decay 0,01 y semilla 42. El entorno empleado fue Python 3.13, PyTorch 2.7.1 con CUDA 12.8 y Transformers 4.46.3, sobre una NVIDIA GeForce RTX 5060 Laptop GPU. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, ya que no es un modelo generativo. El autor señala que el ajuste fino completo es clave para separar clases solapadas como love/joy y fear/surprise, frente a un baseline con características congeladas que solo alcanza 0,633 de precisión en validación.

## Capacidades

- Clasificación de emociones en texto corto en inglés con seis etiquetas: sadness, joy, love, anger, fear y surprise.
- Devuelve una puntuación de confianza por predicción mediante la pipeline de text-classification de Transformers.
- Inferencia ligera y rápida gracias al tamaño reducido del modelo (66,96 M de parámetros).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No incorpora modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Análisis de sentimiento fino en reseñas y comentarios: clasificar opiniones de usuarios en seis emociones permite segmentar la respuesta de atención al cliente según el tono emocional detectado.
- Moderación de contenido en foros y redes: detectar ira o miedo en mensajes cortos para priorizar revisiones humanas o activar protocolos de escalado.
- Enriquecimiento de datasets de texto: etiquetar automáticamente grandes volúmenes de frases cortas en inglés para entrenar modelos posteriores o construir paneles analíticos.
- Monitorización de opinión en encuestas abiertas: procesar respuestas breves y agregar la distribución emocional por segmento de usuarios.
- Investigación en psicolingüística y análisis del discurso: clasificar corpus de frases cortas con una etiqueta emocional estandarizada y reproducible (semilla 42, hiperparámetros documentados).
- Preprocesado en pipelines de NLP más amplios: usar la emoción detectada como característica adicional en sistemas de recomendación, chatbots o análisis de conversaciones.
- Prototipado rápido en entornos con recursos limitados: al caber en GPU de consumo y con licencia MIT, sirve para validar ideas de producto sin infraestructura dedicada.

## Benchmarks y rendimiento

| Split | Accuracy | Weighted F1 | Macro F1 |
|---|---|---|---|
| Validación | 0,9425 | 0,9426 | 0,9181 |
| Test | 0,9325 | 0,9326 | no disponible |

Referencias del autor: un baseline con características congeladas ([CLS] + regresión logística) alcanza 0,633 de precisión en validación, y un DummyClassifier de clase mayoritaria, 0,352. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (66,96 M de parámetros); en la práctica, unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor entrenó en una NVIDIA GeForce RTX 5060 Laptop. Funciona igualmente en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: pipeline de Transformers, TorchServe, FastAPI con PyTorch, ONNX Runtime; llama.cpp y Ollama no aplican de forma nativa a este clasificador.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-emotion-hw2 | 66,96 M | no disponible | Clasificación de emociones (6 clases, inglés) | MIT | Hugging Face |
| distilbert-base-uncased | 66,96 M | 512 tokens | Modelo base (no ajustado) | Apache 2.0 | Hugging Face |
| BERT-base-uncased | 110 M | 512 tokens | Modelo base (no ajustado) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros clasificadores de emociones en la información proporcionada.

## Limitaciones y advertencias

- Solo procesa inglés; el rendimiento en otros idiomas no está evaluado.
- Entrenado con textos cortos del dataset CARER; puede degradarse en textos largos o de dominio muy distinto.
- Riesgo de confusión entre clases solapadas (love/joy, fear/surprise), como reconoce el propio autor.
- No es un modelo generativo: no puede explicar sus predicciones ni mantener conversaciones.
- Proyecto de curso con solo 26 descargas y sin validación externa; no hay garantías de robustez en producción.
- Riesgo de sesgos heredados del dataset CARER y del corpus de distilbert-base-uncased (por ejemplo, sesgos de género o culturales en la anotación emocional).
- Posible alucinación no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en entradas ambiguas.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del dataset de origen (dair-ai/emotion) y del modelo base.
- No hay información sobre calibración de probabilidades ni sobre rendimiento fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zapl1n/distilbert-emotion-hw2
- Dataset dair-ai/emotion: https://huggingface.co/datasets/dair-ai/emotion
- Modelo base distilbert-base-uncased: https://huggingface.co/distilbert-base-uncased
- Documentación de Transformers (pipeline text-classification): https://huggingface.co/docs/transformers/main/en/main_classes/pipelines#transformers.TextClassificationPipeline
