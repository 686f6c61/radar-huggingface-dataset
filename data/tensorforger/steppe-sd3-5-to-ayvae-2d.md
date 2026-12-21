# TensorForger/Steppe-SD3.5-to-AyVAE-2D

## Resumen

Steppe-SD3.5-to-AyVAE-2D es un traductor de latentes desarrollado por TensorForger que convierte una imagen generada con Stable Diffusion 3.5 (latente de 16 canales) en un latente compatible con el decodificador AyVAE-2D (48 canales), manteniendo las mismas dimensiones en pixeles. No es un modelo generativo de texto ni un difusor completo, sino un modulo de traduccion entre espacios latentes que se integra en flujos de trabajo de ComfyUI para habilitar el decodificado y el reescalado con AyVAE.

El modelo resuelve un problema practico de interoperabilidad: SD 3.5 produce latentes de 16 canales con un VAE concreto, mientras que AyVAE-2D opera en un espacio de 48 canales. En lugar de regenerar la imagen, Steppe aprende una proyeccion y genera el residuo en el espacio destino, lo que permite reutilizar el muestreo ya realizado y aplicar despues un upscaler latente (Steppe-AyVAE-2D) para reescalados de 2x o 4x.

Se distribuye en dos variantes de 100M de parametros: una destilada de un paso (32,6 ms a 1024x1024 en RTX 5090) y una base de cuatro pasos (125,3 ms). Su relevancia radica en que reduce el coste de pasar de un pipeline SD 3.5 a un decodificador de mayor fidelidad sin volver a muestrear, algo util en produccion de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes (proyeccion aprendida + generacion de residuo en espacio AyVAE; no disponible el detalle de capas) |
| Parametros totales | 100M (ambas variantes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre tensores de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, inferencia en BF16 segun la model card) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | stabilityai-ai-community (etiquetada como "other" en los metadatos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el mecanismo como una proyeccion aprendida del latente de origen (16 canales) mas la generacion de un residuo en el espacio AyVAE (48 canales). La entrada tiene forma `[B, 16, H/8, W/8]` y la salida `[B, 48, H/8, W/8]`; los ultimos 16 canales se dejan a cero para representar una imagen opaca. El tensor de entrada debe ser el latente en espacio VAE sin el escalado de difusion aplicado por el sampler (o deshaciendo ese escalado y el shift si se integra fuera de ComfyUI).

Existen dos variantes: la base ejecuta cuatro pasos Euler corregidos con shift 1.25, y la variante de un paso fue destilada a partir de la base. La model card indica que el traductor de un paso ignora la guia (guidance) y que debe usarse con `steps=0`, `hff=-1` y `guidance=1` en el nodo de ComfyUI. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Traduccion de latentes SD 3.5 (Medium, Large y Large Turbo) de 16 canales a latentes AyVAE-2D de 48 canales con dimensiones de pixel identicas.
- Decodificado directo a traves de AyVAE-2D en calidad High o Medium.
- Encadenamiento con el upscaler latente Steppe-AyVAE-2D (500M, un paso) para reescalados de 2x y 4x sin volver a ejecutar el generador.
- Integracion nativa en ComfyUI mediante el paquete ComfyUI-Steppe 2.0, con nodos dedicados (Load Steppe Translator, Steppe Translate Latent, AyVAE Decode).
- Soporte de entrada desde fotografia: codificacion RGB con `sd3.5_vae.safetensors` y posterior traduccion.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue, al no ser un modelo de lenguaje.

## Casos de uso

- Mejora de calidad de decodificado en pipelines SD 3.5: tras muestrear con SD 3.5 Medium o Large, se traduce el latente y se decodifica con AyVAE High para obtener mayor detalle en texturas finas sin repetir el muestreo.
- Reescalado de imagenes generadas: combinando el traductor con Steppe-AyVAE-2D en dos pasadas se obtiene un 4x (por ejemplo, de 1024 a 4096) manteniendo el generador ejecutado una sola vez, lo que reduce coste frente a regenerar a resolucion alta.
- Restauracion y mejora de fotografias: codificando una foto RGB con el VAE de SD 3.5 y traduciendo despues, se aplica el upscaler latente para recuperar detalle en ojos, mecanismos o superficies, como muestra el ejemplo del robot humanoide.
- Produccion editorial de ilustracion botanica o cientifica: el ejemplo de la lamina de amapolas a 4x ilustra el uso para material impreso donde importan los detalles de estambres y venas de hoja.
- Flujos de trabajo en ComfyUI para artistas tecnicos: al distribuirse como workflow JSON y PNG con workflow embebido, permite a estudios estandarizar un pipeline SD 3.5 + AyVAE sin programar.
- Prototipado rapido con la variante de un paso: con 32,6 ms por traduccion a 1024x1024 en RTX 5090, es adecuada para previsualizacion interactiva antes de lanzar la variante de cuatro pasos.
- Integracion en herramientas propias fuera de ComfyUI: al ser un modulo de 100M en safetensors, puede cargarse en un pipeline Python que ya genere latentes SD 3.5 y desee cambiar de decodificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta tiempos de inferencia:

| Variante | Pasos | Tiempo a 1024² (RTX 5090, batch 1, BF16 eager) |
|---|---:|---:|
| steppe_sd_3_5_to_ayvae_2d_100M_1step.safetensors | 1 | 32,6 ms (mediana de 60 ejecuciones en caliente) |
| steppe_sd_3_5_to_ayvae_2d_100M_base.safetensors | 4 | 125,3 ms (mediana de 60 ejecuciones en caliente) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 100M de parametros en BF16 el peso ocupa aproximadamente 0,2 GB, por lo que el consumo dominante sera el del VAE y el del modelo SD 3.5 que genere el latente.
- GPU recomendadas: la medicion oficial se hizo en RTX 5090; por tamano del modulo cabe en cualquier GPU consumer con suficiente VRAM para el pipeline completo (SD 3.5 Medium/Large + AyVAE).
- Cabe en GPU consumer: si, siempre que el resto del pipeline (SD 3.5 y AyVAE) quepa; el traductor en si es ligero.
- Opciones de despliegue: ComfyUI con ComfyUI-Steppe 2.0 (instalable via ComfyUI-Manager o `comfy node install steppe`); instalacion manual colocando el traductor en `models/latent_translate_models/` y `ayvae_2d.safetensors` en `models/vae/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modulo.
- Latencia y throughput estimados: 32,6 ms (un paso) y 125,3 ms (cuatro pasos) por traduccion a 1024x1024 en RTX 5090, batch uno, BF16 eager.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / espacio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steppe-SD3.5-to-AyVAE-2D | Traductor de latentes SD 3.5 a AyVAE | 100M | 16 a 48 canales, misma resolucion | stabilityai-ai-community | Hugging Face + ComfyUI-Steppe |
| Steppe-AyVAE-2D | Upscaler latente en espacio AyVAE | 500M | Opera sobre latentes AyVAE 48 canales | no disponible en la informacion | Hugging Face (TensorForger) |
| Otros traductores de 16 canales de Steppe | Traductores de latentes alternativos | no disponible | 16 canales, pesos distintos | no disponible | Mencionados en la model card |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo acepta latentes de SD 3.5 Medium, Large y Large Turbo; otros modelos con VAE de 16 canales requieren traductores distintos, segun advierte la model card.
- Si se integra fuera de ComfyUI es imprescindible deshacer el escalado de difusion y el shift del sampler antes de pasar el tensor; de lo contrario la traduccion sera incorrecta.
- Los ultimos 16 canales de salida se fijan a cero (imagen opaca), por lo que no hay soporte para transparencia o canal alfa.
- La variante de un paso ignora la guia y debe configurarse con `steps=0`, `hff=-1` y `guidance=1`; usarla con otros valores puede degradar el resultado.
- La model card indica que los detalles finos pueden variar entre ejecuciones aunque las semillas esten fijas.
- Licencia stabilityai-ai-community: existen condiciones de registro comercial e ingresos en la Seccion III que deben revisarse antes de uso comercial.
- Riesgo de artefactos o alucinacion visual: al ser un modulo de traduccion entre espacios latentes, puede introducir detalles no presentes en la imagen original, especialmente en la variante de cuatro pasos y en reescalados encadenados.
- No hay informacion sobre sesgos, idiomas ni evaluacion cuantitativa de calidad; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-SD3.5-to-AyVAE-2D
- Licencia: https://huggingface.co/TensorForger/Steppe-SD3.5-to-AyVAE-2D/blob/main/LICENSE
- Galeria interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de reescalado: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Upscaler Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- VAE AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D/blob/main/ayvae_2d.safetensors
- Stable Diffusion 3.5 Medium: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Stable Diffusion 3.5 Large: https://huggingface.co/stabilityai/stable-diffusion-3.5-large
- Stable Diffusion 3.5 Large Turbo: https://huggingface.co/stabilityai/stable-diffusion-3.5-large-turbo
- Dataset de ejemplo Axis-V1: https://huggingface.co/datasets/refine-axis/axis-v1_1k/blob/main/Robotics_Photo/robotics_041.jpg
