# solitariusai/argus-30m

## Resumen

Argus 30M es un modelo experimental de puntuación desarrollado por SolitariusAI que asigna una puntuación numérica a una imagen fija o a un fragmento de texto. Las puntuaciones pueden ser negativas o superar 100, y el modelo está pensado para comparar imágenes con imágenes y textos con textos, con o sin una historia o contexto compartido. Se publica bajo licencia Apache 2.0 y se distribuye con un runtime compilado en un wheel de Python para Linux, macOS y Windows (64 bits y Python 3.10 o superior).

El modelo tiene 30.683.968 parámetros en `safetensors` (el checkpoint pesa aproximadamente 122.741.240 bytes, unos 123 MB) y el repositorio ocupa 0,1 GB. Se ofrece una demo en un Space de Hugging Face que procesa las imágenes en el dispositivo del usuario, además de API en Python (`argus_pipeline`), comandos de línea (`argus --json image sample.png`) y un notebook de Jupyter. Su relevancia actual es acotada: es un proyecto con cero descargas y cero «likes» en el momento de la consulta, de naturaleza experimental y sin datos publicados de arquitectura, entrenamiento ni benchmarks, por lo que debe tratarse como una pieza de evaluación preliminar más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se especifica en la model card; se trata de un modelo de puntuación multimodal imagen/texto) |
| Parametros totales | 30.683.968 (según los metadatos de pesos del Hub) |
| Parametros activos | No aplica: no se indica que sea un modelo MoE |
| Longitud de contexto | No disponible; la model card fija límites de entrada: hasta 8.192 caracteres para el texto y el historial opcional, e imágenes de hasta 20 megapíxeles |
| Tipos de cuantizacion | No disponible; el checkpoint publicado es `model.safetensors` (123 MB) y se infiere en local sin GPU, pero no se documentan formatos cuantizados |
| Idiomas soportados | No disponibles (el ejemplo de la model card usa texto en inglés) |
| Licencia | Apache 2.0 (código, documentación, ejemplos y pesos del repositorio) |
| Formato de pesos | Safetensors (`model.safetensors`), más un wheel de runtime compilado: `argus_30m_pipeline-1.0.0-py3-none-any.whl` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los datos de entrenamiento: no se indica si es un transformer, un modelo mixto o una red de puntuación con head de regresión, ni el número de tokens, la composición del dataset o si hubo fases de RLHF o DPO. Lo único verificable es el recuento de parámetros (30,68 M), el tamaño del checkpoint y la existencia de un runtime compilado dentro del wheel, que el autor indica como requisito de instalación.

Sí se documentan detalles de su interfaz de inference: el pipeline descarga el checkpoint la primera vez y verifica su digest SHA-256 (esperado: 122.741.240 bytes); posteriores llamadas pueden usar caché local u operar en modo offline con `pipeline(offline=True)` o `argus --offline`, e incluso con una copia propia de `model.safetensors` mediante `pipeline(model="/ruta/model.safetensors")`. Las imágenes y los textos se procesan localmente, sin cuenta ni clave de API. La model card advierte de que los ficheros de definición del modelo y el código de entrenamiento no están incluidos, por lo que no es posible auditar el entrenamiento ni reproducirlo.

## Capacidades

- Puntuación de imágenes fijas (PNG, JPEG y WebP de hasta 20 megapíxeles) mediante `argus(image="photo.jpg")` y por línea de comandos con `argus --json image sample.png`; el ejemplo de la model card indica una puntuación de 50,19 para `sample.png`.
- Puntuación de texto de hasta 8.192 caracteres por entrada, con la opción de un historial fijo de hasta 8.192 caracteres (`--history`); el ejemplo de la model card devuelve aproximadamente `{"score": 1.3}`.
- Ranking de varios candidatos con contexto compartido: `argus.rank(texts, kind="text", history=history)` y `argus.rank(paths, kind="image")`, devolviendo cada resultado con índice base cero y puntuación.
- Entrada de imagen en tres formatos de API: rutas, bytes de imagen codificados y objetos Pillow.
- Línea de comandos con salida JSON (`--json`), múltiples entradas en orden, lectura desde la entrada estándar con `-` y alias `python -m argus_pipeline`.
- Ejecución local sin GPU, sin clave de API y con opción offline tras la primera descarga.
- No se documentan tool calling, function calling, razonamiento multi-paso, agentes, capacidades multilingües, visión generativa, audio ni ninguno de los modos de pensamiento habituales.

## Casos de uso

- Filtrado de candidatos en el ranking de una búsqueda de texto: usando `argus.rank(..., kind="text", history="...")` se puntúan y ordenan varias respuestas candidatas con un contexto común; el ejemplo de la model card (historial "Mali lost her bag at the market." y dos textos candidatos) muestra que el modelo está pensado exactamente para ordenar alternativas ante una historia dada.
- Selección de imágenes en un pipeline de datos: con `argus.rank(paths, kind="image")` se pueden ordenar lotes de ficheros PNG, JPEG o WebP de hasta 20 megapíxeles y priorizar las que se revisan a continuación, sin salir del entorno local.
- Automatización de un criterio de evaluación artesanal en el propio equipo: para un historial y un conjunto fijo de candidatos, el modelo ofrece una puntuación numérica reproducible (con el checkpoint verificable por SHA-256), útil como señal auxiliar en almacenamiento y comparación de resultados.
- Detección de valores atípicos en conjuntos de imágenes: la model card señala que las puntuaciones pueden ser negativas o superar 100, por lo que valores fuera del rango esperado sirven de aviso en una revisión humana y permiten ordenar lotes de hasta varias decenas de megapíxeles.
- Evaluación de textos breves frente a un historial fijo en tareas de curaduría: introduciendo por `-` (entrada estándar) textos de hasta 8.192 caracteres, se puede comparar la relevancia relativa de respuestas con el mismo historial sin教诲[no] de obra humana continuada.
- Integración offline en entornos sin conectividad: tras la primera ejecución, `argus --offline` o `pipeline(offline=True)` permite puntuar imágenes y textos sin acceso a red, algo indicado para entornos aislados y para reproducibilidad con el checkpoint descargado por el usuario.
- Demo interactiva para presentaciones: el Space de Hugging Face permite arrastrar una imagen o pulsar «Try a sample» y procesa la imagen en el dispositivo del visitante, sin que los ficheros salgan del navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta dos valores de ejemplo concretos: la puntuación aproximada de 50,19 para `sample.png` y `{"score": 1.3}` para el texto y el historial de ejemplo. No hay tablas comparativas, ni métricas de exactitud, ni latencia o throughput medidos.

