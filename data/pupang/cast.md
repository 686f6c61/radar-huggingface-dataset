# pupang/CAST

## Resumen

CAST (siglas no desarrolladas en la información disponible) es un modelo de investigación para captura de movimiento (motion capture) en tiempo real a partir de vídeo monoculo, con la particularidad de que transfiere el movimiento recuperado a personajes con topologías de esqueleto arbitrarias. Lo firman Pu Pang, Zhongfei Qing, Ling-Hao Chen, Songnan Li, Hua Huang y Bo Hu, y se presenta en ICLR 2027 según la model card.

El problema que aborda es doble: estimar movimiento humano desde una sola cámara y remapearlo a rigs cuyo esqueleto no coincide con el humanoide estándar, algo habitual en pipelines de animación de personajes. La propuesta combina un backbone visual congelado de tipo DINO (DINOv2 o DINOv3) con un módulo entrenable al que la model card denomina GRACE, y publica variantes orientadas a streaming causal fotograma a fotograma y a completado de fotogramas enmascarados con atención bidireccional.

Es relevante ahora porque la model card publica checkpoints listos para usar con configuraciones apareadas, incluyendo una ruta de captura en vivo (CAST Live y CAST Remote Live) integrada con Blender, y porque el proyecto se libera bajo licencia MIT en el código y los pesos, aunque el backbone DINO debe obtenerse por separado bajo su propia licencia. El repositorio de Hugging Face ocupa 1,9 GB y contiene siete checkpoints.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No convencional de lenguaje: backbone visual DINOv2/DINOv3 congelado más módulo entrenable (GRACE) para recuperación y retargeting de movimiento; no disponible el detalle interno |
| Parámetros totales | No disponible (los checkpoints excluyen el backbone DINO congelado) |
| Parámetros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible; en modo causal procesa fotograma a fotograma en streaming |
| Tipos de cuantización | No disponible (solo se publican checkpoints en PyTorch `.pt`) |
| Idiomas soportados | No disponible (el modelo no procesa texto) |
| Licencia | MIT (los pesos DINOv2/DINOv3, separados, bajo sus propias licencias) |
| Formato de pesos | PyTorch `.pt` con diccionario que contiene `model_state` y `global_step` |
| Pipeline | `other` (motion-capture, character-animation, computer-vision) |
| Tamaño del repositorio | 1,9 GB |
| Resolución de entrada | 224 o 256 píxeles según checkpoint |

Checkpoints publicados:

| Archivo | Configuración | Entrada | Paso de entrenamiento |
|---|---|---|---|
| CAST_B_dinov2.pt | `CAST_B_dinov2.yaml` | 224 | 6000 |
| CAST_B_dinov3.pt | `CAST_B_dinov3.yaml` | 256 | 6000 |
| CAST_B_dinov2_no_grace.pt | `CAST_B_dinov2_no_grace.yaml` | 224 | 6000 |
| CAST_B_dinov3_no_grace.pt | `CAST_B_dinov3_no_grace.yaml` | 256 | 6000 |
| CAST_L_dinov3.pt | `CAST_L_dinov3.yaml` | 256 | 6000 |
| CAST_B_dinov3_causal.pt | `CAST_B_dinov3_causal.yaml` | 256 | 3000 (fine-tuning) |
| CAST_B_dinov3_mask_completion.pt | `CAST_B_dinov3_mask_completion.yaml` | 224 | 3000 (fine-tuning) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que el modelo se apoya en un backbone visual DINOv2 o DINOv3 congelado, que no se incluye en los checkpoints y debe descargarse aparte siguiendo la guía de assets del repositorio de código. La nomenclatura `_B` y `_L` de los archivos sugiere variantes de tamaño base y large del backbone, aunque la model card no explicita el mapeo ni el recuento de parámetros. Los nombres `_no_grace` indican la existencia de un componente llamado GRACE que puede desactivarse seleccionando el checkpoint y la configuración correspondientes.

Se publican dos regímenes de inferencia: uno de atención bidireccional, representado por el checkpoint `CAST_B_dinov3_mask_completion.pt`, destinado al completado de fotogramas enmascarados y no apto para streaming causal de un solo fotograma; y uno causal, `CAST_B_dinov3_causal.pt`, pensado para captura fotograma a fotograma en CAST Live y CAST Remote Live. Tanto el causal como el de mask completion son modelos afinados, y sus pasos (3000) se refieren al ajuste fino sobre los base (6000). No se dispone de datos sobre número de tokens, composición del conjunto de entrenamiento, uso de RLHF/DPO ni sobre innovaciones técnicas como decodificación especulativa o atención lineal; la model card remite al artículo de arXiv y al repositorio de código para esos detalles.

## Capacidades

