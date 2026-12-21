# TensorForger/Steppe-Qwen-Image2.1-to-AyVAE-2D

## Resumen

Steppe · Qwen-Image 2.1 → AyVAE-2D es un traductor de latentes (latent translator) desarrollado por TensorForger que convierte muestras generadas por Qwen-Image 2.1 y Qwen-Image 2.1 Turbo desde el espacio latente del VAE original de 64 canales al espacio latente de AyVAE-2D, de 48 canales. El modelo no genera imagenes desde cero: actua como un adaptador entre dos representaciones latentes, manteniendo las dimensiones originales de ancho y alto y anadiendo 16 canales de opacidad junto a 32 canales de color, lo que permite obtener PNG con transparencia real.

La relevancia practica del modelo reside en que desbloquea el uso de AyVAE-2D como decodificador de alta fidelidad sobre imagenes generadas con Qwen-Image 2.1, algo que de otro modo requeriria reentrenar o adaptar el generador. Al operar en un unico paso (variante de 100M) o en cuatro pasos, se integra en flujos de ComfyUI mediante los nodos Steppe Translate Latent y AyVAE Decode, y puede combinarse con el upscaler Steppe-AyVAE-2D de 500M para ampliar la capa en espacio latente antes de decodificar.

El repositorio ocupa aproximadamente 0,5 GB y se distribuye bajo licencia qwen-research, orientada a investigacion y evaluacion, con uso comercial sujeto a licencia separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de latentes (latent translator) sobre espacios latentes de VAE; no disponible el detalle interno de capas |
| Parametros totales | 100M en la variante de un paso (`steppe_qwen_image_2_1_to_ayvae_2d_100M_1step.safetensors`); no disponible el total del repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible; pesos en safetensors (se menciona bf16 para el VAE de Qwen-Image 2.1) |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (etiqueta `license: other`); uso comercial requiere licencia separada |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un traductor de latentes que mapea una entrada de forma `[B, 64, H/16, W/16]` procedente del VAE de 64 canales de Qwen-Image 2.1 a una salida de forma `[B, 48, H/8, W/8]` compatible con AyVAE-2D. La salida combina 32 canales de color con 16 canales de opacidad, lo que habilita la decodificacion con canal alfa. El cambio de resolucion espacial (de H/16 a H/8) y de numero de canales (de 64 a 48) se resuelve dentro del propio traductor, sin alterar las dimensiones originales de ancho y alto de la imagen.

Se distribuye una variante de un paso con 100M de parametros, que ignora la guia (guidance) y funciona con `steps=0`, `hff=-1` y `guidance=1` por defecto, y se documenta tambien un modo de cuatro pasos para casos en los que se requiere mayor fidelidad. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre si se emplearon tecnicas de ajuste como RLHF o DPO. El flujo recomendado en ComfyUI encadena Load Steppe Translator, Steppe Translate Latent, opcionalmente Steppe Upscale Latent (con el modelo de 500M de Steppe-AyVAE-2D) y AyVAE Decode, con la opcion `decode_alpha` para exportar PNG transparentes.

## Capacidades

