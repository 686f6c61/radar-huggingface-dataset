# wrspatii/rupastra-10M

## Resumen

RUPASTRA Text-to-Image 10M es un modelo generativo de texto a imagen de tamano muy reducido (10.234.624 parametros, aproximadamente 10,23 millones) desarrollado por el usuario wrspatii y publicado en Hugging Face bajo licencia Apache 2.0. Su proposito es generar personajes de estilo pixel art a 128x128 pixeles a partir de descripciones textuales, inspirados en los personajes del ecosistema Nouns. El modelo se ha entrenado desde cero sobre el dataset `m1guelpf/nouns`, sin partir de un checkpoint preentrenado de mayor escala.

La relevancia del modelo es fundamentalmente experimental: explora hasta que punto una arquitectura transformer muy compacta puede abordar generacion condicionada por texto cuando el dominio visual esta fuertemente restringido (paletas planas, formas geometricas, resolucion baja). Para ello incorpora componentes poco habituales en modelos de este tamano, como Grouped Query Dual-Attention (GQDA), RoPE-2D multimodal, decodificacion por parches espaciales 2x2 y weight tying entre embeddings.

No es un modelo de proposito general ni compite con difusores o transformers multimodales de gran escala. Su interes esta en servir como banco de pruebas reproducible para arquitecturas autoregresivas de imagen con presupuesto de parametros minimo, y en su facilidad de ejecucion en hardware muy modesto dada su huella de pesos de aproximadamente 40 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GQDATextToImageForConditionalGeneration (transformer GQDA personalizado, autoregresivo) |
| Parametros totales | 10.234.624 (~10,23 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 pasos autoregresivos (16x16 parches latentes); texto con longitud maxima de 64 tokens |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, ~40 MB) |

## Arquitectura y entrenamiento

El backbone es un transformer autoregresivo de 8 capas con `d_model = 288`, 8 cabezas de consulta y 2 cabezas KV (atencion agrupada), y una FFN SwiGLU de dimension 768. La innovacion principal es la Grouped Query Dual-Attention (GQDA), que combina atencion agrupada con un esquema de doble atencion sobre las representaciones multimodales. La posicion espacial se codifica mediante RoPE-2D, que aplica rotaciones separadas para los ejes horizontal y vertical, algo coherente con la naturaleza bidimensional de la imagen latente.

La generacion de imagen no opera pixel a pixel, sino sobre un espacio latente de 16x16 parches que se decodifican en bloques de 2x2, produciendo 32x32 = 1.024 tokens latentes a partir de 256 pasos autoregresivos. Esos latentes se reconstruyen a 128x128 RGB mediante un VQ-VAE externo, concretamente `CompVis/ldm-super-resolution-4x-openimages` (subcarpeta `vqvae`, codebook de 8.192 entradas). El tokenizador de texto es un BPE propio con vocabulario de 828 entradas y longitud maxima de 64 tokens. El modelo aplica weight tying sobre los embeddings.

El entrenamiento se realizo desde cero durante 12 epocas y 9.348 pasos sobre el dataset `m1guelpf/nouns`, con un dropout de Classifier-Free Guidance de 0,1. La perdida final de entrenamiento fue de 1,1018 y la de evaluacion de 0,9337. No se documenta en la informacion disponible el uso de RLHF, DPO ni fases de alineacion posteriores, ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Generacion de imagenes de personajes pixel art a 128x128 RGB condicionadas por texto en ingles.
- Control de atributos mediante prompt: forma de cabeza, color de cuerpo y tipo de fondo (por ejemplo, `cat-shaped head, red-colored body, warm background`).
- Generacion autoregresiva sobre espacio latente con decodificacion VQ-VAE, lo que permite muestreo paso a paso y control de la secuencia latente.
- Soporte de Classifier-Free Guidance en inferencia gracias al entrenamiento con CFG dropout de 0,1.
- Capacidad multilingue: limitada al ingles; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision de entrada, audio ni otras modalidades adicionales.

## Casos de uso

