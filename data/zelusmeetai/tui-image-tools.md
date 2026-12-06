# zelusmeetai/tui-image-tools

## Resumen

Tui AI image tools es un repositorio de modelos de vision por computador empaquetados en formato LiteRT/TFLite para su ejecucion en dispositivos Android, concretamente en la aplicacion Tui AI. No se trata de un modelo de lenguaje ni de un modelo unico, sino de una coleccion de cuatro archivos TFLite que cubren tres tareas distintas: superresolucion, segmentacion de imagen y estimacion de profundidad. El autor, zelusmeetai, no entrena ningun modelo propio: redistribuye exportaciones ya existentes de modelos de referencia de la comunidad.

Los modelos subyacentes son Real-ESRGAN (variante general x4v3) para el reescalado 4x, U-2-Net para la eliminacion de fondo y Depth-Anything-V2 Small para la generacion de mapas de profundidad. Las exportaciones a TFLite proceden de Qualcomm AI Hub Models v0.67.0 y de litert-community, y estan pensadas para ejecutarse sobre aceleradores NPU/GPU en hardware movil. El repositorio ocupa 0,4 GB e incluye los ficheros de licencia originales y sumas de verificacion SHA256.

Su relevancia es practica: ofrece un paquete listo para integrar en pipelines de vision on-device en Android sin necesidad de conversiones adicionales, con licencias permisivas (BSD-3-Clause y Apache-2.0) y pesos ya optimizados para LiteRT. No aporta innovaciones de arquitectura propias ni datos de entrenamiento nuevos; su valor esta en la curaduria y el empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (Real-ESRGAN, U-2-Net) y transformer/encoder de profundidad (Depth-Anything-V2 Small); empaquetado LiteRT/TFLite |
| Parametros totales | no disponible (pesos en TFLite, sin recuento publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision) |
| Tipos de cuantizacion | float32 (exportaciones Qualcomm) y FP16 (u2net_fp16.tflite) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BSD-3-Clause y Apache-2.0 (campo `license: other`, `license_name: bsd-3-clause-and-apache-2.0`) |
| Formato de pesos | TFLite (LiteRT) |

Detalle por archivo:

| Archivo | Tarea | Entrada | Salida | Licencia |
|---|---|---|---|---|
| `real_esrgan_general_x4v3.tflite` | Superresolucion 4x | 128x128 RGB float 0-1 | 512x512 | BSD-3-Clause |
| `u2net_segmentation.tflite` | Eliminacion de fondo | 320x320 RGB float 0-1 | 1x1x320x320 mascara 0-1 | Apache-2.0 |
| `u2net_fp16.tflite` | Eliminacion de fondo (FP16) | 1x3x320x320 NCHW RGB (dividir por max, luego media/std ImageNet) | 1x1x320x320 mascara 0-1 | Apache-2.0 |
| `depth_anything_v2_small.tflite` | Profundidad relativa 2.5D | 1x518x518x3 RGB float 0-1 | 1x518x518x1 profundidad inversa (mas brillante = mas cerca) | Apache-2.0 |

## Arquitectura y entrenamiento

No se aportan datos de entrenamiento propios: el repositorio redistribuye pesos ya entrenados por terceros. Real-ESRGAN es una red generativa adversaria (GAN) para superresolucion que parte de una arquitectura RRDB y se entrena con degradaciones sinteticas realistas; la variante `realesr-general-x4v3` esta disenada para reescalado general de 4x. U-2-Net es una red encoder-decoder con estructura anidada de dos niveles (RSU) orientada a segmentacion de objetos salientes, de la que se deriva la mascara de fondo. Depth-Anything-V2 Small es un modelo de estimacion de profundidad monocular basado en un encoder tipo DINOv2 con decodificador ligero, que produce profundidad relativa inversa.

Las conversiones a TFLite las realiza Qualcomm AI Hub Models v0.67.0 (exportaciones float) y litert-community/U-2-Net (conversion FP16 para el modelo U-2-Net). No hay innovaciones tecnicas propias del autor del repositorio: el trabajo consiste en seleccionar, empaquetar y verificar (SHA256) estos artefactos para la app Android Tui AI.

## Capacidades

- Superresolucion de imagen 4x sobre recortes de 128x128 px (salida 512x512), orientada a mejora de detalle en fotografia general.
- Segmentacion de primer plano / eliminacion de fondo mediante mascara binaria 0-1 a 320x320.
- Estimacion de profundidad relativa monocular a 518x518, util para efectos 2.5D (desenfoque de fondo, parallax, recorte por profundidad).
- Ejecucion on-device en Android con aceleracion NPU/GPU mediante LiteRT.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto.
- No tiene capacidades multilingues ni modo de razonamiento: son modelos puramente visuales.
- Variante FP16 de U-2-Net para reducir huella de memoria en movil.

