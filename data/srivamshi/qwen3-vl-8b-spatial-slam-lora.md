# Srivamshi/qwen3-vl-8b-spatial-slam-lora

## Resumen

`Srivamshi/qwen3-vl-8b-spatial-slam-lora` es un adaptador LoRA (entrenado como QLoRA de 4 bits) sobre el modelo base `Qwen/Qwen3-VL-8B-Instruct`, publicado por el usuario Srivamshi en Hugging Face. Su proposito es convertir un modelo vision-lenguaje generalista en un asistente de grounding espacial 3D para robotica indoor con camara RGB: recibe una imagen de keyframe o crop junto con una lista JSON de objetos 3D mapeados (centroides en metros y descripciones open-vocabulary) y devuelve JSON estricto con la intencion, los IDs de los objetos objetivo y una coordenada metrica `[x, y, z]` de navegacion.

El adaptador cubre cuatro intenciones: localizacion directa de objetos (`locate`), navegacion a un punto medio relacional (`navigate_between`), desambiguacion espacial contextual (`navigate_near`) y rechazo de objetos ausentes (`not_found`), evitando coordenadas alucinadas. La relevancia practica radica en que resuelve uno de los cuellos de botella de los pipelines de SLAM semantico: traducir una orden en lenguaje natural a un objetivo metrico consumible por el planificador de navegacion, con salida parseable al 100% en el benchmark del autor.

El adaptador ocupa 0,1 GB en el repositorio y solo entrena 15.335.424 parametros (0,175% del total del modelo base), lo que permite cargarlo sobre una unica GPU de 24 GB usando cuantizacion NF4 del modelo base. El autor publica tambien un modelo hermano de 4B, pensado para Jetson Orin y con ligeramente mejor precision en habitaciones no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-lenguaje Qwen3-VL (`AutoModelForImageTextToText`), con cuantizacion NF4 del modelo base en inferencia |
| Parametros totales | Modelo base Qwen3-VL-8B-Instruct (tamano exacto no disponible); adaptador con 15.335.424 parametros entrenables (0,175% del total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base cuantizado en 4 bits NF4 con doble cuantizacion (`bnb_4bit_use_double_quant=True`) y computo en bf16; el adaptador se distribuye en safetensors en precision completa |
| Idiomas soportados | Ingles unicamente (`en` en la metadata) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (formato de adaptador PEFT); el modelo base se obtiene por separado desde Qwen/Qwen3-VL-8B-Instruct |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3-VL-8B-Instruct`, un modelo de la familia Qwen3-VL con entrada imagen-texto (`image-text-to-text`) y capacidades conversacionales. El adaptador es un QLoRA de 4 bits en formato NF4 con rango `r=16`, `lora_alpha=32` y `lora_dropout=0.05`, aplicado exclusivamente a las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`). El autor justifica el alcance solo en atencion para que el quipo completo entre holgadamente en una GPU de 24 GB. El entrenamiento se realizo en una NVIDIA L4 (24 GB) en Google Colab, con 2 epocas, 76 pasos, batch efectivo 16, optimizador `paged_adamw_8bit`, LR coseno de `1.5e-4`, `warmup_steps=5`, computo `bf16` y `max_pixels=200*28*28`. La curva de perdida pasa de 0.8968 (epoca 0.13) a 0.0617 (epoca 0.93), con minimo de 0.0537 y cierre en 0.0712; la perdida media de entrenamiento es 0.1846.

