# wtjeong/MuSD

## Resumen

MuSD es un modelo de generacion de imagenes texto-a-imagen destilado de Stable Diffusion 3.5 Medium que genera imagenes de 1024 x 1024 en solo dos evaluaciones del transformer, sin classifier-free guidance. Lo desarrolla Wootaek Jeong y colaboradores (ICLR 2027, paper "Diffusion as a Multi-Scale Discriminator: Rethinking Noise Scales for Diffusion Model Distillation") y se publica bajo la Stability AI Community License como derivado del modelo base de Stability AI.

El modelo resuelve el coste computacional de la inferencia en modelos de difusion: frente a las decenas de pasos que requiere SD 3.5 Medium, MuSD reduce la generacion a dos pasos del scheduler (sigmas [1.0, 0.7]) manteniendo la arquitectura MMDiT del modelo base mediante un adaptador LoRA de rango 64 fusionado. Es relevante porque permite desplegar generacion de imagenes de alta resolucion con una latencia muy reducida y sin necesidad de CFG, a costa de cierta perdida de diversidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (SD3Transformer2DModel), derivada de Stable Diffusion 3.5 Medium |
| Parametros totales | no disponible (el recuento no esta verificado; el transformer fusionado en bf16 ocupa 4.9 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (texto codificado por los text encoders del modelo base) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 y LoRA en fp32) |
| Idiomas soportados | en |
| Licencia | Stability AI Community License (derivado de SD 3.5 Medium) |
| Formato de pesos | safetensors (transformer fusionado + adaptador LoRA) |

## Arquitectura y entrenamiento

MuSD parte de Stable Diffusion 3.5 Medium y conserva su arquitectura MMDiT (transformer de difusion multimodal con bloques MMDiT). El entrenamiento ajusta unicamente un LoRA de rango 64 sobre las proyecciones de atencion y MLP de todos los bloques MMDiT, con un objetivo de matching adversarial de distribuciones: un critico lee caracteristicas congeladas del profesor (bloques MMDiT 10 y 12) con cabezas multirresolucion, y se anade una direccion CFG del profesor al gradiente del estudiante. El muestreo se define en dos pasos: paso 1 en t = 1000 desde ruido y paso 2 en t = 700 a partir de la salida del paso 1 re-ruidificada con ruido nuevo.

El dataset de entrenamiento consta de 500.000 pares imagen-caption a 1024 px (recorte central), con batch 256 y EMA del estudiante (vida media de 500.000 imagenes). La composicion es: 205.831 fotografias de Fine-T2I (Pexels, Unsplash Lite, Pixabay; 41,2%), 12.015 imagenes de Aesthetic-4K (2,4%) y 282.154 imagenes sinteticas de Fine-T2I generadas con Z-Image-Turbo y FLUX.2-dev (56,4%). Los captions son los propios de los datasets. El entrenamiento se realizo en 2 x NVIDIA B200 durante aproximadamente 27 horas. El codigo de entrenamiento se publica por separado bajo Apache 2.0.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024 x 1024 en exactamente dos evaluaciones del transformer.
- Inferencia sin classifier-free guidance (`guidance_scale=1.0`), lo que reduce el coste por paso.
- Sampler especifico: FlowMatchEulerDiscreteScheduler con `shift=1.0`, `stochastic_sampling=True` y sigmas `[1.0, 0.7]`.
- Distribucion en dos formatos equivalentes: transformer fusionado en bf16 o LoRA de rango 64 sobre el transformer de SD 3.5 Medium.
- Soporte en la libreria diffusers mediante `StableDiffusion3Pipeline`.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagenes, no un LLM.

## Casos de uso

