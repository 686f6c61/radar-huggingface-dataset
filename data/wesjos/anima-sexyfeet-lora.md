# wesjos/Anima-SexyFeet-Lora

## Resumen

Anima-SexyFeet-Lora es un adaptador LoRA de estilo y composición para la familia de modelos de difusión Anima, desarrollada por CircleStone Labs en colaboración con Comfy Org. Lo publica el usuario wesjos en Hugging Face y está orientado a la generación de imágenes de cuerpo completo con énfasis en pies descalzos, con contenido NSFW explícito según declara el propio autor en la model card.

El adaptador no es un modelo generativo autónomo: se carga sobre los checkpoints oficiales de Anima (base, aesthetic o turbo) y modifica el comportamiento del UNet de difusión. El repositorio ocupa 0,2 GB, lo que es coherente con un LoRA de rango bajo y no con un modelo completo. La librería declarada es diffusers y el pipeline es text-to-image.

Su relevancia es acotada: se trata de un adaptador de nicho, de un solo autor, sin documentación técnica sobre el proceso de entrenamiento ni benchmarks. Resulta útil únicamente para quienes ya trabajan con el ecosistema Anima en ComfyUI o diffusers y necesitan este estilo concreto, y debe evaluarse con cautela por su licencia "other" y su contenido NSFW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión Anima; arquitectura base del UNet no disponible |
| Parametros totales | No disponible (repo de 0,2 GB, coherente con un LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | No especificados por el autor; el formato safetensors permite cuantización posterior del checkpoint base, pero no hay datos publicados |
| Idiomas soportados | No disponible (prompts en inglés en los ejemplos de la model card) |
| Licencia | other (condiciones no detalladas en la información disponible) |
| Formato de pesos | safetensors (archivo `super_feet_anima.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un LoRA cargado sobre la familia Anima, un modelo de difusión text-to-image. La model card indica que el adaptador fue entrenado sobre la variante `anima-base-v1.0` y que transfiere a `anima-aesthetic-v1.1` y `anima-turbo-v1.1` por herencia de linaje, siendo Base la que ofrece mayor fidelidad. En ComfyUI se integra mediante un nodo `LoraLoaderModelOnly` conectado al `UNETLoader(anima-base-v1.0)` antes del `KSampler`; en diffusers se carga con `pipe.load_lora_weights()`.

No hay información disponible sobre el número de imágenes de entrenamiento, la composición del dataset, el rango del LoRA, la tasa de aprendizaje, el número de pasos ni si se aplicó algún tipo de ajuste posterior. Tampoco se documenta ninguna innovación técnica específica más allá del propio mecanismo LoRA estándar. Los parámetros de muestreo recomendados (sampler `er_sde`, scheduler `simple`, 30–40 pasos, CFG 4,0–4,5, fuerza de LoRA 0,8–1,0) provienen de la model card y no de una evaluación sistemática publicada.

## Capacidades

- Generación de imágenes text-to-image mediante la familia Anima, con énfasis en composiciones de cuerpo completo y pies descalzos.
- Efecto activable por descripción textual: la palabra de activación `sexyfeet_nsfw` es opcional según el autor y solo se recomienda para forzar el efecto o combinarlo con otros adaptadores.
- Apilamiento con LoRA hermanos del mismo autor (`wesjos/Anima-Genshin-TCG-Lora`, `wesjos/Anima-PantyAndStocking-Lora`), con fuerza reducida a 0,6–0,7.
- Compatibilidad con los tres checkpoints oficiales de Anima (Base, Aesthetic y Turbo), con ajustes de pasos y CFG distintos en Turbo (8–12 pasos, CFG 1,0).
- Resoluciones de trabajo de 512² a 1536², incluidas 768×1344, 832×1216, 1024×1024 y 1920×1280.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de visión o audio, dado que no es un modelo de lenguaje.
- Generación de contenido NSFW explícito, declarada en la propia model card.

## Casos de uso

- Ilustración de personajes en proyectos de fan art: el adaptador permite renderizar personajes de franquicias conocidas (los ejemplos usan personajes de Honkai Star Rail, Zenless Zone Zero y Genshin Impact) con una composición de cuerpo completo y pies destacados, a 1920×1280 y 30 pasos.
- Producción de material para comunidades de nicho: estudios pequeños o creadores individuales que necesitan un estilo consistente de pies descalzos pueden aplicar el LoRA con fuerza 0,85–0,95 sobre Anima Base para mantener coherencia entre imágenes de una misma serie.
- Flujos de trabajo en ComfyUI: al ser un LoRA compatible con `LoraLoaderModelOnly`, se integra en grafos existentes de generación por lotes sin reentrenar ni sustituir el checkpoint base.
- Combinación de estilos en un mismo prompt: el autor documenta el apilamiento con sus LoRA hermanos a fuerza 0,6–0,7, lo que permite mezclar estéticas en una única generación.
- Prototipado rápido con Anima Turbo: sobre `anima-turbo-v1.1` el adaptador funciona con 8–12 pasos y CFG 1,0, lo que reduce el coste por imagen en fase de exploración de composiciones.
- Experimentación en investigación sobre adaptadores de bajo rango: el repositorio sirve como ejemplo reproducible de un LoRA de estilo entrenado sobre un modelo de difusión y publicado con parámetros de muestreo explícitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,2 GB en disco, pero la inferencia requiere cargar el checkpoint base Anima completo, cuyo tamaño no está disponible en la información proporcionada.
- VRAM estimada: no disponible para el modelo base; el LoRA añade una sobrecarga marginal sobre los pesos del UNet.
- GPU recomendadas: no disponibles en la documentación; el uso de `torch_dtype=torch.bfloat16` en el ejemplo de diffusers sugiere GPUs con soporte bfloat16 (Ampere o posterior), pero el autor no publica requisitos.
- Compatibilidad con GPU de consumo: no confirmada; las resoluciones de ejemplo de hasta 1920×1280 y 30 pasos implican requisitos de memoria superiores a los de una generación a 512², sin datos concretos.
- Opciones de despliegue documentadas: ComfyUI (nodo `LoraLoaderModelOnly`) y diffusers con `DiffusionPipeline` y `load_lora_weights()`. No se mencionan llama.cpp, Ollama, vLLM ni TGI, que no aplican a un modelo de difusión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| wesjos/Anima-SexyFeet-Lora | LoRA sobre Anima | No disponible (repo 0,2 GB) | No aplica | Sin benchmarks publicados | other | Hugging Face, 8200 descargas, 38 likes |
| wesjos/Anima-Genshin-TCG-Lora | LoRA sobre Anima | No disponible | No aplica | Sin benchmarks publicados | No disponible | Hugging Face (mismo autor) |
| wesjos/Anima-PantyAndStocking-Lora | LoRA sobre Anima | No disponible | No aplica | Sin benchmarks publicados | No disponible | Hugging Face (mismo autor) |
| circlestone-labs/Anima (Base, Aesthetic, Turbo) | Modelo de difusión completo | No disponible | No aplica | Sin datos en la información disponible | No disponible | Hugging Face, checkpoints en `split_files/diffusion_models/` |

No se dispone de datos de rendimiento ni de especificaciones de parámetros para ninguno de los modelos comparables en la información proporcionada, por lo que la comparación se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Contenido NSFW explícito: el autor lo declara en la model card y la palabra de activación incluye el sufijo `nsfw`. No es apto para entornos de producción con políticas de contenido.
- Licencia "other" sin condiciones detalladas: no se especifican restricciones de uso comercial, atribución ni redistribución, lo que impide evaluar su viabilidad legal en productos.
- Dependencia total del checkpoint base Anima: el adaptador no funciona de forma aislada y hereda las limitaciones, sesgos y licencia del modelo base.
- Ausencia de documentación de entrenamiento: no hay datos sobre dataset, imágenes de origen, posibles sesgos de representación ni consentimiento de las imágenes utilizadas.
- Los ejemplos de la model card incluyen personajes con apariencia juvenil de videojuegos (Nahida, entre otros) en un adaptador marcado como NSFW; esto supone un riesgo relevante de contenido sexualizado de personajes menores y debe considerarse una advertencia seria antes de cualquier uso.
- Sin benchmarks ni evaluación de calidad: no existen métricas objetivas de fidelidad, coherencia anatómica ni estabilidad entre semillas.
- Riesgo de artefactos anatómicos en extremidades: los LoRA centrados en manos y pies suelen degradar la anatomía en resoluciones bajas o con fuerzas altas; el autor recomienda 0,8–1,0 sin documentar estudios al respecto.
- Efecto sensible al prompt: la activación por descripción textual implica que el estilo puede aparecer de forma no deseada en prompts que mencionen pies o cuerpo completo, sin palabra de activación.
- Idiomas: no hay información sobre el comportamiento con prompts en castellano; todos los ejemplos publicados están en inglés.
- Sin garantías de mantenimiento: el repositorio pertenece a un autor individual, actualizado por última vez el 2026-12-28, sin hoja de ruta publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Anima-SexyFeet-Lora
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- Checkpoint diffusers de Anima Base: https://huggingface.co/circlestone-labs/Anima-Base-v1.0-Diffusers
- LoRA hermano: https://huggingface.co/wesjos/Anima-Genshin-TCG-Lora
- LoRA hermano: https://huggingface.co/wesjos/Anima-PantyAndStocking-Lora
- Peso del adaptador: https://huggingface.co/wesjos/Anima-SexyFeet-Lora/resolve/main/super_feet_anima.safetensors
- Imagen de ejemplo 1: https://huggingface.co/wesjos/Anima-SexyFeet-Lora/resolve/main/demo/super_feet_01.png
- Imagen de ejemplo 2: https://huggingface.co/wesjos/Anima-SexyFeet-Lora/resolve/main/demo/super_feet_02.png
- Imagen de ejemplo 3: https://huggingface.co/wesjos/Anima-SexyFeet-Lora/resolve/main/demo/super_feet_03.png
- Imagen de ejemplo 4: https://huggingface.co/wesjos/Anima-SexyFeet-Lora/resolve/main/demo/super_feet_04.png
- Imagen de ejemplo 5: https://huggingface.co/wesjos/Anima-SexyFeet-Lora/resolve/main/demo/super_feet_05.png
- Imagen de ejemplo 6: https://huggingface.co/wesjos/Anima-SexyFeet-Lora/resolve/main/demo/super_feet_06.png
