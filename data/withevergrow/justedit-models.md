# withevergrow/justedit-models

## Resumen

`withevergrow/justedit-models` no es un modelo de lenguaje, sino un repositorio agregado de artefactos ONNX y ficheros de datos que la aplicacion JustEdit (estudio de diseno y PDF que se ejecuta en el navegador) descarga bajo demanda para ejecutar tareas de vision por computador y OCR en el dispositivo del usuario. Lo publica el equipo de Evergrow/JustEdit y su funcion es servir como espejo de redistribucion de modelos abiertos de terceros, a veces convertidos o cuantizados para su uso en el navegador.

El contenido abarca segmentacion de fondo (U²-Net small, U²-Net human segmentation, BiRefNet y BiRefNet lite en fp16 a 1024 px), estimacion de profundidad (Depth Anything V2 Small en 4 bits), deteccion y mapeado facial (MediaPipe face detector, face landmarker y blendshapes), segmentacion multiclase de selfies (MediaPipe), y OCR basado en Tesseract (`tessdata_fast` y `tessdata_best`, 118-119 idiomas) junto con listas de caracteres de PaddleOCR.

Es relevante porque ilustra un patron de despliegue on-device para herramientas creativas en el navegador: el cliente verifica cada fichero contra un SHA-256 y un tamano fijados, sin subir datos a ningun servidor. El repositorio ocupa 1,4 GB y no contiene pesos de modelos generativos ni de lenguaje; cada componente conserva la licencia de su autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo de redes: U²-Net (encoder-decoder con RSU), BiRefNet (transformer bimodal), Depth Anything V2 Small (ViT small + DPT), MediaPipe (CNN ligera de landmarks/segmentacion), Tesseract LSTM y PaddleOCR |
| Parametros totales | No disponible (depende de cada fichero; no se publican recuentos agregados) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de vision y OCR, no de lenguaje) |
| Tipos de cuantizacion | int8 (U²-Net y U²-Net human segmentation), fp16 (BiRefNet y BiRefNet lite), 4-bit (`depth_anything_v2_small_q4.onnx`), pesos enteros de Tesseract `tessdata_best` |
| Idiomas soportados | OCR en 118-119 idiomas via Tesseract; listas de caracteres PaddleOCR para arabe, devanagari, coreano y otros; el resto de modelos no procesa lenguaje |
| Licencia | `other` / `per-file-open-licences`: Apache-2.0 (U²-Net, Depth Anything V2, MediaPipe, Tesseract, PaddleOCR) y MIT (BiRefNet) |
| Formato de pesos | ONNX (`.onnx`), Tesseract `.traineddata`, listas `.dict.txt` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: redistribuye artefactos ya entrenados por sus autores originales. U²-Net emplea una arquitectura encoder-decoder con bloques RSU (Residual U-blocks) para salient object detection; BiRefNet usa un esquema bimodal con backbone transformer para segmentacion de alta resolucion (1024 px); Depth Anything V2 Small es un ViT pequeno con cabecera DPT para profundidad monoculo; MediaPipe aporta CNNs ligeras para deteccion facial, 468 landmarks y blendshapes, y segmentacion multiclase de selfie. Tesseract usa una red LSTM sobre caracteristicas de imagen para reconocimiento de texto.

Las unicas transformaciones aplicadas por el publicador son conversion a ONNX y cuantizacion (int8, fp16, 4-bit) para reducir el tamano de descarga en el navegador. No hay informacion sobre datasets de entrenamiento, numero de tokens, RLHF/DPO ni innovaciones de decodificacion, ya que no se trata de un modelo generativo. La integridad se garantiza mediante SHA-256 y tamano fijados en `assets/data/models.json`, con orden de fuentes: este repositorio (anclado a un commit), la copia original del autor si es byte-identica, y `agents.justedit.io`.

## Capacidades

- Eliminacion de fondo con tres niveles de calidad: U²-Net small (rapido), U²-Net y U²-Net human segmentation en int8 (mas detalle y personas), y BiRefNet/BiRefNet lite en fp16 (mejor calidad, con soporte de GPU).
- Estimacion de profundidad monoculo con Depth Anything V2 Small cuantizado a 4 bits.
- Deteccion facial, extraccion de landmarks y blendshapes con MediaPipe.
- Segmentacion multiclase de selfie (pelo, piel y otras clases) con MediaPipe.
- OCR en 118-119 idiomas con Tesseract, en dos variantes (`fast` y `best`), mas listas de caracteres PaddleOCR para escrituras no latinas.
- Ejecucion integramente on-device: el cliente descarga el fichero solo cuando se usa la herramienta correspondiente y lo conserva localmente; no se sube nada.
- No incluye generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades conversacionales.

## Casos de uso

