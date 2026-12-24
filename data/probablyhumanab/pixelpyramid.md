# ProbablyHumanAB/PixelPyramid

## Resumen

PixelPyramid v1.0 es un modelo de difusión de texto a imagen especializado en pixel art y sprites de videojuego, desarrollado por ProbablyHumanAB y publicado en Hugging Face bajo licencia Apache 2.0. A diferencia de los modelos de difusión convencionales que trabajan en un espacio latente comprimido mediante VAE, PixelPyramid opera directamente en espacio de píxeles a resolución nativa de 64×64 con cuatro canales RGBA, lo que evita artefactos de reescalado y produce sprites con transparencia alfa binaria limpia y bordes alineados al píxel.

El modelo se construye como un fine-tune de la arquitectura P-JiT de 21.000 millones de parámetros de Linum-AI (Linum-AI/pjit-21k), con un tronco en BF16 y normas y refinador en FP32. Incorpora un refinador convolucional de etapa tardía (LateStagePixelRefiner) para condiciones de tiempo bajas, un LoRA Turbo de 8 pasos que reduce la generación a unos 0,40 segundos por sprite en una RTX 4090, y control opcional de paleta discreta en espacio OKLab con dithering protegido en bordes.

Su relevancia actual radica en que cubre un nicho poco atendido por los modelos generalistas: la generación de assets de pixel art listos para producción, con integración nativa en ComfyUI, un paquete cuantizado en INT4 para inferencia íntegra en navegador mediante WebGPU (3,63 GB en total) y condicionamiento textual enriquecido con Qwen3.5-4B. El repositorio acumula 222 descargas y 1 like desde su creación el 9 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión flow-matching en espacio de píxeles sobre P-JiT (transformer con parches 4×4), con LateStagePixelRefiner convolucional |
| Parametros totales | 21.000 millones en el modelo base (Linum-AI/pjit-21k); tamaño de repo 8,6 GB |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; la entrada de imagen es una rejilla de 16×16 parches de 4×4 = 256 tokens a 64×64 RGBA |
| Tipos de cuantizacion | BF16 (tronco), FP32 (normas y refinador), MLX-Affine INT4 con group_size=64 en el paquete WebGPU |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusers); LoRAs en safetensors; workflows ComfyUI en JSON |

## Arquitectura y entrenamiento

PixelPyramid es un modelo de difusión de flujo (flow matching) que opera directamente sobre un tensor RGBA de 64×64 píxeles, tokenizado en una rejilla de 4×4 parches (256 tokens) sin VAE de por medio. El tronco es un fine-tune de Linum-AI/pjit-21k, con pesos en BF16 y capas de normalización junto al refinador en FP32. Para las condiciones de ruido bajas (t <= 0,35) se activa un refinador convolucional denominado LateStagePixelRefiner, orientado a fijar contornos de 1 píxel, ojos legibles y sombreado plano limpio.

El condicionamiento textual se obtiene de estados ocultos multicapa de Qwen3.5-4B (capas 7, 15 y 27), lo que permite prompts descriptivos de 50 a 100 palabras con detalles de pose, vestuario, silueta y colores. El modelo se entrenó sobre los conjuntos de datos ProbablyHumanAB/moss-pixelart-64-large y ProbablyHumanAB/moss-pixelart-64. Además, incluye control de paleta discreta en espacio OKLab (paletas de Lospec como Resurrect 64, Endesga 32, PICO-8 o Sweetie 16), generación automática de rampas de 24 colores y dithering protegido en bordes. Un LoRA Turbo de 8 pasos (pixel_pyramid_64_v19_turbo8.safetensors, 139 MB) permite muestrear con CFG 1.0 y sampler Euler/simple en unas 8 iteraciones. Se referencian además dos LoRAs experimentales para resolución 32×32 y 16×16 y un adaptador de referencia de estilo/edición sobre checkpoints v12/v14.

## Capacidades

