# Wolkyen/Pluto-Decide-Safetensors

## Resumen

Pluto Decide es un modelo de clasificación y decisión de texto desarrollado por Wolkyen, afinado a partir de LiquidAI/LFM3-1.7B. Su propósito es resolver tareas de elección estructurada entre 2 y 5 opciones, decisiones booleanas y puntuaciones ordinales, devolviendo una única letra de respuesta (A–E) o una distribución de probabilidad calibrada sobre las opciones activas. Se distribuye como un checkpoint completo en BF16 Safetensors (1.728.801.536 parámetros) con la plantilla ChatML, el system prompt de decisión y una configuración de decisión embebida.

El modelo implementa el protocolo pplx-decider: acepta prompts estructurados con campos State, Question y Options (A–E) y permite tres tipos de tarea: choice (2 a 5 opciones), noul (probabilidad booleana) y score (2 a 5 niveles ordenados). La lectura se realiza en una sola pasada forward, leyendo los logits del siguiente token sobre los códigos de opción activos, con una temperatura de calibración de 2,27 y códigos de respuesta mapeados a los token IDs 41–45.

Su relevancia actual radica en que ofrece un clasificador determinista y de baja latencia (hasta ~240 tok/s de generación en una RTX 3060 con cuantización Q4_0) que cabe en GPUs de consumo, con una precisión global reportada del 87,65 % en 2–5 opciones y una invariancia al orden de opciones del 94,80 %. Está pensado para integrarse como componente de decisión en pipelines de agentes y sistemas de enrutamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (transformer, custom_code) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q4_K_M, Q4_0, NVFP4, IQ3_M, IQ3_XS, Flash_IQ3_XS, Flash_IQ2_XS, Flash_IQ1_M |
| Idiomas soportados | en |
| Licencia | lfm1.0 (licencia "other" en la model card) |
| Formato de pesos | safetensors (BF16); GGUF en repositorios complementarios |

## Arquitectura y entrenamiento

El modelo se basa en LFM3-1.7B de LiquidAI, un transformer causal de 1,7 mil millones de parámetros, y se ha afinado (finetune) para la tarea de decisión y clasificación. El checkpoint se publica como Lfm3ForCausalLM con código personalizado (custom_code), lo que implica que requiere confiar en implementaciones remotas al cargarlo con transformers. Incluye una plantilla ChatML embebida (chat_template.jinja) con enable_thinking=False por defecto y etiquetas think desactivadas, además de un system prompt de decisión y una configuración de decisión (decision_config.json) que fija los códigos de respuesta A–E en los token IDs 41–45 y una temperatura de lectura calibrada de 2,27.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el mecanismo de lectura en una sola pasada: en lugar de generar texto libre, el modelo lee las probabilidades calibradas directamente de los logits del siguiente token sobre los códigos de opción activos, lo que permite obtener una decisión determinista con max_new_tokens=1 y do_sample=False, o bien una distribución de probabilidad sobre las opciones.

## Capacidades

- Clasificación y decisión estructurada entre 2 y 5 opciones (tarea choice), con códigos de respuesta A–E.
- Decisión booleana con probabilidad calibrada (tarea noul).
- Puntuación ordinal en 2 a 5 niveles ordenados (tarea score).
- Lectura de probabilidades calibradas en una sola pasada forward sobre los logits de los códigos de opción.
- Generación determinista de una única letra de respuesta (max_new_tokens=1, do_sample=False).
- Cumplimiento de formato del vocabulario completo del 100,00 % en modo greedy sin enmascaramiento de logits.
- Invariancia al orden de las opciones (simetría) del 94,80 %.
- Soporte de prompts estructurados estilo pplx-decider con campos State, Question y Options.
- Capacidades multilingües: únicamente inglés (en).
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso más allá de la decisión de una sola pasada.

## Casos de uso

