# turkishai/Trendyol-Vision-Flash

## Resumen

Trendyol-Vision-Flash es un modelo de vision-lenguaje (VLM) afinado a partir de OpenGVLab/InternVL3_5-1B-Instruct, orientado a operaciones de catalogo de comercio electronico: moderacion y enriquecimiento de fichas de producto. Lo publica Trendyol, y el repositorio `turkishai/Trendyol-Vision-Flash` es un espejo comunitario del original `Trendyol/Trendyol-Vision-Flash` que solo anade la documentacion de atribucion y licencia, sin modificar los pesos. Forma parte de la familia Trendyol-Vision como variante ligera ("Flash"), pensada para servir en produccion con alta carga sobre una unica GPU y con baja latencia.

Resuelve tareas concretas de catalogo: deteccion de marca a partir de imagenes con contexto de categoria, similitud entre anuncios para decidir si dos fichas corresponden al mismo SKU, extraccion de atributos estructurados, generacion de titulos y descripciones, extraccion de cantidad por pack y clasificacion de seguridad de contenido (0 = prohibido, 1 = fantasia/+18, 2 = seguro). El modelo tiene 1.060.897.792 parametros segun los metadatos del Hub, acepta hasta 16 imagenes por prompt y esta entrenado con SFT completo sobre datos multimodales de catalogo de Trendyol.

Es relevante porque demuestra un patron de despliegue habitual en industria: adaptar un VLM pequeno de codigo abierto a un dominio muy verticalizado, con tareas con prompt especifico y un umbral de coste y latencia que lo hace viable en trafico de millones de articulos, mientras se reserva un modelo hermano mayor (Trendyol-Vision-Master) para casos criticos o dificiles. Sus idiomas son turco (principal) e ingles (secundario), lo que condiciona su uso fuera de ese ambito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model: InternVL3.5-1B (InternViT-300M + backbone LLM Qwen3-0.6B) |
| Parametros totales | 1.060.897.792 (aprox. 1,06 B) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (principal), ingles (secundario) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Safetensors (repositorio de 2,1 GB) |

Datos adicionales: pipeline `image-text-to-text`, tarea declarada `feature-extraction`, libreria `transformers` (requiere `trust_remote_code`), modelo base `OpenGVLab/InternVL3_5-1B-Instruct`, modalidades imagen + texto con hasta 16 imagenes por prompt, despliegue previsto en una sola GPU.

## Arquitectura y entrenamiento

La arquitectura es la de InternVL3.5 en su tamano de 1B: un codificador visual InternViT de aproximadamente 300 M de parametros acoplado a un LLM Qwen3 de aproximadamente 0,6 B de parametros. Las imagenes se preprocesan con `torchvision` a 448x448 píxeles, normalizadas con media y desviacion estandar de ImageNet, y se inyectan como tokens visuales en la secuencia del LLM, que se invoca mediante la API nativa `model.chat()` de InternVL.

El entrenamiento consistio en SFT completo (full supervised fine-tuning) sobre datos multimodales de catalogo de Trendyol. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si hubo fases de RLHF o DPO; tampoco documenta innovaciones tecnicas adicionales sobre el modelo base, mas alla de la especializacion por tareas y plantillas de prompt descritas en la seccion de tareas. Los pesos del modelo base se han mantenido sin cambios en el espejo comunitario.

## Capacidades

- Comprension de imagenes de producto combinada con texto (titulo, descripcion o contexto de categoria).
- Deteccion de marca a partir de la imagen, con contexto opcional de categoria.
- Similitud de producto: decidir si dos anuncios (imagenes y titulos) corresponden al mismo SKU.
- Extraccion de atributos estructurados a partir de imagen y titulo o descripcion.
- Generacion de titulos de catalogo limpios a partir de la imagen y un titulo de referencia.
- Generacion de descripciones de producto fundamentadas en la imagen y metadatos opcionales.
- Clasificacion de seguridad de contenido en tres etiquetas: 0 = prohibido, 1 = fantasia (+18 publicable con advertencia), 2 = seguro.
- Extraccion de cantidad por pack y unidad a partir de imagen y titulo largo.
- Procesamiento de hasta 16 imagenes en un mismo prompt.
- Capacidades multilingues limitadas a turco como idioma principal e ingles como secundario.
- No orientado a chat abierto de proposito general ni a razonamiento agentico de multiples pasos (no documentado).

## Casos de uso

