# quantum-suite/RealESR-animevideov3-MLX

## Resumen

RealESR-animevideov3-MLX es una conversión a formato MLX del checkpoint Real-ESRGAN AnimeVideo v3, un modelo de superresolución de imágenes especializado en fotogramas de anime. Lo publica el usuario quantum-suite dentro del ecosistema Quantum Suite, y no es un lanzamiento oficial de los autores originales (Xintao Wang et al.): se trata de una conversión de pesos sin reentrenamiento, pensada para ejecutarse en Apple Silicon mediante la librería MLX.

El modelo resuelve un problema muy concreto: reescalar imágenes y fotogramas de anime a 4x manteniendo nitidez y reduciendo artefactos, con un coste computacional lo bastante bajo como para procesar vídeo fotograma a fotograma. Su arquitectura es una SRVGGNetCompact de 16 convoluciones y 621.424 parámetros, lo que lo sitúa en la categoría de modelos ultraligeros de superresolución.

La relevancia de esta ficha es acotada: el repositorio contiene únicamente pesos fp16 en safetensors con disposición MLX, un manifiesto de procedencia y licencia BSD 3-Clause. No hay evaluación de calidad visual publicada, ni benchmarks, ni datos de velocidad o memoria en producción más allá de las pruebas de paridad numérica frente a la implementación oficial en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (familia `compact`), 16 convoluciones |
| Parametros totales | 621.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el repositorio solo incluye pesos fp16 sin cuantizar |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | BSD 3-Clause |
| Formato de pesos | safetensors (fp16, disposición MLX `[out, kH, kW, in]`) |
| Escala de superresolucion | 4x |
| Tamano del checkpoint | 1.247.640 bytes (~1,2 MB) |
| Tensores en el state-dict de origen | 53 |
| SHA-256 del safetensors | `2f07c00773e7d6344ff4032bf64bb5700c903765e6ccd464d1a04b5244e130d8` |
| SHA-256 del `.pth` de origen | `b8a8376811077954d82ca3fcf476f1ac3da3e8a68a4f4d71363008000a18b75d` |
| Libreria | mlx |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

La red es una SRVGGNetCompact con 16 capas convolucionales y 621.424 parámetros, diseñada por los autores de Real-ESRGAN específicamente para vídeo de anime. El checkpoint de origen es `realesr-animevideov3.pth`, publicado en la release v0.2.5.0 del repositorio oficial de Real-ESRGAN (commit master `a4abfb2979a7bbff3f69f58f58ae324608821e27`). No hubo entrenamiento, ajuste fino, mezcla ni poda por parte del publicador de esta conversión.

La conversión consiste en: verificar el SHA-256 del checkpoint PyTorch original, cargar la entrada `params_ema`/`params`, renombrar tensores donde el esquema antiguo de ESRGAN lo requería para los nombres de BasicSR, convertir todos los tensores a float16, transponer los pesos de convolución de `[out, in, kH, kW]` (PyTorch) a `[out, kH, kW, in]` (MLX), permutar los pesos de ConvTranspose y escribir safetensors con los metadatos de procedencia en la cabecera del fichero. El conversor es `tools/anime_convert.py` de Quantum Upscaler, commit `e84d0c0c40ea87acaf6144c4dc94287f2bb7fe56`.

Las pruebas de paridad frente a la referencia oficial en PyTorch (fp32 sobre CPU) dan un error relativo máximo de 1,3e-6 en fp32 y 1,2e-6 con teselado en fp32; en la ruta de producción fp16, la diferencia absoluta máxima es 0,00310 sobre imágenes normalizadas en [0,1]. Las imágenes de prueba son tres recortes de 64x48 y una imagen de 400x336 del webcomic Pepper&Carrot (CC BY 4.0), no fotogramas de anime, por lo que la paridad está verificada numéricamente pero no en el dominio objetivo.

## Capacidades

- Superresolución 4x de imágenes individuales (capturas, ilustraciones, stills de anime).
- Superresolución fotograma a fotograma de vídeo de anime, incluyendo material de 480p o 720p hacia 4K.
- Reducción de artefactos típicos de compresión y escalado en contenido de animación (líneas, degradados planos, contornos definidos).
- Integración en el pipeline de Quantum Upscaler bajo la etapa `anime` y el identificador de catálogo `realesr-animevideov3`.
- Carga mediante la librería MLX en Apple Silicon, con pesos ya transpuestos al layout nativo.
- No soporta tool calling, agentes, razonamiento multietapa ni capacidades de lenguaje: es exclusivamente un modelo de imagen a imagen.

## Casos de uso

