# tahadhiab/yolo11-ncnn-mobile-suite

## Resumen

YOLO11n NCNN Mobile Suite es un paquete de pesos del modelo YOLO11n de Ultralytics convertidos al formato NCNN y redistribuidos por Taha Dhiab para inferencia en dispositivo (edge). No es un modelo de lenguaje: es una suite de visión por computador que incluye cinco variantes de la familia YOLO11n (detección de objetos, segmentación de instancias, estimación de pose, clasificación de imágenes y detección de cajas orientadas OBB), todas optimizadas para ejecutarse con los backends Vulkan y ARM NEON en Android y Flutter.

El problema que resuelve es la ausencia de un paquete coherente y listo para producción de pesos YOLO11n en NCNN con hashes verificables y flujo de distribución centralizado (OTA ModelOps). Los modelos originales provienen de Ultralytics y la conversión e infraestructura de inferencia de nihui y Tencent NCNN; este repositorio empaqueta esos artefactos bajo licencia AGPL-3.0 con atribución completa.

Es relevante para desarrolladores móviles que necesitan varios pipelines de visión (detección, segmentación, pose, OBB y clasificación) con los mismos nombres de fichero, tamaños predecibles (entre 5,2 y 5,8 MB por binario) y hashes SHA-256 publicados, lo que simplifica la verificación de integridad en despliegues OTA. El repositorio ocupa 0,0 GB y no declara descargas ni resultados de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (CNN de detección de un solo estadio de Ultralytics, variante nano), convertida a NCNN |
| Parametros totales | no disponible (el tamaño del fichero .bin es de 5.249.340 bytes para Detect, 5.755.248 para Segment, 5.749.984 para Pose, 5.626.368 para Classify y 5.329.696 para OBB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; trabaja con imágenes y la resolución de entrada configurada en cada tarea) |
| Tipos de cuantizacion | no disponible de forma explícita; los pesoss se distribuyen en el formato binario NCNN sin cuantizar documentada |
| Idiomas soportados | en, ar (etiquetas de la metadatos; las clases del modelo dependen del dataset COCO de YOLO11) |
| Licencia | AGPL-3.0 |
| Formato de pesos | NCNN: pares `.ncnn.param` (estructura de grafo) y `.ncnn.bin` (pesos) |

## Arquitectura y entrenamiento

Cada variante es la red YOLO11n de Ultralytics, una arquitectura CNN de detección/generación de máscaras orientada a baja latencia, convertida al formato NCNN mediante el pipeline de conversión mantenido por nihui. NCNN es un framework de inferencia en C++ optimizado para plataformas móviles con backends Vulkan (GPU) y ARM NEON (CPU), lo que permite ejecutar los modelos en Android sin CUDA.

No se documentan en la información proporcionada el número de tokens o imágenes de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO (no aplica a un modelo de visión). Los pesos originales provienen del pretraining de Ultralytics sobre el conjunto estándar de clases COCO, pero este repositorio solo redistribuye los ficheros convertidos y no incluye el pipeline de entrenamiento ni ajustes finos propios.

## Capacidades

