# TensorForger/Steppe-Qwen-Image2.1-to-AyVAE-2D

## Resumen
Steppe-Qwen-Image2.1-to-AyVAE-2D es un "traductor de latentes" (latent translator) publicado por TensorForger, pensado para convertir muestras generadas por Qwen-Image 2.1 al espacio latente del autoencoder AyVAE-2D a la misma resolucion. El modelo transforma tensores de entrada `[B, 64, H/16, W/16]` en tensores `[B, 48, H/8, W/8]`, de modo que las 48 dimensiones se reparten entre 32 canales de color y 16 canales de opacidad (RGBA), habilitando salidas con transparencia real.

Funciona como un paso intermedio en un pipeline de image-to-image orientado a ComfyUI (con nodos propios de Steppe y el nodo AyVAE Decode) y permite ademas ampliar la imagen en espacio latente antes de decodificar, usando el modelo auxiliar Steppe-AyVAE-2D (Recursive 500M). La relevancia practica esta en obtener PNG con alfa y ampliar resolucion sin volver a pasar por el generador, algo escaso en los modelos de difusion habituales que solo operan en RGB.

El repo ocupa aproximadamente 0,6 GB y contiene principalmente los pesos del traductor (se menciona la variante `steppe_qwen_image_2_1_to_ayvae_2d_100M_1step.safetensors`). La licencia es `other` con nombre `qwen-research`: uso de investigacion y evaluacion; el uso comercial requiere licencia aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes (latent translator) de un solo paso, derivado del ecosistema Steppe sobre Qwen-Image 2.1; estructura interna no detallada en la model card |
| Parametros totales | Aproximadamente 100 millones en la variante 1-step (segun el nombre del fichero `..._100M_1step`); el repositorio pesa ~0,6 GB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen; la "ventana" es el tamaño latente de entrada) |
| Tipos de cuantizacion | No disponible; la model card usa pesos `safetensors` en `bf16` para el VAE asociado (`qwen_image_2.1_vae_bf16`) |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | `other` / `qwen-research`, con el enlace al fichero LICENSE en el repo; uso comercial solo con licencia separada |
| Formato de pesos | safetensors (la model card cita el fichero `steppe_qwen_image_2_1_to_ayvae_2d_100M_1step.safetensors`) |

## Arquitectura y entrenamiento
El modelo no es un generador de imagenes por si mismo, sino un traductor de representaciones: recibe el latente de 64 canales del VAE de Qwen-Image 2.1 (resolucion espacial H/16 x W/16) y lo reasigna al latente de 48 canales de AyVAE-2D (H/8 x W/8), conservando el ancho y el alto originales. De esos 48 canales, 32 corresponden a color y 16 a opacidad, de modo que la transparencia emerge de forma explicita en el latente de salida. La model card indica que es un traductor de "1 paso" y que ignora la guia (guidance), lo que simplifica el muestreo: en ComfyUI se recomienda dejar `steps=0`, `hff=-1` y `guidance=1`.

Existen ademas variantes de 4 pasos documentadas en los ejemplos del propio autor (por ejemplo, para fotografia RGB), empleadas junto a modelos auxiliares de ampliacion (Recursive 500M, Steppe-AyVAE-2D) y al decodificador AyVAE-2D en modos "High" o "Medium". La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens o imagenes, ni si se empleo RLHF/DPO; tampoco describe innovaciones como decodificacion especulativa o atencion lineal. La documentacion se centra en el flujo de uso dentro de ComfyUI y en la compatibilidad con Qwen-Image 2.1 y Qwen-Image 2.1 Turbo (VAE de 64 canales).

## Capacidades
- Traduccion de latentes de Qwen-Image 2.1 (y Turbo) al espacio de AyVAE-2D, manteniendo las dimensiones originales de la imagen.
- Generacion de canales de opacidad (16 canales alfa) junto a los 32 canales de color, permitiendo PNG con transparencia.
- Ampliacion en espacio latente antes de la decodificacion (2x y 4x) combinada con Steppe Upscale Latent y el modelo Steppe-AyVAE-2D (Recursive 500M).
- Traduccion a partir de fotografias RGB mediante Load Image -> VAE Encode con `qwen_image_2.1_vae_bf16.safetensors`.
- Integracion con ComfyUI mediante el paquete ComfyUI-Steppe 2.1 y nodos dedicados: Load Steppe Translator, Steppe Translate Latent, AyVAE Decode, Steppe Upscale Latent.
- Compatible con seeds fijas para reproducibilidad; la model card advierte de que los detalles finos pueden variar entre ejecuciones.
- No es un modelo de texto: no tiene capacidades de razonamiento linguistico, tool calling, agentes ni multilingue en el sentido de un LLM.

