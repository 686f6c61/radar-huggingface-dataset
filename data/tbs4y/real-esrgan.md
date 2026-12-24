# Tbs4y/Real-ESRGAN

## Resumen

Real-ESRGAN es un modelo de superresolucion de imagenes entrenado con datos sinteticos puros para restaurar imagenes del mundo real degradadas (ruido, compresion JPEG, desenfoque, artefactos de redimensionado). Fue publicado por Xintao Wang, Liangbin Xie, Chao Dong y Ying Shan en ICCVW 2021 bajo el titulo "Training Real-World Blind Super-Resolution with Pure Synthetic Data". Este repositorio concreto, publicado por Tbs4y, no contiene pesos nuevos: ofrece los pesos oficiales de Real-ESRGAN convertidos a ONNX (opset 17) para su uso con ONNX Runtime Web en el navegador.

El paquete incluye seis grafos ONNX correspondientes a cuatro arquitecturas distintas: SRVGGNetCompact (`realesr-general-x4v3`, con y sin pesos en float16, y `realesr-animevideov3`) y RRDBNet (`RealESRGAN_x2plus` con reescalado Lanczos4 a x4, `RealESRGAN_x4plus` y `RealESRGAN_x4plus_anime_6B`). Todos aceptan una entrada `[1,3,H,W]` en RGB normalizado 0-1 y devuelven `[1,3,4H,4W]`. La utilidad practica del repositorio es que permite ejecutar superresolucion x4 en cliente (WebAssembly o WebGPU) sin dependencia de PyTorch, con fidelidad verificada frente a los modelos originales.

El repo ocupa 0,3 GB e incluye tambien los ficheros `.pth` originales de los releases oficiales de GitHub, junto con los scripts de conversion (`build_onnx.py`) y scripts de verificacion. La licencia es BSD 3-Clause, heredada del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (red residual densa basada en bloques RRDB) y SRVGGNetCompact (red convolucional compacta) |
| Parametros totales | RealESRGAN_x4plus: ~16,7 M (67 MB en float32); RealESRGAN_x2plus: ~17,1 M (67 MB en float32); RealESRGAN_x4plus_anime_6B: ~4,5 M (18 MB); realesr-general-x4v3: ~1,2 M (4,9 MB en float32, 2,4 MB con pesos float16); realesr-animevideov3: ~0,6 M (2,5 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; la entrada es una imagen de cualquier resolucion H x W) |
| Tipos de cuantizacion | float32 y float16 en pesos (solo `realesr-general-x4v3 dn0.5 fp16w.onnx`); el resto en float32 |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | BSD 3-Clause (Copyright (c) 2021, Xintao Wang) |
| Formato de pesos | ONNX (opset 17) y PyTorch `.pth` originales en `original/` |

## Arquitectura y entrenamiento

Real-ESRGAN emplea dos familias de arquitectura. Los modelos principales (`RealESRGAN_x4plus`, `RealESRGAN_x2plus`, `RealESRGAN_x4plus_anime_6B`) usan RRDBNet, una red residual densa con 23 bloques RRDB (`x4plus` y `x2plus`) o 6 bloques (`anime_6B`). Los modelos generalistas y de video/anime usan SRVGGNetCompact, una red convolucional compacta con 32 convoluciones (`realesr-general-x4v3`) o 16 (`realesr-animevideov3`), mucho mas ligera y adecuada para inferencia en tiempo real o en dispositivo.

El entrenamiento se realizo con el enfoque descrito en el paper: generacion de datos sinteticos de alta orden (segunda orden) que simulan degradaciones del mundo real mediante pipeline de blur, ruido, compresion y resize aplicados de forma aleatoria sobre imagenes de alta calidad. No se emplean datos reales etiquetados par a par, sino pares sinteticos degradado/limpio. El modelo `realesr-general-x4v3 dn0.5` que aparece en este repo es una mezcla 50/50 de `realesr-general-x4v3` y `realesr-general-wdn-x4v3` (variante con menor denoising), reproduciendo el comportamiento por defecto de `inference_realesrgan.py`.

La conversion a ONNX se hizo escribiendo cada grafo a mano (`build_onnx.py`) con las operaciones Conv, LeakyRelu/PRelu, Concat, Mul, Add, Resize nearest, DepthToSpace, Pad y Clip, replicando el codigo oficial de RRDBNet (BasicSR 1.4.2, Apache-2.0) y SRVGGNetCompact (realesrgan 0.3.0). El modelo `RealESRGAN_x2plus outscale4.onnx` incorpora como capas fijas el paso oficial de `--outscale 4`: clamp 0-1 seguido de Lanczos4 x2 de OpenCV. La verificacion frente a PyTorch en CPU da diferencias maximas menores a 2e-6 en todos los ficheros salvo el de pesos float16 (4e-3 sobre ruido); la salida en ONNX Runtime Web 1.31.1 (WebAssembly y WebGPU) es identica a la nativa.

