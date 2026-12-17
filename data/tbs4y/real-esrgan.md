# Tbs4y/Real-ESRGAN

## Resumen

Real-ESRGAN es un modelo de superresolucion de imagenes orientado a escenarios reales con degradaciones desconocidas, desarrollado originalmente por Xintao Wang, Xiaozhe Xie, Wenxiu Dong y Ying Shan (ICCVW 2021). Este repositorio concreto, publicado por Tbs4y, no contiene el modelo en su formato original de PyTorch, sino una conversion a ONNX (opset 17) de los pesos oficiales, pensada para ejecutarse en navegador mediante ONNX Runtime Web.

La conversion cubre cuatro variantes funcionales: dos versiones de `realesr-general-x4v3` (SRVGGNetCompact con 32 convoluciones, a fuerza de denoise 0.5, una en float32 y otra con pesos en float16) y dos versiones de la familia RRDBNet de 23 bloques (`RealESRGAN_x2plus` con paso posterior de reescalado Lanczos4 a x4, y `RealESRGAN_x4plus`). Todas las redes toman una entrada RGB `[1, 3, H, W]` normalizada en 0-1 y devuelven una salida RGB de 4x la resolucion.

La relevancia de esta publicacion es practica: permite desplegar superresolucion de calidad Real-ESRGAN en el cliente (navegador via WebAssembly y WebGPU) sin servidor GPU, con verificacion numerica frente a los modelos PyTorch oficiales (diferencias inferiores a 2e-6 en float32). El repositorio ocupa 0,3 GB e incluye tambien los pesos originales sin modificar y los scripts de conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (32 convs) y RRDBNet (23 bloques), segun variante |
| Parametros totales | No disponible (el repo indica numero de capas, no de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Float32 y float16 (pesos en fp16, computo en fp32); no se documentan INT8 ni otras |
| Idiomas soportados | No aplica (procesamiento de imagen) |
| Licencia | BSD 3-Clause (Copyright 2021, Xintao Wang) |
| Formato de pesos | ONNX (opset 17) y PyTorch `.pth` originales en `original/` |

Variantes incluidas:

| Archivo | Red | Escala | Tamano |
|---|---|---|---|
| `realesr-general-x4v3 dn0.5.onnx` | SRVGGNetCompact | x4 | 4.863.218 bytes |
| `realesr-general-x4v3 dn0.5 fp16w.onnx` | SRVGGNetCompact | x4 | 2.444.503 bytes |
| `RealESRGAN_x2plus outscale4.onnx` | RRDBNet 23 bloques | x2 + Lanczos4 x2 | 66.966.752 bytes |
| `RealESRGAN_x4plus.onnx` | RRDBNet 23 bloques | x4 | 66.940.766 bytes |

## Arquitectura y entrenamiento

El modelo original Real-ESRGAN se entrena con datos sinteticos puros de alta orden (high-order degradation modeling) para simular degradaciones del mundo real: desenfoque, ruido, compresion JPEG y reescalados sucesivos. La red `RealESRGAN_x4plus` y `RealESRGAN_x2plus` emplean RRDBNet (Residual in Residual Dense Block Network) con 23 bloques, mientras que `realesr-general-x4v3` usa SRVGGNetCompact, una arquitectura mas ligera de 32 convoluciones pensada para inferencia rapida.

En esta publicacion ONNX, los grafos se construyen manualmente desde los pesos con operadores Conv, LeakyRelu/PRelu, Concat, Mul, Add, Resize nearest, DepthToSpace, Pad y Clip, siguiendo el codigo oficial de BasicSR 1.4.2 y realesrgan 0.3.0. El modelo x2plus incluye el paso oficial `--outscale 4` (clamp a 0-1 y Lanczos4 x2) como capas fijas, y su pixel unshuffle se implementa como una convolucion one-hot 2x2 de stride 2 exacta. La variante `dn0.5` mezcla al 50/50 los pesos de `realesr-general-x4v3` y `realesr-general-wdn-x4v3`, replicando el comportamiento por defecto de `inference_realesrgan.py`.

## Capacidades

- Superresolucion de imagenes x4 (y x2 con reescalado posterior a x4) sobre entradas RGB normalizadas en 0-1.
- Eliminacion de ruido y artefactos de compresion incorporada en la variante `dn0.5` (denoise strength 0.5).
- Ejecucion en navegador mediante ONNX Runtime Web (WebAssembly y WebGPU), con salida identica a la inferencia nativa.
- Inferencia en CPU con ONNX Runtime en float32.
- Procesamiento por lotes de una imagen por llamada (`[1, 3, H, W]`); no se documenta soporte batch.
- No es un modelo de lenguaje: no tiene generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Mejora de fotos de usuario en aplicaciones web: el modelo puede ejecutarse en el propio navegador via ONNX Runtime Web, subiendo la resolucion x4 de imagenes enviadas por el usuario sin enviar datos a un servidor ni requerir GPU en backend.
- Restauracion de imagenes antiguas o de baja calidad: la variante `realesr-general-x4v3 dn0.5` aplica denoise 0.5, adecuada para fotos con ruido y artefactos JPEG, con un modelo de solo 4,8 MB que cabe en cualquier dispositivo.
- Escalado de miniaturas y avatares en redes sociales: `RealESRGAN_x4plus.onnx` (67 MB) permite generar versiones de alta resolucion de avatares o portadas en pipelines de procesamiento de imagen.
- Up-sampling en pipelines de vision por computador: usar la salida x4 como preprocesado antes de modelos de deteccion o segmentacion que se benefician de mayor resolucion, ejecutandolo en CPU con ONNX Runtime.
- Procesamiento offline en dispositivos sin GPU: la variante fp16w reduce el peso a 2,4 MB manteniendo 64-67 dB de PSNR respecto a la version float32 en fotos, util para aplicaciones de escritorio o moviles con ONNX Runtime.
- Integracion en herramientas de edicion de imagen o visores: el modelo x2plus con outscale4 reproduce exactamente el flujo oficial (x2 + Lanczos4) y puede incrustarse como capa de mejora en un editor web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificaciones numericas frente a los modelos PyTorch oficiales: diferencia maxima inferior a 2e-6 en todos los archivos salvo el de pesos float16 (4e-3 sobre ruido), y diferencia inferior a 1e-6 para `RealESRGAN_x2plus outscale4.onnx` frente a PyTorch x2 seguido de `cv2.resize(..., INTER_LANCZOS4)`. Tambien indica que la salida en ONNX Runtime Web 1.31.1 (WebAssembly y WebGPU) es identica a la nativa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de pesos, las variantes general-x4v3 requieren menos de 10 MB y las RRDBNet alrededor de 67 MB en float32, por lo que caben en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecutarse en CPU o en navegador (WebGPU/WebAssembly), sin necesidad de GPU dedicada.
- Cabe en consumer GPU: si, en cualquier GPU con al menos unos cientos de MB libres; tambien en CPU.
- Opciones de despliegue: ONNX Runtime (CPU y Web), ONNX Runtime Web 1.31.1 (WebAssembly y WebGPU); los pesos originales `.pth` permiten usar el codigo oficial de Real-ESRGAN con PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Real-ESRGAN (este repo, ONNX) | SRVGGNetCompact / RRDBNet | x2, x4 | 2,4-67 MB | BSD 3-Clause | ONNX y PyTorch |
| Real-ESRGAN oficial (xinntao) | SRVGGNetCompact / RRDBNet | x2, x4 | similar | BSD 3-Clause | PyTorch |
| ESRGAN original | RRDBNet | x4 | no disponible | BSD 3-Clause (segun repo original) | PyTorch |
| SwinIR | Transformer | x2, x3, x4, x8 | no disponible | Apache-2.0 | PyTorch |

La comparativa se limita a familias conocidas de superresolucion; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un modelo de lenguaje: no soporta texto, codigo, tool calling ni razonamiento; cualquier uso en esos ambitos es invalido.
- La salida nominal esta en 0-1 pero debe hacerse clamp explicitamente; no hacerlo puede producir valores fuera de rango.
- `RealESRGAN_x2plus outscale4.onnx` requiere dimensiones H y W pares.
- La variante fp16w introduce un error de hasta 4e-3 sobre ruido respecto a float32 (64-67 dB en fotos), aceptable para uso visual pero no para pipelines que exijan precision numerica estricta.
- Riesgo de artefactos y alucinacion visual en imagenes muy degradadas: como todo modelo generativo de superresolucion, puede inventar texturas plausibles que no estaban en la imagen original.
- La licencia BSD 3-Clause permite uso comercial con atribucion y sin endoso; debe conservarse el aviso de copyright de Xintao Wang.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por la comunidad en esta publicacion concreta, aunque los pesos proceden del proyecto oficial.
- No se documentan sesgos ni idiomas porque no aplica a un modelo de vision.

## Enlaces

- Hugging Face: https://huggingface.co/Tbs4y/Real-ESRGAN
- Codigo oficial Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Paper: Wang, Xie, Dong, Shan, "Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data", ICCVW 2021
- BasicSR (arquitectura RRDBNet): paquete PyPI basicsr 1.4.2, Apache-2.0
- Paquete realesrgan 0.3.0 (arquitectura SRVGGNetCompact)
