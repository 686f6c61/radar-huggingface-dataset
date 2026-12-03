# nynxz/ml-depth-pro-2

## Resumen

Depth Pro 2 es un modelo de estimación de profundidad monocular métrica desarrollado por Apple Machine Learning Research, publicado bajo el título "Sharp and Temporally Consistent Metric Monocular Depth". El repositorio `nynxz/ml-depth-pro-2` no es el lanzamiento oficial, sino una conversión de los pesos originales de Apple (`.pt`) a formato `safetensors` en `bfloat16`, empaquetada para su uso con el nodo personalizado ComfyUI-AppleDepthPro2 dentro de ComfyUI. Resuelve el problema de obtener mapas de profundidad absolutos (en metros) a partir de una sola imagen o de un fotograma de vídeo, con estimación integrada del campo de visión (FoV) de la cámara.

La conversión ofrece cuatro variantes de tamaño (S, B, L y H+) más un estimador FoV independiente, todas autocontenidas: cada fichero de modelo lleva el estimador FoV compartido bajo el prefijo `fov.*`, de modo que un único fichero colocado en `ComfyUI/models/geometry_estimation/` habilita la estimación métrica completa tanto para imagen como para vídeo.

Es relevante porque reduce el despliegue de un modelo de profundidad de investigación a un único fichero `safetensors` de entre 24M y 872M parámetros, ejecutable en flujos de trabajo de ComfyUI sin dependencias de PyTorch originales. La licencia Apple AMLR restringe el uso a fines de investigación no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de estimacion de profundidad monocular metrica; la model card no detalla el backbone) |
| Parametros totales | 24M (S), 97M (B), 334M (L), 872M (H+) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | bfloat16 (pesos); cabezas de profundidad inversa y FoV ejecutadas en float32 |
| Idiomas soportados | no disponible |
| Licencia | Apple Machine Learning Research Model License (apple-amlr); solo investigacion no comercial |
| Formato de pesos | safetensors (bf16) |

Variantes incluidas en el repositorio:

| Fichero | Variante | Precision |
|---|---|---|
| `geometry_estimation/depthpro2_s_bf16.safetensors` | S (24M + FoV incluido) | bf16 |
| `geometry_estimation/depthpro2_b_bf16.safetensors` | B (97M + FoV incluido) | bf16 |
| `geometry_estimation/depthpro2_l_bf16.safetensors` | L (334M + FoV incluido) | bf16 |
| `geometry_estimation/depthpro2_h_bf16.safetensors` | H+ (872M + FoV incluido) | bf16 |
| `geometry_estimation/depthpro2_focal_bf16.safetensors` | FoV independiente (`DepthPro2-focal`, 24M) | bf16 |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna ni el proceso de entrenamiento del modelo original; únicamente indica que se trata de un modelo de profundidad monocular métrica con consistencia temporal para vídeo, y que incorpora un estimador de campo de visión que permite recuperar profundidad absoluta sin conocer los parámetros intrínsecos de la cámara. Para detalles de arquitectura y datos de entrenamiento hay que remitirse al repositorio oficial de Apple (`apple-aiml-research/ml-depth-pro-2`), no incluido en la información proporcionada.

La modificación respecto al lanzamiento oficial consiste en la conversión de los checkpoints `.pt` de Apple (`apple/DepthPro2`, `depthpro2-{s,b,l,h}` y `depthpro2-fov`) a `safetensors` mediante el script `convert.py` de ComfyUI-AppleDepthPro2, el casteo de pesos a `bfloat16` (precisión de entrenamiento y evaluación en GPU según Apple) y el empaquetado del estimador FoV compartido bajo el prefijo `fov.` en cada fichero. Las cabezas de profundidad inversa y de FoV se ejecutan en `float32` dentro del nodo de ComfyUI.

## Capacidades

