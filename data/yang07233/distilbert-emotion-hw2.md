# Yang07233/distilbert-emotion-hw2

## Resumen

`Yang07233/distilbert-emotion-hw2` es un modelo de clasificación de texto basado en DistilBERT, desarrollado por el usuario Yang07233 como parte de un trabajo de curso (HW2). Está ajustado para clasificar textos cortos en inglés en seis categorías emocionales: sadness, joy, love, anger, fear y surprise. El modelo resuelve el problema de asignar una única etiqueta emocional a una frase o texto breve en inglés.

El modelo parte de la arquitectura DistilBERT (una versión destilada de BERT, con 66.958.086 parámetros) y se ha fine-tuneado sobre un conjunto de entrenamiento de 16.000 ejemplos emocionales proporcionado en el contexto del curso. Se seleccionó la configuración de 3 épocas, con una precisión de validación de 0,941 y un F1 ponderado de 0,941078, medidos sobre el mismo conjunto de validación usado para comparar hiperparámetros (no son métricas de test held-out).

Es relevante únicamente como ejemplo académico de fine-tuning de un encoder para clasificación emocional. No es un modelo de propósito general, no tiene descargas ni likes en el Hub, y el propio autor advierte que se trata de un experimento de curso y no de una herramienta fiable para evaluar el estado mental de una persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT estandar admite hasta 512 tokens, pero no se especifica en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un DistilBERT, es decir, un transformer encoder obtenido por destilación de conocimiento de BERT, con 6 capas y 66.958.086 parámetros. Sobre esta base se ha añadido una cabeza de clasificación de secuencia para text-classification con 6 etiquetas (sadness, joy, love, anger, fear, surprise). La salida es una única etiqueta por texto corto en inglés.

El fine-tuning se realizó en modo "full" (actualización completa de pesos) sobre un split de entrenamiento de 16.000 ejemplos emocionales proporcionado en el curso. Se seleccionó la configuración `epochs_3` tras comparar hiperparámetros, con semilla 42. La precisión de validación reportada es 0,941000 y el F1 ponderado 0,941078, medidos sobre el mismo conjunto de validación empleado para la selección de hiperparámetros; el autor indica explícitamente que no son métricas de test held-out y que el split de test no se utilizó. No se documentan detalles sobre el dataset de entrenamiento (composición, fuente, proceso de anotación) ni sobre técnicas de regularización o aumento de datos.

## Capacidades

- Clasificación de texto corto en inglés en una de seis emociones: sadness, joy, love, anger, fear y surprise.
- Salida de una única etiqueta por texto (clasificación multiclase de secuencia).
- Inferencia mediante la librería `transformers` y compatible con Text Embeddings Inference y endpoints.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling, function calling ni agentes.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Clasificación de reseñas o comentarios breves en inglés por emoción dominante: el modelo asigna una de las seis etiquetas a cada texto, útil para prototipos de análisis de sentimiento emocional en datos de redes sociales o encuestas abiertas.
- Etiquetado automático de un corpus académico de emociones: al estar entrenado sobre un split de 16.000 ejemplos, puede usarse para pre-anotar textos cortos en inglés y acelerar la revisión manual en proyectos de investigación.
- Filtrado de mensajes en un foro o chat en inglés: permite marcar mensajes con carga emocional negativa (anger, fear, sadness) para su revisión por moderadores, siempre como señal preliminar y no como decisión final.
- Análisis exploratorio de conversaciones de atención al cliente en inglés: clasificar turnos individuales por emoción para agregar estadísticas por sesión o por agente.
- Componente de un pipeline de NLP educativo: sirve como ejemplo reproducible de fine-tuning de DistilBERT para clasificación de secuencias, con métricas de validación documentadas.
- Detección de emociones en titulares o textos muy breves en inglés: la arquitectura encoder es rápida en inferencia y adecuada para volúmenes altos de textos cortos, aunque con las cautelas de fiabilidad indicadas por el autor.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles en la información proporcionada son las métricas de validación reportadas por el autor:

| Metrica | Valor | Conjunto |
|---|---|---|
| Validation accuracy | 0,941000 | Validacion (usado tambien para seleccion de hiperparametros) |
| Weighted F1 | 0,941078 | Validacion (usado tambien para seleccion de hiperparametros) |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) ni métricas sobre un split de test held-out en la información disponible. El autor advierte que las métricas de validación no deben interpretarse como rendimiento en test.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos (66,96 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB para lotes pequeños.
- VRAM estimada en fp16: aproximadamente 0,13 GB para pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (PyTorch), Text Embeddings Inference (etiqueta `text-embeddings-inference` presente en el Hub) y endpoints compatibles. No se documenta soporte explícito de llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia en GPU es del orden de milisegundos por texto corto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yang07233/distilbert-emotion-hw2 | 66.958.086 | no disponible | Clasificacion emocional (6 clases, en) | no disponible | Hugging Face, 0 descargas |
| DistilBERT base (distilbert-base-uncased) | 66 M aprox. | 512 tokens (estandar) | Modelo base, sin cabeza de clasificacion emocional | Apache 2.0 (segun el modelo original de Hugging Face) | Hugging Face, ampliamente usado |
| Modelos de clasificacion emocional de la familia `j-hartmann/emotion-english-distilroberta-base` | no disponible en esta ficha | no disponible | Clasificacion emocional (7 clases, en) | no disponible en esta ficha | Hugging Face, popular |

La comparativa se limita a referencias generales de la categoría; no se dispone de datos verificados en la información proporcionada para comparar métricas de rendimiento entre estos modelos. El modelo de esta ficha es un experimento de curso con 0 descargas y 0 likes, sin licencia declarada, por lo que su disponibilidad y soporte son muy limitados frente a alternativas establecidas.

## Limitaciones y advertencias

- El propio autor advierte que el modelo puede fallar en lenguaje ambiguo, negación y sarcasmo.
- Es un experimento de curso, no una evaluación fiable del estado mental de una persona; no debe usarse con fines clínicos, de salud mental ni de diagnóstico.
- Las métricas reportadas (accuracy 0,941 y F1 ponderado 0,941078) son de validación y se usaron para seleccionar hiperparámetros; no son métricas de test held-out, por lo que probablemente estén optimistas.
- Solo soporta inglés; no se ha evaluado en otros idiomas.
- No se declara licencia, lo que impide conocer las restricciones de uso comercial y de redistribución.
- No hay información sobre el dataset de entrenamiento (fuente, composición, posibles sesgos), por lo que no se pueden evaluar sesgos conocidos.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de etiquetas incorrectas en textos ambiguos o fuera de distribución.
- Longitud máxima de contexto no documentada en la model card; los textos deben ser cortos según la descripción del autor.
- Sin descargas ni likes en el Hub, no hay evidencia de uso en producción ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yang07233/distilbert-emotion-hw2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