- Generacion de avatares estilo Nouns para comunidades web3: el modelo produce personajes coherentes con la estetica del dataset de entrenamiento a partir de descripciones breves, util para prototipado rapido de identidades visuales.
- Prototipado de assets para videojuegos pixel art: permite generar variaciones de personajes a 128x128 en milisegundos en hardware de consumo, sirviendo como primer borrador antes del retoque manual.
- Investigacion en arquitecturas generativas compactas: su codigo y pesos de ~40 MB permiten reproducir experimentos de generacion autoregresiva condicionada en una sola GPU de gama baja, algo inviable con modelos de difusion de gran escala.
- Docencia y divulgacion: sirve para ilustrar de extremo a extremo el pipeline texto -> tokens -> latentes -> VQ-VAE -> imagen con un coste computacional minimo.
- Generacion de sprites para prototipos de juegos 2D: la resolucion nativa de 128x128 encaja con la escala tipica de sprites en juegos indie, y el estilo plano del dataset reduce la necesidad de posprocesado.
- Pruebas de concepto de control por prompt en dominios restringidos: util para evaluar como responde un modelo pequeno a variaciones sistematicas de atributos (forma, color, fondo) sin la variabilidad de los difusores.
- Benchmarking de tecnicas de atencion eficiente: la combinacion GQDA + RoPE-2D permite medir el impacto de la atencion agrupada en un modelo de 10 M de parametros con resultados reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento: perdida final de entrenamiento de 1,1018 y perdida de evaluacion de 0,9337 tras 12 epocas y 9.348 pasos. No se proporcionan FID, CLIP score, IS ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos del modelo (~40 MB en safetensors); el VQ-VAE externo y las activaciones anaden un consumo marginal, por lo que cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU para inferencia puntual; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos diez anos, y tambien en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (arquitectura custom con `custom_code`), dado que no se documentan conversiones a GGUF, Ollama, vLLM ni TGI. El VQ-VAE se carga por separado desde `CompVis/ldm-super-resolution-4x-openimages`.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo y los 256 pasos autoregresivos, la generacion deberia completarse en el orden de decimas de segundo a pocos segundos en GPU consumer, aunque no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUPASTRA Text-to-Image 10M | ~10,23 M | 256 pasos latentes, 128x128 RGB | Autoregresivo GQDA + VQ-VAE | Apache 2.0 | Hugging Face |
| Stable Diffusion 1.5 | ~860 M (UNet) | 512x512 RGB | Difusion latente | CreativeML OpenRAIL-M | Amplia |
| PixArt-alpha | ~610 M | 1024x1024 RGB | Difusion transformer | OpenRAIL++ | Hugging Face |
| Parti / modelos AR de imagen a gran escala | miles de millones | variable | Autoregresivo sobre tokens ViT | no disponible | no disponible |

La comparacion directa es limitada: RUPASTRA opera en un dominio visual muy restringido y con una resolucion mucho menor que los difusores citados, por lo que no es un sustituto funcional de estos. Su interes comparativo esta en el regimen de parametros (dos ordenes de magnitud por debajo) y en la simplicidad del pipeline.

## Limitaciones y advertencias

- Dominio muy restringido: solo genera personajes estilo Nouns a 128x128; no produce escenas, texto legible ni imagenes fotorrealistas.
- Idioma: el tokenizador y el entrenamiento estan limitados al ingles; los prompts en castellano probablemente degraden la calidad de forma significativa.
- Riesgo de alucinacion visual: al ser un modelo pequeno entrenado con una perdida de evaluacion de 0,9337, es esperable que ignore atributos del prompt o los combine de forma incorrecta.
- Sesgos: el dataset `m1guelpf/nouns` tiene una distribucion acotada de formas, colores y fondos; el modelo reproducira esos sesgos y tendra dificultades con combinaciones fuera de distribucion.
- Dependencia externa: requiere cargar el VQ-VAE de `CompVis/ldm-super-resolution-4x-openimages`, lo que anade una dependencia y posibles variaciones en la reconstruccion final.
- Ejecucion con codigo remoto: la arquitectura es custom (`custom_code`), por lo que es necesario `trust_remote_code=True`; conviene auditar el codigo antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantia alguna sobre la calidad ni sobre la originalidad de las imagenes generadas.
- Madurez: el modelo tiene 62 descargas y 0 likes en el momento de la ficha, sin validacion externa ni benchmarks publicos; no se recomienda para produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrspatii/rupastra-10M
- Dataset de entrenamiento: https://huggingface.co/datasets/m1guelpf/nouns
- VQ-VAE utilizado: https://huggingface.co/CompVis/ldm-super-resolution-4x-openimages
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
