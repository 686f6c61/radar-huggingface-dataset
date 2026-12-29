# XiajieGuo/vyutpatti-tangut-4b-sft-v3

## Resumen

`vyutpatti-tangut-4b-sft-v3` es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por XiajieGuo, especializado en filología del tangut (txg), la lengua muerta de la dinastía Xia Occidental, con énfasis en textos budistas, glosado de Leipzig, morfología verbal y traducción al chino moderno. Parte del modelo base Qwen/Qwen3-4B y forma parte de la colección Vyutpatti Tangut Philology Suite.

La versión v3.0 corresponde a un ajuste supervisado (SFT) construido sobre un refresco de preentrenamiento continuado (CPT) con embeddings descongelados; integra 10.337 ejemplos Open-Safe que combinan el corpus UD_Tangut-MiCA (Lotus y Avataṃsaka), el Léxico Budista v2.3, ediciones filológicas y ejemplos de abstención calibrada. Su rasgo diferencial es el diseño anti-alucinación: logra una tasa de fabricación del 5,00 % frente al 70,00 % de v2.0, con una tasa del 0,00 % de identificadores de catálogo falsos.

Resulta relevante ahora porque demuestra que un modelo de 4B pueden abordar una lengua con muy pocos recursos, enlazando técnicas de RLVR/GRPO, verificación determinista de lecturas (`glb`) y grounding por RAG para ofrecer respuestas filológicamente trazables sin necesidad de GPU de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen/Qwen3-4B (la model card no detalla atención, FFN ni innovaciones adicionales) |
| Parametros totales | 4.000 millones (denominación del ID; la model card no aporta el número exacto) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card; entrenamiento con MAX_LEN = 1024 |
| Tipos de cuantizacion | no disponible (la model card solo usa torch.bfloat16 en el ejemplo de uso) |
| Idiomas soportados | tangut (txg), chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers; la model card no indica otros formatos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y pasa por un refresco de preentrenamiento continuado (`base-v3`) ejecutado en una NVIDIA A100-SXM4-40GB con `embed_tokens` sin congelar, pérdida de entrenamiento CPT de 0,6753 y un 49,3 % de caracteres tangut de temática budista (3,35× respecto a v2.0). Después, el ajuste supervisado (`sft-v3`) se realizó con `MAX_LEN = 1024`, pérdida de evaluación de 0,2980 y embeddings también descongelados, cubriendo 10.337 ejemplos Open-Safe: UD_Tangut-MiCA (Lotus y Avataṃsaka) filtrado al 100 %, 461 ejemplos paralelos de sutras budistas del Léxico Budista v2.3, ediciones filológicas (Ezang 15, Juyongguan, Huguosanbaoji, sutra del Rey Naga T599), fonología sin identificadores, balance de clases minoritarias en Verbinator v3.2 y 308 ejemplos de abstención calibrada.

La fase de RLVR/GRPO se documenta para `rlvr-v3` (300 prompts verificables × 4 rollouts con 7 verificadores y pérdida GRPO de 0,0017), pero no se indica que el checkpoint `sft-v3` incorpore esa fase de RL. Una innovación clave es el emparejamiento con RAG determinista (`tangut_rag.py` e `infer_grounded.py`), que inyecta tarjetas de referencia del Léxico Budista v2.3, Verbinator v3.2 y GX2024.11 y verifica de forma determinista las lecturas `glb`.

## Capacidades

- Traducción de textos en tangut (especialmente sutras budistas como el sutra del Lotus y el Avataṃsaka) al chino moderno con preservación de terminología budista establecida.
- Glosado morfológico siguiendo las convenciones de Leipzig (`v4_leipzig_gloss`).
- Morfología verbal (Verbinator) y análisis de léxico budista.
- Extracción y restauración de texto (`cloze_restore`) y análisis sintáctico (`ud_parse`).
- Abstención calibrada ante preguntas sin evidencia: 100 % en el conjunto de 40 ítems evaluados.
- Modo dual con grounding por RAG: la etiqueta de la model card indica `enable_thinking=False` en el ejemplo de uso, pero no se documenta explícitamente un modo de razonamiento activo para esta revisión SFT.
- Soporte multilingüe: tangut, chino e inglés.
- No se documentan capacidades de tool calling, agentes, visión, audio ni qwen3 thinking nativo para este checkpoint concreto.

## Casos de uso

- Transcripción y edición filológica asistida: el modelo traduce y glosa pasajes tangut de manuscritos budistas, con abstención cuando no hay evidencia, lo que evita fabricar lecturas en ediciones críticas.
- Investigación en lingüística histórica: producción de glosados de Leipzig y análisis morfológico verbal sobre corpus de estudio.
- Traducción de sutras budistas al chino moderno para digitalización de colecciones (Ezang 15, Juyongguan, Huguosanbaoji), manteniendo terminología especializada.
- Sistemas RAG para bibliotecas documentales: combinación con `tangut_rag.py` para inyectar tarjetas léxicas y verificar automáticamente las lecturas generadas.
- Aplicaciones educativas de filología: explicación guiada de morfología y vocabulario tangut a estudiantes de licenciatura o máster, con capacidad de declinar respuestas inciertas.
- Curaduría de lexicografía: apoyo a la creación de entradas de diccionario y a la contrastación con el Verbinator v3.2 mediante la generación de hipótesis marcadas como verificables.
- Análisis de corpus documental para estudios budistas: localización y glosa de pies de página y fórmulas repetidas (evaluación del conjunto `Leilin` sin errores de boilerplate).