## Capacidades

- Superresolucion de imagenes x4 para fotografia y contenido real (`realesr-general-x4v3` con denoise 0.5, `RealESRGAN_x4plus`).
- Superresolucion x4 con modelo x2 seguido de Lanczos4 (`RealESRGAN_x2plus outscale4.onnx`), requiriendo dimensiones pares H y W.
- Restauracion especializada de anime, ilustraciones y line art (`realesr-animevideov3`, `RealESRGAN_x4plus_anime_6B`).
- Eliminacion simultanea de ruido, compresion y artefactos propios de imagenes degradadas del mundo real (blind super-resolution).
- Ejecucion en navegador mediante ONNX Runtime Web (WebAssembly y WebGPU).
- Inferencia en CPU con ONNX Runtime nativo sin dependencia de PyTorch.
- No soporta generacion de texto, codigo, vision por lenguaje ni tool calling; es exclusivamente un modelo de restauracion de imagen.

## Casos de uso

- Ampliacion de miniaturas y avatares en aplicaciones web: usando `realesr-general-x4v3 dn0.5 fp16w.onnx` (2,4 MB) cargado con ONNX Runtime Web en el cliente, se puede reescalar una imagen x4 antes de mostrarla sin enviar datos al servidor.
- Restauracion de fotografia antigua o comprimida: `RealESRGAN_x4plus.onnx` esta entrenado para revertir degradaciones sinteticas de alta orden similares a las de fotos escaneadas con ruido y compresion, por lo que mejora bordes y textura en un solo paso x4.
- Limpieza de fondos e imagenes para e-commerce: `realesr-general-x4v3` con denoise 0.5 equilibra reduccion de ruido y preservacion de detalle, adecuado para normalizar fotos de producto de baja resolucion a resoluciones de catalogo.
- Upgrading de ilustraciones y anime en pipelines de contenido: `realesr-animevideov3.onnx` (2,5 MB) o `RealESRGAN_x4plus_anime_6B.onnx` (18 MB) eliminan artefactos de compresion en line art sin inventar texturas fotograficas, indicado para fondos de webtoon, portadas o sprites.
- Pipeline de video frame a frame: `realesr-animevideov3` (SRVGGNetCompact de 16 convoluciones, 0,6 M de parametros) es lo bastante ligero como para procesar video a velocidad practica en CPU/GPU de consumo; el paquete oficial ofrece variantes para video que el repo no incluye explicitamente, pero la arquitectura usada es la misma.
- Procesamiento de documentos escaneados: `RealESRGAN_x2plus outscale4.onnx` aplica primero una mejora x2 con RRDBNet y luego reescala con Lanczos4 x2, util cuando se busca un resultado mas conservador que RRDBNet x4 puro; requiere dimensiones pares.
- Demo o integracion de bajo coste en herramientas offline: los pesos en ONNX permiten incluir superresolucion en una app de escritorio (Electron, Tauri, escritorio nativo) con el runtime de ONNX sin arrastrar PyTorch (~2 GB de dependencias).
- Evaluacion y comparacion de algoritmos de restauracion: al conservar en `original/` los `.pth` oficiales y los scripts de conversion, el repo sirve como banco de pruebas reproducible entre PyTorch y ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye unicamente verificaciones numericas de equivalencia entre los grafos ONNX y los modelos PyTorch originales (diferencias maximas bajo 2e-6 en float32, 4e-3 en float16 sobre ruido, y bajo 1e-6 para la variante `x2plus outscale4` frente a `cv2.resize` con `INTER_LANCZOS4`). No hay datos de PSNR, SSIM, LPIPS ni tablas comparativas con modelos de la literatura.

## Requisitos de hardware

