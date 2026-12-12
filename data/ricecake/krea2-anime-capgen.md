# ricecake/krea2-anime-capgen

## Resumen

krea2-anime-capgen es una herramienta de generación de pies de foto (captioning) para imágenes de estilo anime, desarrollada por el usuario ricecake. A diferencia de un modelo de lenguaje generativo, no emplea ninguna red neuronal: cada caption se ensambla a partir de grupos de frases completas extraídos de captions de entrenamiento reales, siguiendo el estilo de las captions de los modelos Krea 2 Anime-tuned (por ejemplo, "anime illustration of ..., comma phrases, ..."). El usuario proporciona una serie de etiquetas de Danbooru y la herramienta devuelve tantas captions distintas como se soliciten, cada una expresando el conjunto de etiquetas de entrada.

La relevancia de esta herramienta es práctica: permite generar captions de entrenamiento con diversidad léxica y sintáctica para el ajuste fino de modelos de difusión orientados a anime, sin necesidad de GPU ni de un LLM. Funciona únicamente con Python y numpy sobre CPU, con un consumo inferior a 1 GB de RAM y un tiempo de carga de aproximadamente 5 segundos. El repositorio ocupa 0,4 GB e incluye los ficheros de datos junto al código (`capgen.py`), sin dependencias de pyarrow ni de ficheros pickle.

El proyecto se publica bajo licencia MIT y se acompaña de un nodo personalizado para ComfyUI y de una demo en Hugging Face Spaces. Su alcance está deliberadamente acotado: solo genera captions de un único personaje, sobre datos de entrenamiento compuestos mayoritariamente por imágenes `1girl` de Danbooru.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal; ensamblador determinista de frases extraídas de captions reales |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible (las captions se generan en inglés, según el estilo de entrenamiento) |
| Licencia | MIT |
| Formato de pesos | Ficheros de datos propios del repositorio (0,4 GB), con `RUNTIME.json` que lista tamano y sha256 de cada fichero; no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

La herramienta no contiene un modelo entrenado en el sentido habitual. Su funcionamiento se basa en un corpus de captions de entrenamiento reales, del que extrae grupos de frases completas y los recombina para construir nuevas captions que cubran las etiquetas solicitadas. Cada resultado se compone de fragmentos íntegros de captions auténticas, de modo que la sintaxis y el vocabulario reproducen la distribución del corpus original. No hay inferencia neuronal ni generación token a token.

El proceso de ensamblaje admite control fino mediante parámetros. El parámetro `wild` regula la sorpresa de las combinaciones (1,0 selecciona captions donantes de forma uniforme; 0 prioriza donantes ponderados por compatibilidad y rechaza conflictos), mientras que `beta` ajusta la nitidez de esa compatibilidad. `order` permite conservar el orden de frases de una caption real o aplicar un orden aprendido fijo. `mix_look` combina rasgos de pelo, ojos y cuerpo de tres captions distintas, y `distinct_donor_chars` limita a un solo fragmento por personaje nombrado. No se documentan datos sobre volumen del corpus, número de tokens ni procesos de RLHF o DPO, que no aplican a esta arquitectura.

## Capacidades

- Generación de captions en el estilo de entrenamiento de Krea 2 Anime-tuned a partir de etiquetas de Danbooru.
- Producción de múltiples captions distintas para un mismo conjunto de etiquetas, con control del número (`n`), la longitud (`long`, `medium`, `short`) y la semilla para reproducibilidad.
- Comprensión de etiquetas generales, personajes (`kanami (strinova)`) y series (`blue archive`), seleccionando un personaje distinto de la serie por caption cuando hay datos de entrenamiento.
- Exclusión de etiquetas y palabras mediante el prefijo `-` (por ejemplo, `-white background`).
- Autocompletado de etiquetas con categoría de Danbooru, recuento en entrenamiento y recuento de posts (`suggest_info`, `suggest`).
- Trazabilidad de la interpretación de cada entrada mediante `describe` y `explain`, que informan de etiquetas descartadas, rechazadas, en crudo o no materializadas.
- Control de marcas superpuestas en la imagen (`overlay_text`) y de texto sobre objetos de la escena (`scene_text`).
- Uso desde línea de comandos (`python capgen.py "beach, bikini, cat ears" -n 5 --length short --seed 1`) y como biblioteca Python.

## Casos de uso

