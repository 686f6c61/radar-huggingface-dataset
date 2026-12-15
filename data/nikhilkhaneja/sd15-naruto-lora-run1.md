# nikhilkhaneja/sd15-naruto-lora-run1

## Resumen

`sd15-naruto-lora-run1` es un adaptador LoRA de bajo rango (rank 4) entrenado sobre Stable Diffusion 1.5 para generar imágenes con el estilo del anime Naruto. Lo desarrolla el usuario `nikhilkhaneja` como parte de la asignatura DATA 266 Lab 2 (Team 42), y se publica en Hugging Face como un experimento académico de ajuste fino de texto-a-imagen.

El adaptador añade 797.184 parámetros entrenables sobre el modelo base `stable-diffusion-v1-5/stable-diffusion-v1-5` y se entrenó durante 1200 pasos a resolución 512 x 512 con el dataset `lambdalabs/naruto-blip-captions` (1098 imágenes de entrenamiento y 123 de test). Su relevancia es limitada: se trata de un artefacto de laboratorio con 0 descargas y 0 likes, útil únicamente como referencia metodológica de un pipeline LoRA reproducible con semilla fija (266) y consumo de memoria muy bajo (4,12 GB de pico en una RTX 4090).

No es un modelo de lenguaje ni un sistema multimodal general: es un adaptador de difusión especializado en un único dominio visual, con licencia CreativeML OpenRAIL-M y advertencia explícita de uso no comercial por tratarse de un personaje con derechos de autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | 797.184 parámetros entrenables en el adaptador (rango LoRA 4); el modelo base SD 1.5 no se incluye en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión; la "entrada" es un prompt de texto sin ventana de contexto definida) |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó en fp16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponible (los prompts de texto se procesan con el text encoder CLIP de SD 1.5, orientado a inglés) |
| Licencia | creativeml-openrail-m (con restricción adicional de uso no comercial por el personaje) |
| Formato de pesos | No disponible en la información proporcionada (repo de 0.0 GB; típicamente safetensors o bin para LoRA, pero no se confirma) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 4 sobre el modelo base Stable Diffusion 1.5, que combina un UNet de difusión, un VAE y un text encoder CLIP. El entrenamiento se realizó a 512 x 512 píxeles durante 1200 pasos, con batch efectivo de 4 (batch 1 y acumulación de gradientes 4), tasa de aprendizaje constante de 0,0001, precisión mixta fp16, gradient checkpointing y semilla 266.

El dataset es `lambdalabs/naruto-blip-captions`, con 1098 imágenes de entrenamiento y 123 de test tras eliminar 0 corruptas y 0 duplicadas, dividido 90/10 con semilla 266. Las captions provienen de BLIP y son genéricas, lo que limita la precisión del condicionamiento textual. El pico de memoria GPU fue de 4,12 GB y el tiempo total de entrenamiento de 0,368 GPU-horas en una NVIDIA GeForce RTX 4090.

## Capacidades

- Generación de imágenes texto-a-imagen en el estilo visual de Naruto, condicionada por prompts de texto.
- Especialización de dominio: reproduce la estética del anime del dataset de entrenamiento.
- Composición básica de escenas mediante prompts (se evaluaron 5 prompts composicionales en la validación del autor).
- Control de diversidad mediante semilla: se midió LPIPS entre dos semillas (0 y 1).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es multilingüe: depende del text encoder CLIP de SD 1.5, orientado a inglés.
- No dispone de modo de razonamiento (thinking), visión de entrada, audio ni otras modalidades.

## Casos de uso

- Experimentación académica en ajuste fino con LoRA: el repositorio documenta un pipeline completo y reproducible (semilla, hiperparámetros, métricas) que sirve como plantilla para prácticas de laboratorio sobre difusión.
- Generación de ilustraciones de estilo anime para prototipos internos no comerciales: el adaptador desplaza la distribución de salida hacia la estética Naruto con prompts en inglés.
- Estudio de métodos de evaluación de modelos generativos: las métricas KID, CLIP score y LPIPS reportadas permiten comparar el efecto del LoRA frente al modelo base en un conjunto fijo de 20 prompts.
- Investigación sobre sobreajuste y deriva de dominio: el adaptador ilustra cómo un dataset de ~1.1k imágenes de un único estilo hace que prompts fuera de dominio deriven hacia ese estilo o se ignoren parcialmente.
- Docencia sobre eficiencia de entrenamiento: con 797.184 parámetros entrenables y 4,12 GB de pico en una RTX 4090, es un caso práctico de ajuste fino de bajo coste.
- Generación de material visual para análisis de sesgos y derechos de autor: permite estudiar cómo un adaptador sobre un personaje protegido reproduce su estética, relevante para auditorías de licencias.

