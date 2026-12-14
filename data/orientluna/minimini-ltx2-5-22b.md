# OrientLuna/MiniMini-LTX2.5-22B

## Resumen

MiniMini-LTX2.5-22B es una derivación cuantizada del modelo de generación de vídeo LTX-2.5 22B Distilled de Lightricks, publicada por el usuario OrientLuna. El modelo original es un DiT (Diffusion Transformer) de 22.000 millones de parámetros que genera vídeo a partir de imagen y texto, con soporte adicional de audio. Esta versión reduce el peso del modelo a 13,71 GiB mediante una combinación de cuantización mixta W6W4 (pesos de 6 y 4 bits) y SVDQuant con rango 32, aplicada sobre 336 adaptadores.

El objetivo de esta ficha es permitir la ejecución del modelo en GPUs de consumo de 16 GB de VRAM, algo imposible con los pesos BF16 originales (que requieren más de 39 GB). El autor ha verificado el funcionamiento extremo a extremo en una RTX 5060 Ti de 16 GB, alcanzando resoluciones de hasta 1024p (1536×1024) mediante un flujo de dos etapas con upscaler espacial x2 y decodificación VAE por mosaicos. El repositorio incluye también el codificador de texto y visión Gemma-4-12B en INT8-ConvRot (14,32 GiB) y un flujo de trabajo de ComfyUI listo para usar.

La relevancia de esta derivación radica en que demuestra que un modelo de vídeo de 22B puede ejecutarse en hardware de consumo con una pérdida de calidad medida (19,76 dB de PSNR frente a BF16 en el pipeline de 1536×1024), lo que abre la puerta a la generación de vídeo local sin infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) destilado, con codificador de texto/visión Gemma-4-12B |
| Parametros totales | 22B (modelo base LTX-2.5 22B Distilled); el archivo cuantizado ocupa 13,71 GiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixed-W6W4 (w6a8_int8 + asym_w4a8_int8) + SVDQuant r=32 (336 adaptadores SVDQ); codificador Gemma-4 en INT8-ConvRot |
| Idiomas soportados | No disponible |
| Licencia | LTX-2.x Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es LTX-2.5 22B Distilled, un Diffusion Transformer (DiT) de Lightricks orientado a generación de vídeo condicionada por imagen y texto, con capacidad de generar audio asociado. La derivación de OrientLuna no reentrena el modelo: aplica una compresión post-entrenamiento sobre los pesos del DiT. La técnica combina dos esquemas: cuantización mixta W6W4, que asigna 6 bits a determinadas capas y 4 bits a otras con activaciones en int8 (w6a8_int8 y asym_w4a8_int8), y SVDQuant con rango 32, que descompone en valores singulares las capas lineales para absorber los valores atípicos y reducir el error de cuantización. El resultado son 336 adaptadores SVDQ embebidos en el archivo de pesos.

El codificador de texto y visión es Gemma-4-12B en formato INT8-ConvRot, incluido en el repositorio para permitir una descarga única. El pipeline de inferencia es de dos etapas: una primera etapa genera a resolución reducida (768×448) y una segunda etapa aplica un upscaler espacial x2 para alcanzar 1024p (1536×1024 o 1536×896), con decodificación VAE por mosaicos para limitar el pico de memoria. El motor de ejecución requerido es OrbitX2V (versión 0.5.4 o superior), que gestiona la carga de tensores cuantizados, la preservación de `QuantizedTensor` dentro de `SVDQuantBypassLinear` y el streaming con `auto_rebind=True` para el upscaling en dos etapas en tarjetas de 16 GB.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) y de texto, con resolución de salida de hasta 1024p (1536×1024 / 1536×896) mediante upscaling x2.
- Generación de audio asociado al vídeo (audio-generation), con salida estéreo AAC; el autor reporta un nivel de silencio de -48,1 dB, cercano al -45,4 dB del modelo BF16.
- Condicionamiento por texto mediante el codificador Gemma-4-12B (texto y visión).
- Ejecución en GPUs de consumo de 16 GB de VRAM gracias a la cuantización mixta y al streaming de pesos.
- Flujo de trabajo de dos etapas con upscaler espacial x2 y decodificación VAE por mosaicos.
- Compatibilidad con ComfyUI mediante el nodo `CLIPLoader` con `type="ltxv"` y el motor OrbitX2V.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento (etiquetas think) en la información disponible.

## Casos de uso