## Benchmarks y rendimiento

| Benchmark / Métrica | v2.0 (`rlvr-v2`) | v3.0 SFT (`sft-v3`) | v3.0 Flagship (`rlvr-v3`) |
|---|---:|---:|---:|
| Puntuación anti-alucinación (40 ítems) | 25,13 % | **96,50 %** | 98,25 % (+73,12 pts) |
| Tasa de fabricación / alucinación | 70,00 % | **5,00 %** | 2,50 % (-67,50 pts) |
| Tasa de ID de catálogo falsos `U+1792D` | 47,50 % | **0,00 %** | 0,00 % (-47,50 pts) |
| Tasa de abstención calibrada | 0,00 % | **100,00 %** | 100,00 % |
| Texto budista en ejecución zero-shot (80 ítems) | 52,01 % | **54,49 %** | 54,11 % (0 % fabricación RAG) |
| Léxico budista held-out (60 ítems, v2.3) | 52,65 % | **61,63 %** (+8,98) | 61,28 % (+8,63) |
| Morfología verbal held-out (40 ítems, v3.2) | 58,53 % | **61,25 %** (+2,72) | 61,25 % (+2,72) |
| Media macro Verbo + Budista | 55,59 % | **61,44 %** (+5,85) | 61,27 % (+5,68) |
| Leilin V4 held-out (30 ítems; boilerplate/arcaico/legacy v3) | 0 % / 0 % / 0 % | 0 % / 0 % / 0 % | 0 % / 0 % / 0 % |

Los datos proceden de la evaluación propia del autor sobre una NVIDIA A100-SXM4-40GB; no se han publicado comparaciones con benchmarks estándar generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no indicada por el autor; para un modelo de 4B en bfloat16, el orden de magnitud habitual es de 8-10 GB para inferencia más overhead, y menor con cuantización de 4 u 8 bits (estimación del editor, no dato del autor).
- GPU recomendadas para entrenamiento/desarrollo del autor: NVIDIA A100-SXM4-40GB.
- GPUs de consumo: previsiblemente aptas RTX 3070/3080/4070/4080/4090 con 8-16 GB o superiores en bfloat16 o cuantizado (no verificado en la model card).
- Opciones de despliegue: transformers (biblioteca declarada), con ejemplo de `device_map="auto"` y `torch.bfloat16`; no se documenta vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vyutpatti-tangut-4b-sft-v3` | 4B | no disponible (entrenado con MAX_LEN 1024) | Tangut, budismo, morfología | Apache-2.0 | Hugging Face |
| `vyutpatti-tangut-4b-rlvr-v3` | 4B | no disponible | Tangut con RLVR/GRPO (flagship de la suite) | Apache-2.0 | Hugging Face |
| `vyutpatti-tangut-4b-rlvr-v2` | 4B | no disponible | Tangut, versión anterior | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | no disponible | Multilingüe general | Apache-2.0 | Hugging Face |

La comparativa con modelos de otras familias especializados en lenguas muertas del Extremo Oriente no está disponible en la información proporcionada; la suite Vyutpatti es la única referencia directa.

## Limitaciones y advertencias

- La model card se redacta en inglés y chino; la evaluación realizada por el autor puede no reflejar rendimiento fuera del dominio budista y filológico.
- Aunque la tasa de fabricación se reduce al 5,00 % en el conjunto de 40 ítems, no es cero; se recomienda usar grounding RAG para contextos de investigación.
- El modelo puede alucinar identificadores, lecturas o nombres de manuscritos si se le pregunta sin contexto documental aportado; la abstención calibrada no está garantizada fuera del conjunto evaluado.
- El contexto efectivo de entrenamiento es de 1024 tokens (MAX_LEN), lo que limita el procesamiento de manuscritos largos a trozos y puede degradar tareas de contexto más amplio.
- Solo se garantiza soporte para tangut, chino e inglés; no se documentan otros idiomas.
- El checkpoint `sft-v3` no incorpora la fase RLVR/GRPO documentada para el flagship `rlvr-v3`; la diferencia de rendimiento es pequeña pero existe (por ejemplo, 96,50 % vs 98,25 % en anti-alucinación).
- La licencia Apache-2.0 permite uso comercial; el propio autor declara un 100 % de datos Open-Safe, pero conviene revisar la trazabilidad de las fuentes de cada componente en el repositorio.
- Requiere `trust_remote_code=True` en el ejemplo de uso, con los riesgos de seguridad que implica.

## Enlaces

- Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v3
- Colección Vyutpatti Tangut Philology Suite: https://huggingface.co/collections/XiajieGuo/vyutpatti-tangut-philology-suite-6b2f81106960db7e8e54f00f
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código y benchmarks: https://github.com/LeonieGUO/vyutpatti-tangut
- Módulo RAG: https://github.com/LeonieGUO/vyutpatti-tangut/blob/main/src/tangut_llm/tangut_rag.py
- Inferencia con grounding: https://github.com/LeonieGUO/vyutpatti-tangut/blob/main/src/tangut_llm/infer_grounded.py
- Workbench complementario: https://github.com/LeonieGUO/vyutpatti
