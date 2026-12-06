# Urdatorn/Makron-seed3

## Resumen

Makron-seed3 es un modelo de transformer a nivel de caracter desarrollado por Urdatorn (Albin Thörn Cleland y Eric Cullhed) que anota la cantidad vocálica de las vocales griegas antiguas α, ι y υ (las *dichrona*), insertando `^` tras una vocal breve y `_` tras una vocal larga. Resuelve una tarea filológica concreta: la macronización automática de textos griegos antiguos, un paso previo necesario para análisis métricos, edición crítica y corpus anotados.

El modelo es una revisión de Ericu950/oga-macronizer-char, con la misma arquitectura pero con datos de entrenamiento descontaminados respecto al benchmark Norma y hiperparámetros ajustados mediante búsqueda Optuna. Es extremadamente compacto: 866.563 parámetros totales (0,87 M) distribuidos en 4 capas con dimensión oculta 128 y 4 cabezas de atención.

Su relevancia radica en que demuestra que una tarea lingüística especializada puede resolverse con un modelo de menos de un millón de parámetros, ejecutable en CPU, sin necesidad de infraestructura de GPU. La ficha se centra en la tarea de token classification a nivel de carácter, no en generación de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder a nivel de caracter (4 capas, hidden size 128, 4 cabezas, intermediate size 512) |
| Parametros totales | 866.563 (0,87 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | Griego antiguo (grc) |
| Licencia | GNU GPL v3 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 4 capas con dimensión oculta 128, 4 cabezas de atención e intermediate size 512, operando a nivel de carácter sobre el alfabeto griego politónico. La tarea es token classification: para cada carácter se predice si debe llevar marca de vocal breve (`^`), vocal larga (`_`) o ninguna marca.

El entrenamiento usa etiquetas plateadas (silver labels) generadas por el macronizador basado en reglas grc-macronizer (commit `a949b76`, con correcciones de errores) sobre el corpus Opera Graeca Adnotata, filtrado en el dataset Urdatorn/oga-macronized-no-norma (revisión `5d737f8`). Se eliminaron todas las frases solapadas con el benchmark Norma y las líneas sin texto griego. El optimizador es AdamW con lr 2,23e-3, weight decay 0,17, batch size 2048, schedule one-cycle con 5 % de warmup, dropout 0,0 y 30 épocas; el checkpoint se selecciona por mejor precisión de validación en Norma (paso 7.000). Los hiperparámetros se eligieron mediante búsqueda Optuna de 24 trials sobre validación de Norma, más una segunda búsqueda de solo learning rate (12 trials) sobre los datos regenerados. Este modelo es la semilla 3 de tres modelos finales idénticos salvo por la semilla; la semilla 1 obtiene la mejor puntuación de validación en Norma.

## Capacidades

- Macronización de vocales α, ι y υ en griego antiguo politónico, insertando `^` (breve) o `_` (larga) tras la vocal.
- Procesamiento por lotes de múltiples líneas mediante el método `macronize_lines`.
- Predicción a nivel de carácter, independiente de la tokenización subword.
- Normalización a cantidades vocálicas áticas (convención del corpus de entrenamiento).
- No soporta tool calling, function calling, agentes ni generación de texto libre.
- No tiene capacidades multilingües: solo griego antiguo.
- No dispone de modo de razonamiento ni de visión o audio.

## Casos de uso

- Edición crítica de textos griegos: el modelo inserta marcas de cantidad vocálica en transcripciones politónicas para preparar aparatos críticos y anotaciones métricas, con un coste computacional mínimo.
- Análisis métrico de poesía griega: la macronización previa permite escandir hexámetros y otros metros, ya que la cantidad de las *dichrona* es determinante para el cómputo de pies.
- Enriquecimiento de corpus digitales: integración en pipelines de procesamiento de corpus como Perseus o la Patrologia Graeca para añadir capas de anotación fonológica.
- Docencia y materiales didácticos: generación automática de textos anotados para estudiantes de griego clásico, marcando vocales breves y largas en pasajes seleccionados.
- Preprocesamiento para léxicos y diccionarios: alimentar bases de datos lexicográficas con información de cantidad vocálica derivada automáticamente.
- Investigación en lingüística histórica: comparación de cantidades predichas frente a formas atestiguadas para estudiar variación dialectal (con la advertencia de que el modelo normaliza a ático).
- Verificación de reglas fonológicas: uso como referencia cruzada frente al macronizador basado en reglas para detectar discrepancias y errores en el sistema de reglas.

## Benchmarks y rendimiento

Resultados en Norma Syllabarum Graecarum (test: 1.916 *dichrona* de oro en sílabas abiertas). Una posición sin marcar cuenta como error.

| Etiqueta | Acc | P | R | F1 | Cov |
|---|---|---|---|---|---|
| Larga | 68,1 | 87,0 | 68,1 | 76,4 | 98,8 |
| Breve | 97,8 | 94,0 | 97,8 | 95,9 | 99,9 |
| Mixta | 92,8 | 93,1 | 92,8 | 92,9 | 99,7 |

- Precisión mixta en validación (Norma, 2.498 posiciones): 94,24 %.
- Variación entre las tres semillas en test: 93,1 ± 0,5 de precisión mixta.
- Versión anterior (datos plateados previos a las correcciones): precisión mixta / precisión en vocal larga de 91,8 / 66,3 (semilla 1), 91,3 / 60,4 (semilla 2) y 90,8 / 58,8 (semilla 3).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo cabe holgadamente en memoria de cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problemas por su tamaño de 0,87 M de parámetros.
- Cabe en cualquier GPU consumer (RTX 3090, RTX 4090, GTX 1660, etc.) y también en entornos sin GPU.
- Opciones de despliegue: el repositorio es autocontenido e incluye `model.py`, `tokenizer.py` y `predict.py`; se usa vía `transformers>=4.49,<5` con PyTorch y safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera procesamiento de lotes en milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Makron-seed3 | 0,87 M | Macronización grc | no disponible | GPL-3.0 | Hugging Face |
| Ericu950/oga-macronizer-char | mismo orden (no detallado) | Macronización grc | no disponible | no disponible | Hugging Face |
| Makron-seed1 | 0,87 M | Macronización grc | no disponible | GPL-3.0 | Hugging Face |
| Makron-seed2 | 0,87 M | Macronización grc | no disponible | GPL-3.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo la referencia a la versión anterior del propio repositorio. La comparativa con modelos de propósito general (LLM multilingües) no es pertinente por la especificidad de la tarea y el tamaño.

## Limitaciones y advertencias

- Normaliza a cantidades vocálicas áticas, por lo que es sistemáticamente incorrecto para formas homéricas, dóricas y de otros dialectos.
- Aprende de etiquetas plateadas generadas por reglas, por lo que hereda los errores del sistema grc-macronizer.
- Las vocales largas son su punto débil: recall del 68,1 % en el test de Norma.
- Solo cubre las vocales α, ι y υ; no anota otras vocales ni diptongos más allá de lo que implique la marca de las *dichrona*.
- Licencia GPL-3.0: el uso comercial implica obligaciones de copyleft sobre obras derivadas; conviene revisar la compatibilidad antes de integrarlo en productos propietarios.
- Riesgo de alucinación en el sentido de marcas incorrectas cuando el contexto es ambiguo o el texto se desvía del ático.
- No es un modelo generativo: no debe usarse para traducción, resumen ni diálogo.
- La información sobre longitud de contexto y cuantizaciones no está publicada; el uso por lotes debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Urdatorn/Makron-seed3
- DOI: https://doi.org/10.57967/hf/11858
- Dataset de entrenamiento: https://huggingface.co/datasets/Urdatorn/oga-macronized-no-norma
- Benchmark Norma: https://huggingface.co/datasets/Urdatorn/norma
- Código, logs y las tres semillas: https://huggingface.co/Urdatorn/Makron-code
- Modelo previo (versión original): https://huggingface.co/Ericu950/oga-macronizer-char
- Semilla 1: https://huggingface.co/Urdatorn/Makron-seed1
- Semilla 2: https://huggingface.co/Urdatorn/Makron-seed2
- Cita: Thörn Cleland, Albin y Eric Cullhed (en prensa). Automatic Annotation of Ancient Greek Vowel Length.
