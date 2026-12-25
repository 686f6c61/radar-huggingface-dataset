# Srivamshi/qwen3-vl-4b-spatial-slam-lora

## Resumen
`Srivamshi/qwen3-vl-4b-spatial-slam-lora` es un adaptador QLoRA de 4 bits publicado por el usuario Srivamshi sobre el modelo base `Qwen/Qwen3-VL-4B-Instruct`. Su objetivo es convertir un modelo vision-language de proposito general en un modulo de grounding espacial en 3D para robotica interior con camara RGB: recibe una imagen (crop o keyframe) junto a una lista JSON de objetos mapeados con centroides en metros y etiquetas de vocabulario abierto, y devuelve JSON estricto con la intencion, los identificadores de objeto objetivo, una coordenada `[x, y, z]` navegable y una justificacion textual.

El adaptador cubre cuatro intenciones: localizacion directa de objetos (`locate`), navegacion al punto medio entre dos objetos (`navigate_between`), desambiguacion espacial contextual (`navigate_near`) y rechazo de objetos ausentes (`not_found`), lo que evita que el modelo invente coordenadas cuando el objetivo no esta en la habitacion. Es relevante porque resuelve con un adaptador de 33 millones de parametros entrenables (0,739 % del total) un problema que normalmente exige pipelines ad hoc de SLAM semantico con modulos geometricos separados.

El adaptador se distribuye con licencia Apache 2.0, ocupa aproximadamente 0,1 GB en el repositorio y esta etiquetado como `peft`, `safetensors` y `image-text-to-text`. El modelo base Qwen3-VL-4B-Instruct no aporta en esta ficha datos propios de arquitectura, contexto o cuantizaciones, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (QLoRA 4 bits NF4) sobre un modelo vision-language `Qwen/Qwen3-VL-4B-Instruct`; la arquitectura interna del modelo base no se detalla en la informacion disponible |
| Parametros totales | 33.030.144 parametros entrenables en el adaptador (0,739 % del total del modelo base); el numero total del modelo base no esta disponible |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4 bits NF4 con doble cuantizacion (`bnb_4bit_use_double_quant=True`) y computo en `bfloat16`; el adaptador en si se publica en safetensors sin cuantizar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio PEFT, ~0,1 GB); requiere el modelo base `Qwen/Qwen3-VL-4B-Instruct` |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 16 (`lora_alpha=32`, `lora_dropout=0,05`) aplicado sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base Qwen3-VL-4B-Instruct, entrenado con cuantizacion 4 bits NF4. El entrenamiento se realizo en una unica NVIDIA L4 de 24 GB en Google Colab, durante 2 epocas (76 pasos, batch efectivo de 16), con `paged_adamw_8bit`, LR coseno de 2e-4, `warmup_steps=5`, computo en `bfloat16` y `max_pixels=320*28*28`. La curva de perdida descendio de 0,8660 (epoca 0,13) a 0,0402 en el minimo (epoca 1,72) y cerro en 0,0566, con una media global de `train_loss = 0,1414`.

El dataset se construyo de forma online sobre 9 secuencias del conjunto TUM RGB-D, combinando deteccion con YOLO-World, embeddings con OpenCLIP (ViT-B-16), fusion persistente de objetos en vóxeles 3D y generacion de leyendas con `Qwen/Qwen3-VL-8B-Instruct`, lo que produjo 429 objetos 3D persistentes. Se usaron 7 escenas para entrenamiento (600 muestras: `freiburg1_desk`, `freiburg1_desk2`, `freiburg1_room`, `freiburg1_plant`, `freiburg2_desk`, `freiburg3_sitting_xyz`, `freiburg3_walking_xyz`, filtrando personas dinamicas mediante un umbral de estabilidad multivista) y 2 escenas nunca vistas para validacion (120 muestras, de las cuales 60 consultas se usaron como benchmark: `freiburg1_teddy` y `freiburg3_long_office_household`). La innovacion principal no es arquitectonica sino de formato de salida: el adaptador fuerza un esquema JSON estricto con `intent`, `target_object_ids`, `target_xyz` y `reasoning`, lo que hace la salida directamente parseable por un planificador de navegacion.

## Capacidades
- Localizacion de objetos en vocabulario abierto: devuelve el identificador del objeto mapeado y su centroide 3D a partir de la imagen y la lista de objetos.
- Navegacion relacional: calcula el punto medio entre dos objetos (`navigate_between`), por ejemplo entre una silla y un escritorio.
- Desambiguacion espacial contextual (`navigate_near`): selecciona el objeto correcto cuando la descripcion incluye una referencia relacional, como "la taza que esta cerca del teclado".
- Rechazo de objetos ausentes (`not_found`): evita emitir coordenadas inventadas cuando el objetivo no aparece en el mapa de la escena.
- Generacion de JSON estricto y parseable, con campo de razonamiento textual sobre la decision.
- Entrada multimodal: imagen RGB (crop o keyframe) mas contexto JSON de objetos 3D con centroides en metros.
- Uso conversacional en el formato de chat del modelo base, con prompt de sistema para fijar el esquema de salida.
- No se documentan capacidades de tool calling, vision de video, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Navegacion de robot movil en interiores: un planificador recibe del adaptador un `target_xyz` en metros y lo pasa directamente al modulo de control de movimiento, evitando convertir texto libre en coordenadas.
- Navegacion entre obstaculos o muebles: consultas del tipo "ve entre la silla y la mesa" se resuelven con `navigate_between` y el punto medio se calcula a partir de los centroides fusionados del mapa de vóxeles.
- Desambiguacion de objetos duplicados: en habitaciones con varias tazas o sillas, `navigate_near` usa el contexto espacial para elegir la instancia correcta sin reentrenar el modelo.
- Seguridad operativa ante objetivos inexistentes: la intencion `not_found` permite que el robot detenga la tarea en lugar de desplazarse a una coordenada alucinada, algo relevante en entornos reales con personas.
- Interfaz de lenguaje natural para teleoperacion y asistencia: un operador describe el destino en ingles y el sistema traduce la peticion a una coordenada metrico consistente con el mapa.
- Anotacion automatica de mapas semanticos: el adaptador puede generar etiquetas y destinos de referencia para un mapa 3D ya construido, util en la validacion de pipelines SLAM.
- Integracion en bucle cerrado con un SLAM existente: el adaptador solo consume la lista JSON de objetos persistentes, por lo que se acopla a cualquier pipeline que exponga centroides y leyendas de vocabulario abierto.

