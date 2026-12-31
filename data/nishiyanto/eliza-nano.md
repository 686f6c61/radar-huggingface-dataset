# nishiyanto/eliza-nano

## Resumen

eliza-nano es un conjunto de pesos cuantizados de Krea 2 Turbo publicados por el usuario nishiyanto en Hugging Face, pensados para ejecutar generacion de imagenes a partir de texto en ComfyUI sobre GPUs de gama media-baja, en concreto la Tesla T4. El repositorio no contiene un modelo propio entrenado desde cero, sino una reempaquetado y cuantizacion de pesos derivados de fuentes publicas (se cita Comfy-Org/Krea-2 en el commit 588feaf9) junto con los componentes auxiliares necesarios para el pipeline: text encoder Qwen3-VL-4B en fp8 escalado, VAE de Wan 2.1 y un PixelDecoder opcional de 2x.

El interes practico esta en la cuantizacion w4a8 (pesos de 4 bits, activaciones de 8 bits) aplicada al modelo de difusion, que reduce los requisitos de VRAM hasta hacer viable la inferencia en una T4 de 16 GB, una GPU sin soporte nativo de bf16 acelerado. El repo ocupa 86.0 GB e incluye varias variantes para comparaciones A/B, lo que lo convierte mas en un paquete de experimentacion para ComfyUI que en una release estable de produccion.

La ficha se basa exclusivamente en la informacion disponible en la model card y los metadatos de Hugging Face; el autor no publica detalles de entrenamiento, benchmarks ni especificaciones completas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para text-to-image (arquitectura base no detallada; derivado de Krea 2 Turbo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica a un pipeline text-to-image; el text encoder es Qwen3-VL-4B) |
| Tipos de cuantizacion | w4a8 (pesos 4 bits, activaciones 8 bits) en el modelo de difusion; fp8 escalado en el text encoder; i8 + w4a8 en la variante A/B |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada, condiciones no detalladas en la model card) |
| Formato de pesos | safetensors |

Componentes incluidos en el repositorio segun la model card:

| Componente | Ruta | Detalle |
|---|---|---|
| Modelo de difusion principal | `diffusion_models/krea2_turbo_Q_w4a8_wo_edges.safetensors` | Construido desde Comfy-Org/Krea-2@588feaf9 |
| Modelo A/B | `diffusion_models/eliza_nano_turbo_i8_edges_w4a8_attn.safetensors` | Variante para comparacion A/B |
| Text encoder | `text_encoders/qwen3vl_4b_fp8_scaled.safetensors` | Qwen3-VL-4B, CLIPLoader type = `krea2` |
| VAE | `vae/wan_2.1_vae.safetensors` | Wan 2.1 VAE |
| Pixel decoder (opcional) | `pixel_decoders/qwen2d_fullpid_real2x.safetensors` | Upscaler 2x opcional |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de Krea 2 Turbo ni del paquete eliza-nano. Lo que se deduce de los ficheros es que se trata de un modelo de difusion para generacion de imagenes condicionado por texto, que usa Qwen3-VL-4B como text encoder (configurado en ComfyUI con el tipo de CLIPLoader `krea2`), un VAE procedente de Wan 2.1 para pasar entre espacio latente y pixeles, y un PixelDecoder opcional de 2x para reescalado en el espacio de pixeles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas del modelo base. El unico dato de procedencia es que los pesos derivan de Comfy-Org/Krea-2 en el commit 588feaf9 y que el autor declara que estan "construidos a partir de fuentes publicas". La aportacion de eliza-nano se limita a la cuantizacion w4a8/i8 y al empaquetado de los componentes para ComfyUI.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline text-to-image) en ComfyUI.
- Inferencia en GPUs Tesla T4, segun el propio autor ("Tesla T4 friendly"), gracias a la cuantizacion w4a8.
- Integracion con el text encoder Qwen3-VL-4B, que aporta comprension visual y textual en la fase de condicionamiento.
- Upscaling 2x opcional mediante el PixelDecoder Qwen2D incluido.
- Comparacion A/B entre variantes de cuantizacion incluidas en el mismo repositorio.
- Soporte de tool calling, agentes, modo thinking, audio o razonamiento multi-paso: no disponible (no aplica a este tipo de modelo).

## Casos de uso

