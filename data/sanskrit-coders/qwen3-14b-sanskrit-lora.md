# sanskrit-coders/qwen3-14b-sanskrit-lora

## Resumen

`sanskrit-coders/qwen3-14b-sanskrit-lora` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Qwen/Qwen3-14B`, desarrollado por el proyecto comunitario sanskrit-coders. Su proposito es especializar un modelo de proposito general de 14.000 millones de parametros en tareas de edicion y correccion de texto sanscrito en formato Markdown: correccion de erratas, separacion silabica de *sandhi* y *samasa*, formateo de clausulas sintacticas, intercalado de comentarios sin reescritura y alineacion de indices de traduccion.

El adaptador resuelve un problema muy concreto del procesamiento de corpus sanscritos: los modelos genericos tienden a reescribir el texto original en lugar de aplicar ediciones minimas y trazables, lo que invalida flujos de trabajo filologicos. La propuesta del autor es combinar el adaptador con guardas deterministas en Python/Rust (`doc_curation.llm.proofreader.guards`) para garantizar que las ediciones sean reversibles y auditables.

Es relevante ahora porque demuestra un patron de especializacion barata (adaptador de ~0,1 GB sobre un base de 14B) para lenguas de bajos recursos, con evaluacion publicada en un informe (`eval_report.json`) que reporta mejoras medibles frente al modelo base en zero-shot: 97,0 % de similitud de caracteres en correccion de prosa (frente al base, +4,1 puntos) y 100 % de particiones validas en alineacion de traducciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3-14B |
| Parametros totales | No disponible (el adaptador ocupa ~0,1 GB en disco; el base tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--max-model-len 4096` |
| Tipos de cuantizacion | No especificados para el adaptador; el ejemplo de vLLM usa el base en AWQ (`Qwen/Qwen3-14B-AWQ`, `--dtype float16`) |
| Idiomas soportados | Sanscrito (`sa`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado mediante QLoRA sobre `Qwen/Qwen3-14B`, un transformer decoder-only de 14.000 millones de parametros con atencion causal estandar. El adaptador no modifica la arquitectura del base: se inyecta en las capas del transformer y se sirve junto al modelo original mediante PEFT o vLLM (`--enable-lora`).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Si se documenta el origen de los datos y las salvaguardas: el repositorio `sanskrit-coders/doc_curation` (ruta `doc_curation/llm/proofreader`) contiene el pipeline de curacion y las guardas deterministas, y existe un espejo del dataset en Kaggle (`vishvasvasuki/qwen3-14b-sanskrit-proofreader-lora`). Las tareas de especializacion declaradas son correccion de erratas en Markdown, separacion de *sandhi* y *samasa*, formateo de clausulas sintacticas, intercalado de comentarios con alineacion de indices de traduccion y redaccion de *padapatha* vedico anclada a un lexico.

La innovacion tecnica destacable no esta en el modelo sino en el flujo de trabajo: el autor exige envolver las salidas con guardas post-proceso deterministas (`मूलम्` masking, merger-veto snap-back, envoltura de ediciones silenciosas `[[OLD|NEW]]`) para evitar que el modelo altere texto que no deberia tocar. Para separacion silabica de texto limpio sin reparacion de erratas OCR, el autor recomienda un separador ONNX destilado de 7,95M parametros en SLP1 (`doc_curation.sanskrit.hyphenator`), mas rapido y predecible que el LLM.

## Capacidades

- Generacion de texto y correccion de prosa sanscrita en Markdown con ediciones minimas y trazables.
- Separacion silabica (*hyphenation*) de compuestos *sandhi* y *samasa*.
- Formateo de clausulas sintacticas con saltos de linea por clausula (62,5 % de tasa multi-linea en evaluacion, +37,5 puntos sobre el base zero-shot).
- Intercalado de comentarios con salida JSON valida (100 % JSON valido, 100 % de precision de rol en evaluacion).
- Alineacion de indices de traduccion con particiones validas (100 % de particiones validas, 94,4 % de F1 por palabra en *span*).
- Redaccion de *padapatha* vedico anclada a candidatos de lexico.
- Capacidades conversacionales y de generacion de texto heredadas del base Qwen3-14B (razonamiento, codigo, matematicas, tool calling), aunque no evaluadas en la model card para este adaptador.
- Soporte multilingue limitado a sanscrito e ingles segun la model card.

## Casos de uso

- Correccion de erratas en corpus sanscritos digitalizados: el adaptador aplica ediciones minimas sobre prosa Markdown con un 97,0 % de similitud de caracteres respecto al texto de referencia, lo que permite revisar transcripciones OCR sin reescrituras masivas.
- Edicion filologica con trazabilidad: combinado con las guardas `[[OLD|NEW]]`, cada cambio queda envuelto y auditable, de modo que un editor humano puede aceptar o rechazar ediciones una a una antes de publicar el texto.
- Separacion silabica de compuestos para diccionarios y glosarios: el modelo divide *sandhi* y *samasa* en componentes, util para generar entradas de lexico o indices de palabras compuestas.
- Formateo de clausulas sintacticas en ediciones criticas: la instruccion de insertar saltos de linea por clausula (62,5 % de cumplimiento multi-linea) sirve para preparar textos legibles en portales de lectura o ediciones digitales.
- Intercalado de comentarios y traducciones: la salida JSON con precision de rol del 100 % permite insertar comentarios y traducciones alineados con el texto fuente sin desalinear indices.
- Redaccion asistida de *padapatha* vedico: con candidatos de lexico como entrada, el adaptador propone segmentaciones (46,5 % de similitud de caracteres, +27,9 puntos sobre el base) que un especialista revisa despues.
- Integracion en pipelines de publicacion: servido con vLLM (`--enable-lora --lora-modules sanskrit-proofreader=...`) y consumido desde `doc_curation`, encaja en flujos batch de curacion documental.

## Benchmarks y rendimiento

Resultados de evaluacion held-out publicados en la model card (`eval_report.json`):

| Tarea | Resultado | Comparacion con base Qwen/Qwen3-14B zero-shot |
|---|---|---|
| Correccion de prosa `विश्वास-प्रस्तुतिः` | 97,0 % similitud de caracteres | +4,1 % |
| Alineacion de traduccion (`translation_matcher`) | 100 % particiones validas; 94,4 % F1 por palabra; 93,2 % precision de frontera <=2 palabras; 0,77 MAE en palabras | No disponible |
| Intercalado de comentarios (`commentary_interleaver`) | 100 % JSON valido; 100 % precision de rol; 93,8 % corte `unmatched_from`; 84,9 % coincidencia de nucleo bruta | No disponible |
| Seguimiento de instruccion de saltos por clausula | 62,5 % tasa multi-linea | +37,5 % |
| Redaccion de *padapatha* vedico con lexico | 46,5 % similitud de caracteres | +27,9 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa ~0,1 GB y el base Qwen3-14B en float16 requiere aproximadamente 28 GB, mientras que en AWQ (ejemplo oficial) se reduce a alrededor de 9-10 GB.
- GPU recomendadas: el ejemplo oficial de vLLM usa `--dtype float16 --quantization awq`, lo que apunta a GPUs de 24 GB (RTX 4090, L4, A10G) o superiores (A100 40/80 GB, H100) para el base en precision completa.
- Cabe en GPU de consumo: si, en configuraciones cuantizadas (AWQ o GGUF) sobre RTX 4090 de 24 GB; en float16 completo no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: vLLM con `--enable-lora` (ejemplo oficial), PEFT/transformers (libreria declarada), y previsiblemente llama.cpp/Ollama si se fusiona el adaptador con el base en GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en sanscrito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanskrit-coders/qwen3-14b-sanskrit-lora` | Adaptador sobre 14B | No disponible (ejemplo con 4096) | 97,0 % similitud en correccion; 100 % JSON valido en intercalado | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-14B` (base zero-shot) | 14B | No disponible | 92,9 % similitud en correccion (-4,1 puntos); 25 % tasa multi-linea (-37,5 puntos) | Apache 2.0 | Hugging Face |
| Separador ONNX SLP1 (`doc_curation.sanskrit.hyphenator`) | 7,95M | No aplica | Especializado solo en *hyphenation* de texto limpio | No disponible | Repositorio del proyecto |

No se dispone de comparativas con otros adaptadores LoRA de sanscrito en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere cargar el base `Qwen/Qwen3-14B` y aplicar el LoRA encima; no sustituye al modelo base.
- Las salidas deben envolverse siempre con las guardas deterministas de `doc_curation.llm.proofreader.guards`; sin ellas, el modelo puede alterar texto que no deberia tocar.
- La correccion de erratas no es perfecta: 97,0 % de similitud de caracteres implica que persiste un ~3 % de divergencia respecto al texto de referencia.
- La redaccion de *padapatha* vedico es debil (46,5 % de similitud de caracteres) y solo es util con anclaje a candidatos de lexico y revision humana posterior.
- El seguimiento de la instruccion de saltos por clausula es parcial (62,5 %), por lo que no debe asumirse cumplimiento fiable en produccion sin validacion.
- Idiomas soportados limitados a sanscrito e ingles; no se documenta comportamiento en otras lenguas.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni evaluacion en tareas generales (razonamiento, codigo, matematicas) para este adaptador.
- Para separacion silabica de texto limpio sin reparacion de erratas, el autor recomienda explicitamente el separador ONNX de 7,95M en lugar del LLM.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base Qwen/Qwen3-14B tiene sus propios terminos que deben verificarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto muy reciente o poco adoptado; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sanskrit-coders/qwen3-14b-sanskrit-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio de curacion y guardas: https://github.com/sanskrit-coders/doc_curation/tree/master/doc_curation/llm/proofreader
- Benchmarks de evaluacion: https://sanskrit-coders.github.io/llm-eval/proofreading/llm-comparison/
- Espejo del dataset en Kaggle: `vishvasvasuki/qwen3-14b-sanskrit-proofreader-lora`
- Referencia sobre la lengua sanscrita: https://en.wikipedia.org/wiki/Sanskrit
- Referencia sobre la lengua sanscrita (Britannica): https://www.britannica.com/topic/Sanskrit-language
