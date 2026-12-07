# QingJ01/Texelume

## Resumen

Texelume es una suite de modelos de restauración de imagen y superresolución 4× publicada por QingJ01 bajo licencia BSD-3-Clause. No se trata de un único modelo, sino de un conjunto de cinco pesos especializados que cubren tanto fotografía real como contenido anime 2D/3D, con variantes de gama alta (Pro) y de bajo coste computacional (Plus y Mini). La arquitectura combina dos familias conocidas: NAFNetMini para la variante 1× de restauración nativa y SRVGG/RRDBNet para las variantes 4×, todas ellas derivadas o inspiradas en Real-ESRGAN.

La propuesta diferencial es el anclaje estructural sin GAN (`-S1.pth`), que permite interpolar de forma continua el equilibrio entre nitidez y suavizado mediante el parámetro `--dni` en el rango 0.0–1.0 sin coste adicional de inferencia. Esto resuelve el problema clásico de los modelos GAN de superresolución, que tienden a introducir artefactos y texturas inventadas cuando se fuerzan niveles altos de detalle.

El modelo está pensado para despliegue en dispositivos de consumo: la variante Mini ocupa 15 MB y procesa una imagen de 512×512 en 329 ms sobre una Apple M1 vía MPS, mientras que la variante Plus-Anime procesa 256→1024 en 63 ms. Es relevante para pipelines de restauración de documentos, fotografía y anime donde se necesita control fino del compromiso velocidad/calidad y no se dispone de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNetMini (Mini 1×), SRVGG32 y SRVGG16 (Plus 4×), RRDBNet-23 y RRDBNet-6B (Pro 4×) |
| Parametros totales | Mini: 3,9 M; Plus-Photo: 1,21 M; Plus-Anime: 0,62 M; Pro-Photo: 16,7 M; Pro-Anime: 4,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de imagen; la model card no declara idiomas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | `.pth` (PyTorch), con fichero `WEIGHTS.sha256` para verificación de integridad |

## Arquitectura y entrenamiento

La suite agrupa cinco modelos con arquitecturas distintas según el nivel de calidad. Texelume Mini usa NAFNetMini (3,9 M de parámetros, 15 MB) y se entrenó desde cero sobre un dataset multidominio de 48.000 imágenes, orientado a denoising nativo, deblocking, eliminación de banding en cielos y limpieza de documentos. Las variantes Plus emplean SRVGG de 32 y 16 bloques (1,21 M y 0,62 M de parámetros) y se obtuvieron por post-entrenamiento a partir de `realesr-general-x4v3` y `realesr-animevideov3` respectivamente. Las variantes Pro usan RRDBNet de 23 bloques (16,7 M) y RRDBNet de 6 bloques (4,5 M), derivadas de `RealESRGAN_x4plus` y `RealESRGAN_x4plus_anime_6B`.

La innovación técnica central es el anclaje estructural sin GAN (`-S1.pth`), que acompaña a cada uno de los cinco modelos principales. Este anclaje permite ajustar el parámetro `--dni` entre 0.0 y 1.0 para interpolar de forma continua entre suavizado y nitidez, sin necesidad de reentrenar ni de ejecutar una segunda pasada. El resto de las variantes 4× aplican superresolución con un factor fijo de 4×, mientras que Mini opera a 1× (restauración sin reescalado). No se detalla en la información disponible la composición exacta del dataset de 48K, el número de iteraciones ni si se emplearon pérdidas perceptuales o adversariales más allá de la referencia a DNI y DISTS en los agradecimientos.

## Capacidades

- Superresolución 4× en fotografía real (Plus-Photo y Pro-Photo) y en anime 2D/3D, cómics, lineart y UI (Plus-Anime y Pro-Anime).
- Restauración de imagen a escala 1× con Mini: denoising, deblocking, eliminación de banding en cielos y limpieza de documentos.
- Control continuo del compromiso nitidez/suavizado mediante `--dni` (0.0–1.0) con el anclaje `-S1.pth`, a coste computacional nulo.
- Procesamiento de imágenes de fotografía real: retratos, DSLR, fauna, tejidos, arquitectura y follaje fino (variantes Pro).
- Procesamiento de fotogramas de vídeo y animación (Plus-Anime y Pro-Anime, derivados de `realesr-animevideov3` y `RealESRGAN_x4plus_anime_6B`).
- Ejecución en hardware de consumo vía PyTorch, con soporte verificado en Apple M1 mediante backend MPS.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni procesamiento de lenguaje: es exclusivamente un modelo image-to-image.

## Casos de uso