## Benchmarks y rendimiento

Evaluación del autor con 20 prompts fijos (10 in-domain, 5 out-of-domain, 5 composicionales) x semillas 0 y 1; 30 pasos, guidance 7.5.

| Metrica | Base SD 1.5 | Este run |
|---|---|---|
| KID vs imagenes de test, prompts in-domain (menor es mejor) | 0.118 | 0.051 |
| CLIP score, prompt vs imagen | 0.312 | 0.305 |
| LPIPS entre las dos semillas (diversidad) | 0.686 | 0.674 |

El adaptador mejora el KID in-domain (0,051 frente a 0,118) pero empeora ligeramente el CLIP score (0,305 frente a 0,312) y la diversidad entre semillas (0,674 frente a 0,686). El propio autor advierte de que el KID calculado sobre 20 imágenes es ruidoso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió 4,12 GB de pico en una RTX 4090 con fp16 y gradient checkpointing, por lo que la inferencia del adaptador sobre SD 1.5 debería caber en GPUs consumer con 6-8 GB o más (estimación no confirmada por el autor).
- GPU recomendadas: NVIDIA GeForce RTX 4090 (usada en el entrenamiento); cualquier GPU con soporte fp16 y al menos ~6 GB de VRAM es suficiente para inferencia de SD 1.5 con LoRA.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; no se documenta prueba en GPUs de gama baja.
- Opciones de despliegue: no disponible en la información proporcionada (el adaptador LoRA es compatible en principio con pipelines de `diffusers`, pero el autor no documenta comandos ni integraciones).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sd15-naruto-lora-run1 | LoRA sobre SD 1.5 | 797.184 entrenables (rango 4) | No aplica | KID in-domain 0.051; CLIP 0.305 | creativeml-openrail-m + no comercial | Hugging Face, 0 descargas |
| Stable Diffusion 1.5 (base) | Modelo de difusión completo | No disponible en la información | No aplica | KID in-domain 0.118; CLIP 0.312 | creativeml-openrail-m | Ampliamente disponible |
| Otros LoRA de estilo anime sobre SD 1.5 | Adaptadores LoRA | No disponible | No aplica | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada; la única comparación cuantitativa es frente al modelo base SD 1.5.

## Limitaciones y advertencias

- Entrenado con ~1.1k imágenes de un único estilo anime: los prompts fuera de dominio derivan hacia ese estilo o se ignoran parcialmente.
- Las captions BLIP del dataset son genéricas, lo que reduce la fidelidad del condicionamiento textual.
- El KID reportado se calcula sobre 20 imágenes y es ruidoso; no debe tomarse como una medida robusta de calidad.
- Sesgos conocidos: no documentados por el autor, pero el dataset de un solo personaje y estilo implica una distribución muy estrecha.
- Riesgo de alucinación visual: el adaptador puede forzar la estética Naruto en prompts que no la piden.
- Restricción de licencia: Naruto es un personaje con derechos de autor; el dataset y el adaptador son solo para investigación y educación no comercial según el autor.
- El CLIP score empeora respecto al modelo base, lo que sugiere menor alineación prompt-imagen en términos generales.
- Repositorio de 0.0 GB y sin descargas ni likes: no hay evidencia de validación por la comunidad ni de mantenimiento.
- No se documentan cuantizaciones, formatos de pesos ni pipelines de despliegue, lo que dificulta su integración en producción.
- Las imágenes se generaron con el safety checker de Stable Diffusion habilitado, pero no se garantiza su comportamiento en todos los entornos.

## Enlaces

- Hugging Face: https://huggingface.co/nikhilkhaneja/sd15-naruto-lora-run1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset: https://huggingface.co/datasets/lambdalabs/naruto-blip-captions
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