- Enrutamiento de consultas en pipelines de agentes: el modelo recibe un estado, una pregunta y un conjunto de 2 a 5 rutas posibles, y devuelve la letra de la ruta elegida en una sola pasada, lo que permite integrarlo como nodo de decisión de baja latencia.
- Clasificación de temas y categorías: con la tarea choice sobre etiquetas predefinidas, puede asignar un texto a una de hasta cinco categorías, como se evalúa en el benchmark de clasificación de temas (dbpedia_14) con un 95–100 % de acierto en las variantes cuantizadas.
- Respuesta a preguntas de opción múltiple: dado un enunciado y opciones A–E, selecciona la respuesta correcta, útil en sistemas de evaluación automática o tutoría.
- Filtrado y moderación binaria: mediante la tarea noul, obtiene una probabilidad calibrada de que un contenido cumpla o no un criterio, con desviación media absoluta de 0,0069 respecto a 0,50 en empates a dos opciones.
- Puntuación de calidad ordinal: con la tarea score, asigna un nivel ordenado (por ejemplo, de 1 a 5) a reseñas, respuestas o resultados, aprovechando la calibración de probabilidades.
- Componente de decisión en sistemas de recomendación o selección: elige entre un conjunto acotado de candidatos (productos, acciones, respuestas) en una sola pasada, sin generación de texto libre.
- Despliegue en entornos con recursos limitados: las variantes Flash GGUF (0,49–0,76 GB) permiten ejecutar el modelo en GPUs de consumo con ~0,9–1,1 GB de VRAM, adecuado para clasificación en el borde o en servicios de bajo coste.

## Benchmarks y rendimiento

Evaluación de decisión en BF16 Safetensors (2–5 opciones):

| Métrica | Resultado medido |
|---|---|
| Precisión global 2–5 opciones | 87,65 % |
| Invariancia al orden de opciones (simetría) | 94,80 % |
| Desviación media absoluta en empate a 2 opciones (\|P(A) − 0,50\|) | 0,0069 (máx. 0,0412) |
| Cumplimiento de formato del vocabulario completo (greedy, sin enmascaramiento) | 100,00 % |

Benchmark multi-tema de 120 preguntas (seed=42, equilibrado por posición A–E; 3 temas × 4 recuentos de opciones × 10 preguntas; datasets tau/commonsense_qa validation, allenai/ai2_arc ARC-Challenge test y fancyzhx/dbpedia_14 test). Velocidades medidas en NVIDIA GeForce RTX 3060 (12 GB VRAM) con llama-bench:

| Variante | Global (120) | Commonsense (40) | Science QA (40) | Clasificación de temas (40) | 2/3/4/5 opciones (%) | pp512 (tok/s) | tg128 (tok/s) |
|---|---|---|---|---|---|---|---|
| BF16 Safetensors | 85,00 % | 80,00 % | 80,00 % | 95,00 % | 80,0/86,7/83,3/90,0 | — | — |
| BF16 GGUF | 83,33 % | 75,00 % | 80,00 % | 95,00 % | 76,7/86,7/83,3/86,7 | 5858,30 | 89,49 |
| F16 GGUF | 82,50 % | 75,00 % | 80,00 % | 92,50 % | 73,3/86,7/83,3/86,7 | 8159,21 | 90,06 |
| Q8_0 GGUF | 87,50 % | 77,50 % | 85,00 % | 100,00 % | 93,3/90,0/80,0/86,7 | 9070,97 | 153,96 |
| Q4_K_M GGUF | 87,50 % | 77,50 % | 85,00 % | 100,00 % | 93,3/93,3/80,0/83,3 | 8271,76 | 222,59 |
| Q4_0 GGUF | 87,50 % | 80,00 % | 82,50 % | 100,00 % | 96,7/90,0/80,0/83,3 | 8518,36 | 241,67 |
| NVFP4 GGUF | 80,00 % | 75,00 % | 72,50 % | 92,50 % | 73,3/83,3/80,0/83,3 | 6425,91 | 157,81 |
| IQ3_M GGUF | 87,50 % | 85,00 % | 77,50 % | 100,00 % | 93,3/93,3/86,7/76,7 | 7959,34 | 202,70 |
| IQ3_XS GGUF | 89,17 % | 87,50 % | 80,00 % | 100,00 % | 96,7/93,3/86,7/80,0 | 8093,95 | 204,35 |
| Flash_IQ3_XS GGUF | 87,50 % | 87,50 % | 75,00 % | 100,00 % | 96,7/93,3/86,7/73,3 | 8181,23 | 212,72 |
| Flash_IQ2_XS GGUF | 76,67 % | 67,50 % | 62,50 % | 100,00 % | 83,3/76,7/83,3/63,3 | 6961,58 | 200,67 |
| Flash_IQ1_M GGUF | 59,17 % | 55,00 % | 37,50 % | 85,00 % | 66,7/66,7/56,7/46,7 | 6902,32 | 237,75 |