## Requisitos de hardware

- VRAM: no se documenta. Con 30,68 M de parámetros (aproximadamente 122,7 MB en `safetensors` en punto flotante estándar) el checkpoint cabe cómodamente en memoria de CPU; la model card indica explícitamente que no se necesita GPU.
- GPU recomendadas: no disponibles. La model card no menciona GPU destino; el uso previsto es CPU en Linux, macOS o Windows.
- GPU de consumo: no se especifica compatibilidad; por el tamaño del checkpoint no hay impedimento de memoria para una GPU de consumo, pero no existe requisito ni validación publicada.
- Despliegue: Python 3.10 o superior de 64 bits con el wheel `argus_30m_pipeline-1.0.0-py3-none-any.whl`; API Python `argus_pipeline.pipeline`; CLI `argus` (o `python -m argus_pipeline`); Jupyter mediante `try-argus.ipynb`; Space de Hugging Face para prueba en navegador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: 0,1 GB de tamaño de repositorio y 122.741.240 bytes para el checkpoint, con caché local tras la primera descarga.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información disponible: la model card no cita alternativas, no hay benchmarks y no se especifica la arquitectura, de modo que no puede establecerse una comparación técnica con otros modelos de puntuación de imagen/texto. Los datos disponibles se resumen a continuación para dejar constancia de lo que sí se conoce.

| Aspecto | argus-30m | Alternativas |
|---|---|---|
| Parámetros | 30.683.968 | No disponible |
| Contexto / límites de entrada | 8.192 caracteres de texto y 8.192 de historial; imágenes de hasta 20 MP | No disponible |
| Rendimiento | Sin benchmarks; ejemplo: 50,19 en `sample.png` y 1,3 en el ejemplo de texto | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Disponibilidad | Repositorio público en Hugging Face con safetensors y wheel; Space de demo | No disponible |

## Limitaciones y advertencias

- La model card califica las puntuaciones como experimentales y pide evitar usarlas para valorar a una persona o tomar decisiones sobre personas; cualquier uso en procesos de selección, moderación o clasificación automatizada de personas queda fuera del alcance declarado.
- Sesgos conocidos: no hay información publicada sobre datos de entrenamiento, composición, demografía ni evaluación de sesgos, por lo que no pueden acotarse.
- Riesgo de alucinación: no aplica un modelo generativo de texto en la documentación; el riesgo relevante es el de puntuaciones numéricas sin calibración publicada, que pueden ser negativas o superar 100.
- Límite de idioma: los idiomas soportados no están declarados y el único ejemplo incluye texto en inglés con nombres en inglés; no hay evidencia de comportamiento en castellano.
- Límite de entrada: textos e historial acotados a 8.192 caracteres cada uno e imágenes acotadas a 20 megapíxeles; el historial debe mantenerse fijo al comparar candidatos.
- Licencia: Apache 2.0 cubre pesos, código, documentación y ejemplos del repositorio; el wheel contiene el runtime compilado, y el autor indica que los ficheros fuente de definición del modelo y entrenamiento no se incluyen, lo que impide auditoría y reproduce una parte del software en forma binaria con sus propias cláusulas de licencia.
- Integridad: si aparece «Unexpected argus-30m checkpoint checksum», debe descargarse de nuevo `model.safetensors` completo; el tamaño esperado es 122.741.240 bytes. Un `model.safetensors` en el directorio de trabajo tiene prioridad sobre la caché.
- Producción: proyecto reciente (repo actualizado el 2026-12-17), con 0 descargas y 0 «likes» en la consulta, sin benchmarks ni versionado de API estable más allá del wheel 1.0.0, sin GPU de destino validada y sin soporte documentado en servidores de inferencia habituales.
- Algunos de los enlaces de la model card llevan a recursos no consultables en este momento (Space, notebook y wheel); la información citada procede de la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solitariusai/argus-30m
- Space de demo: https://huggingface.co/spaces/solitariusai/argus-30m
- Wheel del runtime: https://huggingface.co/solitariusai/argus-30m/resolve/main/argus_30m_pipeline-1.0.0-py3-none-any.whl
- Notebook de ejemplo: https://huggingface.co/solitariusai/argus-30m/blob/main/try-argus.ipynb
- Checkpoint: https://huggingface.co/solitariusai/argus-30m/resolve/main/model.safetensors
- Imagen de muestra: https://huggingface.co/solitariusai/argus-30m/resolve/main/sample.png
- Licencia: https://huggingface.co/solitariusai/argus-30m/blob/main/LICENSE
