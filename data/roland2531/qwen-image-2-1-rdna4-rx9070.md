# Roland2531/Qwen-Image-2.1-RDNA4-RX9070

## Resumen

Qwen-Image-2.1-RDNA4-RX9070 es un paquete de pesos pre-fusionados para el modelo de difusion texto-a-imagen Qwen-Image-2.1, empaquetado por el usuario Roland2531 para su uso en GPUs AMD con arquitectura RDNA 4, concretamente la Radeon RX 9070 de 16 GB. No se trata de un modelo entrenado desde cero, sino de una conversión y cuantización específica del checkpoint base de Qwen (Qwen/Qwen-Image-2.1) combinado con la variante Uncensored Omni de ChatR Labs, orientada a ComfyUI y al runtime ROCm.

El problema que resuelve es práctico: el checkpoint oficial de Qwen-Image-2.1 no cabe ni se ejecuta de forma eficiente en GPUs de consumo AMD de gama media-alta bajo ROCm. Este paquete ofrece checkpoints DiT en INT8 con fusión en dominio rotado (ConvRot), eliminando el coste en tiempo de ejecución de las LoRA turbo y reduciendo el error de cuantización respecto a una ida y vuelta en BF16. Se distribuyen dos variantes: turbo8 (8 pasos, recomendada por defecto) y turbo4 (4 pasos, para borradores rápidos).

Es relevante ahora porque el ecosistema de difusión en GPUs AMD bajo ROCm está mucho menos maduro que en NVIDIA, y este tipo de empaquetados específicos por hardware, con nodo de ComfyUI propio y benchmarks medidos en una RX 9070 real, permiten a desarrolladores e investigadores ejecutar un modelo de imagen de última generación en hardware de consumo. El repositorio ocupa 14,5 GB e incluye únicamente los pesos del DiT; requiere descargar aparte el text encoder y el VAE oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de Qwen-Image-2.1, pesos en INT8 con fusión ConvRot en dominio rotado |
| Parametros totales | no disponible (el fichero DiT cuantizado pesa 6,76 GiB; el modelo base no declara recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; el text encoder es Qwen3-VL 8B) |
| Tipos de cuantizacion | INT8 ConvRot fused (group_size=256, base Hadamard ortogonal por bloques); text encoder w4a8; VAE bf16 |
| Idiomas soportados | no disponibles (prompts multilingües vía text encoder Qwen3-VL) |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen-Image-2.1, un diffusion transformer de la familia Qwen orientado a generación de imágenes y edición imagen-a-imagen. El text encoder asociado es Qwen3-VL 8B, cuantizado a w4a8 en el paquete oficial de Comfy-Org, y el VAE se distribuye en bf16. Este repositorio no entrena el modelo: parte del checkpoint INT8-ConvRot publicado por ChatR Labs (variante Uncensored Omni) y aplica una fusión algebraica de las LoRA turbo directamente sobre los pesos cuantizados.

La innovación técnica clave es la fusión en dominio rotado. El checkpoint base almacena los pesos en la base de Hadamard Regular ortogonal por bloques de `comfy_kitchen` (W0 = (S · q0) R^T, con R = R^T = R^-1 y group_size=256). En lugar de desquantizar toda la matriz a BF16, rotar y volver a cuantizar, se aplica la identidad (W0 + cBA)R = S · q0 + cB(AR): solo se rota el factor A de la LoRA (rango 64), la fusión se acumula en FP32, las filas INT8 no saturadas se preservan literalmente y se hace una única recuantización INT8 por filas. El resultado es una reducción del error de cuantización del 7,8 % (relL2 = 0,00700 frente a 0,00759 del round-trip BF16) y la eliminación total del sobrecoste de LoRA en inferencia.

## Capacidades

- Generación de imágenes texto-a-imagen (T2I) a resoluciones de 1024×1024 y 1536×1536 verificadas en benchmarks.
- Edición de imágenes imagen-a-imagen (I2I) con el text encoder Qwen3-VL 8B, incluyendo codificación visual (ViT) cacheada en CPU.
- Muestreo acelerado con dos variantes turbo: 8 pasos (calidad por defecto) y 4 pasos (borrador rápido).
- Variante Uncensored Omni: el checkpoint base de ChatR Labs relaja las restricciones de contenido del modelo original.
- Integración nativa con ComfyUI mediante nodo personalizado, sin necesidad de nodo cargador de LoRA.
- Soporte de prompts multilingües heredado del text encoder Qwen3-VL (idiomas concretos no declarados).
- No dispone de tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagen, no un LLM.

## Casos de uso

- Generación de ilustraciones en estaciones de trabajo AMD: un equipo con RX 9070 de 16 GB puede producir imágenes de 1024×1024 en unos 5,4 s con prompt cacheado y 9,3 s con prompt nuevo, lo que permite iterar en local sin depender de la nube.
- Prototipado rápido de conceptos visuales: la variante turbo4 reduce la edición I2I a 11,4 s de extremo a extremo, adecuada para sesiones de exploración de ideas donde prima la velocidad sobre el acabado final.
- Edición de imágenes por lotes: el pipeline I2I con caché de ViT en CPU (0,72 s de codificación visual) hace viable procesar catálogos o variaciones de producto de forma repetida sobre la misma imagen de referencia.
- Render de alta resolución para impresión o web: la ruta de 1536×1536 con `WAN_STRIP_ELEMS=2^22` completa en 17,1 s, suficiente para generar material gráfico de calidad en un flujo de trabajo doméstico.
- Investigación en cuantización y despliegue en ROCm: el repositorio incluye el script reproducible `scripts/fuse_qwen21_int8.py`, útil para estudiar el impacto de la fusión en dominio rotado sobre la fidelidad del modelo.
- Creación de contenido sin filtros editoriales: la variante Uncensored Omni está pensada para flujos creativos o de investigación que requieran evitar las restricciones del checkpoint original, siempre dentro de los límites legales aplicables.
- Automatización de pipelines de ComfyUI: al ser un single-file con checksums SHA256 publicados, se puede integrar en despliegues reproducibles y verificar la integridad de los pesos en cada arranque.