## Benchmarks y rendimiento
Evaluacion sobre 60 consultas espaciales retenidas de 2 habitaciones no vistas durante el entrenamiento (`freiburg1_teddy` y `freiburg3_long_office_household`), comparando el modelo base sin ajuste con el adaptador:

| Metrica (habitaciones no vistas) | Zero-shot Qwen3-VL-4B-Instruct | Adaptador qwen3-vl-4b-spatial-slam-lora | Ganancia |
|---|---:|---:|---:|
| Validez de JSON | 86,7 % | 100,0 % | +13,3 % |
| Precision de intencion | 3,3 % | 100,0 % | +96,7 % |
| F1 de nodo objetivo | 0,595 | 0,845 | +0,250 |
| Precision a 0,25 m | 48,3 % | 77,6 % | +29,3 % |
| Precision a 0,50 m | 56,9 % | 84,5 % | +27,6 % |
| Precision a 1,00 m | 62,1 % | 94,8 % | +32,7 % |
| Error 3D mediano | 0,403 m | 0,000 m | -0,403 m |
| Rechazo de objeto ausente | 100,0 % | 100,0 % | Mantenido |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparativas con modelos de terceros.

## Requisitos de hardware
- Modelo base Qwen3-VL-4B-Instruct en 4 bits NF4 con doble cuantizacion: cabe en una unica NVIDIA L4 de 24 GB, que es el hardware usado durante el entrenamiento; se desconoce el pico de VRAM exacto durante la inferencia.
- El repositorio del adaptador ocupa ~0,1 GB, por lo que el coste de almacenamiento adicional es minimo respecto al modelo base.
- GPU recomendadas: NVIDIA L4 (24 GB) para ejecucion en 4 bits; GPUs con 16-24 GB de VRAM (RTX 4090, A10, A5000) permiten cargar el base en 4 bits o en `bfloat16` segun el margen disponible; A100 y H100 son suficientes pero sobredimensionadas para un modelo de 4B.
- Opciones de despliegue: `transformers` + `peft` con `BitsAndBytesConfig` es la ruta documentada por el autor; tambien se puede fusionar el adaptador en el modelo base y servir con vLLM o TGI, aunque no se documentan configuraciones ni recetas para esas rutas.
- No se proporcionan datos de latencia ni de throughput (tokens por segundo) para esta configuracion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Srivamshi/qwen3-vl-4b-spatial-slam-lora` | Adaptador de 33,03 M sobre un base de 4B | No disponible | Precision @0,50 m de 84,5 %; error mediano 0,000 m | Apache 2.0 | Hugging Face (PEFT) |
| `Srivamshi/qwen3-vl-8b-spatial-slam-lora` | Adaptador sobre un base de 8B | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face (PEFT, modelo hermano para estaciones de trabajo) |
| `Qwen/Qwen3-VL-4B-Instruct` (zero-shot, mismo benchmark) | 4B | No disponible | Precision @0,50 m de 56,9 %; error mediano 0,403 m | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con otros adaptadores de grounding espacial ni con modelos de SLAM semantico de terceros.

## Limitaciones y advertencias
- Entrenado exclusivamente con datos de TUM RGB-D en interiores; no hay evidencia de generalizacion a exteriores, escenas nocturnas, cambios de iluminacion intensos ni dominios industriales.
- El idioma de entrenamiento y de las etiquetas es solo ingles; las consultas en castellano no estan soportadas de forma documentada.
- El adaptador asume que el mapa de objetos 3D (centroides y leyendas) ya existe y es correcto; errores en la fusion de vóxeles o en las leyendas de OpenCLIP se propagan directamente a la coordenada de salida.
- La precision a 0,25 m es del 77,6 %, insuficiente para manipulacion fina; el caso de uso previsto es navegacion aproximada, no agarre preciso.
- El esquema de salida depende de un prompt de sistema concreto; variar ese prompt puede degradar la validez del JSON, aunque la tasa de JSON valido en el benchmark fue del 100 %.
- No hay informacion sobre sesgos, tasas de alucinacion fuera del benchmark ni comportamiento con imagenes ajenas al dominio (por ejemplo, capturas, diagramas o fotos de exterior).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card esta truncada en la seccion final; no hay evidencia de uso en produccion ni de revision por terceros.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tiene su propia licencia, que debe verificarse antes de distribuir un producto.
- Requiere cargar el modelo base completo ademas del adaptador; no es un checkpoint autonomo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Srivamshi/qwen3-vl-4b-spatial-slam-lora
- Modelo hermano de 8B: https://huggingface.co/Srivamshi/qwen3-vl-8b-spatial-slam-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