El dataset de mapeo multi-escena se construyo sobre 9 secuencias indoor de TUM RGB-D combinando YOLO-World y OpenCLIP (`ViT-B-16`) para deteccion y embeddings, fusion persistente de objetos en vóxeles 3D y generacion de captions con `Qwen/Qwen3-VL-8B-Instruct`, produciendo 429 objetos 3D persistentes. Las escenas de entrenamiento son 7 habitaciones con 600 muestras (`freiburg1_desk`, `freiburg1_desk2`, `freiburg1_room`, `freiburg1_plant`, `freiburg2_desk`, `freiburg3_sitting_xyz`, `freiburg3_walking_xyz`, con las personas dinamicas filtradas mediante un umbral de estabilidad multivista), y la validacion se hace sobre 2 habitaciones nunca vistas con 120 muestras (`freiburg1_teddy`, `freiburg3_long_office_household`). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Grounding espacial 3D en lenguaje natural sobre imagenes RGB y listas JSON de objetos mapeados con centroides en metros.
- Localizacion directa de objetos open-vocabulary (`locate`) usando las etiquetas y captions aportados en el mapa.
- Navegacion a punto medio entre dos entidades (`navigate_between`), por ejemplo entre una silla y un escritorio.
- Desambiguacion espacial contextual (`navigate_near`), seleccionando un objeto por su relacion con otro del mapa.
- Rechazo explicito de objetos ausentes (`not_found`), que evita coordenadas alucinadas cuando el objetivo no esta en la escena.
- Salida JSON estricta y parseable con claves `intent`, `target_object_ids`, `target_xyz` y `reasoning`.
- Entrada multimodal imagen-texto mediante chat template de transformers (`AutoProcessor` + `process_vision_info`).
- Inferencia determinista recomendada en la model card (`do_sample=False`, `max_new_tokens=160`).
- No se documentan capacidades de tool calling, modo pensamiento ni audio en la informacion disponible.

## Casos de uso

- Navegacion de robots indoor por orden en lenguaje natural: el robot envia un keyframe y el mapa persistente de objetos al adaptador, recibe un `target_xyz` metrico y lo pasa al planificador de trayectoria, eliminando la necesidad de reglas de mapeo etiqueta-a-coordenada.
- Desambiguacion contextual en habitaciones con objetos repetidos: el modelo distingue "la taza cerca del teclado" frente a otras tazas de la escena usando la lista de centroides y captions, algo relevante en oficinas y domesticos con multiples instancias de la misma clase.
- Navegacion relacional entre muebles: ordenes como "ve entre el silla y el escritorio" se resuelven con `navigate_between`, un caso frecuente en misiones de traslado y limpieza donde el destino es una zona de paso y no un objeto.
- Rechazo seguro de objetivos inexistentes: en misiones de recogida el `not_found` evita que el robot se desplace a coordenadas inventadas, algo critico en produccion porque un falso positivo puede provocar colisiones o misiones fallidas.
- Evaluacion de pipelines SLAM semanticos: el adaptador sirve como oraculo de grounding para medir la calidad de mapas 3D generados por YOLO-World/OpenCLIP en escenas nuevas, usando la metrica de error 3D mediano del benchmark del autor.
- Integracion en sistemas de asistencia para personas con movilidad reducida: el usuario formula ordenes coloquiales ("acercame la taza del escritorio") y el sistema traduce la intencion a un objetivo metrico para una silla de ruedas robotizada.
- Despliegue en robotica edge con el modelo hermano de 4B: el autor indica que `qwen3-vl-4b-spatial-slam-lora` es la opcion para Jetson Orin, por lo que este adaptador de 8B queda como referencia en estaciones con L4/RTX 4090.

## Benchmarks y rendimiento

Evaluacion en 60 consultas espaciales retenidas de 2 habitaciones no vistas durante el entrenamiento (`TUM RGB-D freiburg1_teddy` y `freiburg3_long_office_household`).

| Metrica (habitaciones no vistas) | Qwen3-VL-8B-Instruct zero-shot | Adaptador SLAM LoRA 8B | Ganancia |
|---|---:|---:|---:|
| Validez JSON | 70,0% | 100,0% | +30,0 pp |
| Precision de intencion | 20,0% | 100,0% | +80,0 pp |
| F1 de nodo objetivo | 0,543 | 0,819 | +0,276 |
| Precision @ 0,25 m | 48,3% | 77,6% | +29,3 pp |
| Precision @ 0,50 m | 51,7% | 82,8% | +31,1 pp |
| Precision @ 1,00 m | 58,6% | 93,1% | +34,5 pp |
| Error 3D mediano | 0,481 m | 0,000 m | -0,481 m |
| Rechazo de objetos ausentes | 100,0% | 100,0% | Sin cambios |