- Generacion rapida de imagenes en produccion: al requerir solo dos pasos del transformer y no usar CFG, MuSD reduce drasticamente el tiempo por imagen frente a SD 3.5 Medium, lo que lo hace adecuado para servicios con alta concurrencia y requisitos de latencia estrictos.
- Prototipado de interfaces y mockups: permite generar variaciones de 1024 x 1024 en segundos para iterar sobre conceptos visuales en diseno de producto.
- Creacion de contenido editorial y marketing: generacion de ilustraciones y fotografias sinteticas a partir de prompts en ingles, con la licencia comunitaria de Stability AI como marco de uso.
- Aumento de datos sinteticos: el modelo puede producir imagenes etiquetadas por prompt para ampliar datasets de entrenamiento de otros modelos de vision.
- Integracion en pipelines de difusion con LoRA: al publicarse tambien como adaptador LoRA de rango 64, puede cargarse sobre el transformer base de SD 3.5 Medium y fusionarse en fp32 para obtener exactamente el transformer fusionado.
- Experimentacion en investigacion sobre destilacion: el modelo y su codigo (Apache 2.0) sirven como referencia reproducible para estudiar destilacion few-step con criticos multirresolucion.
- Generacion de assets para videojuegos y contenido creativo: imagenes cuadradas de 1024 px generadas en dos pasos, utiles para texturas, fondos o conceptos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (ICLR 2027) para las evaluaciones.

## Requisitos de hardware

- El transformer fusionado en bf16 ocupa 4.9 GB; el repo completo ocupa 5.2 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo oficial usa `torch.bfloat16` y `.to("cuda")`, por lo que se necesita VRAM suficiente para el transformer (4.9 GB) mas los text encoders y el VAE del modelo base SD 3.5 Medium.
- GPU recomendadas: no disponibles en la informacion; el entrenamiento se realizo en 2 x NVIDIA B200.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: diffusers (`StableDiffusion3Pipeline` con `SD3Transformer2DModel`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles; la model card solo indica que la generacion requiere dos evaluaciones del transformer sin CFG.
- Nota: los text encoders y el VAE provienen del repositorio base `stabilityai/stable-diffusion-3.5-medium`, que esta restringido (gated) y requiere aceptar la licencia e iniciar sesion con `hf auth login`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pasos de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MuSD | no disponible (transformer bf16 de 4.9 GB) | no disponible | 2 (sin CFG) | Stability AI Community License | Hugging Face (wtjeong/MuSD) |
| Stable Diffusion 3.5 Medium | no disponible | no disponible | multi-paso (modelo base) | Stability AI Community License | Hugging Face (gated) |
| Modelos few-step destilados de SD 3.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva MuSD, ya que la informacion proporcionada no incluye datos de otros modelos destilados comparables.

## Limitaciones y advertencias

- Hereda las limitaciones y sesgos de Stable Diffusion 3.5 Medium y de sus imagenes de entrenamiento.
- Entrenado exclusivamente para 1024 x 1024 y para los dos timesteps especificados (t = 1000 y t = 700); otras resoluciones, numero de pasos o escalas de guidance no han sido probadas.
- Como otros modelos few-step, sacrifica parte de la diversidad a cambio de velocidad.
- Solo soporta ingles como idioma.
- Riesgo de alucinacion visual y de sesgos presentes en los datasets de entrenamiento (fotografias de Pexels, Unsplash Lite, Pixabay, Aesthetic-4K e imagenes sinteticas).
- La licencia Stability AI Community License impone condiciones para uso comercial; es necesario revisar `LICENSE.md`.
- El repositorio base `stabilityai/stable-diffusion-3.5-medium` esta restringido: hay que aceptar su licencia y autenticarse con `hf auth login` para descargar los text encoders y el VAE.
- El scheduler dibuja el ruido de cada paso del RNG global, por lo que la reproducibilidad depende de fijar la semilla global ademas del generador.
- El recuento de parametros no esta verificado; no debe inferirse el tamano ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/wtjeong/MuSD
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Paper (OpenReview): https://openreview.net/forum?id=p0JqtZGmch
- Codigo: https://github.com/wtjeong/MuSD
- Dataset Fine-T2I: https://huggingface.co/datasets/ma-xu/fine-t2i
- Dataset Aesthetic-4K: https://huggingface.co/datasets/zhang0jhon/Aesthetic-4K
