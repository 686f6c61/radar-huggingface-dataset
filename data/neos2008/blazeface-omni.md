# neos2008/blazeface-omni

## Resumen

BlazeFace Omni-32 (`v3.0`, variantes `Apex` y `Nano`) es un detector y motor de percepción facial 3D en un único pase, desarrollado por `neos2008` (`zineos/blazeface`) y publicado en Hugging Face. Frente a los detectores faciales clásicos, que se limitan a cajas y 5 puntos clave, este modelo emite en un único tensor empaquetado `[1, 192, H/16, W/16]` las cajas 2D, 5 landmarks con incertidumbre `1σ` (RLE de Laplace), visibilidad/oclusión, pose 3D de cabeza en `SO(3)` expresada como `6D` y un estimador de desenfoque.

El modelo está co-diseñado para megakernels persistentes en GPU (`MegaRT`), Apple Neural Engine y `WebGPU` en navegador, con decodificación nativa `O2O NMS-Free`. Las variantes son extremadamente ligeras: `Apex` con 0,62 M de parámetros (1,26 MB en FP16) y `Nano` con 0,23 M (483 KB en FP16), lo que lo sitúa en la categoría de detección facial de borde (edge AI), donde compite con YuNet y modelos de la familia SCRFD.

Su relevancia ahora radica en que combina tareas que normalmente requieren dos o tres modelos independientes (detección, landmarks, pose 3D) en un único pase con incertidumbre calibrada, y en que ofrece tiempos de inferencia de milisegundos en una L4 con `MegaRT CUDA_SM89` (1,98 ms / 504,6 FPS en `Nano`; 3,35 ms / 298,5 FPS en `Apex` a 640×640).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector facial de un solo pase tipo anchor-free/one-stage con decodificación `O2O NMS-Free`; salida empaquetada `[1, 192, H/16, W/16]` |
| Parametros totales | 624.290 (metadatos Hub); `Apex` 0,62 M; `Nano` 0,23 M |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP32 y FP16 (artefactos ONNX y safetensors); cuantizaciones adicionales no disponibles |
| Idiomas soportados | No aplicable (modelo de visión); no disponibles |
| Licencia | Código y ABI C11: Apache-2.0. Pesos preentrenados: términos no comerciales de los conjuntos de datos (`apache-2.0-code-non-commercial-dataset-weights`) |
| Formato de pesos | `safetensors`, ONNX (`detector.onnx` FP32, `detector-fp16.onnx` FP16), `config.json` |

## Arquitectura y entrenamiento

El modelo es un detector de un solo pase con salida empaquetada: un único tensor de 192 canales a resolución `H/16 × W/16` del que se decodifican simultáneamente cajas 2D, 5 landmarks con incertidumbre `1σ` modelada con una distribución de Laplace (RLE), visibilidad/oclusión, pose 3D de cabeza en `SO(3)` parametrizada como `6D` y una predicción de desenfoque. La decodificación `O2O` (one-to-one) elimina la necesidad de NMS posterior, lo que reduce la latencia y simplifica el pipeline de despliegue. Existe además una variante `O2M` (one-to-many) calibrada en el subdirectorio `/o2m/`.

El entrenamiento utiliza los conjuntos `CUHK-CSE/wider_face`, `300W-LP` y `WFLW`, manteniendo `AFLW2000-3D` como conjunto de evaluación sin solapamiento (`0%`). No se detalla en la información disponible el número de tokens o imágenes, la composición exacta del dataset, ni si se empleó RLHF/DPO (no aplica en un modelo de visión). La innovación técnica destacable es el co-diseño con `MegaRT` (megakernel persistente en CUDA SM89 sin spill a HBM) y la integración con Apple Neural Engine y `WebGPU`.

## Capacidades