- Generación de datasets de captioning para ajuste fino de modelos de difusión de anime: la herramienta produce captions variadas y fieles al estilo Krea 2 a partir de las etiquetas de cada imagen de un dataset Danbooru, reduciendo el trabajo manual de anotación.
- Aumento de datos en pipelines de entrenamiento: para un mismo conjunto de etiquetas se pueden generar decenas de captions con `n` alto y semillas distintas, ampliando la diversidad textual sin duplicar imágenes.
- Integración en ComfyUI: el nodo personalizado `ComfyUI-Krea2-Anime-Capgen` permite autocompletar etiquetas y generar captions dentro del propio flujo de trabajo de generación de imágenes, útil para prototipado rápido.
- Normalización y enriquecimiento de metadatos: dado un conjunto de etiquetas de una imagen, la herramienta devuelve una caption en lenguaje natural que puede almacenarse como descripción legible junto al fichero original.
- Exploración de combinaciones de etiquetas: el modo `wild` y el control de `mix_look` permiten estudiar qué combinaciones de rasgos (pelo, ojos, cuerpo) resultan plausibles según la distribución del corpus, útil para investigar sesgos en los datos de Danbooru.
- Filtrado y limpieza de etiquetas: el informe de `describe` clasifica cada entrada como etiqueta, personaje, serie, descartada o rechazada, lo que facilita auditar y depurar listas de etiquetas antes de usarlas en entrenamiento.
- Generación de descripciones en entornos sin GPU: al ejecutarse en CPU con menos de 1 GB de RAM, es adecuada para servidores ligeros o entornos de CI donde no hay acelerador disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- CPU únicamente; no requiere GPU.
- RAM inferior a 1 GB durante la carga y el uso.
- Tiempo de carga de aproximadamente 5 segundos (instancia reutilizable; se recomienda cargar una vez y conservarla).
- Python 3 con numpy (probado con Python 3.12 y numpy 2.5).
- No requiere vLLM, llama.cpp, Ollama ni TGI; la integración es mediante importación directa del módulo `capgen` o la línea de comandos.
- Almacenamiento: 0,4 GB para el repositorio completo.
- Latencia y throughput: no disponibles de forma numérica; la generación es de naturaleza determinista y ligera, sin inferencia neuronal.
- Advertencia de concurrencia: una instancia de `Generator` no es segura para hilos; debe protegerse con un lock si se comparte entre hilos.

## Comparativa con modelos similares

| Herramienta | Enfoque | Requiere GPU | Dependencias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krea2-anime-capgen | Ensamblaje de frases de captions reales | No | Python y numpy | MIT | Hugging Face, ComfyUI, Space |
| Modelos de captioning neuronal (por ejemplo, BLIP, LLaVA) | Red neuronal visión-lenguaje | Sí (o CPU lenta) | Frameworks de deep learning | Variable | Amplia |
| Anotación manual de etiquetas Danbooru | Humano | No | Ninguna | No aplica | No aplica |

No se dispone de datos de rendimiento comparativo con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Solo genera captions de un único personaje: las peticiones multicarácter (`2girls`, `multiple girls`) se rechazan con una advertencia, y `1boy` dispone de muchos menos datos de respaldo.
- Las entradas no vistas en entrenamiento (ni etiqueta, alias, personaje o serie) no se comprenden: se insertan literalmente como frase y se reportan en `s.raw`.
- Las etiquetas de artista y meta (como `highres`) se descartan y se reportan en `s.dropped`.
- Las exclusiones solo funcionan sobre etiquetas y palabras; excluir un personaje, una serie o `1boy` se ignora (`exclude_unsupported`), y una exclusión contenida en una etiqueta requerida se rechaza (prevalece el requisito).
- Sesgo documentado por el autor: las captions generadas contienen con frecuencia "white background" y se inclinan hacia la calificación s de Danbooru (aproximadamente R-12 a R-15). No existe filtro de calificación; el usuario debe excluir los elementos no deseados mediante etiquetas negativas.
- Riesgo de alucinación no aplica en el sentido habitual, pero las combinaciones con `wild` alto pueden producir asociaciones poco plausibles por construcción.
- La instancia de `Generator` no es segura para hilos; en producción concurrente debe protegerse con un lock.
- Aunque la licencia es MIT, el corpus subyacente procede de captions de Danbooru, por lo que conviene revisar las condiciones de uso de esos datos en contextos comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ricecake/krea2-anime-capgen
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ricecake/krea2-anime-capgen
- Nodo para ComfyUI: https://github.com/ricecake000/ComfyUI-Krea2-Anime-Capgen
- Modelo relacionado Krea 2 Anime-tuned Turbo: https://huggingface.co/ricecake/Krea-2-Anime-tuned-Turbo
- Modelo relacionado Krea 2 Anime-tuned Raw: https://huggingface.co/ricecake/Krea-2-Anime-tuned-Raw
