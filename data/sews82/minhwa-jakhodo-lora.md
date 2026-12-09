# sews82/minhwa-jakhodo-lora

## Resumen

minhwa-jakhodo-lora es un adaptador LoRA para Stable Diffusion v1.5 entrenado por el usuario sews82 (proyecto de fin de asignatura de aprendizaje en visión artificial) para reproducir el estilo de la pintura popular coreana *jakhodo* (작호도), la representación tradicional del tigre y la urraca. El modelo no es un generador autónomo: se carga sobre la base SD v1.5 y se activa con el token de disparo `jakhodo style`, que condiciona la generación hacia la estética de la pintura minhwa.

Técnicamente es un LoRA de rango 8 entrenado sobre 32 recortes de 512×512 extraídos de 20 obras originales en dominio público o con licencia pública (Museo Nacional de Corea, Honolulu Museum of Art, Wikimedia Commons), con 1500 pasos de entrenamiento en una GPU T4 de Google Colab en unos 52 minutos. Su relevancia es acotada: se trata de un adaptador de nicho, sin descargas ni validación por parte de la comunidad, útil como ejemplo reproducible de fine-tuning de estilo con muy pocos datos.

El interés práctico reside en su documentación transparente (composición del dataset, hiperparámetros, evaluación con CLIP score y similitud DINOv2) y en sus limitaciones explícitas: con solo 32 imágenes de entrenamiento, el estilo se impone con facilidad sobre el contenido del prompt. No debe evaluarse como un modelo de producción, sino como una pieza de estilo cultural específica sobre una base ya desfasada (SD v1.5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion v1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | no disponible (LoRA rango 8; no se publica el recuento de parametros del adaptador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; sin límite publicado, sujeto al text encoder de SD v1.5) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en el formato de pesos de diffusers; la base admite fp16 y cuantizaciones de la comunidad) |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos; el text encoder CLIP de SD v1.5 está entrenado principalmente en inglés) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (formato de pesos LoRA de diffusers, cargable con `load_lora_weights`) |

## Arquitectura y entrenamiento

El adaptador se inyecta en las capas de atención del UNet de Stable Diffusion v1.5 mediante LoRA de rango 8. El entrenamiento se realizó con el script oficial de diffusers `examples/text_to_image/train_text_to_image_lora.py`, a resolución 512, con batch 1 y acumulación de gradiente 4, learning rate 1e-4 con scheduler cosine, precisión fp16, gradient checkpointing y semilla 42, durante 1500 pasos (aproximadamente 52 minutos en una NVIDIA T4 de Colab).

El dataset consta de 20 obras originales de *jakhodo* con condiciones de uso verificadas: 18 fotografías de 9 piezas del Museo Nacional de Corea (licencia pública tipo 1), una pieza del Honolulu Museum of Art y una de Wikimedia Commons (dominio público). De ellas se extrajeron 67 recortes cuadrados de 512×512, de los que se seleccionaron manualmente 32 con presencia de tigre, leopardo o urraca. Los pies de foto se generaron automáticamente con BLIP y fueron revisados manualmente en su totalidad. No consta entrenamiento con RLHF ni DPO; es un fine-tuning puramente de estilo sobre pares imagen-texto.

## Capacidades

- Generación de imágenes texto-a-imagen condicionada al estilo *jakhodo* mediante el token de disparo `jakhodo style`.
- Transferencia de estilo sobre contenidos arbitrarios del prompt (por ejemplo, un tigre en el metro o tomando café), aunque con pérdida de elementos modernos cuando la escala LoRA es alta.
- Composición con otros LoRA y con el pipeline estándar de diffusers mediante `cross_attention_kwargs={"scale": ...}`, con control ajustable de la intensidad del estilo.
- Compatible con el ecosistema diffusers (StableDiffusionPipeline) y, por extensión, con herramientas que carguen LoRA de SD v1.5.
- No soporta tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de pensamiento; es exclusivamente un adaptador de generación de imágenes.
- Capacidad multilingüe limitada por el text encoder CLIP de SD v1.5 (predominantemente inglés).

## Casos de uso

- Ilustración editorial de temática coreana: generar portadas o ilustraciones para artículos sobre cultura popular de Joseon usando el token `jakhodo style` y prompts descriptivos, aprovechando que el estilo se aplica de forma consistente con escala 1.0.
- Prototipado de arte conceptual para proyectos de animación o videojuegos ambientados en Corea: el adaptador permite explorar variaciones de una estética tradicional concreta sin encargar ilustraciones nuevas.
- Material didáctico sobre pintura minhwa: generar comparativas visuales entre la obra original y recreaciones sintéticas para explicar motivos, composición y simbolismo del tigre y la urraca.
- Merchandising y productos derivados de bajo riesgo: estampados, postales o camisetas con motivos *jakhodo* generados a partir de prompts controlados, sujetos a la licencia OpenRAIL-M.
- Investigación reproducible sobre fine-tuning de estilo: sirve como caso base documentado (dataset pequeño, hiperparámetros y métricas publicadas) para estudiar sobreajuste de estilo y el efecto de la escala LoRA.
- Experimentos de mezcla de estilos: combinarlo con otros LoRA de SD v1.5 para estudiar intersecciones entre estéticas tradicionales y contemporáneas, ajustando la escala para evitar que el tigre de entrenamiento domine la composición.
- Docencia de visión artificial: ejemplo práctico de pipeline completo (curaduría de dataset, captioning con BLIP, entrenamiento LoRA y evaluación con CLIP y DINOv2) para un curso de introducción.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre 4 prompts × 4 semillas (16 imágenes), con CLIP score y similitud de estilo medida con DINOv2:

| Configuracion | CLIP score | Similitud de estilo (DINOv2) |
|---|---|---|
| Base SD v1.5 (sin LoRA) | 34.74 | 0.2042 |
| LoRA scale 0.5 | 35.79 | 0.2536 |
| LoRA scale 1.0 (1500 pasos) | 33.17 | 0.3027 |

La escala 1.0 maximiza la similitud de estilo (0.3027 frente a 0.2042 de la base) a costa de una caída del CLIP score (33.17 frente a 34.74), lo que refleja el compromiso entre fidelidad al prompt y adherencia al estilo. La escala 0.5 ofrece el mejor CLIP score (35.79) con una mejora moderada de estilo. No se han publicado resultados de benchmarks estándar (FID, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa muy poco espacio (el repositorio figura con 0.0 GB, es decir, por debajo del umbral de redondeo); el coste real lo determina la base SD v1.5.
- VRAM estimada para inferencia con SD v1.5 en fp16: en torno a 4-6 GB, suficiente para GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; con cuantizaciones de la comunidad puede bajar a 3-4 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16; A100 o H100 solo tienen sentido para generación por lotes a gran escala.
- Entrenamiento validado en una NVIDIA T4 de Google Colab (unos 52 minutos para 1500 pasos), por lo que el ajuste es reproducible en hardware de gama media.
- Opciones de despliegue: diffusers (StableDiffusionPipeline con `load_lora_weights`), ComfyUI, Automatic1111/Forge y otras interfaces que carguen LoRA de SD v1.5; llama.cpp, Ollama y TGI no aplican a modelos de difusión.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Base | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minhwa-jakhodo-lora | SD v1.5 | LoRA rango 8 | Estilo *jakhodo* (pintura popular coreana) | CreativeML OpenRAIL-M | Hugging Face, 0 descargas |
| Adaptadores LoRA de estilo minhwa en la comunidad | SD v1.5 / SDXL | LoRA | Pintura tradicional coreana genérica | variable | no disponible (no se identifican alternativas concretas en la información proporcionada) |
| SD v1.5 base | - | Modelo completo | Generación texto-a-imagen generalista | CreativeML OpenRAIL-M | Ampliamente disponible |
| SDXL | - | Modelo completo | Generación texto-a-imagen de mayor resolución | CreativeML OpenRAIL++-M | Ampliamente disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores de estilo coreano en la información proporcionada; la comparación con SD v1.5 y SDXL es estructural (base y capacidad), no de rendimiento medido frente a este LoRA.

## Limitaciones y advertencias

- Sobreajuste de estilo: con solo 32 imágenes de entrenamiento y escala 1.0, el modelo tiende a eliminar elementos modernos del prompt (apartamentos, urracas) y a reproducir únicamente los tigres presentes en el dataset, tal como advierte el propio autor.
- Sesgo de dominio: el adaptador solo conoce la iconografía y la paleta de las 20 obras de origen; fuera de ese repertorio (otros animales, escenas urbanas, retratos) la calidad cae de forma notable.
- Riesgo de alucinación visual: al ser un modelo de difusión, puede generar anatomías incorrectas o composiciones incoherentes, especialmente con prompts alejados del estilo aprendido.
- Idioma: los prompts deben formularse preferentemente en inglés por las limitaciones del text encoder CLIP de SD v1.5; el soporte de coreano o castellano no está garantizado.
- Licencia: CreativeML OpenRAIL-M permite uso comercial con restricciones (prohibición de usos dañinos, engañosos o ilegales descritos en el anexo de la licencia); debe revisarse antes de explotar las imágenes en producción.
- Madurez: 0 descargas y 0 likes, sin validación externa; no hay garantía de calidad ni mantenimiento, y la base SD v1.5 está tecnológicamente desfasada frente a SDXL o modelos de difusión actuales.
- Resolución: entrenado a 512×512, por lo que la generación a resoluciones superiores requerirá upscaling y puede degradar el estilo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sews82/minhwa-jakhodo-lora
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Script de entrenamiento de diffusers: https://github.com/huggingface/diffusers/blob/main/examples/text_to_image/train_text_to_image_lora.py
- Museo Nacional de Corea (fuente del dataset): https://www.museum.go.kr
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