El autor indica ademas que el modelo hermano de 4B (`qwen3-vl-4b-spatial-slam-lora`) alcanza un 94,8% de precision a 1,00 m frente al 93,1% de este adaptador de 8B. No hay datos publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks generalistas para el adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 8B en 4 bits NF4 con doble cuantizacion requiere aproximadamente 6-8 GB de pesos, mas el adaptador (0,1 GB en disco) y el activador visual; en la practica encaja en 24 GB con margen amplio. No se especifica un minimo medido en la model card.
- GPU recomendadas: NVIDIA L4 de 24 GB (la usada para el entrenamiento en Colab) y, por extension, GPUs de 24 GB como RTX 4090 o A10G. El modelo base a 8B en bf16 sin cuantizar requeriria aproximadamente 16-18 GB de pesos mas activaciones.
- Cabe en consumer GPU si se aplica la cuantizacion 4 bits documentada; no es necesario hardware de centro de datos para inferencia.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `BitsAndBytesConfig` y `peft` (`PeftModel.from_pretrained`), con `AutoProcessor` y `qwen_vl_utils.process_vision_info`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El ejemplo oficial fija `max_new_tokens=160` y `do_sample=False`, lo que acota la longitud de salida a un JSON corto y reduce el coste de generacion.

## Comparativa con modelos similares

| Modelo | Base | Parametros entrenados | Alcance del adaptador | Precisio @ 1,00 m | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Srivamshi/qwen3-vl-8b-spatial-slam-lora` | Qwen3-VL-8B-Instruct | 15.335.424 (atencion) | 4 proyecciones de atencion | 93,1% | Apache-2.0 | Comunidad (0 descargas, 0 likes) |
| `Srivamshi/qwen3-vl-4b-spatial-slam-lora` | Qwen3-VL-4B-Instruct | No disponible | QLoRA de 7 capas | 94,8% | Apache-2.0 (segun repositorio) | Comunidad |
| Qwen3-VL-8B-Instruct zero-shot | — | — | — | 58,6% | Apache-2.0 (modelo base) | Hugging Face, oficial |
| Otros adaptadores de grounding espacial | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Los dos adaptadores del autor comparten dataset y esquema de salida, pero el de 4B esta documentado para Jetson Orin y obtiene mejor precision a 1,00 m en las habitaciones retenidas; el de 8B entrena menos modulos (solo atencion) y exige una GPU de 24 GB para su uso recomendado.

## Limitaciones y advertencias

- Idiomas: el adaptador esta entrenado y etiquetado unicamente en ingles; las consultas en castellano no estan cubiertas ni evaluadas.
- Alcance restringido: el modelo no resuelve SLAM ni mapeo 3D; depende de que el pipeline externo le proporcione centroides y captions ya construidos. Si el mapa contiene errores de deteccion o fusion, el adaptador no los corrige.
- Dataset pequeno: 600 muestras de entrenamiento y 120 de validacion sobre 9 secuencias de TUM RGB-D. El rendimiento fuera de interiores domesticos/oficina y camaras RGB similares no esta medido.
- Contexto y escenas dinamicas: las personas se filtraron en entrenamiento, por lo que el comportamiento ante objetos que se mueven entre keyframe y consulta es incierto.
- Riesgo de alucinacion: aunque la tasa de rechazo de objetos ausentes es del 100% en el benchmark, la precision a 0,25 m es del 77,6%, por lo que un error de coordenada de decenas de centimetros sigue siendo posible en produccion.
- Licencia Apache-2.0 en el adaptador y en el modelo base; conviene verificar las condiciones del modelo base antes de un uso comercial, aunque la licencia declarada es permisiva en ambos casos.
- Repositorio practicamente sin uso publico (0 descargas, 0 likes) y creado pocos minutos antes de la ultima actualizacion segun los metadatos; no hay evidencia externa de estabilidad en despliegues reales.
- La model card no documenta longitud de contexto, latencia, ni rendimiento con formatos de peso diferentes a PEFT + bitsandbytes.
- Precaución operativa: el esquema de salida exige JSON estricto; sin validacion sintactica en el cliente, cualquier desviacion rompe el parser del planificador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Srivamshi/qwen3-vl-8b-spatial-slam-lora
- Modelo hermano de 4B: https://huggingface.co/Srivamshi/qwen3-vl-4b-spatial-slam-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset TUM RGB-D (utilizado en entrenamiento y evaluacion): https://rgbd-dataset.cs.washington.edu/ y https://vision.in.tum.de/data/datasets/rgbd-dataset
- Paper de YOLO-World (detector usado en el pipeline de mapeo): https://arxiv.org/abs/2401.17270
- OpenCLIP (embeddings visuales del pipeline): https://github.com/mlfoundations/open_clip
- PEFT (libreria de adaptadores LoRA): https://github.com/huggingface/peft
