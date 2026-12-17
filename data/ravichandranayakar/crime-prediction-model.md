# RavichandraNayakar/crime-prediction-model

## Resumen

Crime Prediction Model es un modelo de clasificación de texto multietiqueta y multitarea desarrollado por Ravichandra Nayakar, orientado al análisis de textos legales y descripciones de incidentes delictivos. Se construye sobre un backbone InLegalBERT afinado con dos cabezas de predicción: una para clasificación multietiqueta en 20 categorías de delito y otra para clasificación multiclase en 7 categorías de severidad.

El modelo resuelve el problema de categorizar automáticamente descripciones textuales de incidentes según el tipo de delito y su gravedad asociada, lo que resulta relevante para sistemas experimentales de información legal y análisis de incidentes. Su interés radica en la combinación de un encoder especializado en dominio legal (InLegalBERT) con un enfoque multitarea que aprovecha señales compartidas entre tipo de delito y severidad.

El repositorio ocupa 1,3 GB y contiene el checkpoint `fold_5_best.pt`, scripts de inferencia y configuración de umbrales por clase. El modelo está pensado exclusivamente para investigación y análisis experimental, no para conclusiones legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InLegalBERT con dos cabezas de predicción (multitarea) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoint PyTorch (`fold_5_best.pt`) |
| Framework | PyTorch / transformers |
| Categorias de delito | 20 (multietiqueta, sigmoid independiente con umbrales por clase) |
| Categorias de severidad | 7 (multiclase, softmax) |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El modelo emplea un encoder InLegalBERT (variante de BERT preentrenada en corpus legales) como backbone, al que se añaden dos cabezas de clasificación independientes. La cabeza de delito produce 20 salidas con activación sigmoide independiente y umbrales específicos por clase (definidos en `thresholds.json`), permitiendo que una misma entrada active múltiples categorías. La cabeza de severidad produce 7 salidas con activación softmax, seleccionando la categoría con mayor probabilidad.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste con datos anotados por humanos. El checkpoint se denomina `fold_5_best.pt`, lo que sugiere un proceso de validación cruzada por folds, aunque no se detalla el esquema de entrenamiento. El repositorio incluye utilidades como `build_labels.py` para el mapeo de etiquetas y archivos de configuración (`baro_ai_label_config.json`, `baro_ai_severity_config.json`) que definen los índices de categorías.

## Capacidades

- Clasificación multietiqueta de texto en 20 categorías de delito (homicidio, fraude, agresión, delito sexual, robo, secuestro, terrorismo, ciberdelito, crimen organizado, entre otras).
- Clasificación multiclase de severidad en 7 categorías (unknown, simple, grievous, fatal, psychological, property_damage, financial).
- Salida estructurada con puntuaciones de probabilidad para todas las categorías de delito y para la severidad predicha.
- Procesamiento de texto en inglés exclusivamente.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación en clasificación de textos legales: el modelo permite categorizar descripciones de incidentes en 20 tipos de delito para estudios académicos sobre NLP legal, aprovechando el backbone InLegalBERT especializado en dominio jurídico.
- Categorización experimental de descripciones de incidentes: en prototipos de sistemas de información, el modelo puede etiquetar automáticamente informes textuales según tipo de delito y severidad para facilitar su indexación y recuperación.
- Análisis exploratorio de severidad: la cabeza de severidad permite agrupar incidentes en categorías de gravedad (simple, grievous, fatal, etc.) para estudios estadísticos preliminares sobre corpus de textos legales.
- Desarrollo de sistemas NLP de información legal: sirve como componente de clasificación en pipelines experimentales que requieren etiquetado previo de textos antes de otras tareas de análisis.
- Investigación en multi-label learning: el modelo ilustra un enfoque multitarea con umbrales por clase, útil como referencia metodológica para experimentos de clasificación multietiqueta en dominios legales.
- Evaluación de técnicas de umbralización: los archivos `thresholds.json` y la salida de puntuaciones permiten estudiar el impacto de distintos umbrales en la precisión y el recall por categoría en contextos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,3 GB, lo que sugiere que el modelo puede cargarse en GPUs con al menos 2-4 GB de VRAM en precisión completa, aunque no se confirma.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, es probable que funcione en GPUs consumer como RTX 3060, RTX 4070 o superiores, pero no hay datos confirmados.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio, pero no confirmado.
- Opciones de despliegue: el repositorio incluye `handler.py` (handler de inferencia personalizado) e `inference.py`, compatibles con el ecosistema transformers y endpoints compatibles. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es un fine-tuning de InLegalBERT para clasificación multitarea de delitos, y no se han identificado alternativas directas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crime Prediction Model (InLegalBERT multitarea) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las predicciones dependen de la calidad, completitud e idioma del texto de entrada; textos ambiguos o incompletos pueden producir clasificaciones incorrectas.
- El modelo puede generar clasificaciones incorrectas, incompletas o engañosas.
- Las puntuaciones de clasificación no están garantizadas como probabilidades calibradas.
- El modelo puede no generalizar igual de bien entre jurisdicciones, sistemas legales o estilos de redacción.
- Las categorías de severidad son definidas por el modelo y no deben interpretarse como determinaciones legales autoritativas.
- El modelo no sustituye a profesionales legales, investigadores ni decisiones judiciales.
- No debe usarse como única base para acusaciones penales, determinaciones de culpabilidad, arrestos, detenciones, sentencias ni decisiones que afecten a derechos fundamentales.
- Se requiere revisión humana y verificación independiente antes de actuar sobre cualquier predicción.
- Aunque la licencia es Apache-2.0 (permite uso comercial), el autor restringe explícitamente el uso a investigación y aplicaciones experimentales, y desaconseja usos legales o de aplicación de la ley sin supervisión humana.
- Solo soporta inglés; no hay soporte multilingüe documentado.

## Enlaces

- Hugging Face: https://huggingface.co/RavichandraNayakar/crime-prediction-model
- GitHub del autor: https://github.com/Ravichandranayakar
- Perfil de Hugging Face del autor: https://huggingface.co/RavichandraNayakar
