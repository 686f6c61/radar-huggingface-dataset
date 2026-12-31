# Neogenea/lightonocr3-1b-pitie-lora

## Resumen

Neogenea/lightonocr3-1b-pitie-lora es un adaptador LoRA (rank 32, alpha 64) entrenado sobre el modelo base lightonai/LightOnOCR-3-1B, un modelo de imagen-a-texto de 1.000 millones de parámetros desarrollado por LightOn. Lo publica el usuario Neogenea para una tarea muy concreta: transcribir una fila de los registros de defunción del hospital de la Pitié de París (1809-1847) y devolver sus 16 campos en francés, un campo por línea con el formato `Label : value`.

El adaptador resuelve un problema de digitalización de archivos históricos: la lectura automatizada (HTR/OCR) de registros manuscritos tabulares en francés antiguo, donde la escritura de los secretarios es uniforme pero densa. El modelo está pensado para recibir una única fila recortada y apilada en escala de grises (generada por `code/cards.py`), no la página completa, y opcionalmente la lectura de la fila anterior, ya que los secretarios escribían «id.» para indicar «lo mismo que arriba» y el modelo expande el valor.

El modelo es relevante ahora porque demuestra que un LoRA de bajo coste (0,2 GB de repositorio, entrenado en una sola GPU) sobre un modelo de visión-lenguaje de 1B puede alcanzar el 86-94 % de campos exactos en registros manuscritos reales, abriendo la puerta a la indexación masiva de archivos genealógicos. El adaptador se publica bajo licencia MIT, mientras que el modelo base se distribuye bajo Apache 2.0 por LightOn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo visión-lenguaje LightOnOcrForConditionalGeneration (LightOnOCR-3-1B) |
| Parametros totales | No disponible (el adaptador LoRA por sí solo no se detalla; el modelo base tiene ~1.000 millones de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se usa sobre el modelo base en bfloat16; sin cuantización indicada) |
| Idiomas soportados | Francés (fr) |
| Licencia | MIT (adaptador y código del repositorio); modelo base bajo Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); librería `peft` |
| Revision del modelo base | 23d544085c886bbdace647bcfab91203299417e2 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base LightOnOCR-3-1B es un modelo de visión-lenguaje de tipo transformer que procesa una imagen junto con un prompt en formato chat y genera texto. El adaptador LoRA se aplica sobre los pesos del modelo base sin modificarlo, con rango 32 y alpha 64. La entrada esperada es una fila de tabla recortada y apilada en escala de grises, y el prompt es vacío o contiene la lectura de la fila anterior, de modo que el modelo resuelva las referencias «id.» (lo mismo que arriba).

El entrenamiento se realizó en una única GPU con AdamW, batches de 8 y cuatro etapas secuenciales encadenadas (cada una parte de la anterior, con aprendizaje decreciente de 0,0002 a 0,0001). La fila anterior se omite del prompt el 30 % de las veces. Los datos son filas de los registros 1 a 31, con repeticiones para las tablas rayadas; el número de filas por época oscila entre 7.962 y 14.274. El adaptador se evaluó sobre divisiones de validación y test (`test_stillborn`, `test_ruled_1`, `test_ruled_2`, `test_blank`).

## Capacidades

- Transcripción de filas de registros manuscritos tabulares en francés a 16 campos estructurados (`Label : value` por línea).
- Resolución de referencias «id.» mediante el contexto de la fila anterior.
- Procesamiento de imagen en escala de grises (fila recortada y apilada).
- Generación determinista (`do_sample=False`) apta para pipelines de digitalización.
- Integración con el procesador y el modelo de LightOn (`LightOnOcrProcessor`, `LightOnOcrForConditionalGeneration`).
- Fusión del LoRA en el modelo base para despliegue con vLLM (`code/merge.py`).
- Lectura secuencial de registros completos con normalización de fechas (`code/transcribe.py`, `code/dates.py`).
- No se indican capacidades de tool calling, agentes, visión general o multi-step reasoning fuera del dominio de transcripción de tablas.

## Casos de uso

- Digitalización masiva de archivos históricos: el modelo transcribe filas de registros del hospital de la Pitié (1809-1847) con un 86-94 % de campos exactos, permitiendo indexar miles de registros sin transcripción humana integral.
- Investigación genealógica: útiles para proyectos que buscan ascendientes mediante la indexación de registros civiles y hospitalarios; el modelo devuelve los 16 campos etiquetados listos para importar en una base de datos.
- Alimentación de bases de datos públicas: el pipeline con `merge.py` + vLLM + `transcribe.py` + `dates.py` permite procesar registros completos en orden y dejar las fechas consistentes con la secuencia del libro.
- Reconstrucción de series demográficas: los campos extraídos (fechas, edades, causas, parroquias) permiten estudios estadísticos de mortalidad por periodos y barrios de París.
- Validación asistida: al detectar campos débiles (direcciones, lugares de nacimiento, apellidos) el modelo sirve como primer paso para que un paleógrafo revise solo las filas marcadas como inseguras.
- Prototipado de HTR sobre tablas manuscritas: el LoRA demuestra el rendimiento alcanzable con 0,2 GB de pesos sobre un modelo de 1B, útil para equipos que quieran replicar la técnica en otros registros tabulares.