## Casos de uso

- Eliminacion de fondo en app de edicion fotografica movil: U-2-Net genera la mascara 320x320 y la app la aplica sobre la imagen original; el formato TFLite permite inferencia local sin subir la foto a la nube, lo que reduce latencia y protege la privacidad.
- Mejora de miniaturas y avatares: Real-ESRGAN 4x permite reescalar recortes de 128x128 a 512x512 para mostrarlos nitidos en pantallas de alta densidad sin coste de servidor.
- Efecto retrato con desenfoque de fondo: Depth-Anything-V2 Small produce el mapa de profundidad y la app aplica un desenfoque selectivo segun la distancia estimada.
- Recorte inteligente por profundidad: combinando la mascara de U-2-Net y el mapa de profundidad se pueden separar sujeto y fondo y generar composiciones 2.5D o fondos parallax.
- Previsualizacion offline en apps de fotografia: al ejecutarse en NPU/GPU del dispositivo, las tres tareas funcionan sin conexion, adecuado para apps de campo o con conectividad limitada.
- Pipeline de preprocesado en apps de realidad aumentada: la profundidad relativa y la segmentacion alimentan la colocacion de objetos virtuales sobre el sujeto real.
- Prototipado rapido en Android con LiteRT: los ficheros TFLite se integran directamente en el Interpreter de LiteRT sin conversion adicional, lo que acelera la validacion de ideas de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de PSNR, SSIM, IoU, mIoU ni latencias medidas.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma oficial; el repositorio completo pesa 0,4 GB y los modelos individuales son ligeros (del orden de decenas a pocos cientos de MB), por lo que caben en memoria de moviles modernos.
- GPU recomendadas: no aplica a servidor; el objetivo es NPU/GPU integrada en SoC Android (Qualcomm, MediaTek, etc.) mediante LiteRT.
- Cabe en GPU de consumo: si, aunque el destino es hardware movil; en escritorio puede ejecutarse via LiteRT o TensorFlow Lite.
- Opciones de despliegue: LiteRT/TensorFlow Lite Interpreter en Android; Qualcomm AI Hub para despliegue en NPU Snapdragon; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Tui AI image tools (este repo) | SR 4x + segmentacion + profundidad | 128x128 / 320x320 / 518x518 | BSD-3-Clause + Apache-2.0 | TFLite | Hugging Face, 101 descargas |
| Real-ESRGAN original (xinntao) | Superresolucion 4x | variable | BSD-3-Clause | PyTorch | GitHub |
| U-2-Net original (xuebinqin) | Segmentacion de saliente | 320x320 | Apache-2.0 | PyTorch | GitHub |
| Depth-Anything-V2 (DepthAnything) | Profundidad monocular | variable | Apache-2.0 | PyTorch | GitHub / HF |

La ventaja de este repositorio frente a los originales es el empaquetado TFLite listo para movil; la desventaja es que fija resoluciones de entrada concretas y no ofrece los pesos PyTorch completos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no tiene contexto conversacional ni capacidades de razonamiento.
- Resoluciones de entrada fijas y pequenas (128x128 para SR, 320x320 para segmentacion, 518x518 para profundidad), lo que limita el detalle en imagenes grandes y obliga a recortar o redimensionar.
- La superresolucion 4x sobre recortes de 128x128 puede introducir artefactos en texturas complejas o texto.
- U-2-Net esta especializado en objetos salientes; puede fallar en escenas con multiples sujetos o fondos ambiguos.
- La profundidad es relativa e inversa, no metrica: no sirve para mediciones absolutas.
- Licencia `other` con doble componente (BSD-3-Clause y Apache-2.0): es necesario revisar los ficheros LICENSE incluidos antes de uso comercial, especialmente para las exportaciones de Qualcomm AI Hub.
- Riesgo de sesgos heredados de los datasets de entrenamiento originales (no documentados en la model card).
- No hay garantias de soporte ni mantenimiento por parte del autor; el repositorio es una redistribucion.
- Fechas de creacion y actualizacion en 2026 segun los metadatos, sin historial de versiones documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/tui-image-tools
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- U-2-Net: https://github.com/xuebinqin/U-2-Net
- Depth-Anything-V2: https://github.com/DepthAnything/Depth-Anything-V2
- Qualcomm AI Hub Models: https://github.com/quic/ai-hub-models
- litert-community/U-2-Net: https://huggingface.co/litert-community/U-2-Net
