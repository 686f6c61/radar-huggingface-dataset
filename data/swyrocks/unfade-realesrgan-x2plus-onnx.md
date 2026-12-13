# swyrocks/unfade-realesrgan-x2plus-onnx

## Resumen

Real-ESRGAN x2plus (ONNX) es una exportación a formato ONNX del modelo `RealESRGAN_x2plus`, un modelo de superresolución de imágenes desarrollado originalmente por Xintao Wang y colaboradores y publicado en el artículo *Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data* (ICCVW 2021). Esta exportación concreta la mantiene el usuario swyrocks para su uso en Unfade, una aplicación que realiza escalado 2x directamente en el navegador mediante `onnxruntime-web`.

El modelo resuelve el problema de la superresolución ciega en imágenes del mundo real: dado un input degradado por ruido, compresión JPEG, desenfoque o artefactos, genera una versión con el doble de resolución y calidad mejorada. A diferencia de los modelos de superresolución entrenados con degradaciones sintéticas simples, Real-ESRGAN emplea un pipeline de degradación de orden superior que simula condiciones reales, lo que lo hace más robusto en fotografías cotidianas.

La relevancia de esta ficha radica en su formato: un único archivo ONNX de 67,2 MB con dimensiones dinámicas y opset 17, pensado para inferencia en el navegador. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una red convolucional de imagen a imagen. No hay información sobre parámetros totales ni contexto en el sentido habitual de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional (RRDB, basada en ESRGAN) para superresolucion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (exportacion en float32) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | BSD 3-Clause |
| Formato de pesos | ONNX (opset 17, dimensiones dinamicas) |

## Arquitectura y entrenamiento

El modelo original `RealESRGAN_x2plus` emplea una arquitectura de red generativa adversarial basada en RRDB (Residual-in-Residual Dense Block), heredera de ESRGAN. El generador produce una imagen con el doble de resolución espacial, y el discriminador se entrena con un pipeline de degradación sintética de orden superior que incluye desenfoque, ruido, redimensionado y compresión JPEG para aproximar degradaciones del mundo real. El entrenamiento original se documenta en el artículo de ICCVW 2021.

Esta exportación concreta se generó cargando los pesos oficiales `RealESRGAN_x2plus.pth` con spandrel 0.4.2 y exportándolos con `torch.onnx.export` desde torch 2.5.1, usando el script `local-restorer/export_onnx.py` del repositorio de Unfade. La comparación con PyTorch sobre una entrada aleatoria de 48×80 arroja una diferencia absoluta máxima de 2,0e-6, lo que indica una fidelidad numérica muy alta respecto al modelo original. El archivo resultante tiene 67,2 MB y un SHA-256 documentado.

## Capacidades

- Superresolución de imágenes 2x: duplica la altura y la anchura de la imagen de entrada.
- Entrada en formato float32, NCHW, RGB normalizado en [0, 1]; altura y anchura deben ser pares.
- Salida en float32, NCHW, RGB, con el doble de dimensiones que la entrada.
- Dimensiones dinámicas de altura y anchura (opset 17), lo que permite procesar imágenes de distintos tamanos sin reexportar.
- Ejecución en navegador mediante `onnxruntime-web`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente de visión.
- No dispone de modo thinking, visión multimodal ni audio.

## Casos de uso

- Mejora de fotografías en aplicaciones web: el modelo se carga en el navegador con `onnxruntime-web` y permite al usuario subir una imagen y obtener una versión 2x sin enviar datos a un servidor, lo que preserva la privacidad.
- Restauración de imágenes antiguas o de baja resolución: al estar entrenado con degradaciones realistas, corrige artefactos de compresión y desenfoque típicos de escaneos y capturas antiguas.
- Previsualización de imágenes en editores online: se puede aplicar un escalado 2x en cliente antes de operaciones de recorte o filtrado, reduciendo la pérdida de calidad percibida.
- Procesamiento por lotes en el navegador para catálogos pequeños: gracias a las dimensiones dinámicas, se pueden procesar imágenes de distintos tamanos con una sola instancia del modelo.
- Integración en pipelines de diseño web: generar versiones 2x de imágenes de interfaz para pantallas de alta densidad sin depender de un servicio backend.
- Prototipado rápido de superresolución en entornos sin GPU dedicada: al ser un archivo ONNX de 67,2 MB, se puede desplegar en entornos con recursos limitados y ejecutar en CPU o WebGPU.
- Educacion y experimentacion: sirve como ejemplo reproducible de exportación de un modelo PyTorch a ONNX con verificación numérica documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la diferencia máxima absoluta de 2,0e-6 frente a PyTorch sobre una entrada aleatoria de 48×80, que es una medida de fidelidad de la exportación, no un benchmark de calidad de superresolución (PSNR, SSIM, LPIPS, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un modelo convolucional de 67,2 MB en float32, la huella de memoria es moderada, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el modelo está pensado para `onnxruntime-web`, por lo que puede ejecutarse en el navegador con WebGPU o WebGL, así como en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamano del archivo, pero no se confirma en la informacion disponible.
- Opciones de despliegue: `onnxruntime-web` (navegador), ONNX Runtime (CPU/GPU), y cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Real-ESRGAN x2plus (ONNX, esta ficha) | no disponible | no aplica | BSD 3-Clause | ONNX | Hugging Face |
| Real-ESRGAN x2plus (PyTorch original) | no disponible | no aplica | BSD 3-Clause | .pth | GitHub (xinntao/Real-ESRGAN) |
| ESRGAN | no disponible | no aplica | licencia del repositorio original | .pth | GitHub |

No se dispone de datos de rendimiento comparativo (PSNR, SSIM) en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo no es original de swyrocks; todos los créditos corresponden a Xintao Wang et al. y al repositorio Real-ESRGAN.
- La licencia BSD 3-Clause permite uso comercial, pero exige conservar el aviso de copyright y no usar los nombres de los contribuyentes para promocionar derivados sin permiso.
- Al ser un modelo de superresolución, puede introducir artefactos o alucinaciones visuales en regiones con texturas ambiguas o poco representadas en el entrenamiento.
- No se documentan sesgos demográficos ni de otro tipo, pero como modelo de imagen puede amplificar patrones presentes en los datos de entrenamiento originales.
- Limitación de entrada: altura y anchura deben ser pares; no se especifica un tamano máximo de imagen.
- No hay información sobre cuantizaciones disponibles ni sobre rendimiento en distintos backends más allá de la verificación numérica frente a PyTorch.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una exportación reciente y poco validada por la comunidad.
- No se proporcionan idiomas soportados porque no aplica a un modelo de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/swyrocks/unfade-realesrgan-x2plus-onnx
- Repositorio original Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Pesos originales `RealESRGAN_x2plus.pth`: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.1/RealESRGAN_x2plus.pth
- Artículo Real-ESRGAN (ICCVW 2021): no se proporciona enlace directo en la informacion disponible
- Repositorio de Unfade (script de exportación `local-restorer/export_onnx.py`): no se proporciona enlace directo en la informacion disponible
