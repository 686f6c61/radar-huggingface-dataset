# zuraxe/seigenki-urotsukidoji-legend-of-the-overfiend

## Resumen

Seigenki es un adaptador LoRA de personaje para generación de imágenes mediante difusión estable, entrenado sobre la arquitectura SDXL y orientado al modelo base AnyIllustrious XL v0.1.1 (variante de la familia Illustrious XL, con predicción epsilon). Lo publica el estudio NSFWstudio a través de la plataforma Renderoverse, y el repositorio de Hugging Face actúa como espejo de la versión 1.0.0 sin modificar los pesos originales. El adaptador reproduce el personaje Seigenki, procedente de la franquicia de anime *Urotsukidōji: Legend of the Overfiend*.

El modelo no es un checkpoint autónomo: requiere cargarse junto a un modelo base SDXL compatible, típicamente dentro de ComfyUI o de cualquier interfaz que admita LoRA (AUTOMATIC1111, Forge, InvokeAI). Su tamaño es de 185.720.200 bytes (unos 0,2 GB), coherente con un adaptador de rango bajo entrenado sobre los bloques de atención de un UNet SDXL.

Es relevante ahora por dos motivos: por un lado, la familia Illustrious se ha consolidado como base para estilización de personajes de anime dentro del ecosistema SDXL; por otro, este espejo preserva unos pesos que solo estaban disponibles en una galería externa, con verificación criptográfica (SHA-256) y licencia MIT. La model card advierte de que el conjunto de entrenamiento incluye imágenes con y sin ropa, por lo que el repositorio está marcado como no apto para todas las audiencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet de difusion SDXL |
| Parametros totales | no disponible (pesos del adaptador: 185.720.200 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; el prompt se tokeniza con el text encoder del base) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en precision original (safetensors) y se puede fusionar con el base cuantizado |
| Idiomas soportados | no disponible (los prompts dependen del text encoder CLIP del modelo base) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | AnyIllustrious XL v0.1.1 / SDXL epsilon |
| Tokens de activacion | `seigenki_renderoverse` (personaje), `Seigenkioutfit` (vestuario) |
| SHA-256 | `994e5173b3774ae367bd5ed78e7e5e352227f4a05f85186438a79e2bac7fcd62` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de personaje, es decir, un conjunto de matrices de bajo rango inyectadas en las capas lineales del UNet de SDXL. SDXL emplea una arquitectura de difusión latente con un UNet de aproximadamente 2.600 millones de parámetros y dos text encoders (CLIP ViT-L y OpenCLIP ViT-bigG), y genera imágenes a 1024x1024 píxeles. La variante Illustrious modifica el entrenamiento del base para mejorar la fidelidad en ilustración anime, y la etiqueta "epsilon" indica que el objetivo de predicción de ruido es el estándar epsilon, no v-prediction.

Los metadatos embebidos en el safetensors identifican el base como AnyIllustrious XL v0.1.1. No se especifican en la información disponible el número de imágenes de entrenamiento, el número de pasos, la tasa de aprendizaje, el rango del LoRA ni si se aplicaron técnicas de regularización como caption dropout. Tampoco hay datos sobre la composición del dataset más allá de la mención a imágenes vestidas y desnudas. No se documenta ningún proceso de RLHF, DPO ni ajuste por preferencias, algo habitual en adaptadores de personaje.

## Capacidades

- Generación de imágenes text-to-image de personajes de anime, condicionada por el modelo base SDXL/Illustrious.
- Reproducción de la identidad visual del personaje Seigenki mediante el token `seigenki_renderoverse`.
- Control de vestuario independiente mediante el token `Seigenkioutfit`.
- Composición con otros LoRA y con el pipeline estándar de SDXL (prompt positivo y negativo, CFG, sampler, scheduler).
- Estilización coherente con el resto de la familia Illustrious, lo que permite mezclarlo con LoRA de estilo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo puramente generativo de imagen.
- No dispone de modo thinking, visión de entrada, audio ni capacidades multimodales de comprensión.
- Capacidad multilingüe limitada a lo que entienda el text encoder CLIP del base (inglés principalmente); el prompt en castellano funcionará de forma degradada.

## Casos de uso