## Requisitos de hardware

- VRAM mínima para BF16 Safetensors: ~4,0 GB (archivo de 3,22 GiB / 3,46 GB más ~0,5 GB de caché KV y buffers de runtime).
- VRAM mínima para GGUF BF16/F16/NVFP4/Q8_0–IQ3_XS: ~1,2 GB – ~4,0 GB (archivos de 0,83 GB – 3,47 GB).
- VRAM mínima para Flash GGUF (IQ3_XS–IQ1_M): ~0,9 GB – ~1,1 GB (archivos de 0,49 GB – 0,76 GB).
- Cabe en GPUs de consumo: se han medido velocidades en una NVIDIA GeForce RTX 3060 de 12 GB; las variantes Flash GGUF caben en GPUs con menos de 2 GB de VRAM.
- Opciones de despliegue: transformers (con custom_code y confianza remota) para safetensors; llama.cpp / llama-bench para GGUF. No se documentan integraciones con vLLM, TGI ni Ollama.
- Rendimiento medido en RTX 3060 con llama-bench (-p 512,128 -n 128,32 -ngl 99 -fa on -ctk q8_0 -ctv q8_0 -r 3): prefill pp512 entre 5.858 y 9.071 tok/s; generación tg128 entre 89,49 y 241,67 tok/s según variante.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el modelo se basa en LiquidAI/LFM3-1.7B (1,7 mil millones de parámetros, licencia LFM Open License v1.0), del que hereda la arquitectura y la licencia. No se han publicado en la información disponible comparaciones con otros clasificadores de decisión de tamaño similar.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pluto Decide (este modelo) | 1.728.801.536 | no disponible | lfm1.0 | Hugging Face (safetensors + GGUF) |
| LiquidAI/LFM3-1.7B (base) | ~1,7 mil millones | no disponible | lfm1.0 | Hugging Face |
| Alternativas de clasificación | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta inglés (en); no se documentan capacidades en otros idiomas.
- Está especializado en decisión y clasificación estructurada; no es un modelo de generación de texto libre ni de razonamiento multi-paso.
- No se documentan sesgos conocidos, pero al derivar de un modelo base de propósito general puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación no evaluado en la información disponible; la lectura por logits reduce la generación libre, pero la calibración depende de la temperatura fijada (2,27).
- La licencia lfm1.0 (LFM Open License v1.0) impone restricciones que deben revisarse antes de uso comercial; la model card la declara como "other".
- Requiere cargar código personalizado (custom_code) con transformers, lo que implica confiar en implementaciones remotas.
- El rendimiento cae notablemente en cuantizaciones muy agresivas: Flash_IQ2_XS baja al 76,67 % y Flash_IQ1_M al 59,17 % en el benchmark de 120 preguntas.
- La longitud de contexto no está documentada, lo que limita la planificación de casos con entradas largas.
- El número de descargas (19) y likes (1) es bajo, por lo que la validación por parte de la comunidad es escasa.

## Enlaces

- Hugging Face (safetensors): https://huggingface.co/Wolkyen/Pluto-Decide-Safetensors
- GGUFs principales: https://huggingface.co/Wolkyen/Pluto-Decide-GGUF
- Flash GGUFs: https://huggingface.co/Wolkyen/Pluto-Decide-Flash-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Sitio del autor: https://wolkyen.grok.me
