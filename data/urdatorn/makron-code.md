# Urdatorn/Makron-code

## Resumen

Makron-code es el repositorio de código de entrenamiento, búsqueda de hiperparámetros y evaluación asociado a la familia de modelos Makron (Makron-seed1, Makron-seed2 y Makron-seed3), unos modelos a nivel de carácter para la macronización automática de griego antiguo (anotación de la longitud vocálica). Lo desarrolla el usuario Urdatorn y corresponde a la versión revisada del macronizador original `Ericu950/oga-macronizer-char`, preparada para la versión revisada del artículo *Automatic Annotation of Ancient Greek Vowel Length* (Thörn Cleland & Cullhed).

El repositorio no contiene pesos de un modelo generativo, sino el código que reproduce el pipeline completo: preparación de datos, entrenamiento, búsqueda de hiperparámetros con Optuna, inferencia por lotes y puntuación frente al benchmark Norma. Su relevancia radica en que documenta de forma reproducible la mejora de los modelos Makron respecto a la versión original (datos descontaminados, selección de checkpoint sobre validación gold y regeneración del corpus silver con el macronizador corregido), con resultados de precisión mixta del 93,1 % y precisión en vocales largas del 70,8 % de media en el test de Norma.

El tamaño del repositorio es de 0,1 GB, la licencia es GPL-3.0 y el único idioma declarado es griego antiguo (`grc`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo a nivel de carácter (char-level) con tokenizador "char-plane"; `model.py` y `tokenizer.py` sin cambios respecto al original |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego antiguo (`grc`) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (según tags del repositorio) |

## Arquitectura y entrenamiento

El modelo es un macronizador a nivel de carácter que predice la longitud vocálica (marcas de macrón) sobre texto en griego antiguo. El código de modelo y tokenizador (`model.py`, `tokenizer.py`) se mantiene idéntico al del proyecto original `grc-macronizer`, por lo que los checkpoints son compatibles en ambos sentidos. El pipeline de entrenamiento codifica el corpus una sola vez en arrays planos y vectoriza el padding y la máscara de diacríticos para acelerar la entrada.

Los cambios respecto al código original (commit `456c970`) son: datos de entrenamiento descontaminados (`Urdatorn/oga-macronized-no-norma`, con eliminación de toda frase solapada con el benchmark); evaluación sobre la versión jsonl de Norma (`data/test.jsonl`, `data/validation.jsonl`); selección de modelo sobre la validación gold de Norma (usada para checkpoint selection, early stopping y búsqueda de hiperparámetros, reservando el test para la evaluación final); búsqueda de hiperparámetros con Optuna sobre learning rate y weight decay (dropout opcional); y corpus silver regenerado con el macronizador corregido (`a949b76`). La configuración final usa 30 épocas, learning rate 2,23e-3, weight decay 0,17 y dropout 0, con tres semillas.

## Capacidades

- Predicción de longitud vocálica (macronización) en griego antiguo a nivel de carácter.
- Anotación automática de posiciones dichronas en sílabas abiertas.
- Inferencia por lotes mediante la clase `MacronPredictor` (`predict.py`).
- Puntuación frente al benchmark Norma (local o desde el Hub) con métricas por etiqueta y predicciones por posición para análisis de errores.
- Evaluación comparativa con el macronizador basado en reglas (`rule_based.py`) y con Stoicheia-macronizer (`--backend stoicheia`).
- No se documentan capacidades de generación de texto libre, razonamiento, código, tool calling, agentes ni multimodalidad.

## Casos de uso

- Anotación de corpus de griego antiguo: el modelo permite marcar automáticamente la longitud vocálica en ediciones digitales y corpus de investigación, reduciendo el trabajo manual de anotación filológica.
- Edición crítica asistida: los editores pueden obtener una primera pasada de macronización sobre textos nuevos y revisar únicamente las posiciones de mayor incertidumbre, usando las predicciones por posición del análisis de errores.
- Investigación en prosodia y métrica griega: la anotación sistemática de vocales largas y breves facilita estudios cuantitativos sobre métrica y fonología a escala de corpus.
- Evaluación reproducible de macronizadores: el repositorio incluye el scorer de Norma y la comparación con el enfoque basado en reglas, útil para validar nuevas aproximaciones contra una referencia común.
- Integración en pipelines de humanidades digitales: `predict.py` con inferencia por lotes permite procesar colecciones completas de textos en un flujo automatizado.
- Análisis de errores y mejora de modelos: los scripts de `analysis/` generan informes por posición (`error_analysis.{test,validation}.md`) que sirven para diagnosticar fallos sistemáticos y guiar el rediseño de datos o arquitectura.

## Benchmarks y rendimiento

Resultados en el test de Norma (precisión mixta / precisión en vocales largas), según la model card del repositorio:

| Semilla | `runs/final` (`880b94a`) | `runs/final-v2` (`5d737f8`) | Validación v2 |
|---|---:|---:|---:|
| 1 | 91,8 / 66,3 | 93,7 / 73,7 | 94,48 |
| 2 | 91,3 / 60,4 | 92,9 / 70,6 | 94,36 |
| 3 | 90,8 / 58,8 | 92,8 / 68,1 | 94,24 |
| Media | 91,3 / 61,8 | 93,1 / 70,8 | no disponible |

La evaluación se realiza sobre las posiciones dichronas marcadas en gold en sílabas abiertas: 1.916 posiciones en test (la apertura de sílaba procede de las líneas de syllabify paralelas) y 2.498 posiciones en validación (se puntúa toda marca gold). Una posición sin marcar cuenta como incorrecta en la métrica de precisión y como "breve" en la métrica de defaults-to-short. La validación reportada corresponde a precisión mixta. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,1 GB y el modelo es a nivel de carácter, pero no se especifica el tamaño de parámetros).
- GPU recomendadas: no disponible; el código incluye trabajos SLURM para nodos Arrhenius GH200, lo que indica que el entrenamiento se ejecutó en ese tipo de nodo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante `predict.py` con `MacronPredictor`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Makron-code (este repositorio) | Código de entrenamiento/evaluación de macronizadores char-level | griego antiguo | GPL-3.0 | Hugging Face (Urdatorn/Makron-code) |
| Ericu950/oga-macronizer-char | Macronizador char-level original | griego antiguo | no disponible en la información proporcionada | Hugging Face |
| Stoicheia-macronizer | Macronizador alternativo evaluado en el pipeline | griego antiguo | no disponible en la información proporcionada | no disponible |
| grc-macronizer (basado en reglas) | Macronizador por reglas | griego antiguo | no disponible en la información proporcionada | GitHub |