## Benchmarks y rendimiento

Rendimiento medido por el autor en AMD Radeon RX 9070 16 GB, 32 GB de RAM, Windows 11 y ROCm 7.2, con el nodo ComfyUI-QwenImage21-RDNA4 y los flags `--use-ck-attention --reserve-vram 4.0`:

| Carga de trabajo | Modelo | CLIP (+ViT/VAEe) | Muestreo DiT | Decodificacion VAE | Total extremo a extremo |
|---|---|---:|---:|---:|---:|
| 8 pasos 1024×1024 T2I (prompt cacheado) | turbo8 fused | 0,00 s | 4,12 s | 1,26 s | 5,39 s |
| 8 pasos 1024×1024 T2I (prompt nuevo) | turbo8 fused | 2,31 s | 5,79 s | 1,18 s | 9,27 s |
| 8 pasos 1024×1024 I2I (completo) | turbo8 fused + cache CPU | 3,37 s (ViT 0,72 s) | 10,47 s (4,8 s puro) | 0,82 s | 14,66 s |
| 8 pasos 1536×1536 T2I (alta resolucion) | turbo8 fused | 2,20 s | 11,92 s | 3,02 s | 17,14 s |
| 4 pasos 1024×1024 I2I (rapido) | turbo4 fused + cache CPU | 3,37 s | 7,22 s | 0,82 s | 11,41 s |

Fidelidad de los pesos fusionados respecto al dominio FP32 rotado: turbo8 con cos = 0,999975 y relL2 = 0,00700; turbo4 con cos = 0,999965 y relL2 = 0,00833. No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el DiT cuantizado ocupa 6,76 GiB; con text encoder (5,88 GiB) y VAE (0,63 GiB) el conjunto cabe en 16 GB con los flags recomendados (`--reserve-vram 4.0`).
- GPU objetivo: AMD Radeon RX 9070 (RDNA 4, 16 GB) bajo ROCm 7.2 en Windows 11; es el hardware verificado por el autor.
- Otras GPU AMD RDNA 4 con al menos 16 GB deberían ser compatibles; no hay verificación publicada para otros modelos.
- No está pensado para GPU NVIDIA ni para CUDA: los pesos están empaquetados y verificados para el runtime ROCm y el nodo específico de ComfyUI.
- Despliegue: ComfyUI con el nodo personalizado ComfyUI-QwenImage21-RDNA4; no se mencionan opciones vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión en este formato).
- Latencia y throughput: entre 5,4 s y 17,1 s por imagen según resolución, pasos y caché de prompt (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-RDNA4-RX9070 (este) | DiT INT8 ConvRot fused, turbo8/turbo4 | no disponible (DiT 6,76 GiB) | 1024×1024 y 1536×1536 verificadas | qwen-research | Hugging Face, ComfyUI |
| Qwen/Qwen-Image-2.1 (oficial) | DiT original | no disponible | no disponible | qwen-research | Hugging Face |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized | DiT INT8 ConvRot base + LoRA | no disponible | no disponible | no disponible | Hugging Face |
| Comfy-Org/Qwen-Image-2.1 | Paquete ComfyUI (text encoder + VAE + DiT) | no disponible | no disponible | qwen-research | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es necesario revisar los términos exactos en el enlace de licencia del modelo base antes de cualquier despliegue productivo.
- La variante Uncensored Omni elimina filtros de contenido del checkpoint original; el responsable del despliegue asume la totalidad del riesgo legal y editorial.
- El modelo está empaquetado y verificado únicamente para AMD RDNA 4 (RX 9070) bajo ROCm; no hay garantías de funcionamiento en otras GPU, sistemas operativos o versiones de ROCm.
- Depende de un nodo de ComfyUI de terceros (ComfyUI-QwenImage21-RDNA4); su mantenimiento y compatibilidad futura no están garantizados.
- Requiere descargar por separado el text encoder y el VAE oficiales de Comfy-Org; el repositorio no es autosuficiente.
- No se han publicado evaluaciones de sesgo, alucinación visual ni calidad de imagen (FID, CLIP score); el autor solo reporta fidelidad de cuantización y latencias.
- Los idiomas soportados no están declarados; el comportamiento multilingüe depende del text encoder Qwen3-VL y no ha sido verificado por el autor.
- Al ser una cuantización INT8, existe una pérdida de fidelidad respecto al modelo en BF16 (relL2 ≈ 0,007), aceptable según el autor pero no despreciable en detalles finos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Roland2531/Qwen-Image-2.1-RDNA4-RX9070
- Modelo base oficial: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Checkpoint Uncensored Omni cuantizado: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- LoRA Uncensored Omni: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1
- Paquete ComfyUI oficial: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Nodo ComfyUI y workflows: https://github.com/ruina37520198-a11y/ComfyUI-QwenImage21-RDNA4
- Text encoder (descarga directa): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/resolve/main/text_encoders/qwen3vl_8b_w4a8.safetensors
- VAE (descarga directa): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/resolve/main/vae/qwen_image_2.1_vae_bf16.safetensors