- Detección de objetos en imágenes y flujos de cámara (`yolo11n.ncnn`), con decodificación de cajas y clases.
- Segmentación de instancias (`yolo11n_seg.ncnn`), que produce máscaras por instancia además de las cajas.
- Estimación de pose y puntos clave (`yolo11n_pose.ncnn`).
- Clasificación de imágenes completa (`yolo11n_cls.ncnn`).
- Detección de objetos con cajas orientadas (OBB, `yolo11n_obb.ncnn`), pensada para objetos rotados.
- Ejecución en dispositivo con backends Vulkan y ARM NEON, orientada a Android y a integración con Flutter.
- Integración con `ncnn-android-yolo11` de nihui para decodificación nativa y captura de cámara (NdkCamera).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Detección de objetos en una app Android de cámara en tiempo real: usar `yolo11n.ncnn` con el backend Vulkan para mantener la inferencia en GPU y reducir el consumo de CPU; la librería `ncnn-android-yolo11` aporta los decodificadores nativos.
- Seguridad industrial y detección de objetos rotados: `yolo11n_obb.ncnn` permite localizar vehículos, contenedores o piezas con cajas orientadas en imágenes aéreas o de cinta transportadora, algo que las cajas alineadas a los ejes no resuelven bien.
- Monitorización deportiva o fisioterapia: `yolo11n_pose.ncnn` detecta puntos clave del cuerpo para contar repeticiones o analizar posturas en vídeo capturado por el móvil.
- Clasificación rápida de productos en el punto de venta: `yolo11n_cls.ncnn` clasifica recortes de imagen con un modelo de 5,6 MB, apto para dispositivos de baja memoria.
- Segmentación de instancias en apps de edición o análisis: `yolo11n_seg.ncnn` genera máscaras por objeto para recortar o contar elementos en escenas complejas.
- Distribución OTA verificable en flotas de dispositivos: el flujo de OTA ModelOps del autor permite descargar las variantes y validar su integridad mediante los hashes SHA-256 publicados, evitando pesos manipulados en flotas remotas.
- Integración en pipelines Flutter con HUD de cámara: la infraestructura V2 Studio y el HUD descritos en la model card permiten usar las cinco tareas con una interfaz común.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ficheros `.bin` de entre 5,25 y 5,76 MB, el modelo es muy ligero y puede ejecutarse en la memoria compartida de móviles y CPUs ARM NEON, además de GPUs Vulkan.
- GPU recomendadas: no especifica GPU de escritorio. El objetivo declarado son dispositivos Android con soporte Vulkan (GPU móvil) y CPUs ARM NEON.
- Cabe en GPU de consumo: no hay datos para GPUs de escritorio (RTX, A100, H100). En MOVIL/edge sí cabe con holgura, dado el tamaño del binario.
- Opciones de despliegue: NCNN (librería C++ en Android mediante `ncnn-android-yolo11`), integración con Flutter y `opencv-mobile`; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no son aplicables a un modelo de visión CNN.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (aprox.) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n NCNN Mobile Suite (esta ficha) | no disponible explícitamente; PCK de 5,2-5,8 MB | n/a (visión) | sin benchmarks publicados en el repo | AGPL-3.0 | Hugging Face y GitHub del autor |
| Ultralytics YOLO11n oficial (PyTorch) | 2,6 M (familia YOLO11n, dato habitual de Ultralytics; no verificado en esta fuente) | n/a | métricas COCO publicadas por Ultralytics | AGPL-3.0 | ultralytics/ultralytics en GitHub |
| nihui/ncnn-android-yolo11 | pesos YOLO11n convertidos a NCNN | n/a | depende de la variante | AGPL-3.0 (en la repo de nihui) | GitHub nihui/ncnn-android-yolo11 |
| YOLOv8n NCNN (variante anterior) | similar, familia nano | n/a | sin datos en esta fuente | AGPL-3.0 | pesos disponibles vía Ultralytics |

Nota: los parámetros y métricas de las alternativas no se han podido verificar en la información proporcionada; se indican como referencia de categoría y deben contrastarse con las fichas oficiales.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos distribuidos exige cumplir las obligaciones de copyleft y publicar el código derivado; no es una licencia permisiva como Apache-2.0 o MIT.
- Los pesos originales son de Ultralytics, sujetos también a su propia política de licencia AGPL-3.0; el repositorio solo redistribuye y convierte, no concede licencia distinta.
- El repositorio ocupa 0,0 GB y declara 0 descargas y 2 likes; no hay evidencia pública de validación en producción más allá de la documentación del autor.
- No se documentan resultados de benchmarks propios; las cifras de precisión/velocidad deben obtenerse del proyecto original de Ultralytics o de mediciones del usuario.
- Los idiomas `en` y `ar` en los metadatos se refieren a la documentación/etiquetas del repositorio, no al idioma del modelo; las clases detectadas corresponden al dataset COCO por defecto y pueden limitar la cobertura en dominios específicos.
- No se especifican umbrales de confianza, tamaño de entrada ni NMS por defecto en la model card, por lo que el usuario debe configurarlos en la integración.
- Al ser un modelo de visión de la familia nano, su precisión en objetos pequeños, oclusiones o escenas densas será inferior a variantes más grandes de YOLO11 (s/m/l/x); no hay datos comparativos en esta fuente.
- Riesgo de alucinación no aplica como en LLM, pero sí existe riesgo de falsos positivos y de detección de objetos no presentes cuando la confianza es baja.

## Enlaces

- Hugging Face: https://huggingface.co/tahadhiab/yolo11-ncnn-mobile-suite
- Repositorio de origen: https://github.com/tahadeab-ai/yolo11-vision-studio
- Release de pesos: https://github.com/tahadeab-ai/yolo11-vision-studio/releases/tag/weights-v1.0.0
- Registro OTA ModelOps: https://github.com/tahadeab-ai/edge-modelops-registry
- ncnn-android-yolo11 (nihui): https://github.com/nihui/ncnn-android-yolo11
- Tencent NCNN: https://github.com/Tencent/ncnn
- opencv-mobile: https://github.com/nihui/opencv-mobile
- Ultralytics: https://github.com/ultralytics/ultralytics
- Contacto: tahadeab60@gmail.com
