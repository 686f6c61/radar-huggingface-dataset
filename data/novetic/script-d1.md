# novetic/script-d1

## Resumen

Novetic Script d1 es un clasificador de dígitos manuscritos desarrollado por Novetic y publicado como release de investigación 1.0. No es un modelo de lenguaje ni un transformer: se trata de una red neuronal de dos capas ocultas que recibe una rejilla normalizada de 8 × 8 con recuentos de píxeles en primer plano, obtenida al agregar bloques de 4 × 4 de una imagen binaria de 32 × 32. El modelo devuelve una predicción de dígito (0-9) a partir de esa rejilla.

El modelo se entrenó con 3.823 ejemplos del conjunto Optical Recognition of Handwritten Digits del repositorio UCI (Alpaydin y Kaynak) y se evaluó sobre el split de test oficial de ese mismo conjunto, con un 95,88 % de acierto (1.723 de 1.797). En una evaluación cruzada sobre MNIST la precisión cae al 58,18 % (5.818 de 10.000), lo que evidencia una dependencia fuerte del formato de entrada y de la distribución de entrenamiento.

Su relevancia es limitada fuera del ámbito de la investigación: el paquete incluye código de inferencia local propio (`model.py`), no expone pipeline de Transformers ni demo alojada, y el propio autor advierte de que no debe usarse para procesamiento real de documentos. La licencia Apache 2.0 permite uso comercial del código y los pesos, pero los conjuntos de datos originales conservan sus propias licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward con dos capas ocultas (MLP) |
| Parametros totales | 17.354 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada fija de 8 × 8 valores) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea numérica, no lingüística) |
| Licencia | Apache 2.0 (código y pesos); datasets originales con sus propias licencias |
| Formato de pesos | safetensors |
| Entrada | Rejilla 8 × 8 de recuentos de píxeles en primer plano (bloques 4 × 4 de imagen binaria 32 × 32) |
| Salida | Clase de dígito (0-9) |
| Tamaño del repositorio | 0,0 GB (según metadatos del Hub) |
| Fecha de creación | 2026-12-17 |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal de dos capas ocultas que procesa una entrada de 64 valores (rejilla 8 × 8). Cada celda de la rejilla cuenta los píxeles en primer plano de un bloque de 4 × 4 dentro de una imagen binaria de 32 × 32, un preprocesado equivalente al del dataset UCI optdigits. El modelo no procesa imágenes en bruto, páginas, letras ni palabras: solo dígitos aislados ya preparados en ese formato.

El entrenamiento se realizó sobre 3.823 ejemplos de `optdigits.tra`, con `optdigits.tes` como split de referencia separado. El código de entrenamiento (`model.py`) verifica los datos y rechaza sobrescribir pesos existentes; las ejecuciones de referencia usaron dos hilos de OpenBLAS y OpenMP en CPU. No se documenta el uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un clasificador supervisado de esta naturaleza. Tampoco se detallan hiperparámetros como tasa de aprendizaje, número de épocas, función de activación o inicialización.

## Capacidades

- Clasificación de dígitos manuscritos aislados (0-9) a partir de una rejilla 8 × 8 de recuentos de píxeles.
- Inferencia local mediante código Python propio (`from model import predict`), sin necesidad de servicio alojado ni clave de API.
- Conversión opcional de imágenes claras sobre fondo oscuro mediante el helper `digit_grid`.
- Evaluación reproducible con `evaluate.py` sobre MNIST en formato IDX.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No transcribe páginas, letras ni palabras; solo dígitos aislados.

## Casos de uso

- Docencia y prácticas de machine learning: el paquete permite reproducir de principio a fin un flujo de clasificación supervisada (carga de datos UCI, entrenamiento en CPU, evaluación y comparación con una línea base ingenua de 182 aciertos).
- Validación de pipelines de preprocesado: sirve para comprobar que la conversión de imágenes binarias 32 × 32 a rejillas 8 × 8 de recuentos de píxeles produce entradas coherentes antes de alimentar modelos mayores.
- Benchmark de referencia para clasificadores de dígitos: con 17.354 parámetros y un 95,88 % en UCI, es un punto de comparación ligero frente a CNN o modelos más grandes sobre la misma tarea.
- Pruebas de integración de inferencia local: al no requerir API ni servicio alojado, encaja en entornos aislados o sin conectividad para verificar que el flujo de carga de safetensors y ejecución de `predict` funciona.
- Estudio de sensibilidad al dominio: la caída de 95,88 % en UCI a 58,18 % en MNIST (y 10,61 % con un recorte estirado a cuadrado) lo convierte en un caso práctico para analizar cómo el preprocesado afecta a la generalización.
- Experimentos de evaluación cruzada: el script `evaluate.py` permite medir el rendimiento sobre las primeras 10.000 imágenes de entrenamiento de MNIST como referencia externa, útil para ilustrar fugas de datos y diferencias de distribución.
- No es adecuado para procesamiento real de documentos, digitalización de formularios ni reconocimiento de matrículas o códigos postales en producción.

