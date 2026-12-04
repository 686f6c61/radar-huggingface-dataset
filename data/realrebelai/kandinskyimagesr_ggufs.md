# realrebelai/KandinskyImageSR_GGUFs

## Resumen

KandinskyImageSR_GGUFs es una coleccion de cuantizaciones del modelo Kandinsky ImageSR 2.0, un modelo de superresolucion de imagen basado en difusion desarrollado originalmente por el equipo Kandinsky (kandinskylab). El trabajo de cuantizacion lo firma realrebelai (Rebel AI), que publica versiones GGUF y safetensors de precision mixta para reducir los requisitos de memoria del transformer y hacer viable la inferencia en GPU de consumo a traves de ComfyUI. El modelo resuelve el problema del reescalado de imagen de alta calidad (factores 2x y 4x) con una sola pasada de inferencia y sin codificador de texto separado.

Arquitectura de difusion con transformer de aproximadamente 3.950 millones de parametros (3.93 mil millones cuantizados), inferencia en un solo paso, procesamiento por tiles para imagenes grandes y compatibilidad con el VAE de FLUX.1. La coleccion incluye ocho variantes GGUF (de Q2_K a Q8_0) y tres variantes safetensors nativas de precision mixta (INT8 ConvRot, W6A8 GS32 y W4A8 GS16), pensadas para presupuestos de VRAM desde 8 GB.

