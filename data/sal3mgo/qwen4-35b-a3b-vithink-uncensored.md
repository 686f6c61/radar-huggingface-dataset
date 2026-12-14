# sal3mgo/Qwen4-35B-A3B-ViThink-Uncensored

## Resumen

Qwen4-35B-A3B-ViThink-Uncensored es una capa de orquestación y prompting en vietnamita construida sobre el modelo base Qwen/Qwen4-35B-A3B (MoE de 35B parámetros totales y 3B activos, con contexto de 1M tokens) y sobre la variante sin censura AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF. Lo publica el usuario sal3mgo y su objetivo es que el modelo razone en vietnamita de forma visible y busque fuentes vietnamitas antes de responder. Es relevante porque demuestra un patrón de adaptación lingüística sin reentrenar pesos: prompt de sistema, bucle de búsqueda y benchmark propio.

La release v0 no contiene pesos nuevos de Qwen4: incluye prompts, un script orquestador (router, generación de consultas en vietnamita, búsqueda en Brave Search, fetch y respuesta con citas `[n]`) y un conjunto de evaluación de 30 preguntas. El autor lo declara explícitamente en la model card. La licencia del modelo es Apache-2.0 y el código y los prompts se publican bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) del modelo base Qwen4-35B-A3B; la capa ViThink añade prompting y orquestación de búsqueda, no modifica la arquitectura |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1M tokens en el modelo base; en la evaluación se usó contexto de 8192 |
| Tipos de cuantizacion | GGUF AD-Q4_K_M (dos shards) en la variante de AtomicChat; no se detallan otras cuantizaciones en la información disponible |
| Idiomas soportados | Vietnamita (vi) y inglés (en) |
| Licencia | Apache-2.0 (modelo); MIT para código y prompts de ViThink |
| Formato de pesos | GGUF (repo de AtomicChat); este repositorio no incluye pesos |
| Modelo base | Qwen/Qwen4-35B-A3B y AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF |
| Pipeline | text-generation |
| Descargas / likes | 0 / 0 en el momento de la consulta |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE de 35B parámetros totales y 3B activos por token, con ventana de contexto de 1M tokens. La variante sin censura de AtomicChat aplica abliteration (eliminación de direcciones de rechazo) sobre el modelo base y se distribuye en GGUF con cuantización AD-Q4_K_M (actualización v6 de shared-expert). Según la model card, no se utilizó el LoRA de reparación opcional.

La capa ViThink no implica entrenamiento adicional en esta versión: es un prompt de sistema en vietnamita combinado con un bucle de orquestación. El bucle funciona así: un router decide si la pregunta requiere datos recientes; si es así, genera entre 1 y 4 consultas en vietnamita, las envía a Brave Search, descarga las fuentes y responde con citas numeradas `[n]`, URL y fecha. El modo de evaluación `think_vi_visible` desactiva el razonamiento oculto y obliga al modelo a escribir los pasos en vietnamita en la respuesta visible, en lugar de mantener el chain-of-thought interno (que por defecto está en inglés).

## Capacidades

- Generación de texto y razonamiento en vietnamita e inglés.
- Razonamiento visible en vietnamita mediante el modo `think_vi_visible` (desactiva el pensamiento oculto y lo expone en la respuesta).
- Bucle search-first: router de necesidad de búsqueda, generación de consultas en vietnamita, búsqueda web (Brave Search, con soporte para Tavily y Serper mediante API key), fetch de fuentes y respuesta con citas `[n]`, URL y fecha.
- Reconocimiento explícito de fuentes contradictorias o insuficientes.
- Variante sin censura (abliteration de AtomicChat) que elimina mecanismos de rechazo.
- Matemáticas, lógica, comprensión lectora y conocimiento sobre Vietnam evaluados en ViThinkBench v0.
- No incluye visión: la variante GGUF sin censura es text-only y no incorpora el vision tower del Qwen4 base.
- No se documenta soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Consultas sobre normativa y actualidad vietnamita: el bucle search-first genera consultas en vietnamita, recupera fuentes oficiales (por ejemplo, vanban.chinhphu.vn) y responde con citas y fecha, lo que reduce el riesgo de respuestas desactualizadas en un dominio donde los datos cambian con frecuencia.
- Atención al cliente en vietnamita: el modelo razona y responde en el idioma del usuario con pasos visibles, útil para auditar respuestas en soporte multi-turno.
- Investigación documental con trazabilidad: cada afirmación puede acompañarse de URL y fecha de recuperación, lo que facilita la verificación manual en flujos de análisis regulatorio o periodístico.
- Evaluación de modelos en vietnamita: ViThinkBench v0 (30 preguntas con respuestas verificadas y harness que mide accuracy, tokens y tiempo) sirve como smoke test reproducible para comparar configuraciones de prompting y cuantización.
- Prototipado de asistentes con razonamiento auditable: al exponer el razonamiento en vietnamita en la respuesta visible, es adecuado para entornos donde se necesita revisar el proceso de deducción, no solo el resultado.
- Experimentación con modelos sin censura en investigación de seguridad: la variante abliterated permite estudiar comportamientos de rechazo y alineación, siempre en entornos controlados y con las advertencias de la sección de limitaciones.
- Despliegue local con llama.cpp: el GGUF AD-Q4_K_M de dos shards se sirve con `llama-server` en una GPU de 96 GB (probado en RTX PRO 6000), lo que permite ejecutar el flujo completo en infraestructura propia.