- Moderacion de catalogo automatizada: clasificar cada imagen y titulo de producto con la etiqueta de seguridad (0/1/2) para bloquear articulos prohibidos y marcar los publicables como adultos. Es adecuado porque la tarea esta explicitamente validada en produccion y el coste de inferencia en una sola GPU permite procesar flujos de miles de fichas por hora.
- Extraccion de atributos estructurados: convertir imagen y titulo en campos de ficha (material, color, talla, capacidad, modelo) para completar el catalogo de forma masiva, reduciendo el trabajo manual de proveedores.
- Unificacion de SKU y deduplicacion: comparar dos listados (pares de imagenes y titulos) para decidir si son el mismo producto, una tarea de similitud pensada para consolidar anuncios duplicados de distintos vendedores.
- Deteccion de marca para control de contrafaccion: inferir la marca desde la imagen con contexto de categoria y contrastarla con la declarada, lo que permite marcar anomalias en el catalogo.
- Generacion de titulos y descripciones normalizadas: crear titulos limpios y captions fundamentados en la imagen a partir de un titulo de referencia de vendedor, homologando la calidad editorial de las fichas.
- Extraccion de cantidad por pack: leer la imagen e interpretar el titulo largo para extraer unidades por pack y unidad de medida, dato necesario para logistica y precios por unidad.
- Enriquecimiento de catalogo en tiempo real: enriquecer la ficha en el momento de la publicacion del vendedor con baja latencia sobre una unica GPU, mediante la plantilla de prompt correspondiente a la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 1,06 B de parametros y se carga en `bfloat16`; los metadatos del repositorio ocupan 2,1 GB, por lo que caben sin dificultad en tarjetas de consumo (8-16 GB).
- GPU recomendadas: el modelo esta disenado para servirse en una unica GPU; por tamano es apto para RTX 4090, A100, H100 o tarjetas de consumo equivalentes. La model card no especifica un modelo concreto de GPU ni versiones de driver.
- Cabe en consumer GPU: si, dado el tamano del checkpoint y el uso de `bfloat16` (y presumiblemente en otros formatos no documentados).
- Opciones de despliegue: la model card solo documenta carga con `transformers` (`AutoModel.from_pretrained` con `trust_remote_code=True`, `dtype=torch.bfloat16`, `low_cpu_mem_usage=True`, `use_flash_attn=False`) y la API nativa `model.chat()`. No se documentan pipelines de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo afirma que el modelo es de inferencia de baja latencia en una sola GPU para cargas de alta frecuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trendyol-Vision-Flash | 1,06 B (InternViT-300M + Qwen3-0.6B) | No disponible | Sin benchmarks publicados; tareas de catalogo validadas en produccion | CC BY 4.0 | Hugging Face, transformers con `trust_remote_code` |
| Trendyol-Vision-Master | No disponible | No disponible | Orientado a casos criticos (deteccion de categoria); segun la model card conserva capacidades generales mas fuertes | No disponible | Hugging Face |
| OpenGVLab/InternVL3_5-1B-Instruct | 1 B aprox. | No disponible | Modelo base generalista; sin metricas en la informacion disponible | No disponible | Hugging Face, transformers |

La diferencia principal con InternVL3_5-1B-Instruct es el ajuste SFT sobre catalogo de Trendyol y las plantillas de prompt por tarea; frente a Master, Flash prioriza latencia y coste por peticion en lugar de capacidad general.

## Limitaciones y advertencias

- Riesgo de alucinacion en tareas abiertas: el modelo esta optimizado para tareas de catalogo con prompt especifico, no para asistencia general; fuera de esos patrones la fiabilidad no esta documentada.
- Idiomas: solo turco (principal) e ingles (secundario). El rendimiento en castellano o en otros idiomas no esta documentado.
- Alcance restringido: la model card excluye explicitamente su uso para deteccion de categoria de nivel Master, chat abierto general, asesoramiento medico o legal, vigilancia y cualquier caso descrito como etico restringido.
- Sesgos: no hay informacion sobre sesgos conocidos, evaluaciones de equidad ni filtros de contenido distintos de la clasificacion de seguridad de tres niveles.
- Licencia CC BY 4.0: permite uso comercial siempre que se acredite la autoria; al ser un espejo comunitario, la atribucion debe dirigirse a los autores originales (Trendyol) y al modelo base (OpenGVLab).
- Repositorio espejo: `turkishai/Trendyol-Vision-Flash` no modifica los pesos, pero no se garantiza que este sincronizado con el original; conviene verificar la version fuente antes de desplegar en produccion.
- Requires `trust_remote_code=True` y codigo personalizado (`custom_code`), lo que implica ejecutar codigo del repositorio; hay que auditar dicho codigo si se despliega en produccion.
- Sin datos publicados de contexto, cuantizacion ni benchmarks: no es posible estimar de forma independiente la calidad en tareas comparables.
- Riesgo en produccion: la clasificacion de seguridad con etiqueta 1 (fantasia) implica contenido adulto; la politica de publicacion debe definirse en el sistema cliente y no depende solo del modelo.

## Enlaces

- Modelo en Hugging Face (espejo comunitario): https://huggingface.co/turkishai/Trendyol-Vision-Flash
- Modelo original: https://huggingface.co/Trendyol/Trendyol-Vision-Flash
- Version fuente (commit): https://huggingface.co/Trendyol/Trendyol-Vision-Flash/tree/3520a839f0246a65971428b8989177b4b9f44eaf
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-1B-Instruct
- Modelo hermano: https://huggingface.co/Trendyol/Trendyol-Vision-Master
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
