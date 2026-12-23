# rizamohamed/kinetic-parallax

## Resumen

Kinetic Parallax v2 es un modelo de síntesis de vistas novedosas (novel-view synthesis) desarrollado por rizamohamed que convierte una única fotografía en un barrido de cámara de cuatro segundos siguiendo una trayectoria conocida. No es un modelo de lenguaje: se trata de un sistema de visión por computador orientado a generar movimiento de cámara plausible a partir de una imagen estática y una secuencia de poses, con aplicaciones en robótica, visualización y demostraciones interactivas.

El modelo se distribuye como código y pesos ligeros ejecutables en CPU con NumPy y OpenCV, sin necesidad de GPU. La versión v2 reporta 0,73100 SSIM sobre 164 clips reales de MemoBench a 640 × 360 en los 80 fotogramas posteriores a la imagen de entrada, y el repositorio incluye variantes adicionales (Detail, Pulse, Fusion, Align, Motion y Adaptive) con distintos compromisos entre resolución, calidad y coste computacional.

Su relevancia actual radica en que ofrece una alternativa determinista y de bajo coste a los modelos generativos de image-to-video: en lugar de alucinar contenido, reproyecta la imagen de entrada según una ruta de cámara conocida, lo que resulta útil cuando se necesita control geométrico y reproducibilidad en lugar de realismo generativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (sistema de reproyección geométrica y mezcla de detalles por profundidad; no se especifica una arquitectura de red concreta) |
| Parámetros totales | No disponible (la variante Adaptive declara 163 parámetros) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | No disponible (ejecución en CPU con NumPy y OpenCV; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | Archivos ZIP con código y pesos ligeros (`kinetic-detail.zip`, `kinetic-pulse.zip`, `kinetic-fusion.zip`, `kinetic-align.zip`, `kinetic-motion.zip`, `kinetic-adaptive.zip`) |

## Arquitectura y entrenamiento

La model card describe un sistema de síntesis de vistas novedosas que combina estimación de deriva de cámara, correcciones de pose y mezcla aprendida de detalles de imagen a distintas profundidades. La variante Pulse estima la deriva de cámara en varias ventanas temporales y mezcla detalle procedente de siete proyecciones de profundidad. La variante Fusion combina correcciones de cámara con una mezcla aprendida de detalles a diferentes profundidades. La variante Align se entrena con 19.833 pares de fotogramas para corregir la deriva de cámara. La variante Motion combina dos estimaciones de traslación de cámara. La variante Adaptive, de 163 parámetros, ajusta el detalle fino en función del movimiento de cámara y el contraste local.

No se documenta en la información disponible el número de tokens de entrenamiento (no aplica), la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El entrenamiento y la evaluación se realizan sobre MemoBench, un conjunto de clips reales; en varias variantes se indica que 12 clips se usaron para desarrollo y que el resto se reservó para evaluación, con advertencia de que experimentos anteriores evaluaron esos mismos clips y las escenas pueden solaparse.

## Capacidades

- Generación de vídeo a partir de una sola imagen (image-to-video) siguiendo una trayectoria de cámara conocida.
- Síntesis de vistas novedosas (novel-view synthesis) con control geométrico de la pose de cámara.
- Estimación y corrección de deriva de cámara (variantes Align, Fusion y Pulse).
- Mezcla de detalles por profundidad para reducir el emborronamiento en bordes sin información.
- Ejecución en CPU con NumPy y OpenCV, sin dependencia de GPU.
- Soporte de resolución nativa de 640 × 360 (variante Detail) y 128 × 128 (variantes Pulse, Fusion, Align, Motion y Adaptive).
- Interfaz de notebook en Colab para probar con la carta de calibración o subir una fotografía propia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto, al no ser un modelo de lenguaje.

## Casos de uso

- Visualización de productos en comercio electrónico: a partir de una fotografía fija de un producto se genera un barrido de cámara de cuatro segundos que aporta sensación de profundidad sin necesidad de grabar vídeo real ni de usar un modelo generativo que pueda alterar el aspecto del producto.
- Demostraciones interactivas en webs: el modelo permite convertir una imagen estática en un clip MP4 de 640 × 360 reproducible en el navegador, con coste de cómputo mínimo y sin GPU, adecuado para páginas de producto o portfolios.
- Robótica y planificación de movimiento: al aceptar una ruta de cámara e intrínsecos conocidos, el modelo puede usarse para previsualizar el campo de visión de un robot antes de ejecutar un desplazamiento, verificando que la trayectoria prevista cubre la escena de interés.
- Evaluación de algoritmos de visión: las variantes con puntuaciones SSIM por clip y scripts de reproducción permiten comparar métodos de síntesis de vistas sobre MemoBench con métricas reproducibles y pares de puntuaciones publicados.
- Generación de material de calibración: la carta de calibración sintética del demo sirve para probar pipelines de reproyección y detectar pérdida de nitidez en los bordes durante el giro de cámara.
- Prototipado de efectos de paralaje en postproducción: el modelo genera un movimiento de cámara manual (handheld) a partir de una foto y una ruta predefinida, útil para animar storyboards o fondos en proyectos con recursos limitados.
- Educación en geometría de cámaras: al separar la ruta de cámara, los intrínsecos y la imagen de entrada, el modelo permite ilustrar conceptos de reproyección, deriva de cámara y mezcla por profundidad en entornos de CPU.

## Benchmarks y rendimiento

Los resultados publicados en la model card se refieren a SSIM sobre clips reales de MemoBench. Las cifras comparan variantes del propio modelo y una línea base de repetición de la imagen de entrada.

| Variante | Resolución | Conjunto de evaluación | SSIM | Notas |
|---|---|---|---|---|
| Parallax v2 | 640 × 360 | 164 clips reales, 80 fotogramas tras la entrada | 0,73100 | 12 clips usados para desarrollo |
| Detail | 640 × 360 | 164 clips reales, resolución nativa | 0,73532 (19,693 dB) | SSIM 0,73201 excluyendo el fotograma de entrada |
| v2 (misma resolución que Detail) | 640 × 360 | 164 clips reales | 0,73432 | — |
| Repetición de la entrada | 640 × 360 | 164 clips reales | 0,58637 | Línea base |
| Pulse | 128 × 128 | 84 clips reales excluidos del ajuste | 0,66897 | 0,66483 en los 80 fotogramas predichos; mejora en 55 de 84 clips |
| Fusion | 128 × 128 | 84 clips reales excluidos del ajuste | 0,66645 | 0,66228 excluyendo la imagen de entrada; mejora en 56 clips |
| Align | 128 × 128 | 84 clips reales fuera del ajuste | 0,66049 | Media completa 0,67172 incluyendo 80 clips de entrenamiento |
| Motion | 128 × 128 | 164 clips reales | 0,64905 | 0,64647 en los 120 clips no usados para ajuste |
| Adaptive | 128 × 128 | No disponible | No disponible | Modelo de 163 parámetros para detalle fino |

En la comparativa interna a 128 × 128, Pulse parte de 0,66645 de Fusion; Align parte de 0,65081 de Motion; Motion parte de 0,64622 de Adaptive. El intervalo de confianza del 95 % para la diferencia entre Motion y Adaptive incluye cero, por lo que esa mejora no es concluyente.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU con NumPy y OpenCV, sin GPU.
- VRAM estimada: no aplica; no se requiere VRAM.
- GPU recomendadas: no aplica; no se documenta soporte ni necesidad de GPU.
- Cabe en cualquier equipo consumer: sí, al ejecutarse en CPU.
- Opciones de despliegue: scripts `demo.py` incluidos en cada archivo ZIP, notebook de Colab (`try_parallax.ipynb`) y llamada directa a `benchmark.parallax_pulse.model.predict`, `benchmark.parallax_fusion.model.predict` o `benchmark.parallax_align.model.predict` con una imagen BGR, la ruta de cámara y los intrínsecos.
- Latencia y throughput: no disponibles. La model card no publica tiempos de ejecución por clip.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos externos en la información proporcionada, por lo que la comparativa se limita a las variantes internas del propio proyecto.

| Modelo | Resolución | SSIM | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kinetic Parallax Detail | 640 × 360 | 0,73532 | MIT | ZIP en Hugging Face |
| Kinetic Parallax v2 | 640 × 360 | 0,73100 | MIT | ZIP en Hugging Face |
| Kinetic Parallax Pulse | 128 × 128 | 0,66897 | MIT | ZIP en Hugging Face |
| Kinetic Parallax Fusion | 128 × 128 | 0,66645 | MIT | ZIP en Hugging Face |
| Kinetic Parallax Align | 128 × 128 | 0,66049 | MIT | ZIP en Hugging Face |
| Kinetic Parallax Motion | 128 × 128 | 0,64905 | MIT | ZIP en Hugging Face |

No se han identificado en la información disponible modelos comparables de terceros con métricas publicadas en el mismo conjunto de evaluación.

## Limitaciones y advertencias

- El modelo no genera contenido nuevo: reproyecta la imagen de entrada según una ruta de cámara conocida, por lo que los bordes pueden emborronarse donde la fotografía no aporta información.
- Requiere proporcionar la ruta de cámara y los intrínsecos; no estima la trayectoria a partir de la imagen.
- Los objetos se mantienen estáticos: no modela movimiento de personas, vehículos u otros elementos de la escena.
- Las métricas se evalúan sobre MemoBench y varias variantes advierten de que experimentos anteriores evaluaron los mismos clips y las escenas pueden solaparse, lo que puede inflar las cifras.
- La variante Motion no muestra una mejora concluyente frente a Adaptive (el intervalo de confianza del 95 % de la diferencia incluye cero).
- La licencia MIT permite uso comercial, pero no se documentan garantías ni soporte del autor.
- El modelo solo declara inglés como idioma y no procesa texto, por lo que no es adecuado para tareas de lenguaje.
- No se documentan sesgos conocidos ni tasas de alucinación; al no ser un modelo generativo de contenido, el riesgo de alucinación se limita a artefactos de reproyección en zonas sin información.
- La resolución de salida está limitada a 640 × 360 en la variante Detail y a 128 × 128 en el resto, insuficiente para producción de vídeo en alta definición.
- El repositorio ocupa 0,0 GB y tiene 24 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto con poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/rizamohamed/kinetic-parallax
- Notebook de Colab: https://colab.research.google.com/github/rizamohamedt/kinetic/blob/main/benchmark/parallax_v2/try_parallax.ipynb
- Demo interactiva: https://rizamohamed.com/kinetic/#parallax
- Comparativa de clips: https://rizamohamed.com/kinetic/#comparison
- Código y evaluación v2: https://github.com/rizamohamedt/kinetic/tree/main/benchmark/parallax_v2
- Código y evaluación Detail: https://github.com/rizamohamedt/kinetic/tree/main/benchmark/detail
- Código y evaluación Pulse: https://github.com/rizamohamedt/kinetic/tree/main/benchmark/parallax_pulse
- Puntuaciones Pulse: https://github.com/rizamohamedt/kinetic/blob/main/benchmark/parallax_pulse/scores.csv
- Código y evaluación Fusion: https://github.com/rizamohamedt/kinetic/tree/main/benchmark/parallax_fusion
- Puntuaciones Fusion: https://github.com/rizamohamedt/kinetic/blob/main/benchmark/parallax_fusion/scores.csv
- Código y evaluación Align: https://github.com/rizamohamedt/kinetic/tree/main/benchmark/parallax_align
- Código y evaluación Motion: https://github.com/rizamohamedt/kinetic/tree/main/benchmark/parallax_motion
- Código y evaluación Adaptive: https://github.com/rizamohamedt/kinetic/tree/main/benchmark/adaptive
- Colección Kinetic: https://huggingface.co/collections/rizamohamed/kinetic-6b24057713635b33e9981ee6
- Descarga Detail: https://huggingface.co/rizamohamed/kinetic-parallax/resolve/main/kinetic-detail.zip?download=true
- Descarga Pulse: https://huggingface.co/rizamohamed/kinetic-parallax/resolve/main/kinetic-pulse.zip?download=true
- Descarga Fusion: https://huggingface.co/rizamohamed/kinetic-parallax/resolve/main/kinetic-fusion.zip?download=true
- Descarga Align: https://huggingface.co/rizamohamed/kinetic-parallax/resolve/main/kinetic-align.zip?download=true
- Descarga Motion: https://huggingface.co/rizamohamed/kinetic-parallax/resolve/main/kinetic-motion.zip?download=true
- Descarga Adaptive: https://huggingface.co/rizamohamed/kinetic-parallax/resolve/main/kinetic-adaptive.zip?download=true