- Traduccion de latentes de Qwen-Image 2.1 y Qwen-Image 2.1 Turbo al espacio latente de AyVAE-2D a la misma resolucion.
- Generacion de capas con transparencia: 16 canales de opacidad ademas de los 32 canales de color.
- Decodificacion con canal alfa (`decode_alpha`) para exportar PNG transparentes y mascara de ComfyUI (blanco = transparente).
- Ampliacion en espacio latente antes de decodificar: 2x con una pasada del upscaler de 500M y 4x encadenando dos pasadas, ejecutando el generador una sola vez.
- Integracion nativa en ComfyUI mediante los nodos de ComfyUI-Steppe 2.0, con carga automatica de pesos en el primer uso.
- Compatibilidad con flujos de image-to-image: permite partir de una fotografia codificada con el VAE de Qwen-Image 2.1 y traducirla a AyVAE para obtener una version ampliada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Postprocesado de imagenes generadas con Qwen-Image 2.1: el traductor convierte el latente nativo a AyVAE-2D para decodificar con mayor fidelidad de detalle (bordes, tejidos, reflejos) sin regenerar la imagen, manteniendo la semilla y la composicion originales.
- Generacion de activos con transparencia: al incluir 16 canales de opacidad, permite producir PNG con alfa para sprites, recortes de producto o elementos de interfaz a partir de muestras de Qwen-Image 2.1, revisando los bordes translucidos antes de componer.
- Ampliacion de capas en latent space: para flujos de produccion que necesitan 2x o 4x, se inserta Steppe Upscale Latent antes del decodificador y se ejecuta el generador una sola vez, reduciendo coste computacional frente a regenerar a mayor resolucion.
- Restauracion y mejora de fotografias: partiendo de una imagen RGB codificada con el VAE de Qwen-Image 2.1 (por ejemplo, un recorte de 672x912 derivado de 1344x1824), el traductor y el upscaler producen una version ampliada con detalle reconstruido en zonas como barba, costuras o hilos.
- Integracion en pipelines de ComfyUI para artistas tecnicos: los workflows JSON de ejemplo (globo de seda, danza del leon, medusa translucida, samovar de cobre) sirven como plantillas reproducibles con semillas fijas para comparar decodificacion nativa frente a traducida.
- Evaluacion comparativa de decodificadores: el modo de cuatro pasos y el de un paso permiten medir el compromiso entre velocidad y fidelidad sobre el mismo latente y la misma semilla, util para decidir la configuracion en produccion.
- Prototipado de flujos image-to-image con transparencia: al aceptar entradas codificadas desde fotografia y salidas con alfa, sirve para experimentar con composicion de capas antes de fijar un pipeline definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparativas visuales cualitativas (ampliaciones bicubicas frente a resultados de Steppe con recortes emparejados) y ajustes de HFF y guidance por ejemplo, pero no tablas con metricas numericas como FID, PSNR o SSIM.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El traductor de un paso tiene 100M de parametros (aproximadamente 0,2 GB en bf16), pero el consumo real depende del VAE de Qwen-Image 2.1, de AyVAE-2D y del upscaler de 500M que se carguen en el mismo flujo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de los componentes (traductor de 100M, upscaler de 500M y decodificadores VAE), el flujo es compatible con GPU de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido de los pesos (repo de 0,5 GB), pero no se confirma en la documentacion.
- Opciones de despliegue: ComfyUI mediante ComfyUI-Steppe 2.0 (instalacion desde ComfyUI-Manager o con `comfy node install steppe`); instalacion manual colocando el traductor en `models/latent_translate_models/` y `ayvae_2d.safetensors` en `models/vae/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card indica que el traductor de un paso ignora la guia y que el decodificador AyVAE ofrece modos High (mas detalle) y Medium (mas velocidad), sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Funcion | Parametros | Entrada / salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steppe · Qwen-Image 2.1 → AyVAE-2D | Traductor de latentes Qwen-Image 2.1 a AyVAE-2D | 100M (variante de un paso) | `[B, 64, H/16, W/16]` → `[B, 48, H/8, W/8]` | qwen-research | Hugging Face, ComfyUI-Steppe |
| Steppe · Wan 2.1 → AyVAE-2D | Traductor para Qwen-Image original y Edit | No disponible | No disponible | No disponible | Hugging Face |
| Steppe · Ming 0.2 → AyVAE-2D | Traductor para Qwen-Image-Layered | No disponible | No disponible | No disponible | Hugging Face |
| Steppe-AyVAE-2D | Upscaler de latentes AyVAE-2D | 500M (un paso) | Latente AyVAE-2D ampliado | No disponible | Hugging Face |

Los tres traductores Steppe cubren generadores distintos del ecosistema Qwen-Image y no son intercambiables: la model card indica explicitamente que Qwen-Image 2.1 y Turbo usan el traductor de 64 canales, mientras que Qwen-Image original y Edit requieren el de Wan 2.1 y Qwen-Image-Layered el de Ming 0.2. El upscaler Steppe-AyVAE-2D es complementario, no alternativo.

## Limitaciones y advertencias

- Licencia qwen-research: uso restringido a investigacion y evaluacion; el uso comercial exige una licencia separada.
- El modelo solo acepta latentes de Qwen-Image 2.1 y Qwen-Image 2.1 Turbo con el VAE de 64 canales; usar el traductor equivocado (Wan 2.1 o Ming 0.2) produce resultados incorrectos.
- Los detalles finos pueden variar entre ejecuciones aunque las semillas esten fijadas.
- Los bordes translucidos deben revisarse antes de componer, segun advierte la propia model card.
- El traductor de un paso ignora la guia; los parametros HFF y guidance que aparecen en los ejemplos corresponden al upscaler, no al traductor.
- No se dispone de informacion sobre sesgos, tasas de alucinacion visual, idiomas ni evaluaciones cuantitativas de fidelidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.
- No hay datos de entrenamiento publicados, lo que impide evaluar la procedencia de los datos y posibles sesgos heredados del generador base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-Qwen-Image2.1-to-AyVAE-2D
- Licencia: https://huggingface.co/TensorForger/Steppe-Qwen-Image2.1-to-AyVAE-2D/blob/main/LICENSE
- Galeria interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de ampliacion: https://huggingface.co/spaces/TensorForger/Steppe
- Coleccion Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Qwen-Image 2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Qwen-Image 2.1 Turbo: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Traductor Wan 2.1: https://huggingface.co/TensorForger/Steppe-Wan2.1-to-AyVAE-2D
- Traductor Ming 0.2: https://huggingface.co/TensorForger/Steppe-Ming0.2-to-AyVAE-2D
- Steppe-AyVAE-2D (upscaler): https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D
- Pesos de AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D/blob/main/ayvae_2d.safetensors
- Dataset Axis-V1 (ejemplo de entrada): https://huggingface.co/datasets/refine-axis/axis-v1_1k/blob/main/Human_Photo/human_081.jpg