- Restauración de capturas de anime: ampliar una imagen suelta de 480p o 720p a 4x con un modelo entrenado para ese dominio, útil para fondos de pantalla, artículos o catálogos. El tamaño de 1,2 MB permite incluirlo en cualquier herramienta de escritorio.
- Reescalado de episodios completos en local: al ser una red de 16 convoluciones, se puede aplicar a cada fotograma de un episodio en un Mac con Apple Silicon sin depender de GPU dedicada, integrándolo en la etapa `anime` de Quantum Upscaler.
- Preprocesado para pipelines de restauración: usar el upscaler como primer paso antes de un modelo de restauración de caras o de limpieza de líneas, ya que el coste por fotograma es mínimo.
- Mejora de material de archivo para edición: subir clips de baja resolución a una resolución de trabajo superior antes de montar, conservando el estilo de dibujo plano del anime.
- Generación de miniaturas y material promocional: ampliar stills de un episodio para portadas, banners o fichas de episodio con un resultado coherente con el estilo original.
- Herramientas de escritorio para macOS: distribuir una utilidad de upscaling de anime que cargue los safetensors directamente con MLX, sin necesidad de convertir pesos en el cliente.
- Procesado por lotes de bibliotecas de imágenes: al no requerir cuantización ni memoria significativa, se puede iterar sobre miles de imágenes en un solo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio únicamente aporta métricas de paridad numérica frente a la implementación oficial de PyTorch:

| Metrica | Resultado |
|---|---|
| Error relativo maximo en fp32 (peor caso) | 1,3e-6 |
| Error relativo maximo en fp32 con teselado | 1,2e-6 |
| Diferencia absoluta maxima en fp16 (imagenes 0..1) | 0,00310 |

No hay evaluación de calidad visual (PSNR, SSIM, LPIPS), ni mediciones de velocidad o memoria en producción, ni resultados de vídeo 4K de extremo a extremo. El campo `recommendedMemoryGB` del manifiesto es un marcador de posición, no una medición.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como medición; el checkpoint ocupa ~1,2 MB y una SRVGGNetCompact de 621.424 parámetros es viable en cualquier GPU moderna, pero no se publica cifra de memoria pico.
- GPU recomendadas: el repositorio está orientado a Apple Silicon mediante MLX. Para PyTorch o chaiNNer se deben usar los ficheros originales del repositorio de Real-ESRGAN, no esta conversión.
- Cabe en GPU de consumo: sí, por tamaño de modelo; no hay lista de GPUs verificadas ni cifras de consumo.
- Opciones de despliegue: MLX (vía Quantum Upscaler, identificador `realesr-animevideov3`). Para vLLM, llama.cpp, Ollama o TGI no aplica, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. El autor indica explícitamente que la velocidad y la memoria pico en producción no están probadas.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RealESR-animevideov3-MLX (esta ficha) | 621.424 | 4x | SRVGGNetCompact, fp16 MLX | BSD 3-Clause | Hugging Face, MLX |
| Real-ESRGAN AnimeVideo v3 original | 621.424 | 4x | SRVGGNetCompact, PyTorch | BSD 3-Clause | GitHub xinntao/Real-ESRGAN |
| Real-ESRGAN x4plus (RRDBNet) | no disponible en esta ficha | 4x | RRDBNet, propósito general | BSD 3-Clause | GitHub xinntao/Real-ESRGAN |
| Real-CUGAN UpCunet | no disponible en esta ficha | 2x/3x/4x | UpCunet, orientado a anime | no disponible en esta ficha | GitHub bilibili/ailab |

La comparación relevante es contra el checkpoint original de PyTorch: mismos pesos y misma arquitectura, con la única diferencia del redondeo a fp16 y la disposición de tensores para MLX. Frente a RRDBNet o Real-CUGAN, esta variante prioriza ligereza y velocidad sobre capacidad de restauración, a costa de un menor poder expresivo.

## Limitaciones y advertencias

- No es un lanzamiento oficial de los autores de Real-ESRGAN; es una conversión de terceros. La atribución y los cambios están documentados en el fichero `NOTICE`.
- Solo se distribuyen pesos fp16; no hay variantes cuantizadas ni versión fp32 en el repositorio.
- Los pesos están en layout MLX. Para PyTorch, chaiNNer u otras herramientas hay que usar los ficheros originales enlazados en la model card.
- La paridad numérica se midió sobre imágenes de un webcomic occidental, no sobre fotogramas de anime; la calidad visual en el dominio objetivo no está evaluada ni publicada.
- No hay mediciones de velocidad, memoria pico ni rendimiento en vídeo 4K de extremo a extremo. El valor `recommendedMemoryGB` del manifiesto es un marcador de posición.
- Riesgo de artefactos en contenido no anime: al estar especializado en animación, puede producir resultados deficientes en fotografía real o en ilustraciones con texturas complejas.
- No hay datos de sesgos: el modelo no genera contenido semántico nuevo, pero puede amplificar patrones o artefactos presentes en la entrada.
- Licencia BSD 3-Clause: permite uso comercial y modificación siempre que se conserve el aviso de copyright, la lista de condiciones y la cláusula de no aval. Conviene revisar el texto completo enlazado en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño declarado de 0.0 GB; la adopción y el mantenimiento por parte del publicador no están contrastados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantum-suite/RealESR-animevideov3-MLX
- Repositorio oficial de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Checkpoint original: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-animevideov3.pth
- Licencia BSD 3-Clause del proyecto original: https://github.com/xinntao/Real-ESRGAN/blob/master/LICENSE
- Paper de Real-ESRGAN (ICCVW 2021): https://arxiv.org/abs/2107.10833
- Real-CUGAN (alternativa para anime): https://github.com/bilibili/ailab
- chaiNNer (herramienta compatible con los pesos originales): https://github.com/chaiNNer-org/chaiNNer
