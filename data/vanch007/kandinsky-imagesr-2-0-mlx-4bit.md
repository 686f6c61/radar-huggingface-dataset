# vanch007/Kandinsky-ImageSR-2.0-mlx-4bit

## Resumen

Kandinsky-ImageSR-2.0-mlx-4bit es una conversion cuantizada a 4 bits en formato MLX nativo del modelo de superresolucion de imagenes kandinskylab/Kandinsky-ImageSR-2.0, publicada por vanch007. El objetivo es ejecutar el pipeline de superresolucion x4/x2 enteramente en Apple Silicon (chips M1/M2/M3/M4) sin necesidad del runtime de PyTorch ni de Diffusers, reduciendo el peso del checkpoint a 4,77 GB frente a los ~10,4 GB de la variante bf16.

El modelo base es un transformer de difusion para image-to-image con VAE de 16 canales compatible con FLUX. La conversion aplica cuantizacion afín de 4 bits (grupo de 64) a los bloques de atencion y FFN, manteniendo en fp32 las tablas de modulacion AdaLN y las tablas de condicionamiento precalculadas, con un VAE que fuerza upcast a fp32 durante el calculo. La fidelidad frente a la referencia en PyTorch para x4 (256→1024) reporta una similitud coseno de 0,9996446, PSNR de 36,31 dB y SSIM de 0,987985.

Su relevancia actual radica en que es una de las primeras implementaciones nativas MLX de un modelo de superresolucion de difusion de esta escala, orientada al publico de Mac con memoria unificada limitada (16 GB o mas). No hay informacion disponible sobre parametros, arquitectura exacta del transformer base ni datos de entrenamiento en la model card de esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para image-to-image con VAE de 16 canales compatible con FLUX (base Kandinsky-ImageSR-2.0); detalle interno no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no aplica contexto de texto) |
| Tipos de cuantizacion | 4 bit afin con grupo 64 (atencion y FFN en 4 bit; modulacion AdaLN y tablas de condicionamiento en fp32; VAE con force_upcast a fp32) |
| Idiomas soportados | no disponibles (modelo de imagen, sin componente textual descrito) |
| Licencia | MIT (VAE FLUX bajo Apache 2.0) |
| Formato de pesos | MLX safetensors (VAE en NHWC, transformer preconvertido) |
| Tamano del checkpoint | 4,77 GB (repo 4,8 GB) |
| Factor de escala | x2 y x4 |
| Libreria | mlx (repo asociado: mlx-kandinsky-imagesr-2) |

## Arquitectura y entrenamiento

Esta publicacion es una conversion de formato y cuantizacion del modelo kandinskylab/Kandinsky-ImageSR-2.0, no un entrenamiento nuevo. Se convierten los pesos del transformer de atencion y FFN a cuantizacion afín de 4 bits con grupo de 64, mientras que las tablas de modulacion AdaLN y las tablas de condicionamiento se mantienen en fp32 y se "prehornean" dentro del checkpoint. El VAE de 16 canales compatible con FLUX se convierte a layout NHWC y se ejecuta con force_upcast=true, es decir, forzando calculo en fp32 pese a la cuantizacion del transformer.

La innovacion tecnica clave es eliminar por completo el runtime de PyTorch y Diffusers, usando solo MLX. El pipeline asociado (mlx-kandinsky-imagesr-2) implementa superresolucion con procesamiento por tiles y parametro de creatividad configurable, lo que permite generar resoluciones hasta 4096x4096 en hardware de escritorio Apple. No hay informacion disponible en la fuente sobre el dataset de entrenamiento, numero de tokens vistos, composicion de datos ni uso de RLHF/DPO del modelo base.

## Capacidades