- Eliminacion de fondo en editor de imagenes web: el usuario sube una foto y el navegador descarga `u2netp.onnx` (rapido) o `birefnet-*.onnx` (mejor calidad) para recortar el sujeto sin enviar la imagen a un servidor.
- Segmentacion de personas para retoque o sustitucion de fondo: `u2net_human_seg-int8.onnx` aísla la figura humana con menor coste computacional que BiRefNet.
- Generacion de mapas de profundidad para efectos de desenfoque o parallax: `depth_anything_v2_small_q4.onnx` produce un mapa de profundidad que la app usa para aplicar bokeh sintetico o animaciones 2.5D.
- Mapas faciales para filtros y edicion de retrato: los ficheros `face_*.onnx` de MediaPipe proporcionan landmarks y blendshapes que permiten alinear, deformar o animar el rostro sin salir del navegador.
- Detalle de pelo y piel en recortes: `selfie_multiclass.onnx` refina mascaras de segmentacion en zonas de transicion (pelo, piel) donde U²-Net suele fallar.
- OCR de PDFs escaneados: `ocr/eng.traineddata` y `ocr/more/*.traineddata` permiten extraer texto de documentos escaneados en 119 idiomas; la variante `best` se usa cuando se requiere mayor precision.
- OCR de escrituras no latinas: las listas `ocr/paddle/*.dict.txt` complementan a Tesseract para arabe, devanagari, coreano y otras escrituras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (IoU, mAP, WER de OCR) ni de latencia/throughput para ninguno de los ficheros.

## Requisitos de hardware

- Inferencia en navegador via ONNX Runtime Web (WebGPU o WASM), sin GPU dedicada obligatoria; los modelos pequenos (U²-Net small, MediaPipe) funcionan en CPU/WASM.
- Los ficheros `pro/birefnet-*.onnx` estan pensados para ejecutarse en tarjetas graficas (la model card indica "on graphics cards"); en CPU pueden ser lentos a 1024 px.
- VRAM estimada: no disponible de forma explicita; por tamano de fichero, BiRefNet fp16 y Depth Anything V2 Small 4-bit son los mas exigentes, mientras que U²-Net int8 y MediaPipe caben holgadamente en cualquier GPU de consumidor e incluso en iGPU.
- Cabe en GPU de consumidor (RTX 3060/4060 en adelante) para BiRefNet; el resto funciona en hardware modesto.
- Despliegue: ONNX Runtime (Web, Python, C++), y para Tesseract el runtime `tesseract.js` o `tesseract` nativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JustEdit models (este repo) | Agregado ONNX de vision/OCR | No disponible | No aplica | per-file (Apache-2.0 / MIT) | Hugging Face + GitHub |
| U²-Net (original) | Segmentacion de saliencia | ~44 M (U²-Net), ~1,1 M (small) | No aplica | Apache-2.0 | GitHub xuebinqin/U-2-Net |
| BiRefNet (original) | Segmentacion de alta resolucion | No disponible | No aplica | MIT | Hugging Face ZhengPeng7/BiRefNet |
| Depth Anything V2 Small (original) | Profundidad monoculo | ~24,8 M | No aplica | Apache-2.0 | Hugging Face depth-anything |

La comparativa directa es limitada porque este repositorio no es un modelo unico sino un paquete de artefactos; frente a cada original, la diferencia principal es la conversion a ONNX y la cuantizacion (menor tamano, posible perdida de precision) y el anclaje por checksum para uso en navegador.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier expectativa en ese sentido es erronea.
- La licencia es `other` con `per-file-open-licences`: el uso comercial depende de la licencia de cada fichero (Apache-2.0 o MIT en su mayoria), pero debe verificarse en `assets/vendor/LICENSES.md` antes de redistribuir o integrar en producto.
- La cuantizacion (int8, 4-bit, fp16) puede degradar la calidad de mascaras y mapas de profundidad respecto a los pesos originales en fp32.
- Los modelos de segmentacion y profundidad pueden fallar en imagenes con oclusiones complejas, pelo fino, transparencias o iluminacion extrema; no se documentan sesgos especificos.
- El OCR de Tesseract tiene precision variable segun idioma, calidad del escaneo y tipografia; la variante `fast` sacrifica exactitud por velocidad.
- Dependencia de la infraestructura de JustEdit (`agents.justedit.io`) y de los pines SHA-256: si un fichero cambia sin actualizar el pin, la verificacion fallara y la app no lo usara.
- No se garantiza soporte ni mantenimiento por parte de los autores originales de los modelos redistribuidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/withevergrow/justedit-models
- Codigo fuente JustEdit: https://github.com/withevergrow/justedit
- Lista de licencias y checksums: https://github.com/withevergrow/justedit/blob/main/assets/vendor/LICENSES.md
- Pines de modelos: https://github.com/withevergrow/justedit/blob/main/assets/data/models.json
- Issues: https://github.com/withevergrow/justedit/issues
- U²-Net: https://github.com/xuebinqin/U-2-Net
- rembg (ONNX de U²-Net): https://github.com/danielgatis/rembg
- BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet
- Depth Anything V2 Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small
- MediaPipe face landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker
- MediaPipe image segmenter: https://ai.google.dev/edge/mediapipe/solutions/vision/image_segmenter
- Tesseract tessdata_fast: https://github.com/tesseract-ocr/tessdata_fast
- Tesseract tessdata_best: https://github.com/tesseract-ocr/tessdata_best
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- JustEdit: https://justedit.io