- Generación de texto a imagen en pixel art nativo a 64×64 RGBA con transparencia alfa binaria limpia.
- Salida de sprites alineados al píxel, sin artefactos de reescalado ni desenfoque.
- Control de paleta discreta mediante paletas Lospec, rampas automáticas OKLab de 24 colores o colores hexadecimales personalizados.
- Dithering con protección de bordes (checkerboard dithering) integrado en los nodos de ComfyUI.
- Modo Turbo de 8 pasos con LoRA dedicado (CFG 1.0, sampler Euler/simple) para generación rápida.
- Condicionamiento textual enriquecido con Qwen3.5-4B; switch opcional de Prompt Enhancer en el workflow de ComfyUI.
- Adaptadores experimentales para resolución nativa 32×32 y 16×16, y para referencia de estilo, turnaround de personaje y edición de sprites.
- Inferencia 100 % en cliente en navegador mediante WebGPU (diffusers.js y @huggingface/kernels) con el paquete INT4.
- Integración nativa en ComfyUI mediante nodos propios (ComfyUI-PixelPyramid y ComfyUI-PJiT).
- Tool calling, agentes, visión general, audio y razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Producción de sprites para videojuegos 2D: generación directa de personajes, ítems y enemigos a 64×64 RGBA con transparencia binaria, listos para importar en motores como Godot, Unity o GameMaker sin postprocesado de recorte.
- Pipeline de assets con paleta fija: fijar una paleta Lospec (por ejemplo Endesga 32 o PICO-8) para que todo el set de sprites comparta coherencia cromática, usando el control OKLab y el dithering protegido en bordes.
- Iteración rápida en ComfyUI: con el LoRA Turbo de 8 pasos y CFG 1.0, generar variantes en menos de medio segundo por sprite en una RTX 4090, lo que permite explorar decenas de diseños por minuto.
- Generación en el navegador para herramientas de creación colaborativa: el paquete INT4 de 3,63 GB (denoiser 1,25 GB + encoder Qwen3.5-4B 2,38 GB) permite que artistas generen sprites sin servidor GPU, mediante WebGPU y diffusers.js.
- Turnaround y edición de sprites: con el LoRA experimental v14_ref64 (T=2) y el workflow PixelPyramid-Edit-Turnaround, generar vistas de un personaje o editar un sprite existente manteniendo estilo.
- Prototipado a baja resolución: con los adaptadores experimentales de 32×32 y 16×16, producir iconos y sprites para juegos retro de resolución reducida sin reescalado.
- Generación automática de hojas de tiles o elementos decorativos: prompts descriptivos de 50 a 100 palabras combinados con el Prompt Enhancer para producir siluetas y sombreados planos coherentes con el estilo pixel art.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Sí se documenta un dato de rendimiento operativo: aproximadamente 0,40 segundos por sprite en una RTX 4090 con el LoRA Turbo de 8 pasos (CFG 1.0, Euler/simple).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en BF16 ocupa 4,36 GB de pesos; el paquete WebGPU cuantizado en INT4 suma 1,25 GB (denoiser fusionado v1.0 + Turbo8) y 2,38 GB (encoder Qwen3.5-4B en dos shards, sin torre de visión), es decir, 3,63 GB totales.
- GPU recomendadas: RTX 4090 (referencia del autor para ~0,40 s/sprite); el tamaño de pesos permite ejecutar el modelo en GPUs de gama media con suficiente VRAM.
- Cabe en GPU de consumo: sí, el paquete INT4 de 3,63 GB es compatible con GPUs de consumo con al menos 4 GB de VRAM efectiva; el modelo base BF16 de 4,36 GB requiere holgura adicional para el encoder.
- Opciones de despliegue: ComfyUI con nodos nativos (ComfyUI-PixelPyramid y ComfyUI-PJiT), diffusers (librería Python), navegador con WebGPU mediante @huggingface/diffusers (diffusers.js) y @huggingface/kernels.
- Latencia y throughput: ~0,40 s por sprite en RTX 4090 con Turbo 8 pasos; el modo base (30 pasos, CFG 3.5) no reporta tiempo medido.
- Instalación: script install.py permite descargar pesos, nodos y workflows en un comando para ComfyUI; el paquete WebGPU se descarga excluyendo "webgpu/*" si no se necesita.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni comparativas con modelos equivalentes en la información proporcionada. Como referencia estructural, el modelo base indicado por el autor es Linum-AI/pjit-21k (21.000 millones de parámetros, licencia no disponible en esta ficha), del que PixelPyramid es un fine-tune especializado. Otros modelos especializados en pixel art o sprites no aparecen mencionados en la documentación consultada.

## Limitaciones y advertencias

- Resolución nativa fija a 64×64; las resoluciones 32×32 y 16×16 requieren adaptadores marcados como experimentales.
- Los LoRAs experimentales (v14_ref64, v12_res32, v12_res16) se entrenaron sobre checkpoints anteriores (v12/v14), no sobre v1.0, por lo que su comportamiento con el modelo base actual puede ser irregular.
- Riesgo de alucinación de detalles finos: al operar en 64×64 píxeles, la información por píxel es limitada y los prompts con exigencia de detalle anatómico o tipográfico pueden no reproducirse con fidelidad.
- Idiomas soportados no documentados; el condicionamiento textual depende de Qwen3.5-4B y los prompts de ejemplo están en inglés.
- Sesgos conocidos: no se documentan sesgos del modelo en la información disponible.
- Uso comercial permitido por la licencia Apache 2.0, pero se debe verificar que los datasets de entrenamiento (ProbablyHumanAB/moss-pixelart-64 y moss-pixelart-64-large) no impongan restricciones adicionales.
- La calidad de los sprites mostrados en la model card procede de cherry-picking, según indicación del propio autor; los resultados no seleccionados pueden tener calidad inferior.
- Requiere ComfyUI con nodos propios o el runtime P-JiT para el flujo completo; el uso con diffusers estándar puede necesitar configuración adicional.
- No se declaran capacidades de visión, audio, tool calling ni agentes; el modelo es únicamente texto a imagen en espacio RGBA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProbablyHumanAB/PixelPyramid
- Demo en navegador (WebGPU): https://pixelpyramid.probablyhuman.se
- Modelo base P-JiT: https://huggingface.co/Linum-AI/pjit-21k
- Dataset moss-pixelart-64-large: https://huggingface.co/datasets/ProbablyHumanAB/moss-pixelart-64-large
- Dataset moss-pixelart-64: https://huggingface.co/datasets/ProbablyHumanAB/moss-pixelart-64
- Paper de referencia arXiv:2511.13720 (https://arxiv.org/abs/2511.13720)
- Paletas Lospec: https://lospec.com/palette-list
- Librería diffusers.js: @huggingface/diffusers
- Librería de kernels: @huggingface/kernels