## Benchmarks y rendimiento

| Conjunto / configuración | Aciertos | Total | Precisión |
|---|---|---|---|
| UCI optdigits (split de test) | 1.723 | 1.797 | 95,88 % |
| UCI optdigits, macro F1 | — | — | 0,959 |
| Línea base (clase más frecuente del entrenamiento) | 182 | 1.797 | 10,13 % |
| MNIST (primeras 10.000 de entrenamiento, referencia externa) | 5.818 | 10.000 | 58,18 % |
| MNIST con recorte estirado a cuadrado | 1.061 | 10.000 | 10,61 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un clasificador de dígitos.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; con 17.354 parámetros el modelo cabe en memoria RAM convencional y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU es suficiente. Las ejecuciones de referencia usaron dos hilos de OpenBLAS y OpenMP en CPU.
- Cabe en cualquier GPU consumer, aunque no es necesario utilizarla.
- Opciones de despliegue: inferencia local con Python 3.12 y `requirements.txt` del repositorio; no hay soporte de vLLM, llama.cpp, Ollama ni TGI, y no se ofrece pipeline de Transformers ni demo alojada.
- Latencia y throughput estimados: no disponibles; para una red de este tamaño en CPU la inferencia por ejemplo es del orden de microsegundos a milisegundos, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión en UCI | Precisión en MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Novetic Script d1 | 17.354 | Rejilla 8 × 8 (64 valores) | 95,88 % | 58,18 % | Apache 2.0 | Pesos safetensors + código local |
| Línea base (clase mayoritaria) | — | Rejilla 8 × 8 | 10,13 % | No disponible | — | — |
| CNN típica sobre MNIST (referencia de la literatura) | No disponible | Imagen 28 × 28 | No disponible | >99 % habitual | Variable | Amplia |
| MLP sobre optdigits (referencia UCI) | No disponible | 64 features | ~97-98 % habitual | No disponible | Variable | Amplia |

No se dispone de datos publicados en la información proporcionada para comparar con alternativas concretas con cifras verificadas; las filas de CNN y MLP son referencias generales de la literatura y no deben tomarse como medidas de este paquete.

## Limitaciones y advertencias

- Dependencia crítica del preprocesado: la precisión cae de 95,88 % en UCI a 58,18 % en MNIST, y a 10,61 % si el recorte se estira a cuadrado. Cualquier cambio en la conversión de imagen a rejilla invalida los resultados.
- Solo reconoce dígitos aislados; no transcribe páginas, letras ni palabras.
- El propio autor recomienda evitar su uso para procesamiento real de documentos.
- Riesgo de sobreajuste al formato UCI: el entrenamiento usó únicamente 3.823 ejemplos de una fuente concreta.
- No se documentan sesgos, pero al ser un clasificador de 10 clases sobre datos de una sola fuente, la generalización a otras distribuciones de escritura no está garantizada.
- Licencia Apache 2.0 para código y pesos, pero los datasets originales (UCI optdigits con CC BY 4.0, MNIST con su propia licencia) conservan sus términos; el paquete no incluye imágenes de MNIST.
- No hay pipeline de Transformers ni demo alojada; la integración exige revisar `model.py` y ejecutar código local.
- Los metadatos del Hub indican 0 descargas y 0 likes, y el tamaño del repositorio figura como 0,0 GB, lo que sugiere un paquete muy pequeño o metadatos incompletos.
- Los campos de idiomas y pipeline figuran como no disponibles en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/novetic/script-d1
- Notas de la release: https://huggingface.co/novetic/script-d1/blob/main/RELEASE_NOTES.md
- Archivos y versiones: https://huggingface.co/novetic/script-d1/tree/main
- Dataset UCI Optical Recognition of Handwritten Digits (DOI): https://doi.org/10.24432/C50P49
- Descarga del dataset UCI: https://archive.ics.uci.edu/static/public/80/optical+recognition+of+handwritten+digits.zip
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- MNIST imágenes (LeCun, Cortes, Burges): https://ossci-datasets.s3.amazonaws.com/mnist/train-images-idx3-ubyte.gz
- MNIST etiquetas: https://ossci-datasets.s3.amazonaws.com/mnist/train-labels-idx1-ubyte.gz
