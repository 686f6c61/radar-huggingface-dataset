# rafjasn/sdxs-512-dreamshaper-onnx

## Resumen

SDXS-512-DreamShaper ONNX es una exportación no oficial a formato ONNX (fp32) del modelo de difusión latente IDKiro/sdxs-512-dreamshaper, realizada por el usuario rafjasn. Se trata de un modelo de generación de imágenes texto-a-imagen (text-to-image) de tipo "one-step": genera una imagen de 512 × 512 píxeles en una única pasada del UNet y sin guidance (sin clasificador guía ni escala de guidance). Está pensado para ejecutarse en CPU mediante ONNX Runtime, y de hecho fue creado para una aplicación de iPhone que ejecuta modelos de Hugging Face en el propio teléfono.

La arquitectura subyacente es una difusión latente de Stable Diffusion destilada (SDXS, "Real-Time One-Step Latent Diffusion Models with Image Conditions", arXiv:2403.16627), con un autoencoder diminuto TAESD para decodificar el latente a imagen. El repositorio ocupa 1,8 GB y contiene los grafos ONNX del text encoder (CLIP), el UNet y el VAE decoder, junto con el tokenizer. Las formas son fijas: una imagen, 512 × 512 y 77 tokens de prompt; no hay encoder de imagen, por lo que no soporta image-to-image.