## Benchmarks y rendimiento

Resultados publicados en la model card (ViThinkBench v0, 30 preguntas, RTX PRO 6000 96GB, llama.cpp server, contexto 8192, temperature 0, máximo 1200 tokens, modo `think_vi_visible`):

| Metrica | Valor |
|---|---|
| Aciertos | 28/30 (93,3%) |
| Tokens de completion por pregunta | 247,7 |
| Tiempo por pregunta | 37,12 s |
| Matemáticas | 12/13 |
| Lógica | 8/8 |
| Comprensión lectora | 4/4 |
| Lengua | 2/2 |
| Vietnam | 2/3 |

Fallos documentados: `vtb-005` (problema de aula, error en el 60% de 40) y `vtb-026` (número de unidades administrativas provinciales, respondió 39 en lugar de 34). El autor advierte que es un smoke benchmark de 30 preguntas, no un leaderboard oficial, y que la puntuación tiene incertidumbre asociada. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el GGUF AD-Q4_K_M de 35B parámetros totales se ejecutó en una RTX PRO 6000 de 96 GB con `-ngl 99` (todas las capas en GPU).
- GPU recomendadas: RTX PRO 6000 96GB (configuración probada); para cuantizaciones Q4 de un MoE de 35B se requiere VRAM suficiente para el peso completo más el contexto, no disponible en la información proporcionada.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo; no disponible.
- Despliegue: llama.cpp (`llama-server`) con soporte para Qwen4 y flag `--jinja`; el bucle ViThink se ejecuta con un script Python que consume la API compatible con OpenAI en `http://localhost:8080`.
- Latencia y throughput: 37,12 s por pregunta y 247,7 tokens de completion por pregunta en la configuración de evaluación (contexto 8192, temperature 0, hasta 1200 tokens).
- Dependencias externas: API key de Brave Search (o Tavily / Serper) para el bucle de búsqueda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-ViThink-Uncensored | 35B totales / 3B activos | 1M (base); 8192 en evaluación | Apache-2.0 (modelo), MIT (código) | Capa de prompting y búsqueda en vietnamita; sin pesos nuevos |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1M | Apache-2.0 | Modelo base oficial, con alineación estándar |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | 1M (base) | Apache-2.0 | Variante abliterated en GGUF; sin capa ViThink |

No se dispone de comparativas de rendimiento frente a otros modelos en la información proporcionada.

## Limitaciones y advertencias

- La versión v0 es prompt más orquestador: no hay LoRA entrenado ni pesos ViThink nuevos.
- La variante sin censura es una abliteration de AtomicChat y puede generar contenido peligroso; el autor desaconseja su uso en entornos infantiles, médicos, legales o de servicios públicos.
- El pensamiento oculto por defecto está en inglés; el modo `think_vi_visible` lo desactiva y fuerza la exposición en vietnamita, pero no modifica el chain-of-thought interno.
- Sin el prompt de sistema ViThink, el modelo puede identificarse como Claude/Anthropic (observado en pruebas); es obligatorio usar el prompt ViThink.
- El benchmark de 30 preguntas es demasiado pequeño para conclusiones firmes; la puntuación de 93,3% tiene incertidumbre y el sistema de puntuación requirió una corrección (lectura de números con espacios y extracción del número final en la línea de respuesta).
- La búsqueda depende de APIs de terceros; las fuentes pueden estar desactualizadas, ser de baja calidad o contener prompt injection, por lo que hay que verificar la URL original.
- El GGUF es text-only: no incluye el vision tower del Qwen4 base y no se ha evaluado visión.
- No existe afiliación oficial con Qwen/Alibaba, AtomicChat ni Anthropic.
- Licencia Apache-2.0 para el modelo y MIT para código y prompts; revisar las condiciones de los repositorios base antes de uso comercial.

## Enlaces

- Repositorio del modelo: https://huggingface.co/sal3mgo/Qwen4-35B-A3B-ViThink-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante sin censura GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Dataset y benchmark ViThinkBench v0: https://huggingface.co/datasets/sal3mgo/vithink-bench
- Resultados del smoke benchmark: https://huggingface.co/datasets/sal3mgo/vithink-bench/blob/main/QWEN4_SMOKE_RESULTS.md
- Transcript del bucle de búsqueda: https://huggingface.co/datasets/sal3mgo/vithink-bench/blob/main/SEARCH_LOOP_TEST.md
