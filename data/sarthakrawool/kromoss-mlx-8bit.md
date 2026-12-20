# SarthakRawool/Kromoss-MLX-8bit

## Resumen

Kromoss-MLX-8bit es un paquete de inferencia listo para ejecutar en Apple Silicon, convertido por SarthakRawool a partir de Kromoss (un fine-tune completo de MOSS-Image-Base a 1024 px desarrollado por lodestones sobre la pila MOSS-Image de OpenMOSS). El modelo es un generador texto-a-imagen de tipo diffusion transformer (DiT) de 42 bloques con atención híbrida lineal/completa (atención completa cada cuarta capa), codificador de texto Qwen3.5-9B y decodificador VAE FLUX.2 small.

El bundle pesa 24,8 GB (23,1 GiB) y se distribuye en shards safetensors por bloque que MLX mapea en memoria uno a uno. El DiT se re-cuantiza a MLX affine int8 con grupo 64, mientras que el codificador de texto se mantiene en bf16 y el VAE en fp32. Incluye los dos LoRA turbo oficiales de destilación DMD/DMD2 para generación en 8 pasos, además de dos LoRA de realismo comunitarios (FameGrid) entrenados sobre MOSS-Image.

Su relevancia radica en que permite ejecutar un modelo de difusión de alta resolución en hardware de Apple sin depender de CUDA, con una receta de cuantización reproducible (se incluye el script convertidor) y soporte directo para el runtime Shuttrr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MOSSImageTransformer, DiT de 42 bloques con atencion hibrida lineal/completa (completa cada 4 capas) |
| Parametros totales | no disponible (peso del DiT: 5.413.698.958 bytes en origen int8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | DiT: MLX affine int8, grupo 64; codificador de texto: bf16; VAE: fp32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (los LoRA FameGrid tienen terminos propios del autor) |
| Formato de pesos | safetensors (shards por bloque, indexados) |

## Arquitectura y entrenamiento

Kromoss es un fine-tune completo de MOSS-Image-Base a 1024 px, construido sobre la pila MOSS-Image de OpenMOSS. El componente generativo es un MOSSImageTransformer de 42 bloques con atención híbrida: atención completa cada cuarta capa y atención lineal en el resto. El condicionamiento textual corre a cargo de un codificador Qwen3.5-9B (torre de visión omitida en este bundle) y la decodificación latente usa el VAE FLUX.2 small (`AutoencoderKLFlux2`) en su ruta de decodificador.

Los pesos incluidos corresponden al checkpoint `update-11000` (`kromoss_int8_convrot`), la misma línea que la carpeta `transformer/` del repositorio upstream, y es la versión para la que están destilados los dos LoRA turbo de 8 pasos. La receta de cuantización parte de un origen int8 tensorwise ConvRot (formato W8A8 de ComfyUI con qkv fusionado), se des-cuantiza y des-rota, se separa qkv en q/k/v y se re-cuantiza como MLX affine int8 con grupo 64. El codificador de texto se mantiene deliberadamente en bf16 (con RMSNorm almacenado como `(1 + w)` en f32) para preservar la calidad del prompt. El muestreo recomendado es de 50 pasos con CFG 3 para el modelo base, o 8 pasos con CFG 1 usando un LoRA DMD (`euler`/`simple`, shift 5, strength 1, sin rama negativa).

## Capacidades

- Generacion texto-a-imagen a 1024 px.
- Generacion rapida en 8 pasos mediante LoRA turbo DMD/DMD2 (CFG 1, sin rama negativa).
- Estilizacion fotorrealista con LoRA comunitarios FameGrid (look de camara de movil de 2013, palabra activadora `famegrid`).
- Condicionamiento textual en ingles mediante Qwen3.5-9B.
- Ejecucion nativa en Apple Silicon via MLX con mapeo de memoria por bloques.
- Integracion con el runtime Shuttrr.
- No soporta tool calling, agentes ni multimodalidad de entrada (la torre de vision del codificador se omite).

## Casos de uso

- Generacion de imagenes en equipos Mac: el bundle permite producir imagenes de 1024 px en Apple Silicon sin GPU NVIDIA, aprovechando el mapeo de memoria por bloques de MLX para ajustar el uso de RAM.
- Prototipado rapido de prompts: con el LoRA DMD2 a 8 pasos y CFG 1 se obtienen borradores en segundos, utiles para iterar sobre descripciones antes de lanzar una generacion de 50 pasos.
- Estilizacion fotorrealista tipo camara de movil: los LoRA FameGrid reproducen el aspecto de fotos directas con flash de la era iPhone 4/5, aplicables a proyectos de estetica retro.
- Creacion de material grafico para blogs y documentacion: imagenes de 1024 px generadas localmente sin depender de servicios en la nube.
- Evaluacion de modelos de difusion en investigacion: el script convertidor incluido y el manifiesto `kromoss.json` permiten reproducir la conversion y comparar recetas de cuantizacion int8 frente a bf16.
- Pipelines de generacion offline en entornos con requisitos de privacidad: al ejecutarse localmente en MLX, los prompts no salen del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el bundle completo ocupa 23,1 GiB en disco; el codificador de texto en bf16 pesa 14,78 GiB y el DiT int8 5,31 GiB, por lo que se recomienda un Mac con al menos 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con MLX; no se especifican modelos concretos de chip en la informacion disponible.
- No es compatible con GPU consumer NVIDIA en este formato (los pesos estan en layout MLX).
- Opciones de despliegue: runtime Shuttrr (destino de la conversion) o cualquier runtime MLX que cargue shards safetensors por bloque.
- Latencia y throughput: no disponibles; el muestreo con LoRA DMD2 es de 8 pasos a CFG 1, lo que reduce el coste frente a los 50 pasos del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kromoss-MLX-8bit | no disponible (DiT int8 5,31 GiB + encoder 14,78 GiB) | no disponible | no disponible | Apache-2.0 | Hugging Face (MLX) |
| Kromoss (lodestones/Kromoss) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (upstream) |
| MOSS-Image-Base (OpenMOSS) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta prompts en ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion visual y de artefactos propios de modelos de difusion; no se documentan evaluaciones cuantitativas.
- Los LoRA FameGrid tienen terminos propios del autor en Civitai: uso comercial de imagenes generadas permitido con atribucion, sin derivados ni relicenciamiento; si el caso de uso exige licencias mas estrictas, deben eliminarse o sustituirse.
- Solo se debe usar un LoRA a la vez.
- El bundle esta orientado exclusivamente a Apple Silicon (MLX); no es directamente portable a CUDA sin reconversion.
- La torre de vision del codificador de texto se omite, por lo que no hay condicionamiento por imagen.
- No se dispone de datos de sesgos, latencia ni requisitos minimos verificados mas alla del tamano del bundle.

## Enlaces

- Hugging Face: https://huggingface.co/SarthakRawool/Kromoss-MLX-8bit
- Modelo base: https://huggingface.co/lodestones/Kromoss
- MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio MOSS-Image: https://github.com/OpenMOSS/MOSS-Image
- Runtime Shuttrr: https://github.com/sarthakrawool/shuttrr
- LoRA DMD2 upstream: https://huggingface.co/lodestones/Kromoss/blob/main/8-steps-dmd2-lora.safetensors
- LoRA DMD upstream: https://huggingface.co/lodestones/Kromoss/blob/main/8-steps-dmd-lora.safetensors
- LoRA FameGrid 2013 (Civitai): https://civitai.com/models/2088956?modelVersionId=3513568
- LoRA FameGrid Spice Preview FIX (Civitai): https://civitai.com/models/2088956?modelVersionId=3486410
- Pagina Civitai del autor: https://civitai.com/models/2088956