Los modelos Makron-seed1/2/3 son las versiones revisadas del macronizador original; el repositorio documenta mejoras de precisión mixta de 91,3 a 93,1 y de precisión en vocales largas de 61,8 a 70,8 de media frente a la versión anterior. No se dispone de datos comparativos de parámetros ni de contexto para el resto de alternativas.

## Limitaciones y advertencias

- El repositorio contiene código, no pesos de modelo; para inferencia hay que usar los checkpoints Makron-seed1/2/3 o entrenar con el pipeline.
- El modelo está especializado exclusivamente en griego antiguo (`grc`) y en la tarea de macronización; no es un modelo de propósito general.
- La precisión en vocales largas (70,8 % de media) es notablemente inferior a la precisión mixta (93,1 %), por lo que los errores se concentran en la detección de vocales largas.
- La métrica por defecto asigna "breve" a las posiciones sin marcar, lo que puede sobreestimar el rendimiento si no se consulta también la precisión por etiqueta.
- La validación no dispone de líneas de syllabify, por lo que se puntúan todas las marcas gold (2.498 posiciones) en lugar de solo las dichronas en sílaba abierta como en test (1.916 posiciones); las métricas de validación y test no son directamente comparables.
- Licencia GPL-3.0: el uso comercial está permitido, pero impone obligaciones de copyleft sobre obras derivadas.
- No se documentan sesgos, tasas de alucinación ni restricciones de contexto más allá de las inherentes a un modelo a nivel de carácter.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Urdatorn/Makron-code
- DOI: https://doi.org/10.57967/hf/11855
- Modelo Makron-seed1: https://huggingface.co/Urdatorn/Makron-seed1
- Modelo Makron-seed2: https://huggingface.co/Urdatorn/Makron-seed2
- Modelo Makron-seed3: https://huggingface.co/Urdatorn/Makron-seed3
- Macronizador original: https://huggingface.co/Ericu950/oga-macronizer-char
- Dataset de entrenamiento: https://huggingface.co/datasets/Urdatorn/oga-macronized-no-norma
- Dataset y scorer Norma: https://huggingface.co/datasets/Urdatorn/norma
- Código original: https://github.com/Urdatorn/grc-macronizer/tree/oga-macronization-improvements/macron_model