- Detección de caras con cajas 2D en una única pasada de red.
- Predicción de 5 landmarks faciales con incertidumbre `1σ` (RLE de Laplace).
- Estimación de visibilidad/oclusión por punto clave.
- Estimación de pose 3D de cabeza en `SO(3)` parametrizada como `6D` (full frame, no requiere recorte previo).
- Estimación de desenfoque de la región facial.
- Decodificación `O2O NMS-Free` nativa (sin post-procesado NMS).
- Ejecución en GPU de borde (CUDA SM89 vía `MegaRT`), Apple Neural Engine y navegador (`WebGPU`).
- Exportación ONNX en FP32 y FP16 para despliegue heterogéneo.
- No dispone de capacidades de texto, tool calling, agentes ni multilingües (es un modelo de visión).

## Casos de uso

- **Autenticación y control de acceso en dispositivos de borde**: el modelo emite caja, landmarks, visibilidad y pose 3D en un único pase (3,35 ms en L4 para `Apex`), suficiente para verificación facial en tiempo real sin NMS ni modelos auxiliares.
- **Seguimiento de mirada y atención en videoconferencia**: la pose 3D en `SO(3)` a 6D y la visibilidad por landmark permiten detectar orientación de la cabeza y oclusiones parciales para métricas de atención en aplicaciones de aula o reuniones.
- **Detección de caras en navegador con WebGPU**: la variante `Nano` (483 KB en FP16) cabe en el presupuesto de descarga de una aplicación web y se ejecuta en `WebGPU` sin backend servidor, útil para editores de imagen o filtros en cliente.
- **Preprocesado para pipelines de reconocimiento facial**: los 5 landmarks con incertidumbre `1σ` permiten alinear caras antes de pasarlas a un modelo de reconocimiento, y la incertidumbre sirve para descartar detecciones de baja calidad.
- **Selección de fotogramas en vídeo**: la salida de desenfoque combinada con visibilidad permite filtrar automáticamente fotogramas borrosos u ocluidos antes de tareas posteriores (por ejemplo, extracción de caras para un dataset).
- **Análisis de calidad de imagen en cámaras de seguridad**: `O2O NMS-Free` y latencias de 1,98 ms (`Nano`) permiten procesar flujos de vídeo de alta resolución en GPU de borde (L4, Jetson) sin cuello de botella en post-procesado.
- **Animación y avatares**: la pose 3D de cabeza en full frame, sin recorte previo, se puede usar para conducir avatares 2D/3D a partir de vídeo de entrada.

## Benchmarks y rendimiento

Datos proporcionados por el autor (configuración `WIDER FACE val` a 640×640 y `AFLW2000-3D`):

| Modelo | Parametros | Tamano artefacto | WIDER 640×640 (Easy / Med / Hard) | WIDER nativo Hard | AFLW2000-3D MAE | Salidas en un pase | NMS-Free |
|---|---|---|---|---|---|---|---|
| RetinaFace-MN0.25 | 0,44 M | 1,7 MB (FP32) | 87,78 / 81,16 / 47,32 | 73,82 | — | Caja + 5pt | No |
| YuNet (OpenCV Zoo) | 0,08 M | 338 KB (FP32) | 83,40 / 82,40 / 70,80 | 75,03 | — | Caja + 5pt | No |
| SCRFD-500M | 0,57 M | 2,5 MB (FP32) | 90,57 / 88,12 / 68,51 | — | — | Solo caja | No |
| SCRFD-500M-KPS | 0,57 M | 2,5 MB (FP32) | 90,97 / 88,44 / 69,49 | — | — | Caja + 5pt | No |
| HopeNet (solo pose 3D, recorte) | 23,9 M | 95 MB (FP32) | — | — | 6,15° (crop GT) | Solo pose 3D | — |
| Omni-32-Nano (`/nano/`) | 0,23 M | 483 KB (FP16) / 949 KB (FP32) | 82,06 / 79,63 / 66,16 | 73,03 | 6,23° (full frame) | Caja + 5pt + RLE `1σ` + Vis + Pose 3D + Blur | Sí (60,47 Hard) |
| Omni-32-Apex (`/` y `/o2m/`) | 0,62 M | 1,26 MB (FP16) / 2,51 MB (FP32) | 90,89 / 87,37 / 70,95 | 78,34 | 6,28° (full frame) | Caja + 5pt + RLE `1σ` + Vis + Pose 3D + Blur | Sí (70,63 Hard) |

