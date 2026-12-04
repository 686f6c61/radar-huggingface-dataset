# SarthakRawool/Wan2.2-TI2V-5B-MLX-8bit-LowMem

## Resumen

Wan2.2-TI2V-5B-MLX-8bit-LowMem es una compilación no oficial, cuantizada a 8 bits y empaquetada en formato MLX, del modelo Wan 2.2 TI2V 5B desarrollado por Wan-AI (el equipo de generación de vídeo de Alibaba). Se trata de un modelo de difusión de tipo transformer (DiT) que unifica generación de vídeo a partir de texto (text-to-video) y a partir de imagen (image-to-video) en un único conjunto de pesos. Esta versión concreta la publica el desarrollador independiente SarthakRawool como motor de inferencia para el proyecto Shuttrr, orientado a ejecutar modelos grandes de vídeo en Macs con Apple Silicon de memoria limitada.

El problema que resuelve es práctico: la release oficial ocupa unos 34 GB en sus componentes principales, lo que la hace inviable en equipos de 16 GB de memoria unificada. Esta build reduce el conjunto a 14,3 GB en disco (13,3 GiB) cuantizando el transformer de difusión y el codificador de texto umT5-XXL a 8 bits, manteniendo el VAE en fp32. Con ello es posible generar clips de 704x1280 y 25 fotogramas con 30 pasos en aproximadamente 10 minutos y un pico de 5,4 GB en un MacBook de 16 GB con chip M5.

Es relevante porque demuestra que la generación de vídeo de gama alta puede ejecutarse en hardware de consumo Apple sin recurrir a swap, mediante técnicas de decodificación por teselas del VAE y de streaming de bloques del transformer desde el SSD. No es un checkpoint compatible con diffusers ni ComfyUI: es un formato propio descrito por un manifiesto `shuttrr.json`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con VAE de 48 canales latentes y compresión espacial 16x16; codificador de texto umT5-XXL |
| Parámetros totales | no disponible (dim 3072, 30 bloques en el DiT) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el prompt se codifica una vez con umT5) |
| Tipos de cuantización | 8 bits (MLX affine, group size 64, escalas bf16) en capas lineales de atención y FFN del DiT y en el codificador umT5; VAE en fp32 |
| Idiomas soportados | no disponible (el prompt se procesa con el tokenizador umT5-XXL) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en layout MLX, empaquetado propio Shuttrr (`shuttrr.json`); no compatible con diffusers ni ComfyUI |

## Arquitectura y entrenamiento

El modelo base Wan 2.2 TI2V 5B emplea un transformer de difusión con dimensión 3072 y 30 bloques, que opera sobre latentes producidos por un VAE de 48 canales con compresión espacial 16x16. El texto se codifica con umT5-XXL (los ficheros del codificador y tokenizador son idénticos a los de Wan 2.1). Esta build cuantiza a 8 bits las capas lineales de atención y de la red feed-forward de cada bloque del DiT, con escalas en bf16; sesgos, normalizaciones, embeddings y la cabeza de salida se mantienen en bf16, y los tensores de modulación en fp32. El codificador umT5 también se cuantiza a 8 bits y se lee de forma perezosa, ejecutando un bloque a la vez en float32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original, ya que la model card de esta build no los detalla. La innovación técnica destacable de esta versión es la gestión de memoria: el motor Shuttrr puede mantener el modelo completo en memoria, liberarlo antes de la decodificación o hacer streaming de los bloques del transformer desde el SSD, y el VAE decodifica un fotograma a la vez (decodificación por teselas, `vae_tile`). Según el autor, todas las variantes medidas producen fotogramas idénticos bit a bit. Los ficheros `.pth` originales se convirtieron a safetensors sin ejecutar su código pickle.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución nativa de entrenamiento de 704x1280.
- Generación de vídeo a partir de imagen (image-to-video), usando el codificador del VAE incluido en el paquete.
- Producción de clips de 25 fotogramas (aproximadamente 1 segundo a 24 fps) en configuraciones de baja memoria, y de hasta 121 fotogramas con 50 pasos en la receta de referencia para equipos con más memoria.
- Control de la calidad mediante el número de pasos: a 704x1280, 30 pasos producen una nitidez comparable a 50 pasos según las rejillas de comparación del autor.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, audio ni modo thinking; es un modelo generativo de vídeo, no un LLM conversacional.
- Soporte multilingüe del prompt: no disponible en la información proporcionada.

## Casos de uso

- Previsualización rápida de vídeo en local: un desarrollador puede generar clips de 704x1280 y 25 fotogramas en unos 10 minutos en un MacBook de 16 GB para validar ideas de guion o de estilo antes de un render de mayor calidad en la nube.
- Animación de fotografías (image-to-video): a partir de una imagen fija y un prompt de movimiento ("She smiles and nods"), el codificador del VAE incluido permite animar retratos o productos sin salir del equipo, útil para prototipos de marketing.
- Iteración creativa en portátil: la reducción de 34 GB a 14,3 GB y el pico de 5,4 GB permiten trabajar con generación de vídeo en un portátil de consumo, sin depender de GPU dedicada ni de servicios externos.
- Integración en pipelines de automatización vía CLI: los comandos `shutter submit` con `--wait` permiten encadenar generaciones en scripts, por ejemplo para producir variaciones de un mismo prompt con distintas semillas.
- Generación de material de demostración para aplicaciones: clips cortos de una escena concreta para poblar prototipos de interfaces, webs o presentaciones sin coste de API.
- Investigación sobre cuantización de modelos de difusión: la build permite comparar bf16 frente a 8 bits con las rejillas publicadas y verificar que la cuantización preserva el detalle a 704x1280.
- Experimentación con gestión de memoria en Apple Silicon: las opciones de streaming desde SSD y decodificación por teselas sirven para estudiar el compromiso entre memoria pico, latencia y fidelidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí incluye mediciones de inferencia propias en un MacBook Pro M5 (Mac17,2) de 16 GB con macOS 27.2 y MLX 0.32.5, con el prompt "A red fox trots through fresh snow in a pine forest at dawn, soft golden light, cinematic" y semilla 42:

| Tamaño | Fotogramas | Pasos | Estrategia de memoria | Pico | Tiempo |
|---|---|---|---|---|---|
| 320x512 | 25 | 20 | staged | 6,34 GB | 72 s |
| 320x512 | 25 | 20 | stream_wide / stream_tight | 4,34 GB | 75 / 74 s |
| 480x832 | 49 | 30 | staged | 6,92 GB | 455 s |
| 704x1280 | 25 | 30 | tiled decode (por defecto en 16 GB) | 5,4 GB | ~10 min |
| 704x1280 | 49 | 30 | no disponible | no disponible | ~21 min |

El autor advierte que los tiempos son cotas superiores porque había otras aplicaciones abiertas. A 480x832 el detalle fino es aproximadamente una cuarta parte del de 704x1280, tanto a 30 como a 50 pasos.

## Requisitos de hardware

- VRAM/memoria unificada: pico medido de 4,34 GB con streaming en 320x512 y de 5,4 GB en 704x1280 con decodificación por teselas; el paquete completo ocupa 14,3 GB en disco.
- GPU recomendadas: Apple Silicon; las mediciones se hicieron en un MacBook Pro M5 de 16 GB. No hay datos para A100, H100 ni RTX 4090, y el formato MLX no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en Macs de 16 GB o más; el autor indica que en equipos con menos de 24 GB Shuttrr usa por defecto 704x1280, 25 fotogramas, 30 pasos y `vae_tile`. Los Macs más grandes usan la receta de referencia (704x1280, 121 fotogramas, 50 pasos).
- Opciones de despliegue: aplicación Shuttrr o CLI `shutter` (`download`, `submit`). No es compatible con vLLM, llama.cpp, Ollama, TGI, diffusers ni ComfyUI; el código de referencia de Wan tampoco puede cargarlo.
- Latencia y throughput: aproximadamente 10 minutos para 704x1280 con 25 fotogramas y 30 pasos en un M5 de 16 GB; unos 21 minutos para 49 fotogramas; 72 s para 320x512 con 25 fotogramas y 20 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-MLX-8bit-LowMem | no disponible (DiT dim 3072, 30 bloques) | 704x1280 nativo; clips de 25 a 121 fotogramas | Apache-2.0 | Hugging Face, formato Shuttrr | Build no oficial cuantizada a 8 bits para Apple Silicon |
| Wan-AI/Wan2.2-TI2V-5B (oficial) | no disponible | 704x1280 nativo | Apache-2.0 | Hugging Face | Release de referencia, ~34 GB en sus componentes; requiere más memoria |
| Alternativas de text-to-video de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Es una build no oficial: no está hecha ni respaldada por Wan-AI, y el autor lo indica explícitamente.
- Formato propietario: no es un checkpoint de diffusers ni de ComfyUI, y el código de referencia de Wan no puede cargarlo; solo funciona con Shuttrr.
- Resolución: el modelo se entrenó a 704x1280 y se ve blando por debajo de esa resolución; a 480x832 el detalle fino cae a aproximadamente una cuarta parte.
- Duración limitada: en equipos de 16 GB la configuración por defecto genera 25 fotogramas (1 s a 24 fps); clips más largos requieren más memoria o más tiempo.
- Sin datos de sesgos, alucinación o cobertura idiomática en la información proporcionada; al ser un modelo generativo de vídeo, existe riesgo de artefactos visuales y de fidelidad limitada al prompt.
- Licencia Apache-2.0: permite uso comercial, pero al ser una modificación conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio y la licencia del modelo base.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay validación de la comunidad ni informes independientes de calidad.
- Las mediciones de rendimiento son cotas superiores y se hicieron con otras aplicaciones abiertas en el equipo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SarthakRawool/Wan2.2-TI2V-5B-MLX-8bit-LowMem
- Modelo base oficial: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Repositorio de Shuttrr: https://github.com/sarthakrawool/shuttrr
- Muestras de vídeo: https://huggingface.co/SarthakRawool/Wan2.2-TI2V-5B-MLX-8bit-LowMem/tree/main/samples
- Rejilla 480x832 vs 704x1280: https://huggingface.co/SarthakRawool/Wan2.2-TI2V-5B-MLX-8bit-LowMem/resolve/main/samples/quality/grid_480_vs_704.jpg
- Rejilla bf16 vs 8 bits: https://huggingface.co/SarthakRawool/Wan2.2-TI2V-5B-MLX-8bit-LowMem/resolve/main/samples/quality/grid_704_bf16_vs_8bit.jpg
- Rejilla 30 vs 50 pasos: https://huggingface.co/SarthakRawool/Wan2.2-TI2V-5B-MLX-8bit-LowMem/resolve/main/samples/quality/grid_704_30_vs_50.jpg
