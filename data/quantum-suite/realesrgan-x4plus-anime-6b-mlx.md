# quantum-suite/RealESRGAN-x4plus-anime-6B-MLX

## Resumen

RealESRGAN-x4plus-anime-6B-MLX es una conversión no oficial del checkpoint `RealESRGAN_x4plus_anime_6B.pth` de Real-ESRGAN al formato MLX, empaquetada por el usuario quantum-suite para su uso en Apple Silicon. Real-ESRGAN es un modelo de superresolución ciega (blind super-resolution) desarrollado por Xintao Wang, Liangbin Xie, Chao Dong y Ying Shan, publicado en ICCVW 2021. Esta variante concreta está especializada en ilustración y anime, y realiza un reescalado de factor 4×.

El repositorio no contiene un modelo de lenguaje ni un transformer generativo: es una red convolucional RRDBNet de 6 bloques residuales-en-residuales densos, con 64 características y 32 canales de crecimiento, y tan solo 4,5 millones de parámetros. Los pesos originales en float32 (17,9 MB) se han convertido de forma determinista a safetensors float16 en disposición MLX (8,95 MB, 192 tensores), transponiendo las convoluciones 4-D de `[out, in, kH, kW]` a `[out, kH, kW, in]`. No hay reentrenamiento, ajuste fino ni mezcla de pesos.

Su relevancia es acotada: no es un lanzamiento oficial de los autores de Real-ESRGAN, sino una pieza de infraestructura interna del ecosistema Quantum Suite (Quantum Image Studio, "Illustration upscaler"). Resulta útil para quien quiera ejecutar el upscaler de anime de Real-ESRGAN de forma nativa en macOS con chip Apple Silicon mediante MLX, evitando la ruta PyTorch. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (6 residual-in-residual dense blocks, 64 features, 32 growth channels) |
| Parametros totales | 4,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float16 sin cuantizar |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BSD 3-Clause (Copyright (c) 2021 Xintao Wang) |
| Formato de pesos | safetensors float16, disposición MLX (192 tensores) |
| Factor de escala | 4× |
| Tamaño del checkpoint | 8.953.054 bytes (≈ 8,95 MB) |
| SHA-256 del safetensors | `4ad32dbe999d5f8fdc947d4494e51381f54694ecb89348170899f587e0b22d78` |
| Librería | mlx |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

La red es una RRDBNet, la arquitectura introducida por ESRGAN y reutilizada por Real-ESRGAN. Consta de 6 bloques residuales-en-residuales densos (RRDB) con 64 canales de características y 32 canales de crecimiento, lo que da un total de 4,5 millones de parámetros. Es una red puramente convolucional orientada a superresolución de imágenes, no un transformer ni un modelo generativo de texto.

El entrenamiento original de Real-ESRGAN, descrito en el paper de ICCVW 2021, emplea un pipeline de degradación sintética pura para simular distorsiones del mundo real (desenfoque, ruido, compresión JPEG, etc.) y combina pérdidas perceptuales y adversarias. La variante `x4plus_anime_6B` está especializada en ilustraciones y anime. En este repositorio no se ha realizado ningún entrenamiento adicional: la conversión es determinista y se limita a reordenar tensores, renombrarlos sin cambios y convertir de float32 a float16. No se documenta en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento original.

## Capacidades

- Superresolución de imágenes con factor de escala 4×, orientada a ilustración, anime y arte digital.
- Superresolución ciega (blind super-resolution): maneja degradaciones del mundo real simuladas durante el entrenamiento original.
- Entrada y salida de imagen (pipeline image-to-image); no procesa texto ni audio.
- Ejecución nativa en Apple Silicon mediante MLX, con pesos en disposición de convolución `[out, kH, kW, in]`.
- Integración con las aplicaciones de Quantum Suite a través de su almacén de modelos compartido.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni modo thinking: es un modelo puramente visual.

## Casos de uso

