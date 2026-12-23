# saadbinrauf/xlm-roberta-roman-urdu-sentiment

## Resumen

`saadbinrauf/xlm-roberta-roman-urdu-sentiment` es un modelo de clasificación de sentimiento en tres clases (`negative`, `neutral`, `positive`) obtenido mediante fine-tuning de `FacebookAI/xlm-roberta-base` sobre texto code-mixed en roman urdu e inglés. Lo publica el usuario `saadbinrauf` en Hugging Face y está pensado como plantilla de desarrollo para tareas de análisis de sentimiento en registros informales de Pakistán, donde se mezclan urdu escrito en alfabeto latino con inglés.

El propio autor lo etiqueta como versión v0 no apta para producción: se entrenó con un corpus sintético de 450 ejemplos (360 de entrenamiento, 45 de validación y 45 de prueba) ante la imposibilidad de resolver los ficheros de texto de los repositorios públicos habituales. Como consecuencia, la cabeza de clasificación ha colapsado y predice `positive` de forma sistemática sobre frases reales no vistas.

Su relevancia es, por tanto, metodológica más que de rendimiento: documenta de forma explícita un fallo conocido (sobreajuste con métricas perfectas en test sintético y colapso en distribución real) y señala el conjunto de datos que debería usarse para reentrenar. Con 278.045.955 parámetros y un tamaño de repositorio de 1,1 GB, el modelo es un encoder transformer estándar, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación de secuencia de 3 clases |
| Parametros totales | 278.045.955 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base XLM-RoBERTa admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ur, en (roman urdu code-mixed) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | FacebookAI/xlm-roberta-base |
| Etiquetas de salida | negative, neutral, positive |
| Tamano del repositorio | 1,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder transformer preentrenado con enmascarado de tokens sobre corpus multilingües, al que se le añade una cabeza de clasificación de secuencia con tres salidas. El fine-tuning se realizó sobre un corpus sintético de 450 ejemplos etiquetados, dividido en 360 de entrenamiento, 45 de validación y 45 de prueba, con texto code-mixed de roman urdu e inglés.

No se documenta en la información disponible el número de épocas, la tasa de aprendizaje, la función de pérdida, el uso de regularización ni si hubo aumento de datos. Tampoco se indica que se aplicara RLHF, DPO o técnicas de calibración. El autor advierte explícitamente que el volumen de datos es insuficiente y que la cabeza ha colapsado hacia la clase `positive`, lo que constituye el principal caveat técnico del artefacto.

## Capacidades

- Clasificación de sentimiento en tres clases (`negative`, `neutral`, `positive`) sobre texto en roman urdu, inglés y mezcla de ambos.
- Procesamiento de texto code-mixed, es decir, frases que alternan urdu transliterado al alfabeto latino con palabras inglesas.
- Clasificación de secuencia de una sola pasada (no generativa): devuelve etiquetas y puntuaciones, no texto.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión ni audio.
- Capacidad multilingüe limitada a los idiomas declarados (`ur`, `en`); no hay evidencia de buen rendimiento en otros idiomas pese al preentrenamiento multilingüe del base.

## Casos de uso

- Plantilla de desarrollo para pipelines de análisis de sentimiento en roman urdu: sirve como punto de partida reproducible para validar la infraestructura de entrenamiento (carga del base, tokenización, cabeza de clasificación) antes de sustituir el corpus sintético por datos reales.
- Monitorización de redes sociales en Pakistán (una vez reentrenado): clasificación de comentarios y publicaciones en roman urdu e inglés para detectar quejas o satisfacción en canales de atención al cliente.
- Análisis de reseñas de productos en marketplaces locales: etiquetado automático de opiniones mezcladas en urdu transliterado e inglés para agregar puntuaciones por producto.
- Filtrado previo en pipelines de moderación: primera capa de triaje que separa mensajes negativos de neutros y positivos antes de un análisis más costoso.
- Investigación sobre code-mixing: banco de pruebas para estudiar el comportamiento de encoders multilingües ante texto mezclado y para comparar estrategias de fine-tuning con pocos datos.
- Detección de opinión en encuestas abiertas: clasificación de respuestas libres en cuestionarios donde los usuarios escriben en roman urdu, siempre que el modelo se haya reentrenado con datos reales.
- Etiquetado asistido para construcción de datasets: uso del modelo como preanotador (con revisión humana) para acelerar el etiquetado de corpus nuevos, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden al conjunto de test sintético de 45 ejemplos:

| Metrica | Valor (test sintetico) |
|---|---|
| Accuracy | 1,0 |
| F1 macro | 1,0 |
| F1 weighted | 1,0 |
| Test loss | 0,4444 |

No se han publicado resultados de benchmarks en la información disponible sobre conjuntos reales (por ejemplo, `junaid008/pak_roman_urdu_sentiment`) ni comparaciones con otros modelos. Las métricas perfectas en test sintético deben interpretarse como señal de sobreajuste, no de calidad: el propio autor indica que el modelo predice `positive` de forma sistemática sobre frases reales no vistas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (278 M de parámetros), más overhead de activaciones y tokenizador; en fp16/bf16 bajaría a unos 0,55 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas últimas están sobredimensionadas para su tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), TorchServe, ONNX Runtime, Triton Inference Server y frameworks de serving de encoders como TGI o vLLM (este último orientado a generativos, por lo que no es la opción natural). No se documenta conversión a GGUF ni soporte en Ollama o llama.cpp.
- Latencia y throughput estimados: no disponible en la información proporcionada. Por el tamaño del modelo, se espera una latencia de milisegundos por frase en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saadbinrauf/xlm-roberta-roman-urdu-sentiment | 278 M | no disponible | Sentimiento 3 clases (roman urdu/en) | no disponible | Hugging Face, 0 descargas |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Encoder multilingüe base (sin cabeza) | MIT (según el repositorio original) | Hugging Face, ampliamente usado |
| Modelos fine-tuned sobre `junaid008/pak_roman_urdu_sentiment` | no disponible | no disponible | Sentimiento en roman urdu | no disponible | Hugging Face (referenciado por el autor) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa. La diferencia principal frente al base es la cabeza de clasificación; frente a los modelos entrenados con el corpus real, la diferencia esperada es de generalización, a favor de estos últimos.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo v0 no está listo para producción.
- Colapso de la cabeza de clasificación: predice `positive` de forma sistemática sobre frases reales no vistas, debido al sobreajuste con 360 ejemplos de entrenamiento.
- Las métricas de test (accuracy y F1 de 1,0) proceden de un conjunto sintético de 45 ejemplos y no son representativas del rendimiento real.
- Sesgo hacia la clase `positive` documentado por el autor; no se han analizado otros sesgos (género, región, registro).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de etiquetado erróneo silencioso: el modelo devuelve una clase con alta confianza aunque sea incorrecta.
- Cobertura lingüística limitada a roman urdu e inglés; no hay evaluación en urdu en alfabeto árabe ni en otros idiomas.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y verificar la licencia del modelo base.
- Longitud máxima de contexto no documentada en la model card; debe consultarse la del base (512 tokens) como referencia.
- El repositorio no tiene descargas ni likes, lo que sugiere ausencia de validación por parte de la comunidad.
- Para cualquier uso real es necesario reentrenar con un corpus verificado, como `junaid008/pak_roman_urdu_sentiment` (aproximadamente 30 000 muestras reales), según recomienda el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saadbinrauf/xlm-roberta-roman-urdu-sentiment
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset recomendado por el autor: https://huggingface.co/datasets/junaid008/pak_roman_urdu_sentiment
- Dataset referenciado como no resuelto: https://huggingface.co/datasets/Khubaib01/roman-urdu-sentiment
