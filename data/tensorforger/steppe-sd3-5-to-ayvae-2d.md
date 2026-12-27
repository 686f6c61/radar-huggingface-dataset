# TensorForger/Steppe-SD3.5-to-AyVAE-2D

## Resumen
Steppe-SD3.5-to-AyVAE-2D es un traductor de espacios latentes desarrollado por TensorForger que convierte latentes de 16 canales de Stable Diffusion 3.5 en latentes de 48 canales compatibles con AyVAE-2D, manteniendo las mismas dimensiones espaciales. Se distribuye como un par de checkpoints de 100M de parametros (una version de un paso destilada y una version base de cuatro pasos) integrables en ComfyUI mediante los nodos de la extension ComfyUI-Steppe.

El modelo resuelve un problema de interoperabilidad entre pipelines generativos: decodificar un latente de SD 3.5 con el decodificador nativo frente a traducirlo a AyVAE permite obtener mayor nivel de detalle y encadenar pasos de reescalado recursivo con Steppe-AyVAE-2D. Incluye un flujo de trabajo image-to-image que acepta tanto latentes generados por SD 3.5 Medium, Large o Large Turbo como imagenes RGB codificadas con el VAE de SD 3.5.

Es relevante en el momento actual porque el ecosistema de latentes de 48 canales (AyVAE) esta ganando traccion frente a los VAE clasicos de 4 y 16 canales, y este traductor permite reutilizar checkpoints existentes de SD 3.5 sin reentrenar el modelo generador, con latencias de 32,6 ms en el modo de un paso para imagenes de 1024x1024.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes basado en proyeccion aprendida del latente origen y generacion de un residuo en el espacio AyVAE; modelo de difusion en el espacio latente (distilado a un paso) |
| Parametros totales | 100M (por checkpoint) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de vision/latente, no procesa texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | stabilityai-ai-community (etiquetada como other en los tags del repositorio) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El traductor opera sobre tensores latentes en bruto tal como los entrega ComfyUI: recibe un tensor `[B, 16, H/8, W/8]` procedente de SD 3.5 y produce un latente AyVAE `[B, 48, H/8, W/8]` a la misma resolucion espacial. Los 16 canales finales del latente de salida se rellenan con ceros, lo que representa una imagen opaca. La arquitectura combina una proyeccion aprendida del latente de origen con un modelo que genera el residuo en el espacio AyVAE.

Existen dos variantes: la version de un paso (`steppe_sd_3_5_to_ayvae_2d_100M_1step.safetensors`), que fue distilada a partir del modelo de cuatro pasos, y la version base (`steppe_sd_3_5_to_ayvae_2d_100M_base.safetensors`), que ejecuta cuatro pasos de Euler corregidos con shift 1.25. No se han publicado detalles sobre el dataset de entrenamiento, el numero de tokens ni el uso de tecnicas de refuerzo como RLHF o DPO en la informacion disponible.

## Capacidades
- Traduccion de latentes en espacio latente de 16 canales (SD 3.5) a 48 canales (AyVAE) sin alterar anchura ni altura.
- Conversión compatible con SD 3.5 Medium, Large y Large Turbo.
- Integracion con peticiones de un solo paso (32,6 ms a 1024x1024 en una GPU RTX, modelo de un paso) o cuatro pasos (125,3 ms) para mayor calidad.
- Flujo completo de image-to-image: codificar una imagen RGB con `sd3.5_vae.safetensors` (hasta 576x768 como entrada de ejemplo), traducir el latente y decodificar con AyVAE.
- Encadenamiento de reescalado recursivo: 2x con dos pasadas y 4x con `repeats=2` usando Steppe-AyVAE-2D (modelo Recursive 500M de un paso).
- Compatibilidad con ComfyUI mediante la extension ComfyUI-Steppe 2.1, con nodos `Load Steppe Translator`, `Steppe Translate Latent`, `Load AyVAE`, `AyVAE Decode` y `Steppe Upscale Latent`.
- No es un modelo de lenguaje: no realiza generacion de texto, tool calling ni razonamiento simbolico.

## Casos de uso
- Restauracion y ampliacion de imagenes generadas: un creador con un catalogo de imagenes producidas con SD 3.5 puede traducir el latente final (o recodificar el RGB con `sd3.5_vae.safetensors`) y decodificarlo con AyVAE para recuperar detalle en ojos, texturas y bordes sin regenerar la imagen.
- Fotografia y producto: partiendo de una fotografia real a 576x768, el pipeline `Load Image → VAE Encode → Steppe Translate Latent → Steppe Upscale Latent → AyVAE Decode` produce ampliaciones 2x y 4x listas para impresion, manteniendo el encuadre original en una sola pasada del vector.
- Escalado 4x de imagenes de prensa o documentacion: con `repeats=2` y el upscaler Recursive 500M se obtienen pasadas sucesivas de 2x que duplican la resolucion efectiva (por ejemplo, de 1024x1024 a 4096x4096) conservando coherencia entre pasos.
- Flujos de trabajo artistico en ComfyUI: ilustrados con casos como una lamina botanica de amapolas a 4x o un camello en el desierto a 2x, donde se generan variantes estilizadas manteniendo la estructura compositiva.
- Recuperacion de codigos latentes almacenados: estudios con archivos `.safetensors` de latentes SD 3.5 pueden convertirlos y redecodificarlos con AyVAE sin tener que conservar el generador original.
- Integracion en pipelines de automatizacion de imagen: la latencia de 32,6 ms en el traductor de un paso (en RTX, 1024x1024) permite insertarlo en lotes intensivos con una sobrecarga minima respecto al coste del muestreo y del decodificador.
- Investigacion sobre calidad de decodificacion: permite comparar directamente la salida del decodificador nativo de SD 3.5 frente a la salida de AyVAE a partir del mismo latente, facilitando estudios de fidelidad y detalle.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks cuantitativos (FID, CLIP, LPIPS, etc.) en la informacion disponible. La unica medida de rendimiento publicada es el tiempo de traductor a 1024x1024 en una GPU RTX (mediana de 60 ejecuciones en caliente):