- Recuperación de movimiento humano a partir de vídeo monoculo.
- Retargeting a personajes con topologías de esqueleto distintas, que es la contribución central declarada en el título.
- Streaming causal fotograma a fotograma en tiempo real (checkpoint causal, CAST Live y CAST Remote Live).
- Completado de fotogramas enmascarados con atención bidireccional (checkpoint de mask completion, con `use_mask_frame_token: true`).
- Variantes sin el módulo GRACE para ablación o despliegue simplificado.
- Integración con Blender documentada en el repositorio de código.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión semántica, tool calling, uso de agentes, multilingüismo, visión general, audio ni modo de pensamiento.

## Casos de uso

- Animación de personajes en producción: el modelo convierte una captura de vídeo monoculo en movimiento aplicable directamente a un esqueleto no humanoide, lo que evita rediseñar el clip a mano para cada rig.
- Captura de movimiento en tiempo real para actuación en vivo: el checkpoint causal permite procesar fotograma a fotograma con las utilidades de CAST Live, adecuado para sesiones de realización virtual o streamings interactivos con retardo bajo.
- Previsualización en Blender: el repositorio incluye flujo y documentación para Blender (`blender/README.md` y `blender/remote/README.md`), de modo que se puede usar como previsualizador de captura antes de renderizados definitivos.
- Prototipado de rigs en videojuegos: al soportar topologías arbitrarias, sirve para validar la calidad de un esqueleto propio antes de invertir en un pipeline de captura dedicado.
- Completado de secuencias con oclusión: el checkpoint de mask completion permite rellenar fotogramas faltantes en una pista de vídeo, útil como paso de limpieza en material archivado.
- Investigación en retargeting esquelético: las variantes con y sin GRACE, y con DINOv2 frente a DINOv3, permiten reproducir ablaciones comparando tamaño de backbone y entrada (224 frente a 256).
- Pilotaje de producto interior: el checkpoint de menor resolución (224) y tamaño base ofrece una configuración de prueba rápida para evaluar la viabilidad de una idea antes de pasar a la variante large con DINOv3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño del backbone DINOv2/DINOv3 elegido y del tamaño `_B` o `_L` del checkpoint, que se cargan por separado.
- GPU recomendadas: no disponible; el artículo y el repositorio no indican modelos concretos. Las herramientas de captura en directo (CAST Live, CAST Remote Live) sugieren una GPU capaz de sostener inferencia fotograma a fotograma, sin que se especifique cuál.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: el proyecto proporciona código propio basado en PyTorch (`torch.load` con `weights_only=True`, carga mediante `load_trainable_state_dict`), con utilidades para Blender y para captura en directo o remota; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ni aplican por tratarse de un modelo de visión y movimiento, no de texto.
- Latencia y throughput: no disponible. El checkpoint causal está diseñado explícitamente para streaming en tiempo real, pero no se publican cifras de FPS.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| CAST (pupang) | Recuperación de movimiento monoculo con retargeting a topología arbitraria | Vídeo, 224/256 px | MIT en pesos y código; backbones DINO aparte | Hugging Face + GitHub + arXiv |
| Modelos alternativos en la categoría | No disponible en la información proporcionada | — | — | — |

No se ofrecen modelos comparables en la información disponible.

## Limitaciones y advertencias

- Los checkpoints no incluyen el backbone DINO; hay que descargar DINOv2 o DINOv3 y sus pesos por separado, con las licencias que cada uno fije, lo que introduce un requisito de terceros no cubierto por la licencia MIT del proyecto.
- Los nombres de archivo y las configuraciones están acoplados: cargar un checkpoint con la configuración de otro produce un modelo mal configurado. En particular, el checkpoint de mask completion exige `data.image_size: 224` y `use_mask_frame_token: true`, mientras que el resto de checkpoints DINOv3 usan 256.
- El checkpoint de mask completion no está pensado para streaming causal de un solo fotograma; para captura en directo debe usarse el checkpoint causal.
- La información disponible no detalla sesgos del modelo. Por la naturaleza de la tarea (voz/monocular motion capture) los riesgos típicos serían oclusiones, proporciones corporales fuera de distribución, ángulos extremos y ruido de cámara, pero conviene tomarlos como expectativas razonables, no como datos documentados aquí.
- No se documenta el comportamiento con más de una persona, con esqueletos muy alejados del humanoide o con manos y rostro a baja resolución.
- No se publican cifras de latencia, throughput ni comparativas de calidad frente a otros métodos de motion capture.
- Es un modelo de investigación: 0 descargas y 0 likes en Hugging Face en el momento de la consulta, publicados recientemente (23 de diciembre de 2026), con solo 6000 pasos de entrenamiento base (o 3000 en los afinados). Escaso respaldo empírico y validación externa.
- Licencia MIT en los archivos del repositorio, pero la licencia efectiva del producto final depende del backbone DINO incluido por separado; verificar dichas licencias antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pupang/CAST
- Página del proyecto: https://fankewen.github.io/CAST/
- Código: https://github.com/fankewen/CAST
- Artículo: https://arxiv.org/abs/2610.14856
- Guía de instalación y backbones: https://github.com/fankewen/CAST/blob/main/docs/installation.md