- Ilustración de fan art: cargar el LoRA en ComfyUI con un checkpoint Illustrious compatible y generar retratos o escenas del personaje con el token de activación, ajustando la fuerza del adaptador entre 0,6 y 1,0 según la fidelidad deseada.
- Creación de hojas de personaje para proyectos derivados: generar variaciones de pose, ángulo y expresión manteniendo la identidad, útil como referencia para modelado o animación.
- Integración en pipelines de generación por lotes: al ser un safetensors estándar, se puede encadenar en scripts con la API de ComfyUI o Diffusers para producir catálogos de imágenes de forma reproducible, fijando semilla y parámetros.
- Prototipado de narrativa visual: combinar el LoRA de personaje con LoRA de estilo y de fondo para maquetar viñetas o keyframes de una historia antes de encargar arte final.
- Pruebas de investigación sobre personalización: servir como caso de estudio de adaptadores de bajo rango en SDXL, comparando fuerza del LoRA, olvido catastrófico y transferencia entre checkpoints base.
- Filtrado y moderación de contenido: dado que el adaptador está marcado como no apto para todas las audiencias, puede emplearse en entornos controlados para evaluar clasificadores NSFW o para probar salvaguardas en pipelines de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que este espejo no incluye ninguna evaluación de calidad de imagen ni métrica cuantitativa (FID, CLIP score, similitud de personaje). Tampoco hay comparaciones con otros LoRA de personaje.

## Requisitos de hardware

- El adaptador en sí ocupa unos 0,2 GB en disco y se carga en memoria junto al UNet del base; su huella adicional en VRAM es pequeña en comparación con el checkpoint.
- El requisito real lo marca el modelo base SDXL: en fp16, el UNet y los text encoders rondan los 6-7 GB, por lo que se recomienda un mínimo de 8 GB de VRAM para 1024x1024.
- GPU consumer viables: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090. En tarjetas de 8 GB puede funcionar con atención eficiente y offloading parcial, a costa de velocidad.
- GPU profesionales: A100, H100, L40S y RTX A6000 para generación por lotes o servicio concurrente.
- Despliegue: ComfyUI (ruta `ComfyUI/models/loras` con nodo Load LoRA), AUTOMATIC1111/Forge, InvokeAI, o Diffusers con `load_lora_weights` sobre un pipeline SDXL.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del base, la GPU, el sampler y el número de pasos (típicamente 20-30 pasos para SDXL).

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Seigenki (este modelo) | LoRA de personaje | AnyIllustrious XL v0.1.1 / SDXL | no disponible (185,7 MB) | no aplica | MIT | Hugging Face y Renderoverse |
| LoRA de personaje SDXL genérico | LoRA de personaje | SDXL o Illustrious | variable (50-200 MB) | no aplica | variable (MIT, CreativeML, otras) | Civitai, Hugging Face |
| Checkpoint Illustrious XL | Modelo completo | SDXL fine-tune | ~2.600 M (UNet) | no aplica | variable según versión | Hugging Face, Civitai |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a tipo de artefacto, base, tamaño y licencia.

## Limitaciones y advertencias

- Contenido para adultos: los metadatos describen imágenes de entrenamiento vestidas y desnudas; el repositorio está marcado como no apto para todas las audiencias. No debe desplegarse en productos accesibles a menores sin filtrado previo.
- Dependencia del base: la calidad y la fidelidad del personaje varían según el checkpoint SDXL/Illustrious empleado; no funciona de forma aislada.
- Riesgo de sobreajuste y olvido: como todo LoRA de personaje, puede degradar la composición general o interferir con otros adaptadores si se usa con fuerza alta.
- Alucinación visual: el modelo puede generar anatomía incorrecta, artefactos en manos y ojos, o mezclar rasgos del personaje con el estilo del base.
- Sesgos: no documentados, pero heredados del dataset de anime y del checkpoint base; posible infrarrepresentación de diversidad corporal y étnica.
- Licencia: MIT cubre los pesos del adaptador, pero no otorga derechos sobre el personaje, nombres ni marcas de *Urotsukidōji*. No es un lanzamiento oficial de los titulares de derechos, por lo que el uso comercial del personaje requiere autorización adicional.
- Idiomas: el prompt efectivo es el que procesa CLIP; el castellano puede dar resultados pobres frente al inglés.
- Sin evaluación: no hay benchmarks ni validación de calidad, de modo que cualquier uso en producción exige evaluación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zuraxe/seigenki-urotsukidoji-legend-of-the-overfiend
- Listado original en Renderoverse: https://renderoverse.com/model/seigenki-urotsukidoji-legend-of-the-overfiend
- Plataforma Renderoverse: https://renderoverse.com/
