# TensorForger/AyVAE-2D

## Resumen

AyVAE-2D es un VAE de imágenes RGB y RGBA desarrollado por TensorForger como componente del ecosistema Steppe 2.0. Su particularidad es que un único fichero de 364 MB (0,4 GB en el repositorio) contiene dos codificadores y tres decodificadores, de modo que una imagen se codifica una sola vez en un latente de 48 canales y después se puede reconstruir con distinto nivel de esfuerzo: un decodificador de vista previa de 0,58M de parámetros, uno intermedio de 10,2M y uno de alta fidelidad de 101,6M.

El modelo resuelve el compromiso entre velocidad y calidad en pipelines de imagen a imagen: permite iterar rápidamente sobre composición y encuadre con el decodificador rápido y reservar el decodificador Teacher para el detalle final, sin recodificar la imagen. Además, gestiona transparencia de forma nativa: los 32 primeros canales del latente almacenan color y los 16 últimos almacenan opacidad, con lo que soporta capas RGBA con alpha recto.

Es relevante ahora porque encaja en flujos de trabajo de ComfyUI (existe un nodo específico, ComfyUI-Steppe) y porque se acompaña de un benchmark reproducible sobre 1.000 fotografías de Axis-V1 a 1024 × 1024, con métricas de Patch FID, PSNR y LPIPS frente a otras 15 configuraciones de VAE.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VAE 2D con normalización afín por canal y atención con ventanas; codificador y decodificadores separados para color y opacidad |
| Parámetros totales | Codificadores: 69,5M. Decodificadores: 101,6M (High/Teacher), 10,2M (Medium/WiT), 0,58M (Low/Preview) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); factor de compresión espacial de 8 × 8 píxeles por celda latente |
| Tipos de cuantización | No disponible; el benchmark se realizó con pesos BF16 eager |
| Idiomas soportados | No disponible (modelo de imagen, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`ayvae_2d.safetensors`, 364 MB) |

## Arquitectura y entrenamiento

AyVAE-2D es un autoencoder variacional para imágenes con una arquitectura local que emplea normalización afín por canal y atención con ventanas. El latente tiene forma `[B, 48, H/8, W/8]`: cada celda cubre un bloque de 8 × 8 píxeles, los 32 primeros canales codifican color y los 16 restantes codifican opacidad relativa a un lienzo completamente opaco (un bloque de opacidad a cero significa opacidad total). Los códigos latentes están normalizados con el esquema `ayvae_v1`.

El modelo se inicializó a partir de KVAE-2D-3.0 (kandinskylab). El decodificador High usa ramas separadas de color y opacidad y puede omitir la pasada de opacidad cuando la salida es RGB; los decodificadores Medium y Low decodifican ambas juntas. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (no aplica de forma directa a un VAE).

## Capacidades

- Reconstrucción de imágenes RGB y RGBA con tres niveles de calidad seleccionables a partir de un único latente.
- Codificación y decodificación con soporte nativo de transparencia (alpha recto) mediante una rama de opacidad dedicada.
- Decodificación con tres presupuestos de cómputo: Preview (0,4 ms), WiT (6,3 ms) y Teacher (150,2 ms) según las mediciones del autor en RTX 5090.
- Procesamiento por mosaicos (tiling) activado por defecto, con tamaño de mosaico automático o configurable.
- Vista previa progresiva durante decodificaciones grandes (opción `preview`).
- Compatibilidad con los nodos de ComfyUI-Steppe 2.0 y lectura de las salidas de los 11 traductores Steppe y de Steppe-AyVAE-2D.
- Ampliación 2× de latentes mediante el modelo de un paso Steppe Upscale Latent (500M) insertado entre codificador y decodificador.
- No es un modelo generativo de texto ni de imagen desde ruido: es un VAE de reconstrucción y codificación para pipelines de imagen a imagen.

## Casos de uso

- Iteración rápida de composición en ComfyUI: codificar una imagen una vez y decodificarla con el decodificador Preview (0,4 ms) para ajustar encuadre y disposición antes de lanzar la decodificación final con Teacher.
- Reconstrucción de alta fidelidad de retratos y fotografías: usar el decodificador Teacher (Patch FID 0,295) para preservar detalle fino como cabello, bordados o reflejos en imágenes de 1024 × 1280.
- Flujos con capas transparentes: recortes RGBA (por ejemplo, cutouts generados por modelos de diseño) se codifican con `encode_alpha` y se decodifican con `decode_alpha`, conservando alpha recto en la salida.
- Upscaling 2× dentro de un pipeline latente: insertar Steppe Upscale Latent entre AyVAE Encode y AyVAE Decode evita decodificar y recodificar la imagen intermedia.
- Procesado de imágenes grandes por mosaicos: con `tile_size=0` el modelo ajusta automáticamente el tamaño de mosaico, lo que permite trabajar con resoluciones que no cabrían en memoria de una sola pasada.
- Integración en herramientas de edición y retoque: al separar color y opacidad, se pueden manipular capas de transparencia sin recomponer la imagen RGB desde cero.
- Evaluación y selección de VAEs: el benchmark sobre Axis-V1 (1.000 imágenes a 1024 × 1024) permite comparar el modelo con otras 15 configuraciones usando Patch FID, PSNR y LPIPS.

