# solitariusai/argus-30m

## Resumen

Argus 30M es un modelo experimental de 30,7 millones de parámetros desarrollado por Solitarius que asigna una puntuación numérica a imágenes fijas o a fragmentos de texto. No es un modelo generativo: su función es la evaluación (scoring), es decir, devolver un valor numérico que ordena o clasifica entradas según un criterio aprendido. Las puntuaciones pueden ser negativas o superar 100, y las escalas de imagen y texto son independientes, por lo que solo deben compararse entradas del mismo tipo.

Su relevancia práctica reside en que está diseñado para ejecutarse localmente en CPU, sin GPU, con un repositorio de apenas 0,1 GB (el archivo `model.safetensors` pesa 122.741.240 bytes). Esto lo hace adecuado para pipelines de filtrado, ranking o moderación de bajo coste. Un caveat importante: la definición del modelo y la implementación del scoring son privadas; el repositorio solo contiene los pesos y un cliente, y para ejecutarlo es necesario instalar un wheel de runtime (`argus_30m_pipeline-0.2.0`) distribuido aparte por el propietario.

El modelo admite puntuación de imágenes PNG, JPEG o WebP de hasta 20 megapíxeles y de textos de hasta 8.192 caracteres, con un argumento opcional `history` para aportar contexto en la evaluación de texto. La licencia de los pesos y del código del repositorio es Apache 2.0, pero el runtime privado queda fuera de esa licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la definición del modelo es privada) |
| Parámetros totales | 30.683.968 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Texto: hasta 8.192 caracteres por entrada y 8.192 por historial; imagen: hasta 20 megapíxeles |
| Tipos de cuantización | No disponible (solo se distribuyen pesos safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos, código, documentación y ejemplos del repositorio); el runtime privado queda excluido |
| Formato de pesos | safetensors (`model.safetensors`, 122.741.240 bytes) |

## Arquitectura y entrenamiento

La arquitectura no está documentada públicamente: la model card indica explícitamente que la definición del modelo y la implementación del scoring permanecen privadas, y que el repositorio solo contiene los pesos y el cliente. Por tanto, no se dispone de información sobre si se trata de un transformer, un encoder multimodal o un híbrido, ni sobre el número de capas, dimensiones ocultas o mecanismo de atención.

Tampoco se han publicado datos sobre el entrenamiento: no se indica el número de tokens, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. Lo único verificable es el tamaño del checkpoint (30,68 millones de parámetros) y la existencia de dos cabezas o modos de puntuación, uno para imagen y otro para texto, con escalas separadas según la documentación.

## Capacidades

- Puntuación numérica de imágenes fijas en formato PNG, JPEG o WebP de hasta 20 megapíxeles.
- Puntuación numérica de texto de hasta 8.192 caracteres, con un argumento opcional `history` de hasta 8.192 caracteres para aportar contexto.
- Ranking de entradas: el método `argus.rank()` ordena imágenes o textos por puntuación descendente y devuelve el índice original de cada elemento.
- Procesamiento por lotes: se pueden pasar múltiples rutas o cadenas para puntuarlas en orden.
- Ejecución local en CPU, con modo offline (`--offline`) que evita descargar pesos desde el Hub.
- Interfaz de línea de comandos con salida JSON estructurada (`--json`) y lectura desde entrada estándar (`-`).
- API de Python con carga única del modelo y reutilización entre llamadas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, capacidades de agente ni modo de pensamiento (etiquetas think): es exclusivamente un modelo de scoring.

## Casos de uso