## Casos de uso
- Composicion de capas con transparencia: a partir de una imagen generada por Qwen-Image 2.1, el traductor produce un latente con canal alfa para exportar PNG con fondo transparente, util en diseno grafico y prototipado de assets.
- Reencuadre y ampliacion sin regenerar: se traduce el latente al espacio AyVAE y se aplica Steppe Upscale Latent antes de decodificar; esto permite obtener 2x o 4x sin volver a muestrear el generador de difusion.
- Flujos de trabajo en ComfyUI: los nodos propios permiten encadenar Load Steppe Translator con AyVAE Decode y Save Image, encajando en pipelines existentes de generacion de imagenes.
- Fotografia a ilustracion con alfa: la model card documenta un ejemplo partiendo de una fotografia (RGB) codificada con el VAE de Qwen-Image 2.1, util para separar sujetos del fondo.
- Prototipado de sprites y assets para videojuegos: al disponer de canal de transparencia, es posible generar variantes de un mismo objeto (por ejemplo, un globo de seda con cesta, como el ejemplo del autor) y mantener alfa consistente.
- Verificacion de calidad de generacion: el repo incluye galerias comparativas (bicubic frente a Steppe) que sirven para evaluar mejoras en detalle fino de tejidos, cuerdas o texturas antes de integrar el modelo en produccion.
- Procesos de investigacion en representaciones latentes: al ser un traductor entre dos espacios VAE (64 a 48 canales), es util para estudiar trasvases de latente y decodificadores alternativos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparaciones visuales (galerias con recortes emparejados a 2x y 4x, por ejemplo un globo de seda, una danza del leon, una medusa translucida y un retrato bajo un arco de piedra), pero no cifras de metricas como PSNR, SSIM, FID o LPIPS.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El repo pesa aproximadamente 0,6 GB, por lo que el traductor en si es pequeno; el consumo total dependera del pipeline (VAE de Qwen-Image 2.1, AyVAE-2D, modelo de ampliacion Recursive 500M y resolucion de la imagen).
- GPU recomendadas: no disponibles en la documentacion. Dado el tamano reducido del traductor, es plausible su ejecucion en GPU consumer, pero la model card no lo confirma.
- Cabe en GPU consumer: no disponible (depende de los modelos auxiliares y de la resolucion latente).
- Opciones de despliegue: ComfyUI mediante ComfyUI-Steppe 2.1 (instalacion via ComfyUI-Manager o `comfy node install steppe`); carga manual colocando el traductor en `models/latent_translate_models/` y `ayvae_2d.safetensors` en `models/vae/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card menciona que el traductor de 1 paso ignora la guia y que la variante de 4 pasos se usa en casos como fotografia RGB, pero no ofrece tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / espacio latente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steppe-Qwen-Image2.1-to-AyVAE-2D | Traductor de latentes Qwen-Image 2.1 -> AyVAE-2D | ~100M (1-step) | 64 canales H/16 -> 48 canales H/8 (32 color + 16 alfa) | `qwen-research` | Hugging Face, ComfyUI |
| Steppe-Wan2.1-to-AyVAE-2D | Traductor de latentes Wan 2.1 -> AyVAE-2D | No disponible | No disponible | No disponible | Hugging Face |
| Steppe-Ming0.2-to-AyVAE-2D | Traductor de latentes Ming 0.2 -> AyVAE-2D | No disponible | No disponible | No disponible | Hugging Face |
| Steppe-AyVAE-2D | Ampliacion latente (Recursive 500M) | ~500M | Complementario al traductor | No disponible | Hugging Face |

## Limitaciones y advertencias
- Licencia `qwen-research`: uso de investigacion y evaluacion; el uso comercial requiere una licencia separada. Es un punto critico antes de integrarlo en productos.
- Solo es compatible con Qwen-Image 2.1 y Qwen-Image 2.1 Turbo con el VAE de 64 canales; para Qwen-Image original o Edit hay que usar el traductor Wan 2.1, y para Qwen-Image-Layered el traductor Ming 0.2.
- No es un generador: no produce imagenes por si mismo, requiere un latente de entrada valido.
- La model card advierte de que los detalles finos pueden variar entre ejecuciones, aunque las seeds sean fijas.
- Riesgo de artefactos en bordes translucidos: recomienda comprobar los bordes antes de componer, especialmente con `decode_alpha`.
- La salida de mascara de ComfyUI codifica blanco como transparente, lo que puede inducir a confusion si se interpreta como una mascara convencional.
- No hay informacion sobre sesgos, calidad multilingue ni evaluaciones cuantitativas (PSNR/SSIM/FID); la evidencia disponible es visual y cualitativa.
- El traductor de 1 paso ignora la guia; no deben ajustarse parametros de guidance ni pasos, segun la documentacion.

## Enlaces
- Hugging Face: https://huggingface.co/TensorForger/Steppe-Qwen-Image2.1-to-AyVAE-2D
- Licencia: https://huggingface.co/TensorForger/Steppe-Qwen-Image2.1-to-AyVAE-2D/blob/main/LICENSE
- Galeria interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Space de ampliacion: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI: https://github.com/TensorForger/ComfyUI-Steppe
- Qwen-Image 2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Qwen-Image 2.1 Turbo: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Traductor Wan 2.1: https://huggingface.co/TensorForger/Steppe-Wan2.1-to-AyVAE-2D
- Traductor Ming 0.2: https://huggingface.co/TensorForger/Steppe-Ming0.2-to-AyVAE-2D
- Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D
- Pesos AyVAE: https://huggingface.co/TensorForger/AyVAE-2D/blob/main/ayvae_2d.safetensors
- Dataset Axis-V1 (fuente de un ejemplo): https://huggingface.co/datasets/refine-axis/axis-v1_1k/blob/main/Human_Photo/human_081.jpg