## Benchmarks y rendimiento

El autor publica un benchmark de reconstrucción a 1× sobre 1.000 fotografías de Axis-V1 a 1024 × 1024, con Patch FID calculado sobre mosaicos RGB nativos de 256 × 256. Los tiempos son de decodificación sin mosaicos, batch uno, en RTX 5090 con pesos BF16 eager.

| Esfuerzo | Decodificador | Parámetros | Patch FID ↓ | Tiempo de decodificación |
|---|---|---:|---:|---:|
| High | Teacher | 101,6M | 0,295 | 150,2 ms |
| Medium | WiT | 10,2M | 0,474 | 6,3 ms |
| Low | Preview | 0,58M | 2,887 | 0,4 ms |

El tiempo de High incluye ambas ramas del decodificador. El documento BENCHMARK.md del repositorio incluye además PSNR, LPIPS, error de color, memoria, velocidad de codificación y una comparación con Imagenette, así como los resultados de 15 configuraciones de VAE en el mismo conjunto de prueba. No se han publicado en la información disponible resultados de benchmarks comparativos con modelos concretos alternativos (MMLU, HumanEval y similares no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El fichero de pesos ocupa 364 MB en BF16, por lo que el modelo cabe holgadamente en cualquier GPU con varios GB de VRAM; el consumo real dependerá de la resolución de la imagen y del uso de mosaicos.
- GPU recomendadas: el autor mide en una RTX 5090. Por tamaño de pesos, el modelo debería ejecutarse en GPUs consumer como RTX 3060, 4060, 4070, 4080 y 4090, así como en A100 o H100, aunque no se publican mediciones en esas tarjetas.
- Cabe en GPU consumer: sí, por el tamaño del fichero (364 MB), sin que la información disponible detalle requisitos mínimos de VRAM.
- Opciones de despliegue: ComfyUI mediante la extensión ComfyUI-Steppe 2.0 (instalable desde ComfyUI-Manager o con `comfy node install steppe`). No se mencionan otros servidores de inferencia (vLLM, TGI, llama.cpp, Ollama) para este modelo.
- Latencia y throughput: decodificación de 0,4 ms (Preview), 6,3 ms (WiT) y 150,2 ms (Teacher) por imagen a 1024 × 1024 en RTX 5090, batch uno y sin mosaicos. No se publican cifras de codificación ni de throughput con lotes mayores.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| AyVAE-2D | VAE RGB/RGBA con tres decodificadores | 69,5M (codificadores) + 101,6M / 10,2M / 0,58M (decodificadores) | MIT | Hugging Face y ComfyUI-Steppe |
| KVAE-2D-3.0 | VAE 2D (modelo base de inicialización) | No disponible | No disponible | Hugging Face (kandinskylab) |
| Otras 15 configuraciones de VAE del benchmark Axis-V1 | VAE de imagen | No disponible | No disponible | No disponible |

La información disponible no identifica por nombre a los 15 VAE comparados en el benchmark ni ofrece sus cifras individuales, por lo que no se puede construir una comparativa numérica detallada con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo generativo: solo codifica y reconstruye imágenes; no genera imágenes desde texto ni desde ruido.
- El decodificador Preview tiene un Patch FID de 2,887, muy superior al de Teacher (0,295), por lo que no es adecuado para resultados finales.
- El latente pierde resolución espacial por un factor de 8 × 8; detalles por debajo de ese bloque no se representan de forma directa.
- Las mediciones de latencia publicadas corresponden a una única GPU (RTX 5090) y no se han verificado en otras tarjetas.
- El modelo se inicializó a partir de KVAE-2D-3.0; no se detallan en la información disponible los datos de entrenamiento ni posibles sesgos heredados.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la reconstrucción puede introducir artefactos en texturas finas según el decodificador elegido.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El modelo está etiquetado para ComfyUI; fuera de ese ecosistema requeriría implementar manualmente la carga del safetensors y el formato latente `ayvae_v1`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorForger/AyVAE-2D
- Galería interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de ampliación de imagen: https://huggingface.co/spaces/TensorForger/Steppe
- Colección Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Modelo Steppe-AyVAE-2D (upscaler de un paso): https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- Modelo base KVAE-2D-3.0: https://huggingface.co/kandinskylab/KVAE-2D-3.0
- Dataset Axis-V1: https://huggingface.co/datasets/refine-axis/axis-v1_1k