- Filtrado de imágenes en pipelines de datos: puntuar lotes de imágenes y descartar las que queden por debajo de un umbral, usando `argus.rank()` para ordenar por calidad percibida antes de entrenar un modelo mayor.
- Selección de candidatos en generación de imágenes: dado un conjunto de imágenes generadas, ordenarlas por puntuación para quedarse con las mejores sin intervención humana.
- Evaluación de respuestas de texto con contexto: usar el argumento `history` para puntuar una respuesta candidata en función de un enunciado o conversación previa, manteniendo el historial fijo al comparar alternativas.
- Ranking de resúmenes o paráfrasis: comparar varias versiones de un mismo texto y ordenarlas por puntuación para elegir la mejor en un pipeline de postprocesado.
- Moderación o triaje de contenido de bajo coste: al ejecutarse en CPU y con un checkpoint de 0,1 GB, puede desplegarse en servidores sin GPU para prefiltrar contenido antes de enviarlo a un modelo mayor.
- Evaluación offline en entornos aislados: el modo `--offline` y la carga desde un archivo local (`model.safetensors`) permiten usarlo en máquinas sin acceso a internet, útil en auditorías o entornos con requisitos de privacidad.
- Análisis de notebooks y prototipado rápido: el repositorio incluye `try-argus.ipynb` y una imagen de muestra (`sample.png`) con salida esperada de aproximadamente `{"score": 50.19}`, lo que facilita validar la instalación antes de integrarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU. Con 30,68 millones de parámetros en safetensors, el checkpoint ocupa 122.741.240 bytes (aproximadamente 117 MB).
- GPU recomendadas: no se requiere GPU; no se documenta soporte ni aceleración por GPU.
- Cabe en cualquier equipo con CPU moderna y al menos unos cientos de MB de RAM libre para cargar los pesos y el runtime.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El despliegue previsto es mediante el paquete Python `argus_pipeline` (wheel privado `argus_30m_pipeline-0.2.0-py3-none-any.whl`), la CLI `argus.py` o Jupyter.
- Latencia y throughput estimados: no disponibles. La model card solo indica que se ejecuta localmente en CPU y que la salida esperada sobre la imagen de muestra es aproximadamente `{"score": 50.19}`.
- Requisitos de entorno: Python 3.10 o superior, acceso al repositorio de Hugging Face y el wheel privado del runtime suministrado separadamente por el propietario del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Argus 30M (Solitarius) | 30.683.968 | Texto: 8.192 caracteres; imagen: 20 MP | Scoring de imagen y texto | Apache 2.0 (pesos y repo); runtime privado | Pesos públicos en el Hub; runtime privado requerido |
| CLIP (referencia de scoring imagen-texto) | No disponible en esta ficha | No disponible en esta ficha | Similitud imagen-texto | No disponible en esta ficha | No disponible en esta ficha |
| Modelos de recompensa tipo reward model (referencia) | No disponible en esta ficha | No disponible en esta ficha | Scoring de texto | No disponible en esta ficha | No disponible en esta ficha |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas; los modelos citados se incluyen únicamente como categorías de referencia y sus cifras no están verificadas en esta ficha.

## Limitaciones y advertencias

- Las puntuaciones son experimentales y no deben usarse para evaluar el valor de una persona ni para tomar decisiones sobre personas, según advierte la propia model card.
- Las escalas de imagen y texto son distintas: no deben compararse puntuaciones de imagen con puntuaciones de texto.
- La arquitectura y la implementación del scoring son privadas; no es posible auditar cómo se calcula la puntuación ni reproducir el entrenamiento.
- Dependencia de un runtime privado: sin el wheel `argus_30m_pipeline-0.2.0` no se puede ejecutar el modelo, aunque los pesos sean Apache 2.0. El runtime queda fuera de la licencia Apache.
- Límites de entrada: imágenes de hasta 20 megapíxeles y textos de hasta 8.192 caracteres por entrada y por historial. El historial debe mantenerse fijo al comparar candidatos para que las puntuaciones sean comparables.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación (el modelo no genera texto, por lo que la alucinación no aplica en el sentido habitual, pero sí puede haber sesgos en la puntuación no documentados).
- Integridad del checkpoint: si aparece el error `Unexpected argus-30m checkpoint checksum`, hay que volver a descargar `model.safetensors`; el tamaño esperado es 122.741.240 bytes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline no está declarado en el Hub; se trata de un modelo experimental sin validación comunitaria conocida.
- No se documentan opciones de cuantización ni despliegue en servidores de inferencia estándar (vLLM, TGI, llama.cpp, Ollama), lo que limita su integración en infraestructuras existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solitariusai/argus-30m
- API de Python y CLI (`argus.py`): https://huggingface.co/solitariusai/argus-30m/blob/main/argus.py
- Notebook de ejemplo (`try-argus.ipynb`): https://huggingface.co/solitariusai/argus-30m/blob/main/try-argus.ipynb
- Imagen de muestra (`sample.png`): https://huggingface.co/solitariusai/argus-30m/blob/main/sample.png
- Licencia Apache 2.0: https://huggingface.co/solitariusai/argus-30m/blob/main/LICENSE