- Estimación de profundidad monocular métrica (valores absolutos en metros) a partir de una sola imagen.
- Estimación de profundidad para vídeo con consistencia temporal entre fotogramas.
- Estimación integrada del campo de visión (FoV) de la cámara, lo que elimina la necesidad de conocer los intrínsecos.
- Cuatro variantes de tamaño que permiten ajustar el equilibrio entre precisión y coste computacional.
- Integración en ComfyUI mediante el nodo ComfyUI-AppleDepthPro2, con carga de un único fichero por modelo.
- Uso del estimador FoV de forma independiente (`depthpro2_focal_bf16.safetensors`) con los checkpoints originales sin empaquetar de Apple.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo; es un modelo puramente de visión.

## Casos de uso

- Reconstrucción 3D y fotogrametría: el mapa de profundidad métrica por imagen permite generar nubes de puntos con escala real, útil para modelado de escenas y escaneo.
- Postproducción de vídeo y VFX: la consistencia temporal entre fotogramas facilita la generación de mates de profundidad estables para desenfoque de fondo, composición o relighting.
- Efecto bokeh sintético y desenfoque de profundidad de campo: al disponer de profundidad absoluta y FoV, se puede simular una apertura de cámara coherente con la escena.
- Robótica y navegación: estimación de distancias a obstáculos a partir de una cámara monocular, sin calibración explícita gracias al estimador FoV.
- Realidad aumentada: oclusión correcta de objetos virtuales mediante la profundidad métrica de la escena capturada por la cámara del dispositivo.
- Preprocesado para pipelines generativos en ComfyUI: uso del mapa de profundidad como condicionamiento en flujos de ControlNet o de generación de vídeo dentro del mismo grafo.
- Análisis de escenas y segmentación asistida por profundidad: separación de primer plano y fondo en imágenes o secuencias para tareas de edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Por tamaño de pesos en bf16, las variantes ocupan aproximadamente 48 MB (S, 24M), 194 MB (B, 97M), 668 MB (L, 334M) y 1,7 GB (H+, 872M), a lo que hay que sumar activaciones y el estimador FoV.
- GPU recomendadas: no disponibles en la información proporcionada; cualquier GPU con soporte de bfloat16 y VRAM suficiente para la variante elegida debería poder ejecutar el modelo.
- Cabe en GPU de consumo: sí, previsiblemente todas las variantes en tarjetas con 4 GB o más de VRAM, aunque la cifra exacta no está documentada.
- Opciones de despliegue: ComfyUI mediante el nodo ComfyUI-AppleDepthPro2; no se documentan otros runners (vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de profundidad monocular (por ejemplo, Depth Anything o MiDaS), por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Licencia Apple AMLR: el uso está restringido a fines de investigación no comerciales; cualquier despliegue en producción comercial requiere autorización expresa de Apple.
- Este repositorio es una conversión no oficial de terceros (`nynxz`); no está respaldado por Apple y puede divergir del lanzamiento original.
- No se documentan sesgos conocidos, pero al ser un modelo de visión entrenado con datos no especificados en esta ficha, puede heredar sesgos de su conjunto de entrenamiento.
- Riesgo de error en la estimación de profundidad en escenas con superficies reflectantes, transparentes o sin textura, habitual en modelos monoculares; no cuantificado en la información disponible.
- La precisión métrica depende del estimador FoV; cámaras con distorsiones fuertes o campos de visión atípicos pueden degradar los resultados.
- No se especifican idiomas ni capacidades de texto: no es adecuado para tareas de lenguaje.
- Solo se distribuyen pesos en bf16; no hay cuantizaciones GGUF ni INT8/INT4 documentadas en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nynxz/ml-depth-pro-2
- Repositorio oficial de Apple Depth Pro 2: https://github.com/apple-aiml-research/ml-depth-pro-2
- Licencia del modelo (Apple AMLR): https://github.com/apple-aiml-research/ml-depth-pro-2/blob/main/LICENSE_MODEL
- Nodo ComfyUI-AppleDepthPro2: https://github.com/apple-aiml-research/ml-depth-pro-2 (referenciado en la model card como `ComfyUI-AppleDepthPro2`; no se proporciona URL directa del nodo)
