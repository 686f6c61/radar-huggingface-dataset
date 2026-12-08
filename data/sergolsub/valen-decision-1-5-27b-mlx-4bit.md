# sergolsub/valen-decision-1.5-27B-MLX-4bit

## Resumen
Valen-Decision-1.5-27B es un modelo de lenguaje de 27.000 millones de parametros (26.085.330.160 reales) desarrollado por Valen-Team, especializado en tareas de decision estructurada sobre texto e imagen: clasificacion booleana, eleccion entre categorias, puntuacion ordinal y localizacion de objetos (grounding con cajas delimitadoras). Esta ficha cubre la conversion a 4 bits en formato MLX publicada por sergolsub, pensada para ejecucion en Apple Silicon mediante `mlx_lm`.

La relevancia de esta version concreta reside en que reduce el peso en disco de 28,15 GB (8 bits) a 15,34 GB (4 bits) manteniendo practicamente intacta la calidad medida por el autor de la conversion: la precision pasa de 88,9% a 87,8% y la perplejidad de calibracion de 1,798 a 1,806, con una divergencia KL media de 8,55e-03 nats respecto a la version de 8 bits. La latencia mediana de decision se mantiene en torno a 2,16 segundos en un Mac mini M4 Pro de 48 GB.

El modelo base emplea la arquitectura `qwen3_5` segun los metadatos de Hugging Face y anade cabezas de decision especificas (archivos `heads.safetensors` y `decision_config.json`) que permiten invocar tareas tipadas directamente desde Python. La licencia es Apache 2.0, heredada de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia `qwen3_5` (segun tags de Hugging Face) con cabezas de decision adicionales |
| Parametros totales | 26.085.330.160 (26,09 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afina (MLX), derivada por dequantizacion y recuantizacion desde la version 8 bits; existe tambien una version 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de los pesos originales; prevalece el LICENSE del repositorio upstream en caso de conflicto) |
| Formato de pesos | safetensors en layout MLX (11 shards), mas `heads.safetensors` para las cabezas de decision |
| Tamano en disco | 15,34 GB |
| Memoria pico en carga | 16,09 GB (medido en Mac mini M4 Pro 48 GB) |
| Tiempo de carga | 2,2 s |

## Arquitectura y entrenamiento
La model card de esta conversion no documenta el proceso de entrenamiento del modelo base. Los metadatos indican que se trata de un transformer de la familia `qwen3_5` con 26.085 millones de parametros y que el autor upstream (Valen-Team) anade un modo de decision con cabezas dedicadas: el repositorio incluye `decision_config.json`, `joint_config.json` y scripts de inferencia (`d3_mlx.py`, `valen_mlx.py`) que exponen una interfaz `decide()` con cuatro tipos de tarea: `noul` (booleana), `choice` (seleccion entre criterios), `score` (puntuacion ordinal sobre una lista de criterios) y `box` (localizacion de objetos con caja delimitadora, evaluada mediante IoU).

La conversion a 4 bits no implica reentrenamiento ni cambios de arquitectura: se parte de la version 8 bits del mismo autor, se dequantiza y se recuantiza en modo afina de 4 bits con el mismo tamano de grupo. El autor reporta que la auditoria KL a nivel de peso por tensor no se ejecuto para este repositorio, aunque proporciona el script `kl_weight_audit.py` para reproducirla. La evaluacion de calidad se realizo sobre el mismo conjunto que la version de 8 bits y el original bf16.

## Capacidades
- Decision booleana (`noul`): responder si/no a una pregunta sobre un texto de entrada, con instrucciones en lenguaje natural.
- Clasificacion por eleccion (`choice`): asignar la entrada a una de varias categorias definidas con criterios y descripciones.
- Puntuacion ordinal (`score`): valorar la entrada sobre una escala de criterios ordenados (por ejemplo, gravedad cosmetico/ molesto/ bloqueante).
- Grounding visual (`box`): localizar objetos en una imagen devolviendo cajas delimitadoras; el autor reporta IoU medio de 0,8175 y 4/4 aciertos con IoU >= 0,5.
- Procesamiento de texto con contexto conversacional (la plantilla de chat esta incluida en `chat_template.jinja`).
- Interfaz programatica directa en Python mediante la clase `Valen` y el metodo `decide()`, con una llamada independiente por tipo de tarea.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, agentes ni modo thinking.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Triaje de tickets de soporte: clasificar cada incidencia en equipos (facturacion, envio, tecnico) usando la tarea `choice` con criterios descriptivos; la latencia de 2,16 s por decision permite procesar colas en lote sobre un Mac mini.
- Deteccion de intencion de reembolso: aplicar la tarea `noul` con la pregunta "Does the customer want a refund?" sobre el cuerpo del ticket para enrutar automaticamente a facturacion.
- Priorizacion de incidencias: usar la tarea `score` con una escala ordinal (cosmetico, molesto, bloqueante) para ordenar la cola de trabajo de un equipo de operaciones.
- Grounding en imagenes para inspeccion: localizar carteles, senales u objetos concretos en fotografias con la tarea `box`, util en moderacion de contenido o inventario visual.
- Enrutado en pipelines de datos: insertar el modelo como clasificador de calidad o categoria en un ETL, aprovechando que el peso de 15,34 GB cabe en un portatil Apple Silicon de 48 GB y no requiere GPU dedicada.
- Prototipado local sin nube: desarrollar y validar logica de decision en un Mac antes de desplegar la version bf16 o 8 bits en servidor, gracias a la paridad de calidad medida (KL media 8,55e-03 frente a 8 bits).
- Evaluacion de conformidad: comprobar si un texto cumple una politica mediante preguntas booleanas encadenadas, con una llamada por criterio.