- Generacion de ilustraciones en local sobre una Tesla T4: el paquete esta disenado para que el modelo de difusion cuantizado a w4a8 quepa en los 16 GB de una T4 junto con el text encoder Qwen3-VL-4B en fp8 y el VAE, permitiendo generar imagenes sin depender de servicios en la nube.
- Prototipado de pipelines de difusion en ComfyUI: el repositorio incluye un notebook (`ElizaNano_v2_Push_and_Run.ipynb`) que verifica el repo, instala el nodo personalizado y ejecuta las comprobaciones ("gates") para T4, util para validar entornos antes de desplegar.
- Comparativas de cuantizacion: las variantes `eliza_nano_turbo_i8_edges_w4a8_attn.safetensors` y `krea2_turbo_Q_w4a8_wo_edges.safetensors` permiten medir el impacto de distintas estrategias de cuantizacion (w4a8 frente a i8 + w4a8 en atencion) sobre la calidad de imagen generada.
- Generacion de imagenes con reescalado integrado: el PixelDecoder `qwen2d_fullpid_real2x.safetensors` permite producir una imagen y aplicarle un 2x en el mismo grafo de ComfyUI, sin salir del pipeline.
- Entornos de investigacion con presupuesto de VRAM reducido: al usar pesos de 4 bits y activaciones de 8 bits, es adecuado para experimentos academicos o de aficionado en GPUs de consumo o T4 alquiladas.
- Evaluacion de modelos de difusion derivados de Krea 2: al estar construido sobre Comfy-Org/Krea-2, sirve para estudiar como se comporta una cuantizacion agresiva de ese modelo base frente a los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El autor indica que esta orientado a Tesla T4 (16 GB), lo que implica que el modelo de difusion cuantizado a w4a8, el text encoder Qwen3-VL-4B en fp8 y el VAE deben caber conjuntamente en 16 GB.
- GPU recomendadas: Tesla T4 (objetivo declarado). No se mencionan otras GPU.
- Cabe en consumer GPU: no confirmado; el unico hardware citado es la T4, que no es una GPU de consumo.
- Opciones de despliegue: ComfyUI (con nodo personalizado, segun el notebook del repo). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 86.0 GB, por lo que conviene descargar solo los ficheros necesarios para el pipeline.
- Extra: se incluye un notebook (`ElizaNano_v2_Push_and_Run.ipynb`) para verificar el repo e instalar el nodo personalizado en ComfyUI.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nishiyanto/eliza-nano | Difusion text-to-image (cuantizado) | no disponible | no disponible | no disponible (sin benchmarks) | other | Hugging Face, 0 descargas, 1 like |
| Comfy-Org/Krea-2 (modelo base citado) | Difusion text-to-image | no disponible | no disponible | no disponible | no disponible | Fuente declarada del paquete |
| Otras variantes del mismo repo (`eliza_nano_turbo_*`, `krea2_turbo_Q_attn_robust`) | Difusion text-to-image (cuantizado) | no disponible | no disponible | no disponible | other | Incluidas en el repo para A/B |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria (mismos parametros o misma tarea).

## Limitaciones y advertencias

- La licencia es "other" y la model card no detalla las condiciones; hay que revisar el texto completo de la licencia antes de cualquier uso comercial.
- El autor declara que los pesos estan "construidos a partir de fuentes publicas", pero no se acredita con detalle la cadena de licencias de los componentes (Krea 2, Qwen3-VL-4B, Wan 2.1 VAE).
- No hay informacion sobre sesgos, calidad de generacion ni idiomas soportados por el text encoder.
- No hay benchmarks publicados; el rendimiento real frente a los pesos originales de Krea 2 Turbo es desconocido.
- El repositorio ocupa 86.0 GB e incluye variantes antiguas (`eliza_nano_turbo_*`, `krea2_turbo_Q_attn_robust`, `qwen_image_vae`) que pueden confundir la seleccion de ficheros.
- Requiere un nodo personalizado de ComfyUI y el uso de un CLIPLoader de tipo `krea2`, lo que anade dependencias de entorno.
- La cuantizacion w4a8 puede degradar la fidelidad de la imagen frente a pesos en mayor precision; no se documenta la magnitud de esa perdida.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta: no hay validacion comunitaria que respalde su estabilidad.
- No se recomienda su uso en produccion sin una evaluacion previa de calidad y de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/nishiyanto/eliza-nano
- Repositorio fuente citado en la model card: Comfy-Org/Krea-2 (commit 588feaf9), sin URL directa en la informacion disponible
- Notebook incluido en el repo: `ElizaNano_v2_Push_and_Run.ipynb` (sin URL directa en la informacion disponible)
