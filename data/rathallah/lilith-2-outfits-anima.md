# Rathallah/Lilith-2-Outfits-Anima

## Resumen

Lilith-2-Outfits-Anima es un adaptador LoRA de generación de texto a imagen (text-to-image) para el modelo base circlestone-labs/Anima. Lo publica Rathallah (usuario de Hugging Face; en GitHub, Rathallah03) y es un espejo de la versión original subida a Civitai. El adaptador representa a Lilith, protagonista de los juegos *The NOexistenceN of you AND me* y *The NOexistenceN of Morphean Paradox* (Nino Games / 0x0Real Studio), con dos atuendos seleccionables mediante palabras de activación (*trigger words*): el atuendo moderno de la precuela (`lilith_default`) y el atuendo de guerrera mágica de la secuela de fantasía (`lilith_fantasy`).

El archivo de pesos (`Lilith-Anima-000009.safetensors`) ocupa 126,2 MB, contiene 1.428 tensores en FP16 y tiene rango (dim) 32 con alpha 16. Se entrenó con `sd-scripts` de Kohya durante 1.863 pasos (9 épocas) a 1024×1024 sobre un conjunto de 59 imágenes anotadas a mano. Es relevante porque permite reproducir de forma consistente una IP de nicho en un flujo de Stable Diffusion (ComfyUI, Automatic1111 u otros pipelines compatibles), y porque su model card documenta con detalle el proceso de entrenamiento, lo que sirve de referencia para proyectos similares.

