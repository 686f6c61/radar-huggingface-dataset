# plantwaterer/duilesc

## Resumen

duilesc es un modelo de decisión multimodal (texto e imagen) obtenido por ajuste fino supervisado de thinkingmachines/Inkling-2-Mini, un modelo MoE de 26,39 mil millones de parámetros totales y 5,4 mil millones activos. Lo desarrolla el usuario plantwaterer y se publica bajo licencia Apache-2.0. Su particularidad es que no genera texto de forma autorregresiva: en una única pasada hacia delante produce una distribución sobre hasta 255 opciones de respuesta, lo que lo convierte en un clasificador de alternativas de propósito general en lugar de un modelo conversacional al uso.

El modelo cubre tres modos de tarea declarados por el autor (choice, noul y score) tanto en texto como en visión, e incorpora una torre de visión nativa de 23 capas que evita depender de un OCR externo. Está pensado para evaluaciones de tipo Decision Index, es decir, preguntas de opción múltiple, decisiones binarias o de selección dispersa y puntuaciones sobre candidatos, con un límite de 255 opciones por pregunta y una longitud máxima de 16.384 tokens.

Su relevancia actual es acotada pero específica: ofrece una arquitectura de lectura lineal calibrada (readout de 255 vías en fp32) sobre un backbone MoE con atención de sesgo de posición relativa de memoria lineal, lo que permite resolver muchas preguntas sobre un mismo contexto compartido mediante ramificación de caché. No es un modelo para generación abierta ni para diálogo libre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (Inkling2LoopForConditionalGeneration), 24 capas físicas con loop_num_passes=3 (48 capas efectivas), 128 expertos MoE (top-8 activos), torre de visión nativa de 23 capas |
| Parámetros totales | 26.386.415.616 (26,39 B) |
| Parámetros activos | 5,4 B |
| Longitud de contexto | max_len = 16.384 tokens |
| Tipos de cuantización | Pesos publicados en bf16 sin pérdida; el autor indica que transformers descuantiza los expertos cuantizados del modelo base a bf16 en VRAM al cargar; no se detallan otros formatos |
| Idiomas soportados | No disponible (la model card menciona datos multilingües de decisión y recuperación en 14 idiomas, pero no enumera idiomas concretos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (13 shards bf16, model-00001-of-00013.safetensors a model-00013-of-00013.safetensors, 52,85 GB) más readout.safetensors en fp32 |

## Arquitectura y entrenamiento

El backbone es un transformer con mezcla de expertos (MoE) de 128 expertos y activación top-8, organizado en 24 capas físicas que se ejecutan tres veces (loop_num_passes=3) para dar 48 capas efectivas. La torre de visión es nativa, de 23 capas, con patch_size=20, hasta 1.638.400 píxeles de entrada y un máximo de 1.462 tokens de imagen. La cabeza de decisión es una lectura lineal de 255 vías en fp32 (peso [255, 2304] y sesgo [255]) inicializada desde lm_head/2.5, sobre códigos de respuesta de un solo token estables en frontera ((A)..(HM)). El motor propio (braid_inkling_engine.py) implementa atención con sesgo de posición relativa en mosaico de memoria O(N) exacta, despacho MoE con grouped_mm de CUDA y una DynamicCache con prefijo compartido KV+Conv que codifica una vez el contexto y las imágenes cuando hay varias preguntas con prefijo común de al menos 1.024 tokens, ramificando después por pregunta.

El entrenamiento parte de thinkingmachines/Inkling-2-Mini (revisión c9d028302cd0f035fdf8e7e91f089a4ce94d2195) y consiste en la media uniforme en FP32 de tres ejecuciones independientes full-BF16 con FSDP2, misma receta y semillas 501, 502 y 503, de 3.000 pasos de optimizador cada una (global_bs = 128, 1.152.000 pasadas de ejemplo combinadas, aproximadamente 558 M tokens primarios y 641 M tokens procesados contando las pasadas de consistencia de permutación). Los hiperparámetros son idénticos en las tres semillas: lr_llm = 7e-6, lr_vit = 2.5e-6 con vit_unfreeze_last = 8 y merger de visión entrenable, lr_head = 4e-4, l2_anchor = 1.5e-4 respecto a los pesos base, permutación aleatoria de opciones, perm_kl_weight = 0.15 con perm_kl_prob = 0.20, vision_ratio = 0.25, max_tokens = 3.072, init_from_lm_head = true con init_temp = 2.5 y balance_head_norms = true. Solo hay autodestilación: los objetivos suaves (45.915 filas de texto) los generó exclusivamente Inkling-2-Mini mediante autodestilación System-2 CoT y autodestilación no sesgada de 4 permutaciones; las 284.410 filas de visión usan únicamente etiquetas gold. Los datos de entrenamiento son 894.500 filas de texto y 284.410 de visión, con 8.263 y 3.022 filas de calibración reservadas respectivamente, procedentes de fuentes permisivas y share-alike, con exclusión de material NC, GPL/AGPL, solo investigación, Winoground y Hateful Memes (30.523 filas descartadas por licencia) y deduplicación contra las suites públicas de evaluación. La temperatura de calibración global T = 1.0450 se incorpora directamente en readout.safetensors, lo que reduce la NLL en retención de 0,4902 a 0,4899 sobre 11.285 filas y da un ECE global de 0,0089 (0,0129 en texto, 0,0119 en visión).

## Capacidades

- Decisión sobre opciones múltiples en texto: modo choice con hasta 255 opciones por pregunta, en una sola pasada sin decodificación autorregresiva.
- Decisión binaria o dispersa: modo noul para preguntas de sí/no o de selección escasa.
- Puntuación de candidatos: modo score para ordenar o valorar alternativas.
- Decisión sobre imagen: modos choice, noul y score con torre de visión nativa de 23 capas y sin OCR externo.
- Multilingüe: los datos de entrenamiento incluyen decisión y recuperación en 14 idiomas, aunque la model card no detalla cuáles.
- Procesamiento multiimagen: 41.017 filas de entrenamiento con varias imágenes por ejemplo.
- Preguntas múltiples sobre contexto compartido: la DynamicCache con prefijo compartido permite codificar una vez contexto e imágenes y ramificar por pregunta cuando el prefijo común es de al menos 1.024 tokens.
- Calibración de probabilidades: readout calibrado con temperatura global, con ECE bajo en texto y visión.
- No soporta generación de texto libre, tool calling, razonamiento multi-paso autorregresivo ni modo thinking; la model card declara explícitamente ausencia de decodificación autorregresiva.

## Casos de uso

- Evaluación automática de exámenes tipo test: el modelo recibe el enunciado y hasta 255 opciones y devuelve la distribución sobre ellas en una pasada, lo que permite corregir baterías grandes de preguntas con contexto de hasta 16.384 tokens.
- Moderación y clasificación de contenido visual: con la torre de visión nativa y el modo choice puede asignar una imagen a una de varias categorías predefinidas sin pipeline OCR separado.
- Enrutamiento de tickets de soporte: dado un mensaje de usuario y un conjunto de colas o departamentos como opciones, el modo choice devuelve la probabilidad de cada destino, aprovechando la calibración para fijar umbrales de derivación.
- Preguntas múltiples sobre un mismo documento o imagen: la ramificación de caché con prefijo compartido permite lanzar decenas de preguntas sobre el mismo contexto pagando la codificación una sola vez, útil en auditoría documental o revisión de contratos.
- Puntuación de relevancia en recuperación multilingüe: el modo score permite ordenar pasajes candidatos frente a una consulta, con datos de entrenamiento específicos de recuperación en 14 idiomas.
- Selección binaria de candidatos en pipelines de datos: el modo noul sirve para filtrar pares pregunta-respuesta o imagen-etiqueta antes de un entrenamiento posterior, con la ventaja de ser una única pasada por ejemplo.
- Comparación de alternativas en herramientas de decisión: dado un conjunto de propuestas y criterios en el contexto, el modelo puntúa cada propuesta, lo que encaja en asistentes de comparación de productos o de priorización de tareas.

## Benchmarks y rendimiento

La model card no incluye una tabla de resultados por benchmark (MMLU, HumanEval, GSM8K u otros). Lo que sí publica son las dos ejecuciones oficiales completas del Decision Index 0.3 en runs/duilesc-text-0.3/ y runs/duilesc-vision-0.3/, junto con métricas de calibración en retención: NLL de 0,4899 sobre 11.285 filas y ECE global de 0,0089 (0,0129 texto, 0,0119 visión). No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que los pesos bf16 sin pérdida usan aproximadamente 52,4 GB de VRAM en tiempo de ejecución, el mismo orden que la carga cuantizada del modelo base.
- GPU recomendadas: el autor menciona una RTX PRO 6000 con tiempos de carga de unos 31 segundos; por capacidad de memoria, encajan GPU de 80 GB (A100, H100) y la propia RTX PRO 6000 de 96 GB. No se documentan pruebas en GPU de 24 GB o 48 GB.
- Cabe en GPU de consumo: no hay datos que lo confirmen; con 52,4 GB de VRAM en bf16 no cabe en tarjetas de 24 GB ni de 32 GB sin cuantización adicional, y la model card no documenta dicha cuantización para este modelo.
- Opciones de despliegue: el repositorio incluye un motor propio (braid_inkling_engine.py) con entorno fijado (pyproject.toml, uv.lock, install.sh, selfcheck.py) y carga mediante transformers; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se documenta el tiempo de carga (~31 s en RTX PRO 6000) y la optimización de despacho MoE con grouped_mm, sin cifras de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duilesc | 26,39 B totales / 5,4 B activos | 16.384 tokens | Decisión multimodal (texto e imagen), sin generación autorregresiva | Apache-2.0 | Hugging Face, 20 descargas |
| thinkingmachines/Inkling-2-Mini | 26,39 B totales / 5,4 B activos (según el autor) | No disponible | Modelo base multimodal generativo | Apache-2.0 | Hugging Face |
| Alternativas de clasificación multimodal de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- No genera texto libre: la model card declara explícitamente ausencia de decodificación autorregresiva, así que no sirve para diálogo, redacción ni razonamiento en cadena.
- Límite estricto de 255 opciones por pregunta y de 16.384 tokens de contexto; las entradas que excedan esos límites no están cubiertas.
- Límite de 1.638.400 píxeles por imagen y 1.462 tokens de imagen; imágenes de mayor resolución requieren preprocesado externo.
- Riesgo de alucinación no evaluado: al ser un clasificador sobre opciones, el modo de fallo es la asignación errónea de probabilidad, agravada si las opciones no cubren la respuesta correcta.
- Sesgos: no se documenta ninguna evaluación de sesgos demográficos, culturales o lingüísticos; los datos provienen de fuentes abiertas con licencias permisivas, lo que puede introducir sesgos de cobertura.
- Cobertura idiomática incierta: aunque se citan 14 idiomas en los datos, no se enumeran ni se aportan métricas por idioma.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento se publican bajo CC BY-SA 4.0, lo que conviene revisar si se redistribuyen derivados del conjunto de datos.
- Dependencia de un motor propio: el despliegue está ligado a braid_inkling_engine.py y a un entorno fijado, sin soporte documentado en servidores de inferencia estándar.
- Madurez baja: 20 descargas y ninguna valoración en el momento de la consulta, con fecha de creación muy reciente; no hay evidencia de uso en producción.
- La calibración se validó sobre conjuntos de retención propios, no sobre benchmarks externos independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plantwaterer/duilesc
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/plantwaterer/duilesc-data
- Código de entrenamiento, datos, calibración y serving: https://github.com/plantwaterability/duilesc
- Decision Index: https://github.com/apolinario/decision-index