Su relevancia radica en que permite inferencia de un modelo de difusión en dispositivos de gama baja (se midió en un iPhone SE de 2.ª generación con 13,3 s por imagen) sin GPU, algo poco habitual en modelos de difusión de este tipo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión latente (UNet) one-step destilada, con text encoder CLIP y decoder TAESD |
| Parámetros totales | No disponible (pesos: text encoder 492 MB, UNet 1.265 MB, decoder 5 MB en fp32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 77 tokens de prompt (fijo) |
| Tipos de cuantización | fp32 (única versión publicada en este repositorio) |
| Idiomas soportados | No disponibles (el prompt se procesa con el tokenizer CLIP) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | ONNX (model.onnx + model.onnx_data), opset 18 |

## Arquitectura y entrenamiento

El modelo es una exportación de los pesos de IDKiro/sdxs-512-dreamshaper (commit `76f720262bb051da75666b22c902a78c8e16c763`), convertidos de safetensors a ONNX con el exportador de torch 2.16 a opset 18, con la atención expresada como MatMul y Softmax simples. El pipeline consta de tres grafos: `text_encoder` (CLIP, entrada `input_ids` int32 [1, 77] → `last_hidden_state` [1, 77, 768]), `unet` (entrada `sample` [1, 4, 64, 64], `timestep` float32 [1] y `encoder_hidden_states` [1, 77, 768] → `out_sample` [1, 4, 64, 64]) y `vae_decoder` (TAESD, `latent_sample` [1, 4, 64, 64] → `sample` [1, 3, 512, 512] en rango −1 a 1).

El entrenamiento original corresponde a SDXS-512-DreamShaper, destilado a partir de DreamShaper (de Lykon) mediante la técnica SDXS de Song, Sun e Yin (2024), que permite generar en un solo paso del UNet sin guidance. La generación sigue este flujo: tokenizar con CLIP (padding con el token 49407 o truncado a 77 tokens), ejecutar el text encoder, partir de ruido normal estándar 1 × 4 × 64 × 64 (sin escalado, σ inicial = 1), ejecutar el UNet una vez en timestep 999, aplicar un paso de `DEISMultistepScheduler` (latents = 14,6426 × noise − 14,5793 × out_sample) y decodificar con TAESD (factor de escala 1), mapeando de −1..1 a 0..1 con (x + 1) / 2 y clipping. Los configs (`model_index.json`, `scheduler/`, `config.json` de cada carpeta) son los de IDKiro sin cambios; el `tokenizer.json` se generó con `CLIPTokenizerFast` a partir de `vocab.json` y `merges.txt`.

## Capacidades

- Generación de imágenes texto-a-imagen de 512 × 512 píxeles a partir de un prompt de hasta 77 tokens.
- Generación en un solo paso (one-step) sin guidance, lo que reduce el coste de inferencia frente a modelos de difusión multi-paso.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Formas fijas: una sola imagen por ejecución, resolución 512 × 512 y 77 tokens de prompt.
- No soporta image-to-image (no hay encoder de imagen).
- No dispone de tool calling, agentes, razonamiento multilingüe ni capacidades de audio o vídeo (no aplica a este tipo de modelo).
- No hay modo "thinking" ni etiquetas think asociadas.

## Casos de uso

- Generación de imágenes en aplicaciones móviles sin GPU: el modelo fue creado precisamente para una app de iPhone; en un iPhone SE (A13, 3 GB) genera una imagen en 13,3 s de mediana con ONNX Runtime en CPU, con un pico de 975 MB de memoria, lo que lo hace viable en dispositivos de gama media-baja.
- Prototipado rápido de prompts en local: al ejecutarse en CPU con ONNX Runtime, permite iterar sobre prompts en un portátil sin GPU, con la ventaja de una sola pasada del UNet por imagen.
- Generación de miniaturas y avatares de 512 × 512 en servidores sin acelerador: adecuado para backends que ya sirven modelos ONNX en CPU y necesitan imágenes pequeñas con baja latencia.
- Integración en pipelines existentes de diffusers con ONNX: los archivos siguen el layout ONNX de diffusers y los nombres de entrada/salida que genera `optimum` para las partes de Stable Diffusion, lo que facilita sustituir el pipeline por la variante ONNX.
- Aplicaciones de privacidad en el dispositivo: al ejecutarse localmente en el teléfono, las prompts no salen del dispositivo, útil en escenarios con requisitos de privacidad.
- Evaluación y benchmarking de modelos one-step: sirve como referencia reproducible (se documentan PSNR de 73,7–81,3 dB frente a `StableDiffusionPipeline` en fp32 sobre CPU con 12 prompts y la misma semilla de ruido) para comparar exportaciones ONNX de modelos de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (FID, CLIP score, etc.) en la información disponible. Los datos de verificación publicados por el autor son:

| Prueba | Resultado |
|---|---|
| Precisión de cada grafo frente a PyTorch (torch 2.16.0, diffusers 0.43.0, transformers 5.27.1) | Diferencia dentro de 5e-5 con las mismas entradas |
| Imágenes frente a diffusers (12 prompts, misma semilla, fp32 CPU) | PSNR de 73,7–81,3 dB sobre imágenes RGB de 8 bits |
| iPhone SE 2.ª gen (A13, 3 GB), ONNX Runtime 1.24.3 CPU, carga secuencial de partes | 13,3 s por imagen (mediana sobre 12 prompts, incluida la carga y la comprobación de imagen explícita); máximo 17,8 s |
| Memoria pico en iPhone SE | 975 MB por encima del footprint de la app en reposo |
| Acuerdo con Mac (M2) | 80,8 dB o más |
| CoreML (ONNX Runtime 1.24.3) | No viable: el proveedor CoreML no lee pesos de `model.onnx_data`; con pesos embebidos supera el límite de 2.200 MB de la app en el SE |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio pesa 1,8 GB en fp32 (text encoder 492 MB, UNet 1.265 MB, decoder 5 MB). En el iPhone SE el pico medido fue de 975 MB cargando las partes una a una, por lo que con carga secuencial el requisito de memoria es del orden de 1 GB.
- GPU recomendadas: no requiere GPU; está optimizado para ONNX Runtime en CPU. No se documentan requisitos de GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~2 GB de VRAM si se ejecuta en fp32, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: ONNX Runtime (CPU; proveedor CoreML descartado por el autor), layout ONNX de diffusers compatible con `optimum`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: 13,3 s por imagen (mediana, 12 prompts) en iPhone SE 2.ª gen con A13 y 3 GB; máximo 17,8 s. No se proporcionan cifras de throughput en otros equipos.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Pasos | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rafjasn/sdxs-512-dreamshaper-onnx | Difusión latente one-step (SDXS) | 512 × 512 | 1 | ONNX (fp32) | Open RAIL++-M | Hugging Face (0 descargas, 0 likes) |
| IDKiro/sdxs-512-dreamshaper | Difusión latente one-step (SDXS) | 512 × 512 | 1 | safetensors | Open RAIL++-M | Hugging Face (modelo base) |
| Stable Diffusion 1.5 / DreamShaper (original) | Difusión latente multi-paso | 512 × 512 | 20–50 típicos | safetensors | CreativeML Open RAIL-M | Ampliamente disponible |

No se dispone de datos de benchmarks comparativos (FID, CLIP score) entre estos modelos en la información proporcionada; la única comparación cuantitativa disponible es la equivalencia numérica frente a la implementación de diffusers en PyTorch (PSNR de 73,7–81,3 dB).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de DreamShaper y de datos de entrenamiento de Stable Diffusion, hereda los sesgos habituales de estos modelos.
- Riesgo de alucinación: como todo modelo de difusión, puede generar contenido incorrecto o incoherente; el autor advierte explícitamente de que, como otros modelos one-step pequeños, falla en recuentos y objetos pequeños ("a teapot and two cups" puede salir como tres teteras y una taza).
- Contenido no seguro: el autor indica que el modelo puede generar imágenes no aptas para el trabajo (NSFW); la app para la que se creó filtra cada imagen con un clasificador de contenido explícito antes de mostrarla.
- Limitaciones de contexto e idioma: prompt fijo de 77 tokens, una sola imagen de 512 × 512 por ejecución, sin image-to-image; no se especifican idiomas soportados.
- Restricciones de licencia: CreativeML Open RAIL++-M; el uso está sujeto a las restricciones de la cláusula 5 y del Anexo A (usos prohibidos), y si se distribuyen los archivos o derivados hay que propagar las mismas restricciones.
- Caveats para producción: es una exportación no oficial y no está afiliada a IDKiro; los pesos son los de IDKiro convertidos, pero los grafos ONNX y el `tokenizer.json` son modificaciones del autor. El proveedor CoreML de ONNX Runtime 1.24.3 no es viable con este layout de pesos. El scheduler cargado por diffusers es `DEISMultistepScheduler` (según `model_index.json`), aunque `scheduler_config.json` indique Euler.

## Enlaces

- Repositorio ONNX: https://huggingface.co/rafjasn/sdxs-512-dreamshaper-onnx
- Modelo base: https://huggingface.co/IDKiro/sdxs-512-dreamshaper
- Paper SDXS: https://arxiv.org/abs/2403.16627
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/rafjasn/sdxs-512-dreamshaper-onnx/blob/main/LICENSE.md