- Superresolucion de imagenes con factores x2 y x4 integrados.
- Procesamiento image-to-image con control de "creatividad" (parametro `creativity`, por ejemplo 4).
- Soporte de resoluciones altas mediante tileado: se han medido salidas de 2048x2048 y 4096x4096.
- Ejecucion nativa en Apple Silicon (Metal) usando MLX, sin dependencia de CUDA.
- Renderizado con VAE de 16 canales compatible con FLUX en fp32 forzado.
- API CLI (`mlx-kandinsky-sr`) y API Python (`KandinskyImageSRPipeline.from_pretrained`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es un modelo puramente de imagen.

## Casos de uso

- Restauracion de fotos antiguas o escaneadas de baja resolucion: el modelo escala 256→1024 o 512→2048 con un x4 real, manteniendo PSNR ~36 dB frente a la referencia; adecuado para lotes masivos en un Mac sin GPU dedicada.
- Preparacion de activos para impresion o visionado en pantalla grande: superresolver imagenes 1024x1024 a 4096x4096 con tileado 5x5 produce salidas de gran formato viables para posters o murales digitales.
- Automatizacion en un Mac mini o MacBook con 16 GB de memoria unificada: la variante 4 bit (4,6 GB de checkpoint) permite ejecutar el pipeline sin salir de Apple Silicon, util en flujos editoriales o de fotografia donde no se quiere usar la nube.
- Integracion en pipelines de image-to-image: la API Python expone `KandinskyImageSRPipeline`, por lo que puede encadenarse con generadores de imagenes o de inpainting para pasar producciones preliminares al tamano final.
- Prototipado de upscaling local para investigadores: al disponer de variantes 4/8/bf16 con el mismo pipeline, se puede comparar fidelidad y consumo de memoria en un solo equipo.
- Demos y portafolio de IA local en Mac: la conversion elimina el coste de instalar CUDA y Diffusers, reduciendo el script de arranque a un comando CLI, lo que simplifica talleres y demostraciones con hardware de escritorio.
- Restauracion selectiva con tiles: en escenarios con imagenes muy grandes, el tileado permite reconstruir por regiones y controlar el pico de memoria (15,7 GB medidos en M3 Max para 4096x4096).

## Benchmarks y rendimiento

Fidelidad frente a la referencia PyTorch (x4, 256→1024):

| Metrica | Valor |
|---|---|
| Similitud coseno | 0,9996446 |
| PSNR | 36,31 dB |
| SSIM | 0,987985 |

Rendimiento medido en Apple M3 Max (128 GB), MLX 0.32.5, `vae_dtype=float32`, `tile_batch_size=1`:

| Resolucion | Escala | Rejilla de tiles | Tiempo total | Por tile | Pico de RAM Metal |
|---|:---:|:---:|---:|---:|---:|
| 512x512 → 2048x2048 | x4 | 3x3 (9) | 135,10 s | 15,01 s | 15,71 GB |
| 1024x1024 → 2048x2048 | x2 | 3x3 (9) | 120,26 s | 13,36 s | 15,77 GB |
| 1024x1024 → 4096x4096 | x4 | 5x5 (25) | 386,88 s | 15,47 s | 15,77 GB |

No se han publicado resultados de benchmarks estandar (p. ej. DIV2K, Set14) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 16 GB o mas para la variante 4 bit (4,6 GB de checkpoint en disco; pico de Metal medido de 15,7 GB con tiles de 1024→4096 en M3 Max de 128 GB).
- Variantes disponibles segun memoria: bf16 (~10,4 GB) para 32 GB+ de memoria unificada; 8 bit grupo 64 (~6,7 GB) para Macs de 24 GB+; 4 bit grupo 64 (~4,6 GB) para 16 GB+.
- GPU compatibles: chips Apple Silicon (M1/M2/M3/M4). No soporta NVIDIA/AMD, puesto que depende de MLX y Metal.
- Cabe en Mac consumer con 16 GB de memoria unificada en configuracion 4 bit; con 8 bits hacen falta ~24 GB; con bf16, ~32 GB.
- Opciones de despliegue: MLX nativo via `mlx` (0.32.5 probado) y el paquete `mlx-kandinsky-imagesr-2` (CLI `mlx-kandinsky-sr` y API `KandinskyImageSRPipeline`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables directamente a este pipeline de difusion).
- Latencia y throughput medidos: 15,01 s por tile de 512→2048 (x4) y 15,47 s por tile de 1024→4096 (x4) en M3 Max; 9 tiles = ~135 s para 2048x2048 y 25 tiles = ~387 s para 4096x4096.
- En GPUs Apple de gama inferior (M1, M2 base), los tiempos seran previsiblemente mayores, pero no hay datos medidos disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Cuantizacion | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-mlx-4bit (este) | Superresolucion x2/x4 | 4,77 GB | 4 bit MLX | Apple Silicon | MIT | HF (vanch007) |
| Kandinsky-ImageSR-2.0-mlx-8bit | Superresolucion x2/x4 | ~6,7 GB | 8 bit MLX | Apple Silicon (24 GB+) | MIT | HF (vanch007) |
| Kandinsky-ImageSR-2.0-mlx-bf16 | Superresolucion x2/x4 | ~10,4 GB | bf16 MLX | Apple Silicon (32 GB+) | MIT | HF (vanch007) |
| Kandinsky-ImageSR-2.0 (base) | Superresolucion x2/x4 | ~10 GB estimado | bf16/fp16 PyTorch | GPU NVIDIA/AMD, Apple | MIT | HF (kandinskylab) |

No se dispone de informacion sobre parametros del transformer original ni de comparativas con alternativas fuera de la familia Kandinsky (p. ej. Real-ESRGAN o Stable Diffusion upscalers), por lo que no se presenta tabla frente a otros modelos.

## Limitaciones y advertencias

- Es una conversion cuantizada a 4 bits: aunque la fidelidad medida frente a PyTorch es alta (SSIM 0,987985), puede haber degradaciones sutiles en texturas finas o detalles de alta frecuencia no recogidos en las metricas agregadas.
- No hay informacion disponible sobre sesgos del modelo base ni sobre el dataset de entrenamiento, por lo que no se puede evaluar su comportamiento en dominios especificos (medico, aereo, satelital, etc.).
- Riesgo de artefactos generativos en superresolucion: como todo modelo de difusion, puede inventar detalle inexistente al ampliar imagenes; conviene revisar resultados en contextos forenses, medicos o documentales.
- No dispone de capacidades de texto ni de idioma: no debe usarse para tareas de compresion textual, OCR ni para interpretar contenido semantico de la imagen.
- Hardware restringido: depende exclusivamente de MLX y Metal. No es ejecutable en CUDA ni en CPU fuera de Apple Silicon con el codigo publicado.
- Pico de memoria alto: incluso con cuantizacion 4 bit, la generacion de 4096x4096 medida alcanza 15,77 GB de memoria Metal, por lo que en Macs de 16 GB reales el margen es escaso y puede provocar swap o fallos.
- Licencia MIT del modelo, pero el VAE incluido procede de black-forest-labs/FLUX.1-schnell y esta bajo Apache 2.0: hay que respetar ambas condiciones en redistribuciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que es una publicacion reciente y con poca validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/Kandinsky-ImageSR-2.0-mlx-4bit
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Repositorio del pipeline MLX: https://github.com/vanch007/mlx-kandinsky-imagesr-2
- Variante bf16: https://huggingface.co/vanch007/Kandinsky-ImageSR-2.0-mlx-bf16
- Variante 8 bit: https://huggingface.co/vanch007/Kandinsky-ImageSR-2.0-mlx-8bit
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- Cuenta del autor en X: https://x.com/vanchYe