## Benchmarks y rendimiento
Resultados reportados por el autor de la conversion sobre su propio conjunto de evaluacion (Mac mini M4 Pro 48 GB, MLX 4 bits):

| Metrica | Original bf16 | 8 bits | 4 bits |
|---|---|---|---|
| Precision | no medida | 88,9% | 87,8% |
| noul | no medida | 92,5% | 92,5% |
| choice | no medida | 88,0% | 88,0% |
| score | no medida | 84,0% | 80,0% |
| Perplejidad de calibracion | no medida | 1,798 | 1,806 |
| Tamano en disco | no medido | 28,15 GB | 15,34 GB |
| Latencia mediana | no medida | 2174 ms | 2160 ms |

Divergencia KL de las probabilidades de decision (8 bits como referencia):

| Par | Filas | Media | p95 | Maximo |
|---|---|---|---|---|
| 8 bits → 4 bits | 100 | 8,55e-03 | 4,65e-02 | 7,11e-02 |

Grounding (cabeza de cajas): IoU medio 0,8175 en 4 bits frente a 0,8314 del original torch bf16, con IoU minimo de 0,9165 respecto a torch. Rendimiento sostenido: 0,61 decisiones cortas por segundo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 16,09 GB de memoria pico residente medida en carga; en la practica conviene disponer de al menos 20-24 GB libres para margen.
- Cabe en Apple Silicon con 32 GB o mas; el autor lo midio en un Mac mini M4 Pro de 48 GB. No es ejecutable en GPUs CUDA con esta conversion (formato MLX).
- GPUs recomendadas: exclusivamente Apple Silicon (series M1/M2/M3/M4). Para CUDA habria que usar los pesos originales bf16 o recurrir a otra cuantizacion.
- Despliegue: `mlx_lm` y el cargador propio incluido en el repositorio (`valen_mlx.py`, `d3_mlx.py`). No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Throughput medido: 0,61 decisiones cortas por segundo en modo sostenido; latencia mediana de 2160 ms por decision; carga del modelo en 2,2 s.
- Almacenamiento: 15,34 GB de pesos mas el overhead del repositorio (15,4 GB totales).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| sergolsub/valen-decision-1.5-27B-MLX-4bit | 26,09 B | no disponible | MLX 4 bits | Apache 2.0 | 15,34 GB, 87,8% precision, 2160 ms |
| sergolsub/valen-decision-1.5-27B-MLX-8bit | 26,09 B | no disponible | MLX 8 bits | Apache 2.0 | 28,15 GB, 88,9% precision, 2174 ms |
| Valen-Team/Valen-Decision-1.5-27B (original) | 26,09 B | no disponible | bf16 (torch) | Apache 2.0 | Referencia de calidad; IoU 0,8314; sin metricas de decision publicadas |

No se dispone de informacion sobre otros modelos de decision comparables en la informacion proporcionada.

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de robustez; no es posible valorar sesgos sistematicos.
- Riesgo de alucinacion no cuantificado: el modelo esta orientado a tareas de decision cerrada, pero las tareas `score` y `choice` con criterios ambiguos pueden producir salidas inconsistentes.
- La tarea `score` es la mas degradada por la cuantizacion a 4 bits (80,0% frente a 84,0% en 8 bits); si esa tarea es critica, conviene usar la version 8 bits.
- El autor no registro las probabilidades del modelo original bf16, por lo que no existe una medida directa de KL original → 4 bits; la referencia es la version 8 bits.
- No se ejecuto auditoria KL a nivel de peso por tensor en este repositorio.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible; no asumir capacidades multilingues sin validacion.
- Restriccion de plataforma: el formato MLX solo funciona en Apple Silicon; no es desplegable en infraestructura CUDA sin reconvertir los pesos.
- Licencia Apache 2.0 permite uso comercial, pero prevalece el LICENSE del repositorio upstream en caso de conflicto; conviene revisarlo antes de produccion.
- Modelo con 43 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado, sin reportes independientes de calidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/sergolsub/valen-decision-1.5-27B-MLX-4bit
- Modelo base: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Version 8 bits del mismo autor: https://huggingface.co/sergolsub/valen-decision-1.5-27B-MLX-8bit