- Mejora de ilustraciones y fan art: el modelo reescala una imagen de entrada 4×, adecuado para limpiar y ampliar dibujos de baja resolución antes de imprimir o publicar en redes.
- Preparación de assets para videojuegos indie: ampliar sprites, fondos y arte conceptual de baja resolución para integrarlos en motores con requisitos de tamaño mayores.
- Restauración de scans de manga y cómic: al estar especializado en anime, reduce el ruido y el aliasing típicos de escaneos comprimidos en JPEG.
- Pipeline de previsualización en apps macOS: gracias a su reducido tamaño (8,95 MB) y a su consumo de memoria medido (≈ 1,4 GB de pico para una salida de 1024×1024), puede incrustarse en aplicaciones de escritorio para Apple Silicon sin dependencias de PyTorch.
- Ampliación de miniaturas y avatares: útil para generar versiones de mayor resolución de imágenes de perfil o portadas en un flujo por lotes.
- Prototipado de investigación en superresolución: al ser una conversión determinista y verificable (SHA-256 documentado), sirve como referencia reproducible para comparar implementaciones MLX frente a la original en PyTorch.
- Upstream de un visor o editor de imágenes: integrable como paso de post-procesado tras un modelo de generación de imagen para aumentar la resolución del resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente una validación funcional: un recorte de foto de 256×256 ampliado ×4 a través del motor de la app Quantum, con salida de 1024×1024 finita y distinta de un reescalado bicúbico. No se publica ninguna evaluación de calidad (PSNR, SSIM, LPIPS) en este repositorio.

## Requisitos de hardware

- Memoria unificada recomendada: 4 GB; pico medido ≈ 1,4 GB para una salida de 1024×1024.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores) con soporte MLX.
- Cabe holgadamente en cualquier Mac con chip Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- No está pensado para GPU NVIDIA/AMD: para esas plataformas deben usarse los pesos originales en PyTorch desde los releases de Real-ESRGAN.
- Opciones de despliegue: aplicaciones de Quantum Suite mediante su almacén de modelos compartido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Factor de escala | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RealESRGAN-x4plus-anime-6B-MLX (este) | 4,5 M | 4× | safetensors float16 (MLX) | BSD 3-Clause | Hugging Face (no oficial) |
| RealESRGAN_x4plus_anime_6B (original) | 4,5 M | 4× | PyTorch `.pth` float32 | BSD 3-Clause | Releases de GitHub de xinntao/Real-ESRGAN |
| Real-ESRGAN x4plus (general) | no disponible en la información | 4× | PyTorch `.pth` | BSD 3-Clause | Releases de GitHub de xinntao/Real-ESRGAN |
| ESRGAN (predecesor) | no disponible en la información | 4× | PyTorch | no disponible | Repositorio de GitHub de xinntao/ESRGAN |

La comparación de rendimiento frente a estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial de los autores de Real-ESRGAN; es una conversión de terceros (quantum-suite) y debe tratarse como tal.
- El repositorio tiene 0 descargas y 0 likes, sin evaluación de calidad publicada; su fiabilidad en producción no está contrastada por la comunidad.
- Específico para anime e ilustración: su uso sobre fotografías reales puede dar resultados inferiores al modelo general `x4plus`.
- La conversión a float16 puede introducir pequeñas diferencias numéricas frente a los pesos originales en float32.
- Los pesos están en disposición MLX (`[out, kH, kW, in]`); no son directamente compatibles con PyTorch sin reconversión.
- No procesa texto ni lenguaje: no aplican sesgos lingüísticos, pero sí posibles artefactos visuales propios del upscaling (sobresuavizado, halos, pérdida de detalle fino).
- Licencia BSD 3-Clause: permite uso comercial con atribución y sin endosar al autor original; debe conservarse el aviso de copyright de Xintao Wang y el archivo NOTICE.
- No se documenta el comportamiento con imágenes de entrada de gran tamaño más allá del caso validado de 256×256 → 1024×1024.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantum-suite/RealESRGAN-x4plus-anime-6B-MLX
- Repositorio original de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Release del checkpoint original (v0.2.2.4): https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.2.4
- Descarga directa del checkpoint original: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth
- Paper de Real-ESRGAN (ICCVW 2021): https://arxiv.org/abs/2107.10833