Es relevante ahora porque demuestra una via practica para llevar modelos de restauracion y superresolucion de gama alta a hardware de consumo, con licencia MIT y un ecosistema de nodos personalizados para ComfyUI. La integracion GGUF se marca como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para superresolucion (single-step, sin text encoder) |
| Parametros totales | 3.950.136.384 (~3,95 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0. Safetensors: INT8 ConvRot, W6A8 GS32, W4A8 GS16 |
| Idiomas soportados | no disponible (no aplica a un modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | GGUF y safetensors (BF16 nativo en origen) |

## Arquitectura y entrenamiento

El modelo original Kandinsky ImageSR 2.0 es un modelo de difusion para superresolucion que emplea un unico checkpoint transformer para los factores 2x y 4x, con inferencia en un solo paso (one-step) y condicionamiento precalculado, de modo que no necesita un codificador de texto independiente. Usa el VAE de FLUX.1 para la codificacion y decodificacion latente y admite procesamiento por tiles para resolver imagenes de alta resolucion con memoria acotada.

Las cuantizaciones de Rebel AI se generan a partir de un checkpoint transformer nativo en BF16, no de los shards originales de Diffusers. El proceso incluye conversion de pesos nativos, fusion de las proyecciones de atencion QKV, plegado previo de las modulaciones, cuantizacion selectiva de 200 matrices de pesos del transformer (unos 3.93 mil millones de parametros) y preservacion de capas sensibles: normalizaciones, tablas de modulacion, tablas de condicionamiento y otros componentes criticos. Los GGUF conservan el layout nativo de tensores y los metadatos de configuracion de arquitectura, con identificador de arquitectura `kandinsky-imagesr2`. No se detallan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Superresolucion de imagen con factores de 2x y 4x desde un unico checkpoint.
- Inferencia en un solo paso (one-step), sin muestreo iterativo multiple.
- Restauracion de detalle y textura con control ajustable de "creatividad" (equilibrio entre preservacion fiel y generacion de detalle).
- Procesamiento por tiles con solapamiento configurable para imagenes de alta resolucion.
- Compatibilidad con el VAE de FLUX.1 (ae.safetensors).
- Sin codificador de texto: no requiere prompts ni condicionamiento textual.
- Integracion con ComfyUI mediante nodos personalizados y soporte GGUF.
- Multiples presupuestos de memoria gracias a las variantes de cuantizacion.
- No dispone de tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Restauracion de fotografias antiguas o de baja resolucion: el modelo reescala 2x o 4x en un solo paso, con el parametro de creatividad bajo para priorizar la fidelidad al original y evitar inventar detalle.
- Mejora de assets para videojuegos: upscaling por tiles de texturas y sprites en pipelines de produccion, eligiendo Q4_K_M o Q5_K_M segun el equilibrio memoria/calidad.
- Preparacion de imagenes para impresion: reescalado 4x de originales pequenos con procesamiento por tiles para mantener la memoria controlada en imagenes grandes.
- Preprocesado en pipelines de vision por computador: aumentar la resolucion de imagenes de entrada antes de tareas de deteccion o segmentacion, usando INT8 ConvRot para mayor fidelidad.
- Flujos de trabajo en ComfyUI para artistas y disenadores: nodos dedicados (Load Image, Kandinsky ImageSR 2.0 Model, Load VAE, Upscale, Save Image) que permiten integrar el upscaling en grafos mayores.
- Despliegue en estaciones de trabajo con 8 GB de VRAM: las variantes Q2_K, Q3_K_S y Q4_K_S permiten ejecutar superresolucion en GPU de consumo con tile batch size 1.
- Restauracion de material de archivo y digitalizacion: mejora de escaneos y fotogramas con control de creatividad para no alterar el contenido historico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se proporcionan cifras exactas por variante; el autor indica que la coleccion esta pensada para sistemas desde 8 GB de VRAM. Las variantes Q2_K y Q3_K_S cubren los presupuestos mas ajustados; Q8_0 e INT8 ConvRot requieren mas memoria.
- GPU recomendadas: no disponibles de forma explicita. El diseno apunta a GPU de consumo (el autor menciona sistemas de 8 GB); para las variantes de mayor precision se necesitarian GPU con mas VRAM.
- Cabe en GPU de consumo: si, segun el autor, incluidas configuraciones de 8 GB con las cuantizaciones mas agresivas y tile batch size 1.
- Opciones de despliegue: ComfyUI con los nodos personalizados de Kandinsky ImageSR 2.0 (fork con soporte GGUF de RealRebelAI) y ComfyUI-GGUF de city96. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. Dependen de la arquitectura de GPU, memoria del sistema, resolucion de entrada, tiling y backend de inferencia.
- Ajustes recomendados: compute dtype Auto, overlap 0.25, tile batch size 1, one-step timestep Auto, fast GELU fusion desactivado, exact mode desactivado, VAE decode mode fast_pixel_blend.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto/pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KandinskyImageSR_GGUFs (esta ficha) | ~3,95 mil millones | Difusion single-step, 2x/4x | image-to-image, tiles, VAE FLUX.1 | MIT | Hugging Face, ComfyUI |
| Kandinsky-ImageSR-2.0 (original) | ~3,95 mil millones | Difusion single-step, 2x/4x | image-to-image | MIT | Hugging Face |
| Alternativas de superresolucion (p. ej. Real-ESRGAN, SwinIR) | no disponible en la informacion | GAN/CNN de upscaling | image-to-image | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones detalladas de modelos competidores para una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La integracion GGUF esta marcada como experimental por el autor; puede presentar inestabilidad o cambios de API.
- No debe usarse el Unet Loader GGUF estandar ni KSampler: el modelo requiere su pipeline dedicado de superresolucion.
- No se debe instalar simultaneamente el pack de nodos original y el fork con soporte GGUF, ya que registran los mismos nodos.
- El parametro de creatividad alta puede generar detalle inexistente; en restauracion fiel conviene mantenerlo bajo.
- Riesgo de artefactos o alucinacion visual en texturas y estructuras finas, especialmente con cuantizaciones agresivas (Q2_K, Q3_K_S, W4A8).
- El rendimiento y la calidad dependen de la resolucion de entrada, el tiling y el backend; no hay cifras publicadas de calidad por variante.
- Licencia MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base y del VAE de FLUX.1 utilizados.
- No soporta texto, tool calling ni razonamiento; su unico dominio es la imagen.
- No se detallan sesgos conocidos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/realrebelai/KandinskyImageSR_GGUFs
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Nodos ComfyUI con soporte GGUF (fork): https://github.com/RealRebelAI/ComfyUI-Kandinsky-ImageSR2_GGUF/tree/feature/gguf-support
- Nodos ComfyUI originales: https://github.com/NidAll/ComfyUI-Kandinsky-ImageSR2
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- VAE FLUX.1 (ae.safetensors): https://huggingface.co/black-forest-labs/FLUX.1-schnell/blob/main/ae.safetensors