- Restauración de documentos escaneados: Mini 1× elimina ruido, artefactos de compresión JPEG y banding sin reescalar, preservando el tamaño original del documento y el texto legible; el coste de 329 ms por 512² en M1 lo hace viable para lotes en portátil.
- Mejora de fotografía de archivo y familiar: Pro-Photo 4× recupera detalle en retratos y escenas DSLR con 16,7 M de parámetros; el control `--dni` permite evitar el aspecto "plastificado" típico de los modelos GAN en caras.
- Upscaling de fotogramas de anime para vídeo: Plus-Anime procesa 256→1024 en 63 ms en M1, lo que permite aplicar 4× a secuencias de animación en tiempo casi real sobre hardware de consumo.
- Limpieza de lineart y UI para pipelines de ilustración: Pro-Anime (RRDBNet-6B) está especializado en líneas limpias y bordes definidos, útil para preparar assets de interfaces o cómics antes de vectorizar.
- Preprocesado para pipelines de visión por computador: Mini como paso previo de denoising y deblocking antes de un modelo de detección o segmentación, reduciendo el ruido de entrada sin alterar la resolución.
- Restauración de fauna y naturaleza en fotografía de campo: Pro-Photo está entrenado para pelo de animales, follaje y texturas finas, escenario donde los modelos genéricos suelen perder detalle.
- Despliegue en dispositivos sin GPU dedicada: Plus-Photo (4,88 MB) y Plus-Anime (2,50 MB) caben en cualquier equipo y se ejecutan vía MPS o CPU, adecuados para aplicaciones de escritorio o móviles con presupuesto de memoria mínimo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (PSNR, SSIM, LPIPS, MMLU u otros) sobre conjuntos de validación. Solo se incluyen curvas de rendimiento velocidad-calidad (Pareto) en formato de imagen para M1 MPS, sin valores numéricos de calidad. Los únicos datos cuantitativos disponibles son los tiempos de inferencia:

| Modelo | Resolucion | Tiempo (Apple M1 MPS) | Parametros | Tamano |
|---|---|---|---|---|
| Texelume Mini 1× | 512² | 329 ms | 3,9 M | 15,0 MB |
| Texelume Plus-Photo 4× | 256→1024 | 114 ms | 1,21 M | 4,88 MB |
| Texelume Plus-Anime 4× | 256→1024 | 63 ms | 0,62 M | 2,50 MB |
| Texelume Pro-Photo 4× | 256→1024 | 1,61 s | 16,7 M | 63,91 MB |
| Texelume Pro-Anime 4× | 256→1024 | 562 ms | 4,5 M | 17,10 MB |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para todas las variantes, dado el tamaño de los pesos (entre 2,50 MB y 63,91 MB). Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte PyTorch, incluidas RTX 3060/4090, Apple Silicon (M1/M2/M3 vía MPS) y GPUs integradas. Los tiempos publicados corresponden a Apple M1 MPS.
- Cabe en GPU de consumo: sí, en todas las variantes; incluso en CPU es viable para lotes pequeños.
- Opciones de despliegue: scripts Python del repositorio GitHub (`code/enhance.py`) sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de imagen). La descarga de pesos se realiza con `huggingface_hub` (`hf download QingJ01/Texelume --local-dir weights --include "*.pth"`).
- Latencia y throughput: 63 ms–1,61 s por imagen 256→1024 en M1 MPS según variante; 329 ms por 512² para Mini. No se publican cifras para CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Texelume (suite) | 0,62 M–16,7 M | 1× y 4× | imagen | BSD-3-Clause | Hugging Face + GitHub |
| Real-ESRGAN x4plus | ~16,7 M (RRDBNet-23) | 4× | imagen | BSD-3-Clause | GitHub, pesos públicos |
| Real-ESRGAN anime 6B | ~4,5 M (RRDBNet-6B) | 4× | imagen | BSD-3-Clause | GitHub, pesos públicos |
| Waifu2x | no disponible | 1× y 2× | imagen | MIT (implementaciones) | GitHub, múltiples ports |

Texelume se apoya directamente en Real-ESRGAN: las variantes Pro-Photo y Pro-Anime son post-entrenamientos de `RealESRGAN_x4plus` y `RealESRGAN_x4plus_anime_6B`, por lo que comparten arquitectura y tamaño de parámetros con sus originales. La diferencia frente a Real-ESRGAN es el anclaje `-S1.pth` y el control `--dni`, que permiten modular nitidez sin reentrenar. Frente a Waifu2x, Texelume añade la variante Mini 1× de restauración nativa y cubre fotografía real además de anime. No se dispone de comparación cuantitativa de calidad (PSNR/SSIM/LPIPS) entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se publican métricas de calidad objetivas (PSNR, SSIM, LPIPS) ni comparaciones cuantitativas con Real-ESRGAN o Waifu2x; la evaluación cualitativa queda a cargo del usuario.
- Las variantes 4× derivadas de modelos GAN pueden introducir texturas inventadas y artefactos en zonas de bajo detalle; el parámetro `--dni` mitiga pero no elimina este comportamiento.
- El modelo es exclusivamente de imagen: no procesa texto, audio ni lenguaje, y no soporta tool calling ni agentes.
- No se declaran sesgos demográficos ni de contenido, pero al ser un modelo de superresolución puede amplificar sesgos presentes en los datos de entrenamiento (por ejemplo, en la reconstrucción de rostros).
- No se documenta el dataset de 48K de Mini (composición, procedencia, licencias de las imágenes), lo que limita la evaluación de riesgos de derechos de autor en uso comercial.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero las dependencias (Real-ESRGAN, BasicSR, NAFNet) tienen sus propias licencias que deben verificarse por separado.
- No hay variantes cuantizadas ni formatos GGUF/ONNX publicados; el despliegue requiere PyTorch.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/QingJ01/Texelume
- Repositorio GitHub: https://github.com/QingJ01/Texelume
- Release v1.0.0: https://github.com/QingJ01/Texelume/releases/tag/v1.0.0
- NAFNet: https://github.com/megvii-research/NAFNet
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- BasicSR: https://github.com/XPixelGroup/BasicSR
- LDL: https://github.com/csjliang/LDL
- DISTS: https://github.com/dingkeyan93/DISTS
- DNI: https://github.com/xinntao/DNI
