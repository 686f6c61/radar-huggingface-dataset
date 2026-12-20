# ProbablyHumanAB/PixelPyramid

## Resumen

PixelPyramid v1.0 es un modelo de difusión de texto a imagen en espacio de píxeles nativo de 64×64 con cuatro canales RGBA, desarrollado por ProbablyHumanAB sobre la arquitectura P-JiT de Linum-AI (modelo base Linum-AI/pjit-21k). Su objetivo es generar sprites de videojuego nítidos, alineados a píxel y con transparencia alfa binaria limpia, evitando el reescalado mediante VAE y los artefactos de desenfoque típicos de los modelos de difusión convencionales.

El modelo opera mediante flow matching directo sobre una rejilla de parches de 4×4 (256 tokens) con un refinador convolucional de etapa tardía (`LateStagePixelRefiner`) que se activa con t ≤ 0,35 para producir contornos de 1 píxel, ojos legibles y sombreado plano. Incluye un LoRA Turbo destilado de 8 pasos que genera un sprite en aproximadamente 0,40 s en una RTX 4090, control opcional de paleta discreta en OKLab con tramado protegido de bordes, y un paquete cuantizado en INT4 para inferencia íntegra en navegador mediante WebGPU.

Su relevancia actual radica en que cubre un nicho poco atendido —generación de arte de píxeles con control de paleta y alfa real— con flujos listos para ComfyUI, nodos personalizados y despliegue cliente-side sin servidor, lo que lo hace útil tanto para pipelines de producción de activos 2D como para herramientas web interactivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión en espacio de píxeles basada en P-JiT (Linum-AI/pjit-21k), flow matching sobre rejilla de parches 4×4 (256 tokens), 4 canales RGBA, con `LateStagePixelRefiner` convolucional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionado por codificador de texto Qwen3.5-4B; sin ventana de contexto declarada) |
| Tipos de cuantizacion | BF16 (tronco principal), FP32 (normas y refinador), INT4 MLX-Affine con `group_size=64` (paquete WebGPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo principal 4,36 GB; LoRA Turbo 139 MB; paquete WebGPU 3,63 GB) |

## Arquitectura y entrenamiento

PixelPyramid emplea un transformer de difusión en espacio de píxeles derivado de P-JiT, sin VAE intermedio: la generación ocurre directamente sobre una imagen de 64×64 con cuatro canales (R, G, B, A) tokenizada en parches de 4×4, lo que da 256 tokens por muestra. El entrenamiento usa flow matching y un refinador convolucional de etapa tardía que solo interviene cuando el nivel de ruido t es inferior o igual a 0,35, momento en el que se fijan detalles finos como contornos de 1 píxel, rasgos faciales y sombreado plano. El condicionamiento textual proviene de estados ocultos multicapa de Qwen3.5-4B (capas 7, 15 y 27), lo que permite prompts descriptivos de 50 a 100 palabras.

El modelo se afinó sobre el checkpoint base Linum-AI/pjit-21k utilizando los datasets ProbablyHumanAB/moss-pixelart-64-large y ProbablyHumanAB/moss-pixelart-64. Se distribuye un LoRA Turbo destilado de 8 pasos (`pixel_pyramid_64_v19_turbo8.safetensors`) que permite muestrear con CFG 1.0 y sampler Euler/simple. Además, el repositorio incluye LoRAs experimentales para resolución nativa de 32×32 y 16×16, y un adaptador de referencia de estilo y edición de sprites (T=2) entrenado sobre checkpoints anteriores. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto a imagen en espacio de píxeles nativo de 64×64 con canal alfa (RGBA) y transparencia binaria limpia.
- Producción de sprites de videojuego nítidos, alineados a píxel, con contornos de 1 píxel y sombreado plano.
- Control de paleta discreta en espacio OKLab: paletas de Lospec (Resurrect 64, Endesga 32, PICO-8, Sweetie 16), rampas automáticas de 24 colores o colores hexadecimales personalizados.
- Tramado (dithering) protegido de bordes para preservar siluetas y contornos.
- Modo Turbo de 8 pasos mediante LoRA destilado, con CFG 1.0 y sampler Euler/simple.
- Condicionamiento textual enriquecido con Qwen3.5-4B (capas 7, 15, 27) y conmutador opcional de "Prompt Enhancer" en el flujo de ComfyUI.
- Adaptadores experimentales para resolución nativa de 32×32 y 16×16, y para referencia de estilo, turnaround de personaje y edición de sprites.
- Inferencia en navegador mediante WebGPU con el paquete INT4 y `@huggingface/diffusers` (diffusers.js) más `@huggingface/kernels`.
- Integración nativa con ComfyUI mediante nodos personalizados (cargador, selector de paleta OKLab, tramado a tablero de ajedrez y previsualización) y flujos de trabajo listos para usar.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de entrada (el codificador de texto del paquete WebGPU tiene el tower de visión eliminado).

## Casos de uso

