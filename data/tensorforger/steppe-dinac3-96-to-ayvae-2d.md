# TensorForger/Steppe-dinac3-96-to-AyVAE-2D

## Resumen

Steppe-dinac3-96-to-AyVAE-2D es un traductor de latentes desarrollado por TensorForger que convierte representaciones latentes del códec dinac3_96 (96 canales, factor de compresión 16) en latentes compatibles con AyVAE-2D (48 canales, factor de compresión 8) manteniendo la resolución original de la imagen. El objetivo es desbloquear el ecosistema de decodificadores AyVAE y los upscalers Steppe para usuarios que generan latentes con dinac3_96 o dflow_2b (por ejemplo, con MOSS-Image SFT o Z-Image Turbo).

El modelo se distribuye como un par de checkpoints safetensors de aproximadamente 100 millones de parámetros: una variante destilada de un paso y una base de cuatro pasos Euler corregidos con shift 1.25. No es un modelo generativo de imagen completo, sino un componente de infraestructura dentro del pipeline de difusión latente, orientado a ComfyUI y a scripts Python mediante el paquete `steppe`.

Su relevancia actual radica en que resuelve un problema de interoperabilidad entre dos familias de códecs latentes (dinac3, con encoder DINOv3 de Meta, y AyVAE), evitando recomprimir imágenes a RGB y preservando la fidelidad estructural en una pasada de milisegundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes con proyección aprendida de la fuente y generación de residual en el espacio AyVAE; procesos iterativos (1 paso destilado o 4 pasos Euler corregidos) |
| Parametros totales | ~100M por checkpoint (nomenclatura `100M` en los ficheros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (imagen a imagen, sin ventana de tokens) |
| Tipos de cuantizacion | no disponible; ejecución en BF16 (eager) |
| Idiomas soportados | no aplica / no disponibles |
| Licencia | dinov3-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (`steppe_dinac3_96_to_ayvae_2d_100M_1step.safetensors`, `steppe_dinac3_96_to_ayvae_2d_100M_base.safetensors`) |

Tensor de entrada: `[B, 96, H/16, W/16]` (latentes blanqueados de dinac3_96 v2.0). Tensor de salida: `[B, 48, H/8, W/8]` (latentes AyVAE). Los últimos 16 canales de la salida se rellenan con ceros para representar imagen opaca.

## Arquitectura y entrenamiento

El traductor proyecta la fuente latente de 96 canales a un espacio compartido y predice el residual necesario para reconstruir la representación en el espacio AyVAE de 48 canales. El modelo base emplea cuatro pasos de integración Euler corregida con shift 1.25; la variante de un solo paso fue destilada a partir del modelo de cuatro pasos, lo que reduce la latencia aproximadamente cuatro veces (32,6 ms frente a 125,2 ms a 1024² en una RTX 5090, mediana de 60 ejecuciones en BF16 eager, batch 1).

No se han publicado detalles del dataset de entrenamiento más allá de la evaluación: el VAE de origen codificó 1.000 fotografías de Axis-V1 a 1024 × 1024 para medir el rendimiento. En las galerías se mencionan latentes generados con MOSS-Image SFT y Z-Image Turbo, así como una fuente fotográfica de Axis-V1 (human_076.jpg, CC BY 4.0). No se documenta en la información disponible si hubo RLHF, DPO ni cuántos tokens o imágenes se usaron en el entrenamiento.

## Capacidades

- Traducción de latentes dinac3_96 v2.0 (blanqueados) a latentes AyVAE-2D manteniendo la resolución de la imagen: `[B, 96, H/16, W/16]` → `[B, 48, H/8, W/8]`.
- Compatibilidad con latentes de dflow_2b v0.9.
- Integración con los tres decodificadores de AyVAE (incluido el modo `High`) y con los upscalers Steppe (por ejemplo, Steppe-AyVAE-2D Recursive 500M) para ampliaciones 2× y 4×.
- Modo de un paso destilado y modo base de cuatro pasos Euler corregidos.
- Uso en ComfyUI mediante el plugin `ComfyUI-Steppe`, y en Python mediante el paquete `steppe` (`load_translator`, `TranslateSettings`, `load_ayvae`).
- No realiza generación de imagen, prompt-to-image, segmentación, visión por computador ni tool calling; es una pieza de interconversión de latentes.
- Capacidades multilingües: no aplica.

## Casos de uso

- Migración de pipelines dinac3 a AyVAE sin recomprimir a RGB: usuarios que generan imágenes con dinac3_96 v2.0 o dflow_2b pueden reaprovechar sus latentes y decodificarlos con AyVAE sin pasar por un ciclo RGB→latente, evitando pérdidas de fidelidad.
- Upscaling 2× y 4× en ComfyUI: el modelo actúa como paso previo a Steppe-AyVAE-2D Recursive 500M, permitiendo ampliar resolución manteniendo detalle fino (plumajes, tejidos, texto pequeño en crops).
- Restauración y mejora de imágenes fijas: fotografías en blanco y negro o ilustraciones (gouache, acuarela) pueden traducirse a latentes AyVAE y decodificarse con el modo `High`, mejorando nitidez de bordes en cabellos, bordes de ropa y ventanas, como se muestra en las galerías.
- Integración en scripts de DAW/servicios de imagen en producción: con 32,6 ms a 1024² en RTX 5090 en modo 1 paso, es viable encadenar generación + traducción + decodificación en servicios de baja latencia.
- Evaluación e investigación de códecs latentes: permite comparar reconstrucciones de dinac3 frente a AyVAE sobre el mismo contenido (métricas Patch FID, FID y PSNR) sin reencodear.
- Prototipado rápido en el Space interactivo Steppe: probar la conversión desde el navegador antes de integrar el modelo en un pipeline local.
- Prep de datasets para reentrenamiento: convertir lotes de latentes dinac3 en latentes AyVAE para entrenar otros componentes del ecosistema Steppe sin duplicar almacenamiento de RGB.

## Benchmarks y rendimiento

El autor publica un benchmark parcial sobre 1.000 fotografías Axis-V1 codificadas a 1024 × 1024 con el VAE de origen, comparando la decodificación nativa con la traducida (sin upscaling). Los ficheros del repo incluyen la tabla, pero en la información disponible los valores están truncados.

| Ruta de decodificación | Patch FID ↓ | FID ↓ | PSNR, dB ↑ |
|---|---:|---:|---:|
| Nativa (dinac3_96) | no disponible (truncado) | no disponible (truncado) | no disponible (truncado) |
| Traducida (AyVAE) | no disponible (truncado) | no disponible (truncado) | no disponible (truncado) |

Latencia medida por el autor (RTX 5090, BF16 eager, batch 1, 1024×1024, mediana de 60 ejecuciones en caliente incluyendo transferencias CPU↔GPU):

| Translator | Pasos | Tiempo a 1024² |
|---|---:|---:|
| `steppe_dinac3_96_to_ayvae_2d_100M_1step.safetensors` | 1 | 32,6 ms |
| `steppe_dinac3_96_to_ayvae_2d_100M_base.safetensors` | 4 | 125,2 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un traductor de latentes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~100M parámetros en BF16 el checkpoint pesa del orden de 200 MB, pero el repo ocupa 0,5 GB (incluye assets y licencias). El cuello de botella en VRAM será el decodificador AyVAE y el upscaler Steppe, no el traductor.
- GPU recomendadas: RTX 5090 (referencia medida por el autor); cualquier GPU Ampere/Ada/Hopper con suficiente VRAM para el VAE y el upscaler debería funcionar (A100, H100, RTX 4090 son candidatas razonables, aunque no se han publicado tiempos concretos para ellas).
- Cabe en GPU de consumo: sí; el traductor es compatible con CUDA consumer, pero el VAE y el upscaler Recursive 500M pueden requerir más VRAM según resolución y modo (`High`).
- Opciones de despliegue: Python con el paquete `steppe`, plugin ComfyUI `ComfyUI-Steppe`, y Spaces de Hugging Face (Steppe y Steppe-2-Gallery). No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 32,6 ms (1 paso) y 125,2 ms (4 pasos) a 1024² en RTX 5090, batch 1. No se documenta throughput con batch mayor.

## Comparativa con modelos similares

No se dispone de información sobre traductores alternativos de latentes dinac3_96 a AyVAE comparables publicados.

| Modelo | Parametros | Contexto | Licencia | Rol |
|---|---|---|---|---|
| Steppe-dinac3-96-to-AyVAE-2D | ~100M | no aplica | dinov3-license | Traductor latente dinac3_96 → AyVAE-2D |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un traductor, no un generador: no crea imágenes desde cero ni funciona fuera de un pipeline de difusión latente con latentes dinac3_96 ya preparados.
- La entrada debe ser un latente blanqueado de dinac3_96 v2.0; latentes de otras versiones u otros códecs no son compatibles.
- El relleno de los últimos 16 canales con ceros fuerza el resultado a imagen opaca: no soporta canal alfa en la salida.
- Sesgos: no documentados; al ser un interpolador de latentes heredará sesgos derivados del dataset de entrenamiento (no especificado en la información disponible).
- Riesgo de alucinación: limitado en el sentido estricto, pero el traductor puede introducir artefactos de reconstrucción en texturas finas; la galería del autor indica explícitamente que hebras muy finas difieren de la fotografía original.
- Idiomas: no aplica (no es modelo de texto).
- Licencia: `dinov3-license` bajo etiqueta `other`; es necesario revisar el LICENSE del repo antes de uso comercial, y además el encoder de origen usa Meta DINOv3, con su propia licencia.
- La entrada del benchmark oficial aparece truncada en la información disponible; hay que consultar la model card completa para conocer los valores exactos de Patch FID, FID y PSNR.
- La integración con ComfyUI requiere el plugin de terceros `ComfyUI-Steppe`; el cargador VAE estándar de ComfyUI no incluye encoder nativo para dinac3_96, por lo que la traducción desde RGB no es directa.
- El ejemplo de Python asume CUDA; no se documenta comportamiento en CPU ni en Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-dinac3-96-to-AyVAE-2D
- Licencia: https://huggingface.co/TensorForger/Steppe-dinac3-96-to-AyVAE-2D/blob/main/LICENSE
- Galería interactiva (Space): https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Upscaler (Space): https://huggingface.co/spaces/TensorForger/Steppe
- Colección Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Plugin ComfyUI: https://github.com/TensorForger/ComfyUI-Steppe
- Paquete Python (mismo repo): https://github.com/TensorForger/ComfyUI-Steppe#python
- Códec dinac3_96 v2.0: https://huggingface.co/data-archetype/dinac3_96
- Códec dflow_2b v0.9: https://huggingface.co/data-archetype/dflow_2b/blob/main/RELEASES.md
- AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D/blob/main/ayvae_2d.safetensors
- Upscaler Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- Dataset de evaluación Axis-V1: https://huggingface.co/datasets/refine-axis/axis-v1_1k
- Fuente fotográfica de ejemplo (human_076.jpg, CC BY 4.0): https://huggingface.co/datasets/refine-axis/axis-v1_1k/blob/main/Human_Photo/human_076.jpg