No es un modelo generativo independiente: requiere el modelo Anima como base. El repositorio tiene, en el momento de la consulta, 0 descargas y 0 likes en Hugging Face, frente a las 199 descargas y 25 likes de la publicación original en Civitai (enero de 2027).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (`anima-preview/lora`) sobre el modelo base Anima; red de difusión (text-to-image) |
| Parametros totales | no disponible (adaptador de 1.428 tensores, 126,2 MB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible; el archivo se distribuye en FP16 |
| Idiomas soportados | no disponible (prompts de etiquetas tipo Danbooru; el autor usa etiquetas en inglés) |
| Licencia | other (uso libre, comercial solo segun la publicacion original en Civitai) |
| Formato de pesos | SafeTensors (`Lilith-Anima-000009.safetensors`, 126,2 MB) |

Otros datos técnicos del adaptador: rango (dim) 32, alpha 16, resolución de entrenamiento 1024×1024, 9 épocas, 1.863 pasos, hash del modelo en sd-scripts `bd43b7cf…`.

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 16 que modifica las matrices de atención del modelo base Anima (`anima-base-v1.0.safetensors`). El archivo contiene 1.428 tensores en FP16 y fue verificado como SafeTensors válido, sin contenido de pickle (scan limpio). Se carga como LoRA estándar en ComfyUI, Automatic1111 o cualquier pipeline de Stable Diffusion compatible con la arquitectura Anima.

El entrenamiento se realizó con `sd-scripts` de Kohya (commit `37a1cbb`). El conjunto de datos consta de 59 imágenes con 59 leyendas estilo Danbooru escritas a mano, repetidas 7 veces (413 imágenes de entrenamiento en total): 45 imágenes etiquetadas como `lilith_default` y 14 como `lilith_fantasy`. Se usó el optimizador AdamW de 8 bits con tasa de aprendizaje `1e-4`, planificador de coseno con reinicios, 100 pasos de calentamiento, decaimiento de pesos de 0,1 y semilla 42. La precisión fue FP16 con *gradient checkpointing* y caché de latentes activados; la pérdida fue Huber (c = 0,1, programación SNR), con muestreo de timesteps sigmoide, *noise offset* 0,03, descuento de ruido multirresolución de 0,3, media logit 0 y desviación estándar 1. Se activó *bucketing* por relación de aspecto (1024×1024 dominante, 140 imágenes), con mínimo 256 y máximo 4096.

La red se activa mediante dos conjuntos de palabras de activación: `lilith_default` (ojos rojos, pelo blanco muy largo, dos coletas laterales, diadema, camisa blanca sin mangas, pulseras de tela, falda negra asimétrica, medias dispares y zapatos dispares) y `lilith_fantasy` (ojos rojos, pelo blanco muy largo, diadema, corona negra puntiaguda, capa, peto, falda blanca, pañuelo blanco de cuello, broche, correa de muslo, media alta en una pierna, botas de tacón y espada).

## Capacidades

- Generación de imágenes de estilo anime de personajes femeninos, con resolución de entrenamiento de 1024×1024.
- Representación consistente de la protagonista Lilith con dos atuendos seleccionables mediante las palabras de activación `lilith_default` y `lilith_fantasy`.
- Control de atributos finos del personaje mediante etiquetas: color de ojos (rojos), longitud y peinado del pelo (blanco, muy largo, dos coletas laterales), piezas de vestuario y accesorios concretos.
- Cambio de atuendo en un mismo adaptador: el conjunto de etiquetas decide si el resultado viste el atuendo moderno o el de guerrera mágica.
- Compatibilidad con el ecosistema SD (ComfyUI, Automatic1111 y otros pipelines que soporten LoRA sobre Anima).
- No soporta tool calling, agentes, razonamiento multi-turno ni otras capacidades de modelos de lenguaje; no es multilingüe por diseño (las etiquetas de entrenamiento están en inglés).
- No dispone de modo de pensamiento, visión, audio ni otras modalidades.

## Casos de uso

- Generación de fan art del personaje: combinando las palabras de activación con las etiquetas del autor se reproducen los dos diseños oficiales de Lilith a 1024×1024, útil para comunidades de los juegos de Nino Games.
- Ilustraciones para ficción y proyectos derivados: al soportar el cambio de atuendo, un mismo proyecto puede generar escenas de la precuela moderna y de la secuela de fantasía manteniendo la identidad del personaje.
- Pipelines de generación en lote con ComfyUI: el LoRA se carga como nodo estándar sobre el modelo Anima y permite producir cientos de variantes variando solo el prompt y la semilla, lo que facilita mantener consistencia de personaje entre encuadres.
- Referencia de entrenamiento: la model card documenta hiperparámetros completos (optimizador, LR, programación SNR, bucketing, número de pasos), lo que convierte el archivo en una plantilla reproducible para quien quiera entrenar LoRA de personajes con `sd-scripts`.
- Pruebas de investigación sobre overfitting en LoRA: con solo 59 imágenes y 45/14 de desbalance entre atuendos, el adaptador sirve para estudiar cómo la frecuencia de etiquetas afecta a la calidad con un conjunto pequeño.
- Prototipado de fichas de personaje para editores o juegos independientes: los conjuntos de etiquetas del autor funcionan como especificación textual de referencia para diseñar prompts y validar consistencia visual.
- Archivo y respaldo de la publicación de Civitai: el espejo en Hugging Face permite descargar el mismo archivo con verificación SafeTensors y sin payload de pickle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el adaptador; al ser un LoRA sobre Anima debe sumarse al consumo del modelo base (no cuantificado en la información disponible).
- El adaptador en FP16 ocupa 126,2 MB, despreciable frente al modelo base.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información; depende del modelo base Anima, no del LoRA.
- Opciones de despliegue: ComfyUI, Automatic1111 y pipelines SD compatibles que soporten LoRA sobre Anima (modelo base anterior vs. adaptador según Metadata).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de otros LoRA de personaje de Anima con los que comparar. Los datos de referencia del propio proyecto son estos:

| Modelo | Base | Tipo | Tamano | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lilith-2-Outfits-Anima (Rathallah) | circlestone-labs/Anima | LoRA (rango 32, alpha 16) | 126,2 MB, 1.428 tensores | 59 imágenes, 1.863 pasos, 9 épocas | other (comercial según Civitai) | Hugging Face (0 descargas) y Civitai (199 descargas, 25 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de un LoRA de personaje, el sesgo dependerá en gran parte del modelo base y del conjunto de 59 imágenes de entrenamiento.
- Riesgo de alucinación: no aplica como en un modelo de lenguaje, pero el adaptador puede producir artefactos o mezclas de atuendos si se activan etiquetas de `lilith_default` y `lilith_fantasy` a la vez; el desbalance (45 imágenes de la precuela frente a 14 de fantasía) puede hacer que el atuendo de fantasía sea menos fiable.
- Limitaciones de contexto o idioma: las etiquetas están en inglés (estilo Danbooru); no hay soporte documentado para prompts en castellano ni para otros idiomas.
- Restricciones de licencia: la licencia es "other"; el uso comercial solo está permitido según lo dispuesto en la publicación original en Civitai; se permite compartir, adaptar y crear derivados, y se agradece la atribución aunque no es obligatoria.
- Proyecto hecho por aficionados: no está afiliado, respaldado ni patrocinado por los creadores originales; toda la propiedad intelectual de Lilith y de *The NOexistenceN* pertenece a sus titulares, y el uso previsto es personal, educativo o de investigación.
- Producción: no es un modelo autónomo; requiere cargar el modelo base Anima y un pipeline SD compatible. La versión en Hugging Face es un espejo sin ejecuciones verificadas en la plataforma (0 descargas), y el autor documenta que el mayor esfuerzo del entrenamiento fue la curaduría del conjunto y la vigilancia del overfitting.

## Enlaces

- Hugging Face: https://huggingface.co/Rathallah/Lilith-2-Outfits-Anima
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- Civitai (original): https://civitai.com/models/2904771/lilith-2-outfits-the-noexistencen-of-you-and-me-anima
- Autor en GitHub: https://github.com/Rathallah03
- Dataset en Kaggle: `hthllh/lilith-the-noexistencen-of-you-and-me` (la model card no incluye enlace directo)
