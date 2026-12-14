# Pedro21613/PS-IMAGE-1.6

## Resumen

PS-IMAGE-1.6 es un LoRA de ajuste fino para el UNet de Stable Diffusion XL (SDXL) base 1.0, publicado por el usuario Pedro21613 en Hugging Face. No es un modelo completo, sino un adaptador de bajo rango que se fusiona con los pesos del UNet de SDXL para modificar el comportamiento generativo del modelo base. Su objetivo declarado es mejorar el realismo en coches y personas, así como la generación de texto legible en imágenes (rótulos, neones, carteles, etiquetas), un punto históricamente débil en los modelos de difusión.

La versión 1.6 es una continuación directa de PS-IMAGE-1.5: mantiene exactamente el mismo formato de LoRA (rango 16, alpha 32, módulos `to_q/k/v/out.0` y `ff.net.0.proj/ff.net.2` del UNet de SDXL) y se entrena por continuación sobre los pesos del 1.5, de modo que es intercambiable sin cambios de código. El entrenamiento se realizó en una única Tesla T4 de Kaggle durante 199 minutos, con 913 pasos y un batch efectivo de 8 a 768 px.

El modelo es relevante para quienes trabajan con SDXL y necesitan un adaptador ligero (el repositorio ocupa 1,0 GB) que mejore la tipografía en imágenes generadas y el fotorrealismo de rostros y vehículos, sin cambiar de pipeline. La información disponible es limitada: no hay model card en castellano, no se declaran licencia ni idiomas, y no se publican benchmarks cuantitativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion XL (difusión latente, transformer con atención) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base SDXL 1.0 tiene ~2,6 mil millones en el UNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusión; resolución de entrenamiento 768 px) |
| Tipos de cuantizacion | no disponible (pesos del LoRA en safetensors; el base admite fp16 y cuantizaciones de la comunidad) |
| Idiomas soportados | no declarados; las leyendas de entrenamiento incluyen EN, PT, ES, FR y DE |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador se inyecta en el UNet de SDXL 1.0 mediante PEFT con rango 16 y alpha 32, sobre los módulos de atención (`to_q`, `to_k`, `to_v`, `to_out.0`) y las capas feed-forward (`ff.net.0.proj`, `ff.net.2`). Se inicializa desde los pesos del LoRA PS-IMAGE-1.5 y se entrena por continuación, lo que permite sustituir un adaptador por otro sin modificar el código de inferencia. El entrenamiento usó latentes y embeddings de texto precalculados, 913 pasos con batch efectivo de 8 a 768 px, learning rate 4e-5 con schedule cosine, min-SNR con γ=5, AdamW y fp16 con GradScaler, junto con gradient checkpointing para caber en una Tesla T4.

El dataset de esta versión combina cuatro fuentes: aproximadamente 800 imágenes de Stanford Cars con leyendas de clase (marca, modelo, año) y descriptores de pintura brillante y reflejos; unas 800 imágenes de FFHQ a 1024 px con leyendas sobre piel, luz natural y lente; unas 520 imágenes sintéticas de rótulos, neones, carteles, etiquetas y escaparates con texto corto y números, con leyendas en cinco idiomas; y unas 500 imágenes de Flickr30k filtradas por resolución con sus leyendas humanas originales. La pérdida final en ventana fue de 0,08327. Se incluyen checkpoints intermedios (`checkpoints/step_*`) para reanudar el entrenamiento y comparaciones A/B con los mismos prompts y semillas entre 1.5 y 1.6.

## Capacidades

- Generación de imágenes fotorrealistas con SDXL, con énfasis en coches (pintura brillante, reflejos) y retratos (piel, iluminación natural).
- Generación de texto legible en imágenes: rótulos de tienda, neones, carteles, etiquetas y escaparates con texto corto y números.
- Mejora de tipografía multilingüe en las imágenes generadas, con leyendas de entrenamiento en inglés, portugués, español, francés y alemán.
- Compatibilidad directa con el pipeline de SDXL 1.0 mediante diffusers y PEFT, incluyendo schedulers como DPMSolverMultistep con Karras.
- Edición de imagen mediante el notebook complementario "PS Image 1.6 Edicao": img2img, inpainting por máscara, ControlNet (canny, depth, pose), IP-Adapter para imagen de referencia y refino de 768 a 1152 px.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un modelo de difusión, no un LLM.
- No tiene entrada de imagen nativa en el modelo base; la edición se realiza a través de pipelines externos (img2img, ControlNet, IP-Adapter).

## Casos de uso