- Generación de vídeo local en estaciones de trabajo con GPU de 16 GB: el modelo permite producir clips de hasta 1024p sin depender de servicios en la nube, usando el flujo de ComfyUI incluido y el motor OrbitX2V.
- Prototipado rápido de vídeo a partir de imagen fija: con el pipeline de dos etapas (768×448 y upscaling x2), un desarrollador puede iterar sobre prompts y configuraciones en una RTX 5060 Ti 16 GB antes de escalar a hardware mayor.
- Creación de contenido con audio sincronizado: la capacidad de audio-generation permite generar clips con pista de audio asociada, útil para vídeos cortos de redes sociales o demos de producto.
- Investigación en cuantización de modelos de difusión: el repositorio documenta la técnica Mixed-W6W4 + SVDQuant r=32 con métricas de PSNR y SSIM frente a BF16, lo que lo convierte en una referencia reproducible para estudiar el impacto de la cuantización en DiT de vídeo.
- Integración en pipelines de ComfyUI existentes: el flujo `workflow_comfyui_16g_2stage.json` se arrastra directamente en ComfyUI, lo que facilita incorporar el modelo a cadenas de post-procesado ya montadas.
- Evaluación comparativa de calidad frente a BF16: el repositorio incluye vídeos lado a lado (BF16 en RTX 4090 40 GiB frente a la versión cuantizada en RTX 5060 Ti 16 GB) y tiras de contactos, útiles para decidir si la pérdida de calidad es aceptable en un caso concreto.
- Despliegue en entornos con RAM de host limitada: el autor reporta un pico de RSS de 17,01 GiB en el pipeline de 1536×1024, lo que permite ejecutar el modelo en máquinas con 20 GB de RAM disponible.

## Benchmarks y rendimiento

| Pipeline de benchmark | 4090 40G BF16 (pico) | 5060 Ti 16G (13,71 GiB, pico) | Métricas frente a BF16 | Notas |
|---|---|---|---|---|
| Etapa 1 Gemma-4-12B INT8 | 15,88 GiB | 14,48 GiB (13,66 GiB RSS) | Codificador de referencia | `CLIPLoader(type="ltxv")` nativo en 9,31 s |
| Etapa 2a/2b 1536×1024 × 97f (x2) | 39,13 GiB | 14,51 GiB base → 13,95 GiB refine | 19,76 dB PSNR | VAE por mosaicos 4,35 GiB, pico RSS de host 17,01 GiB, `wav_rms=0.17989` |
| Strong Buy Melon · FL2V 2-Shot 1536×896 (x2) | 39,47 GiB / 40,24 GiB | 7,71 GiB / 8,70 GiB refine | S1 21,28 dB / SSIM 0,919; nitidez 0,987–0,995× | Prompt solo visual (suelo AAC estéreo -48,1 dB frente a -45,4 dB de BF16) |

## Requisitos de hardware

- VRAM mínima: 16 GB para el pipeline completo con cuantización Mixed-W6W4 + SVDQuant r=32; el autor lo ha verificado en una RTX 5060 Ti 16 GB.
- RAM de host: al menos 20 GB disponibles; el pico medido es de 17,01 GiB en el pipeline de 1536×1024.
- GPU recomendadas: RTX 5060 Ti 16 GB (verificada), RTX 4090 40 GiB (referencia BF16), cualquier GPU NVIDIA con CUDA y 16 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB como la RTX 5060 Ti; no se documenta funcionamiento en tarjetas de 8 o 12 GB.
- Opciones de despliegue: ComfyUI con el nodo `CLIPLoader` (`type="ltxv"`) y el motor OrbitX2V (>= 0.5.4), más `comfy-kitchen >= 0.2.42`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusión de vídeo).
- Archivos complementarios necesarios desde `Lightricks/LTX-2.5`: `ltx-2.5-video-vae-bf16.safetensors`, `ltx-2.5-audio-vae-bf16.safetensors` y `ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors`.
- Latencia y throughput: no se publican tiempos de generación completos; solo se reporta que la carga del codificador Gemma-4-12B INT8 tarda 9,31 s en la RTX 5060 Ti 16 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-LTX2.5-22B (esta ficha) | 22B (13,71 GiB cuantizado) | No disponible | 19,76 dB PSNR frente a BF16 en 1536×1024; SSIM 0,919 en 1536×896 | LTX-2.x Community License Agreement | Hugging Face y ModelScope |
| LTX-2.5 22B Distilled (BF16, Lightricks) | 22B | No disponible | Referencia (pico de 39,13–40,24 GiB en RTX 4090 40 GiB) | LTX-2.x Community License Agreement | Hugging Face (`Lightricks/LTX-2.5`) |
| Otros modelos de vídeo de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad medible: 19,76 dB de PSNR en el pipeline de 1536×1024 y SSIM de 0,919 en el caso de 1536×896 frente al modelo BF16.
- Requiere un motor específico (OrbitX2V >= 0.5.4); no funciona con el nodo estándar `Load Diffusion Model` de ComfyUI sin adaptaciones.
- Depende de archivos complementarios del repositorio `Lightricks/LTX-2.5` (VAE de vídeo, VAE de audio y upscaler espacial) que no están incluidos en este repositorio.
- La licencia LTX-2.x Community License Agreement impone restricciones de uso comercial; es necesario revisar `LICENSE` y `NOTICE` antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (14 de diciembre de 2026), por lo que no hay validación comunitaria independiente.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos en la información disponible.
- El funcionamiento solo está verificado en una RTX 5060 Ti 16 GB; no hay datos de rendimiento en otras GPU de consumo.
- El modelo es una derivación no oficial de LTX-2.5; el soporte y las actualizaciones dependen del autor de la derivación (OrientLuna).

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-LTX2.5-22B
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-LTX2.5-22B
- Repositorio del motor ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Repositorio del motor OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