## Benchmarks y rendimiento

Resultados del adaptador sobre filas nunca vistas (cada fila leída con la lectura de la fila superior), con `evaluation/m4_scores.log` como detalle campo a campo. «Campos exactamente correctos» ignora acentos, mayúsculas y puntuación; las fechas y números se ajustan primero por el orden del registro.

| Split | Campos exactamente correctos | Caracteres erróneos |
|---|---|---|
| validation | 86,3 % | 7,0 % |
| test | 88,7 % | 5,8 % |
| test_ruled_1 | 93,4 % | 1,7 % |
| test_ruled_2 | 93,9 % | 2,1 % |
| test_blank | 99,5 % | - |
| test_stillborn | 97,6 % | 0,9 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia sobre el modelo base de 1B en bfloat16: requiere una GPU con al menos 8-12 GB de VRAM (estimación basada en el tamaño del modelo base; no confirmada en la información proporcionada).
- El adaptador LoRA añade 0,2 GB de pesos en disco, una vez fusionado el modelo base.
- GPU recomendadas: cualquier GPU con soporte bfloat16; los autores del código usan `device_map="cuda"` (no se especifica el modelo de GPU).
- Cabe en GPU de consumo: al ser un modelo de 1B en bfloat16, es razonablemente desplegable en GPUs de 12 GB o superiores; no se confirma en la información disponible.
- Opciones de despliegue: transformers + peft (código de ejemplo en la model card); vLLM tras fusionar el LoRA con `code/merge.py`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (la generación usa `max_new_tokens=360` y `do_sample=False` en el ejemplo).

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros modelos HTR/OCR en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Neogenea/lightonocr3-1b-pitie-lora | ~1B (base) + LoRA | No disponible | MIT (adaptador) / Apache 2.0 (base) | Hugging Face | HTR de registros de hospital franceses 1809-1847 |
| lightonai/LightOnOCR-3-1B | ~1B | No disponible | Apache 2.0 | Hugging Face | Modelo base de LightOn para imagen-a-texto |
| Otros modelos HTR/OCR | No disponible | No disponible | No disponible | No disponible | No se dispone de comparación |

## Limitaciones y advertencias

- Solo válido para los registros tabulares (números 1 a 31, hasta 1847). Los formularios impresos usados a partir de 1848 no se entrenaron y no están cubiertos.
- Campos más débiles: direcciones, lugares de nacimiento y apellidos; conviene cotejarlos con la imagen original antes de darlos por buenos.
- Etiquetas de `test_ruled_1`, `test_ruled_2` y `test_stillborn` leídas por un asistente de IA y no por un paleógrafo; esas divisiones son pequeñas.
- Parte de las etiquetas (1.090 filas) procede de la lectura de un asistente de IA, no de voluntarios humanos.
- La selección del modelo se hizo sobre `validation`; las divisiones de test se revisaron entre versiones y se encontró un error en el paso de fechas.
- Los datos de entrenamiento, los escaneos y las lecturas fila a fila no están publicados.
- Los escaneos pertenecen a los Archives de l'AP-HP (serie 3 Q 2), cuyos términos permiten reutilización «à des fins personnelles et non commerciales» citando fuente y referencia; la licencia MIT no cubre los escaneos. Verificar las condiciones de la AP-HP antes de usarlos.
- Riesgo de alucinación en campos poco visibles o con partes omitidas; el modelo puede inferir valores por contexto de la fila superior.
- Modelo especializado en francés; no se indica soporte multilingüe fuera del dominio de los registros.

## Enlaces

- Hugging Face: https://huggingface.co/Neogenea/lightonocr3-1b-pitie-lora
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-1B
- Repositorio de etiquetas de voluntarios (ICA-APHP): https://github.com/sidam31/ICA-APHP
- Archivo de escaneos: Archives de l'AP-HP (serie 3 Q 2), condiciones de reutilización en su sitio web
- Neogenea (sitio): https://neogenea.fr/
- Búsqueda Neogenea: https://neogenea.fr/search.html
- Artículo de RF Genealogie: https://www.rfgenealogie.com/infos/neogenea-une-indexation-innovante-des-fiches-matricules-militaires