- Generación de rótulos y cartelería comercial: el adaptador está entrenado específicamente con imágenes sintéticas de placas, neones y escaparates, por lo que resulta adecuado para producir mockups de letreros con texto corto legible (por ejemplo, "PADARIA 123") en pasos de inferencia moderados (24 pasos, guidance 6.5).
- Prototipado de packaging y etiquetas: permite generar etiquetas de producto con texto y números legibles, útil para pruebas de concepto de diseño antes de la producción real.
- Fotografía de producto automovilístico: el entrenamiento con Stanford Cars y descriptores de pintura brillante y reflejos lo orienta a renders de vehículos con acabados realistas para catálogos o anuncios.
- Retratos y avatares realistas: el uso de FFHQ con leyendas de piel y luz natural lo hace adecuado para generar retratos de estudio o avatares con iluminación creíble.
- Edición de fotos existentes: mediante el notebook de edición con inpainting por máscara y ControlNet se pueden sustituir elementos, corregir texto en una imagen o mantener la pose y profundidad de una foto original.
- Refino de imágenes de 768 a 1152 px: el flujo de edición incluye una etapa de upscale y refino que aprovecha el LoRA para mantener el estilo y la coherencia en resoluciones mayores.
- Integración en pipelines de generación por lotes: al ser un LoRA de 1,0 GB compatible con PEFT, se puede cargar y fusionar en el UNet en entornos con GPUs de gama media, lo que facilita la producción por lotes de imágenes con temática controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento: 913 pasos, batch efectivo 8, 768 px, LR 4e-5 cosine, min-SNR γ=5, 199 minutos en Tesla T4 y loss final en ventana de 0,08327. No hay comparaciones cuantitativas tipo FID, CLIP score ni evaluaciones de legibilidad de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA en sí ocupa 1,0 GB en disco; el pipeline SDXL 1.0 completo en fp16 requiere aproximadamente 8-10 GB de VRAM para 768x768, y más si se usa refino a 1152 px o ControlNet adicional.
- GPU recomendadas: Tesla T4 (la usada para entrenar, válida para inferencia a 768 px), RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 para lotes grandes o mayor resolución.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando fp16 y `enable_model_cpu_offload` o VAE slicing; con 12 GB o más se puede trabajar con comodidad a 768 px.
- Opciones de despliegue: diffusers + PEFT (flujo oficial de la model card), ComfyUI y Automatic1111/Forge mediante carga de LoRA, y llama.cpp no aplica por ser un modelo de difusión.
- Latencia y throughput estimados: no disponibles de forma oficial; en una T4 a 24 pasos y 768 px es habitual el orden de decenas de segundos por imagen, pero no se ha publicado una medición para este adaptador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PS-IMAGE-1.6 | LoRA sobre UNet SDXL | no disponible (adaptador) | 768 px de entrenamiento | no disponible | Hugging Face, 0 descargas |
| PS-IMAGE-1.5 | LoRA sobre UNet SDXL | mismo formato (r16/α32) | 768 px | no disponible | Hugging Face, predecesor directo |
| SDXL 1.0 base | Modelo de difusión completo | ~2,6 mil millones (UNet) | 1024 px nativo | CreativeML Open RAIL++-M | Stability AI, ampliamente disponible |
| LoRAs de tipografía para SDXL (comunidad) | Adaptadores LoRA | variable | 1024 px | variable según autor | Hugging Face / Civitai |

La comparación cuantitativa con alternativas no está disponible: no hay benchmarks publicados ni métricas de legibilidad que permitan situar este LoRA frente a otros adaptadores de tipografía o realismo para SDXL.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide confirmar si se permite uso comercial; hay que contactar con el autor antes de usarlo en producción.
- No se declaran idiomas oficialmente soportados; las leyendas de entrenamiento incluyen cinco idiomas, pero no hay evaluación de calidad por idioma.
- El texto generado se limita a cadenas cortas y números; no debe esperarse la generación de párrafos o frases largas legibles.
- Riesgo de alucinación tipográfica: el modelo puede producir letras deformadas o pseudo-texto en escenarios no cubiertos por el dataset sintético.
- Sesgos potenciales heredados de Stanford Cars, FFHQ y Flickr30k (composición demográfica, marcas y contextos sobrerrepresentados), sin análisis publicado.
- El adaptador depende del modelo base SDXL 1.0; no es un modelo autónomo y no funciona sin él.
- El entrenamiento se realizó en una sola T4 con 913 pasos, lo que limita la cobertura y puede producir sobreajuste a los estilos de las fuentes de datos.
- No dispone de benchmarks ni evaluaciones independientes; las comparaciones A/B con 1.5 son cualitativas y con las mismas semillas, no métricas objetivas.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación de la comunidad ni informes de errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pedro21613/PS-IMAGE-1.6
- Versión predecesora PS-IMAGE-1.5: https://huggingface.co/Pedro21613/PS-IMAGE-1.5
- Modelo base SDXL 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Diffusers (librería de inferencia): https://github.com/huggingface/diffusers
- PEFT (carga de adaptadores LoRA): https://github.com/huggingface/peft