- Producción de sprites para videojuegos 2D: el modelo genera activos RGBA de 64×64 con alfa binaria y contornos alineados a píxel, listos para importar en motores como Godot, Unity o GameMaker sin post-procesado de transparencia.
- Generación masiva de variantes de personajes en pipelines de contenido: con el LoRA Turbo de 8 pasos (~0,40 s por sprite en RTX 4090) se pueden producir cientos de variantes por lotes para prototipado rápido o contenido procedural.
- Coherencia de estilo mediante control de paleta: al fijar una paleta de Lospec (por ejemplo Resurrect 64 o PICO-8) con tramado OKLab, todos los sprites de un proyecto comparten una paleta consistente sin retoque manual.
- Herramientas web interactivas sin servidor: el paquete WebGPU INT4 (3,63 GB totales) permite generar sprites íntegramente en el navegador del usuario, útil para editores de personajes, demos o generadores comunitarios.
- Integración en ComfyUI para artistas técnicos: los flujos incluidos (TextToImage con subgrafos y Simple de 11 nodos) permiten encadenar PixelPyramid con otros nodos de ComfyUI para composición, edición o variaciones.
- Edición y turnaround de personajes: el LoRA experimental de referencia de estilo (T=2) y el flujo PixelPyramid-Edit-Turnaround permiten generar vistas coherentes de un mismo personaje o editar sprites existentes.
- Generación de iconos y elementos de interfaz retro: la resolución nativa de 64×64 con alfa limpia es adecuada para iconos de inventario, retratos de diálogo o elementos de HUD en juegos con estética pixel art.
- Activos para resolución reducida: los adaptadores experimentales de 32×32 y 16×16 permiten generar directamente a resoluciones menores sin reescalado, útiles para juegos de estilo retro o tilesets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo principal en BF16 ocupa 4,36 GB en disco; se estima un uso de VRAM en torno a 6-10 GB incluyendo el codificador de texto Qwen3.5-4B, aunque no se proporciona una cifra oficial.
- Paquete WebGPU INT4: 3,63 GB totales (1,25 GB denoiser fusionado + 2,38 GB codificador de texto), pensado para ejecutarse en el navegador con WebGPU.
- GPU recomendadas: RTX 4090 para el modo Turbo (≈0,40 s por sprite según el autor). No se especifican requisitos para otras GPU.
- Compatibilidad con GPU de consumo: el tamaño del modelo principal (4,36 GB) sugiere que cabe en GPU de consumo con 8 GB o más de VRAM, pero no se confirma en la información disponible.
- Opciones de despliegue: ComfyUI (con nodos personalizados ComfyUI-PixelPyramid y ComfyUI-PJiT), instalador `install.py`, y navegador mediante WebGPU con `@huggingface/diffusers` (diffusers.js) y `@huggingface/kernels`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de imagen).
- Latencia y throughput: ≈0,40 s por sprite en RTX 4090 con el LoRA Turbo de 8 pasos, CFG 1.0, sampler Euler/simple. Para el modo base (30 pasos, CFG 3.5) no se indica latencia.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, PixelPyramid se diferencia de los modelos de difusión de propósito general (por ejemplo, Stable Diffusion o Flux) en que opera en espacio de píxeles nativo de 64×64 con alfa RGBA y control de paleta, en lugar de generar a resoluciones altas y reescalar. No obstante, no se dispone de cifras de parámetros, contexto ni benchmarks de esos modelos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Resolución nativa fija de 64×64: no está pensado para generar imágenes de mayor resolución; los adaptadores de 32×32 y 16×16 son experimentales y entrenados sobre checkpoints anteriores (v12/v14).
- Los LoRAs experimentales (referencia de estilo, resoluciones reducidas) se entrenaron sobre checkpoints v12/v14, no sobre v1.0, por lo que su compatibilidad y calidad con el modelo principal no están garantizadas.
- Dependencia de un codificador de texto externo (Qwen3.5-4B de Comfy-Org/Qwen3.5): es necesario descargarlo por separado y colocarlo en `ComfyUI/models/text_encoders/`.
- El rendimiento óptimo requiere prompts descriptivos de 50-100 palabras; para ideas cortas se recomienda el conmutador "Prompt Enhancer", lo que añade una etapa adicional al flujo.
- No se han publicado datos sobre sesgos, tasas de alucinación, idiomas soportados ni evaluación cuantitativa de calidad; la información disponible es únicamente la model card del autor.
- El paquete WebGPU requiere un navegador con soporte de WebGPU y 3,63 GB de descarga; el codificador de texto del paquete WebGPU tiene el tower de visión eliminado, por lo que no admite condicionamiento visual.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Linum-AI/pjit-21k y el codificador Qwen3.5-4B tienen sus propias licencias que deben verificarse antes de un despliegue en producción.
- El repositorio ocupa 39,4 GB, lo que implica una descarga considerable si no se excluye el directorio `webgpu/` (el propio autor recomienda `--exclude "webgpu/*"` en la instalación para ComfyUI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProbablyHumanAB/PixelPyramid
- Modelo base P-JiT: https://huggingface.co/Linum-AI/pjit-21k
- Codificador de texto Qwen3.5: https://huggingface.co/Comfy-Org/Qwen3.5
- Dataset moss-pixelart-64-large: https://huggingface.co/datasets/ProbablyHumanAB/moss-pixelart-64-large
- Dataset moss-pixelart-64: https://huggingface.co/datasets/ProbablyHumanAB/moss-pixelart-64
- Paletas de Lospec: https://lospec.com/palette-list
- Referencia arXiv citada en los tags: arxiv:2511.13720