Rendimiento en `NVIDIA L4` con `MegaRT CUDA_SM89` (640×640, kernel persistente, 0 spill a HBM):

| Variante | Latencia | Throughput |
|---|---|---|
| Omni-32-Nano | 1,98 ms | 504,6 FPS |
| Omni-32-Apex | 3,35 ms | 298,5 FPS |

## Requisitos de hardware

- VRAM: no se indican cifras explícitas de consumo; por el tamaño de los artefactos (483 KB a 2,51 MB) el modelo cabe en cualquier GPU moderna y en memoria de dispositivo de borde.
- GPU recomendadas: `NVIDIA L4` con `MegaRT CUDA_SM89` (datos medidos por el autor); compatible con Apple Neural Engine y con ejecución en navegador vía `WebGPU`.
- GPU de consumo: sí cabe en cualquier GPU de consumo con soporte CUDA/WebGPU; no se publican cifras específicas para RTX 4090 o similares.
- Opciones de despliegue: runtime `MegaRT` (megakernel persistente CUDA SM89), ONNX Runtime, Apple Neural Engine y `WebGPU` en navegador. No hay referencias a vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: 1,98 ms / 504,6 FPS (`Nano`) y 3,35 ms / 298,5 FPS (`Apex`) en L4 a 640×640.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlazeFace Omni-32 Apex | 0,62 M | No aplica (visión) | WIDER Hard 70,95 (640×640), MAE 6,28° | Código Apache-2.0; pesos no comerciales por términos del dataset | Hugging Face + GitHub |
| SCRFD-500M-KPS | 0,57 M | No aplica | WIDER Hard 69,49 (640×640) | No disponible | OpenCV / InsightFace |
| YuNet | 0,08 M | No aplica | WIDER Hard 70,80 (640×640) | No disponible | OpenCV Zoo |
| RetinaFace-MN0.25 | 0,44 M | No aplica | WIDER Hard 47,32 (640×640) | No disponible | Público |
| HopeNet | 23,9 M | No aplica | Pose 3D MAE 6,15° (crop GT) | No disponible | Público |

Frente a SCRFD-500M-KPS y YuNet, `Apex` añade incertidumbre `1σ`, visibilidad, pose 3D y desenfoque en un solo pase, con `NMS-Free`. Frente a HopeNet, `Apex` obtiene un MAE de 6,28° en full frame con 38× menos parámetros (0,62 M frente a 23,9 M), aunque HopeNet reporta 6,15° sobre recorte GT, por lo que la comparación no es estrictamente equivalente.

## Limitaciones y advertencias

- Pesos preentrenados bajo términos no comerciales de los datasets (`WIDER FACE`, `300W-LP`, `WFLW`): no se permite uso comercial de los pesos sin revisar las condiciones; solo el código y la ABI C11 son Apache-2.0.
- No se han publicado análisis de sesgos demográficos (género, edad, tono de piel) en la información disponible.
- Riesgo de alucinación de detecciones en escenas con oclusiones severas o caras muy pequeñas; la incertidumbre `1σ` y la visibilidad permiten filtrar, pero no eliminan falsos positivos.
- La variante `Nano` reduce notablemente el rendimiento en WIDER Hard (73,03 frente a 78,34 en `Apex`, y 60,47 con `NMS-Free`), por lo que no es adecuada para escenas densas.
- El MAE de pose 3D se reporta en full frame; no hay datos de MAE con recorte GT, lo que limita la comparación directa con HopeNet.
- El modelo es solo de visión: no procesa texto, no tiene capacidades de tool calling, agentes ni multilingües.
- No se publican cifras de consumo de VRAM, latencia en GPU de consumo ni en Apple Neural Engine.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un proyecto muy reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/neos2008/blazeface-omni
- Demo WebGPU: https://zineos.github.io/blazeface/
- GitHub: https://github.com/zineos/blazeface
- Release v3.0.0: https://github.com/zineos/blazeface/releases/tag/v3.0.0
- Dataset WIDER FACE: https://huggingface.co/datasets/CUHK-CSE/wider_face
