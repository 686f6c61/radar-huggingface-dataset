# stabilityai/stable-diffusion-3.5-large

## Resumen

Stable Diffusion 3.5 Large es un modelo de generacion de imagenes texto-a-imagen desarrollado por Stability AI, publicado en octubre de 2024 como parte de la familia SD 3.5 (que incluye tambien las variantes Large Turbo, Medium y Large). Sustituye a Stable Diffusion 3 Medium y se posiciona como el modelo abierto de mayor calidad de Stability hasta la fecha, con aproximadamente 8.146 millones de parametros y una arquitectura multimodal de difusion (MMDiT) combinada con codificadores de texto multiples.

El modelo resuelve el problema de la generacion de imagenes fotorrealistas y artisticas de alta resolucion a partir de descripciones textuales, con especial enfasis en el seguimiento fiel del prompt, la coherencia tipografica y la composicion multiobjeto. Es relevante porque ofrece pesos abiertos (bajo licencia de comunidad) en un momento en que los modelos de imagen de referencia (DALL-E 3, Midjourney, Imagen) son propietarios, y porque su integracion nativa en `diffusers` facilita el despliegue en pipelines de investigacion y produccion.

La familia SD 3.5 fue entrenada con un enfoque de rectified flow y utiliza tres codificadores de texto (CLIP-L, CLIP-G y T5-XXL), lo que mejora notablemente la comprension de prompts largos y complejos respecto a SDXL. El acceso esta restringido (gated) y requiere aceptar la licencia de comunidad de Stability AI en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal Diffusion Transformer (MMDiT) con rectified flow |
| Parametros totales | 8.146.280.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; T5-XXL acepta hasta 512 tokens) |
| Tipos de cuantizacion | no disponible en la informacion; compatible con bfloat16/float16 y cuantizacion via diffusers/bitsandbytes |
| Idiomas soportados | en (ingles) |
| Licencia | stabilityai-ai-community (licencia de comunidad, acceso gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SD 3.5 Large emplea una arquitectura MMDiT (Multimodal Diffusion Transformer), en la que los tokens de texto y los parches de imagen se procesan conjuntamente en un transformer con mecanismos de atencion compartidos. El modelo integra tres codificadores de texto: CLIP-L, CLIP-G y T5-XXL, cuyas representaciones se concatenan para condicionar el proceso de difusion. El entrenamiento utiliza rectified flow (una formulacion de flujo continuo que sustituye al scheduler DDPM clasico), lo que permite trayectorias de muestreo mas rectas y, por tanto, menos pasos de inferencia para obtener calidad comparable.

Stability AI no ha publicado en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset. Se sabe que el modelo se entrena sobre pares imagen-texto a gran escala y que incorpora tecnicas de filtrado y curacion de datos, pero los detalles cuantitativos no estan accesibles en la ficha proporcionada. No se documenta en la informacion disponible el uso de RLHF o DPO especifico para esta variante. La innovacion principal respecto a SD 3 Medium es el aumento de parametros (de ~2B a ~8B) y la mejora en seguimiento de prompt y generacion de texto en imagen.

## Capacidades

- Generacion de imagenes texto-a-imagen de alta resolucion (hasta 1024x1024 de forma nativa, con soporte para otras relaciones de aspecto).
- Seguimiento fiel de prompts largos y complejos gracias al codificador T5-XXL.
- Generacion de texto legible dentro de la imagen (tipografia, carteles, logos).
- Composicion multiobjeto y control de escenas con multiples entidades.
- Generacion fotorrealista y estilizada (ilustracion, arte conceptual, fotografia).
- Soporte de image-to-image y control mediante adaptadores externos (ControlNet, IP-Adapter) en el ecosistema `diffusers`.
- Integracion con pipelines de `diffusers` (`StableDiffusion3Pipeline`).
- No soporta tool calling ni function calling (es un modelo generativo de imagen, no un LLM).
- Capacidades multilingues limitadas al ingles segun la ficha.

## Casos de uso

- Generacion de ilustraciones para articulos y blogs: el modelo produce imagenes coherentes con descripciones detalladas en ingles, util para equipos editoriales que necesitan material visual rapido sin depender de bancos de imagenes.
- Creacion de assets para videojuegos y prototipado conceptual: la coherencia multiobjeto y la capacidad de generar texto en imagen permiten iterar sobre concept art, iconos y UI mockups.
- Publicidad y marketing: generacion de banners y creatividades con tipografia legible integrada, aprovechando la mejora en renderizado de texto respecto a SDXL.
- Diseno de producto y arquitectura: generacion de variaciones fotorrealistas de conceptos a partir de descripciones, con image-to-image para refinar bocetos existentes.
- Investigacion en generacion de imagen: al ser pesos abiertos, sirve como base para fine-tuning, LoRA, ControlNet y estudios de sesgo o alineacion en modelos de difusion.
- Educacion y divulgacion: creacion de material visual para clases y presentaciones a partir de descripciones textuales, con coste marginal bajo frente a soluciones propietarias.
- Prototipado de interfaces y apps: generacion rapida de mockups y placeholders visuales en pipelines de diseno automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16-20 GB para el modelo completo (8.146 millones de parametros), mas la memoria de los codificadores de texto (T5-XXL anade ~9 GB adicionales si se carga en precision completa).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para inferencia en bf16 con offloading parcial.
- En GPU de consumo: cabe en RTX 4090 (24 GB) con `enable_model_cpu_offload()` o cuantizacion; en RTX 3090 (24 GB) de forma similar; en GPUs de 12-16 GB requiere cuantizacion y offloading agresivo.
- Opciones de despliegue: `diffusers` (PyTorch), ComfyUI, Automatic1111 (via extensiones), InvokeAI, y servidores de inferencia basados en diffusers. No es compatible con llama.cpp ni Ollama (no es un LLM).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del numero de pasos, resolucion y hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/prompt | Licencia | Disponibilidad |
|---|---|---|---|---|
| SD 3.5 Large | ~8.146 M | T5-XXL hasta 512 tokens | stabilityai-ai-community (gated) | Pesos abiertos en HF |
| SD 3.5 Medium | ~2.500 M (aprox.) | T5-XXL | stabilityai-ai-community | Pesos abiertos en HF |
| SDXL 1.0 | ~3.500 M (UNet + refiner) | CLIP hasta 77 tokens | CreativeML OpenRAIL++-M | Pesos abiertos en HF |
| FLUX.1 [dev] | ~12.000 M | T5-XXL + CLIP | non-commercial | Pesos abiertos en HF |

La comparativa se basa en datos publicos de cada familia; los parametros exactos de SD 3.5 Medium y FLUX.1 no estan confirmados en la informacion proporcionada y deben verificarse en sus fichas respectivas.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar la licencia de comunidad de Stability AI en Hugging Face; el uso comercial esta sujeto a los terminos de dicha licencia (no es una licencia OSI).
- Idiomas: el modelo esta entrenado y documentado principalmente en ingles; los prompts en castellano pueden producir resultados inferiores.
- Sesgos: como todo modelo entrenado con datos web a gran escala, puede reproducir estereotipos de genero, raza, profesion y cultura; se recomienda auditoria y filtrado en produccion.
- Alucinacion visual: puede generar texto ilegible, anatomia incorrecta (manos, dedos), objetos imposibles o incoherencias fisicas, especialmente en escenas complejas.
- Riesgo de contenido no deseado: a pesar de los filtros, puede generar contenido sensible; se recomienda moderacion posterior.
- Limitaciones de resolucion: la generacion nativa es 1024x1024; resoluciones mayores requieren upscaling externo.
- No apto para tareas de lenguaje: es un modelo de difusion de imagen, no un LLM; no soporta razonamiento textual ni tool calling.
- Requisitos de hardware elevados: la inferencia en precision completa exige GPUs de gama alta (16-24 GB+), lo que limita su despliegue en entornos con recursos modestos.

## Enlaces

- Hugging Face: https://huggingface.co/stabilityai/stable-diffusion-3.5-large
- Paper de referencia (SD3): https://arxiv.org/abs/2403.03206
- Documentacion de diffusers (StableDiffusion3Pipeline): https://huggingface.co/docs/diffusers/main/en/api/pipelines/stable_diffusion/stable_diffusion_3
- Blog de Stability AI sobre SD 3.5: https://stability.ai/news/introducing-stable-diffusion-3-5
- Licencia de comunidad: https://huggingface.co/stabilityai/stable-diffusion-3.5-large/blob/main/LICENSE.md