| Variante | Pasos | Tiempo a 1024² |
|---|---:|---:|
| `steppe_sd_3_5_to_ayvae_2d_100M_1step.safetensors` | 1 | 32,6 ms |
| `steppe_sd_3_5_to_ayvae_2d_100M_base.safetensors` | 4 | 125,3 ms |

## Requisitos de hardware
- VRAM estimada: no publicada; con 100M de parametros en un unico checkpoint y pesos en safetensors (repo de 0,5 GB), la huella del traductor es pequena comparada con la del generador y el decodificador.
- GPU recomendada: RTX (serie consumer) segun las mediciones del autor; no se especifica modelo exacto ni se mencionan A100/H100.
- Cabe en GPU consumer: si el traductor ocupa una fraccion pequena de VRAM; el cuello de botella real sera SD 3.5 (Medium, Large o Large Turbo) y el decodificador AyVAE.
- Despliegue: ComfyUI (via ComfyUI-Steppe 2.1, `comfy node install steppe`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (son modelos de imagen, no de texto).
- Latencia: 32,6 ms (un paso) y 125,3 ms (cuatro pasos) a 1024x1024, medianas sobre 60 ejecuciones en RTX.
- Throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steppe-SD3.5-to-AyVAE-2D | 100M | No aplica | 32,6 ms / 125,3 ms a 1024² | stabilityai-ai-community | HF (TensorForger) |
| Steppe-AyVAE-2D (Recursive 500M) | 500M | No aplica | No disponible | No disponible | HF (TensorForger) |
| SD 3.5 VAE nativo (`sd3.5_vae.safetensors`) | No disponible | No aplica | No disponible | Stability AI (restringida) | HF (stabilityai) |
| AyVAE-2D (`ayvae_2d.safetensors`) | No disponible | No aplica | No disponible | No disponible | HF (TensorForger) |

Los modelos comparables son herramientas del propio ecosistema Steppe (traductores entre distintos VAE de 16 canales y el decodificador AyVAE) mas que modelos de generacion. No hay modelos externos directamente equivalentes con datos publicados.

## Limitaciones y advertencias
- Restricciones de licencia: la licencia es stabilityai-ai-community (etiquetada como "other" en el repo) y la propia model card remite a las condiciones comerciales de la seccion III de Stability AI; es obligatorio revisar los requisitos de registro comercial e ingresos antes de un uso en produccion.
- Entrada sensible al pipeline: el traductor espera el tensor latente sin escalar tal como lo entrega ComfyUI; si se integra fuera de ComfyUI es necesario deshacer el escalado de difusion (diffusion scaling) y el shift, y los demas traductores de 16 canales usan pesos distintos.
- La configuracion recomendada del traductor de un paso es `steps=0`, `hff=-1`, `guidance=1` con ruido por defecto; el traductor de un paso ignora la guia, por lo que forzar valores distintos puede degradar el resultado.
- Detalles finos: el autor advierte que los detalles finos pueden variar entre ejecuciones aunque las semillas esten fijas.
- Limitado al ecosistema SD 3.5 y AyVAE; no es un modelo de texto, no soporta idiomas ni tool calling.
- No hay datos publicados sobre sesgos, tasas de alucinacion visual, ni evaluacion cuantitativa de fidelidad; el repositorio tiene solo 38 descargas y 1 like, lo que indica un modelo muy reciente (creado el 2026-12-21) y poco validado por la comunidad.
- Modelo pensado para imagen opaca: los 16 canales finales se rellenan con ceros, por lo que no representa transparencia/alfa.

## Enlaces
- Hugging Face: https://huggingface.co/TensorForger/Steppe-SD3.5-to-AyVAE-2D
- Galeria interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de upscale: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D/blob/main/ayvae_2d.safetensors
- SD 3.5 Medium: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- SD 3.5 Large: https://huggingface.co/stabilityai/stable-diffusion-3.5-large
- SD 3.5 Large Turbo: https://huggingface.co/stabilityai/stable-diffusion-3.5-large-turbo
- Licencia del modelo: https://huggingface.co/TensorForger/Steppe-SD3.5-to-AyVAE-2D/blob/main/LICENSE
- Dataset Axis-V1 (imagen fuente del ejemplo): https://huggingface.co/datasets/refine-axis/axis-v1_1k/blob/main/Robotics_Photo/robotics_041.jpg