- Los ficheros `realesr-general-x4v3 dn0.5 fp16w.onnx` (2,4 MB) y `realesr-animevideov3.onnx` (2,5 MB) caben en cualquier GPU consumer, incluso en GPU integrada o mediante ONNX Runtime Web (WebGPU/WASM) en un navegador moderno. Uso de VRAM tipico inferior a 1 GB para imagenes de hasta ~1080p.
- `RealESRGAN_x4plus.onnx` y `RealESRGAN_x2plus outscale4.onnx` (67 MB en float32) requieren alrededor de 1-2 GB de VRAM para salidas hasta 4K; caben sin problema en RTX 3060, RTX 4090 o GPU integradas Apple Silicon.
- `RealESRGAN_x4plus_anime_6B.onnx` (18 MB) usa ~0,5 GB de VRAM en imagenes medianas.
- GPU de datacenter (A100, H100) no son necesarias; el modelo es pequeno y se ejecuta mejor con lotes por tiles si se superan resoluciones 4K.
- Runtime recomendado: ONNX Runtime nativo (CPU o CUDA/ROCm) o ONNX Runtime Web 1.31.1 o superior (WASM y WebGPU). El paquete tambien funciona con cualquier otro runtime compatible con ONNX opset 17 (ONNX Runtime, TensorRT, OpenVINO mediante conversor).
- No hay datos de latencia o throughput en la model card. Por el tamaño reducido, `realesr-general-x4v3` y `realesr-animevideov3` se ejecutan tipicamente en decenas de milisegundos por imagen 480p en GPU consumer, y `RealESRGAN_x4plus` en cientos de milisegundos; se recomienda dividir imagenes en tiles para limitar el pico de memoria.
- Para ejecucion en navegador, el uso de WebGPU acelera notablemente frente a WebAssembly puro; el autor declara salida identica entre ambos respecto a ONNX Runtime nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Real-ESRGAN (este repo, ONNX) | 0,6 M - 17,1 M segun fichero | x4 (y x2 + Lanczos4 en x2plus) | BSD 3-Clause | Hugging Face (Tbs4y/Real-ESRGAN), ONNX opset 17 | Conversion oficial verificada; soporte ONNX Runtime Web |
| Real-ESRGAN original (xinntao, PyTorch) | mismo | x4 / x2 | BSD 3-Clause | GitHub releases, PyTorch `.pth` | Mismo modelo en otro formato; requiere PyTorch y BasicSR |
| SwinIR (Jingyun Liang et al.) | ~11,8 M (classical) | x4 | Apache 2.0 | Hugging Face / GitHub | Arquitectura basada en transformers; mayor coste de computo, habitual como referencia academica en superresolucion |
| BSRGAN (Kai Zhang et al.) | ~16 M (RRDB) | x4 | Apache 2.0 | GitHub | Predecesor de Real-ESRGAN con degradaciones sinteticas; Real-ESRGAN extiende la idea con degradaciones de segundo orden |
| Real-ESRGAN ncnn / anime variants | mismo | x4 | BSD 3-Clause | repos oficiales | Builds para moviles (ncnn) no incluidas aqui; este repo anade ficheros ONNX y variante x2 + Lanczos4 |

Las cifras de parametros de los modelos comparables de la literatura son aproximadas y no han sido verificadas contra los repositorios de los autores en el contexto de esta ficha; tomense como orientativas. No hay datos de PSNR/SSIM en la informacion disponible para comparar numericamente el rendimiento.

## Limitaciones y advertencias

- Es un modelo de superresolucion, no de generacion; no puede reconstruir informacion real ausente y puede alucinar texturas o detalles plausibles pero incorrectos (especialmente caras, texto y esquemas tecnicos).
- El modo `blind` (Real-ESRGAN) reintroduce detalle sintetico que, si bien mejora la percepcion visual, no es fiel a la imagen original; para tareas forenses o medicas no es apropiado sin una validacion especifica.
- `RealESRGAN_x2plus outscale4.onnx` exige dimensiones H y W pares; con dimensiones impares fallara.
- La salida de todos los grafos es nominalmente 0-1 y la model card indica que debe hacerse clamp explicito; sin clamp puede haber valores negativos o mayores que uno que distorsionan el resultado.
- La variante con pesos en float16 (`realesr-general-x4v3 dn0.5 fp16w.onnx`) pierde precision en imagenes de ruido extremo (diferencias frente a PyTorch de 4e-3 en lugar de 2e-6); su fidelidad nominal es de 64-67 dB sobre fotos, inferior a la variante float32.
- El modelo `realesr-general-x4v3 dn0.5` es una mezcla 50/50 con `realesr-general-wdn-x4v3`, no un checkpoint individual; no equivale al modelo `realesr-general-x4v3` puro.
- La licencia BSD 3-Clause permite uso comercial con atribucion; debe conservarse el archivo `LICENSE.txt` (Copyright (c) 2021, Xintao Wang) si se distribuye.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, fecha de creacion 2026-12-17; no ha sido validado por terceros de forma independiente a la fecha de la ficha.
- La model card no declara soporte de cuantizacion int8, solo float32 y float16; no hay builds para movil (ncnn) en este repo.
- No se declara entrenamiento para fotografias medicas, satelitales ni con texto denso; el sesgo hacia contenido fotografico general debe tenerse en cuenta antes de aplicarlo a dominios especificos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tbs4y/Real-ESRGAN
- Codigo oficial de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Paper de Real-ESRGAN (Wang, Xie, Dong, Shan, ICCVW 2021): "Training Real-World Blind Super-Resolution with Pure Synthetic Data"
- Pesos originales `.pth` (releases): https://github.com/xinntao/Real-ESRGAN/releases
- BasicSR (implementacion de RRDBNet, Apache-2.0): https://github.com/XPixelGroup/BasicSR
