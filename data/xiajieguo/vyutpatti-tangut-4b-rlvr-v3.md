# XiajieGuo/vyutpatti-tangut-4b-rlvr-v3

## Resumen

`vyutpatti-tangut-4b-rlvr-v3` es un modelo de lenguaje de 4.440 millones de parametros desarrollado por XiajieGuo, especializado en filologia de la lengua tangut (escritura tangut, `txg`) y en estudios budistas historicos. Se construye sobre `Qwen/Qwen3-4B` mediante un pipeline de tres fases: preentrenamiento continuado (CPT) con embeddings descongelados sobre manuscritos tangut budistas, ajuste supervisado (SFT) de modo dual con anclaje RAG y ejemplos de abstencion calibrada, y aprendizaje por refuerzo con verificacion programatica (RLVR/GRPO) con siete verificadores.

El modelo aborda un problema concreto: la generacion de glosas, traducciones y analisis morfologicos de tangut sin fabricar identificadores de catalogo ni lecturas fonologicas inexistentes. Segun la model card, reduce la tasa de fabricacion del 70,00 % al 2,50 % y alcanza un 100,00 % de abstencion calibrada en el conjunto de evaluacion de 40 items. Su relevancia actual radica en que demuestra un patron replicable de IA para humanidades: modelos pequenos (4B) alineados con verificadores deterministas y RAG externo que superan en fiabilidad a modelos mayores sin dominio especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B); detalles internos no disponibles |
| Parametros totales | 4.441.898.496 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (MAX_LEN = 1024 en SFT) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Tangut (`txg`), chino (`zh`), ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,9 GB |
| Modelo base | Qwen/Qwen3-4B |
| Libreria | transformers |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-28 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B`, un transformer decoder-only de 4B parametros, y lo especializa en tres etapas documentadas en la model card. La primera es un preentrenamiento continuado (`base-v3`) ejecutado en NVIDIA A100-SXM4-40GB con `embed_tokens` descongelados, `cpt_train_loss = 0.6753` y un 49,3 % de caracteres tangut budistas en el corpus (3,35 veces la proporcion de la version v2.0). La segunda es un SFT de modo dual (`sft-v3`) sobre 10.337 ejemplos Open-Safe con `sft_eval_loss = 0.2980`, `unfreeze_embed = True` y `MAX_LEN = 1024`, que unifica el corpus chino V4 limpio de `UD_Tangut-MiCA` (Lotus y Avatamsaka), 461 ejemplos paralelos de sutras budistas procedentes del Buddhist Lexicon v2.3, ediciones filologicas de Ezang 15, Juyongguan, Huguosanbaoji y Dragon King Sutra (T599), fonologia sin identificadores, la clase minoritaria balanceada de Verbinator v3.2 y 308 ejemplos de abstencion calibrada.

La tercera etapa es RLVR/GRPO (`rlvr-v3`) con 300 prompts verificables y 4 rollouts por prompt, supervisados por siete verificadores: `v4_leipzig_gloss`, `buddhist_translation`, `anti_hallucination`, `verb_morphology`, `buddhist_lexicon`, `ud_parse` y `cloze_restore`, con `grpo_loss = 0.0017`. La innovacion destacable no es arquitectonica sino de alineacion: el anclaje RAG determinista y la post-verificacion de lecturas `\glb` mediante los scripts `tangut_rag.py` e `infer_grounded.py`, que inyectan tarjetas de referencia del Buddhist Lexicon v2.3, Verbinator v3.2 y GX2024.11. La model card menciona etiquetas think de Qwen3 y el ejemplo de uso las desactiva con `enable_thinking=False`.

## Capacidades

- Generacion de texto en tangut, chino e ingles, con foco en traduccion de tangut a chino moderno.
- Glosado interlineal segun convenciones de Leipzig (`v4_leipzig_gloss`).
- Analisis morfologico verbal (`verb_morphology`, Verbinator v3.2).
- Analisis sintactico con dependencias estilo Universal Dependencies (`ud_parse`).
- Restauracion de texto con huecos (`cloze_restore`).
- Traduccion de textos budistas con preservacion de terminologia tecnica establecida.
- Modo RAG anclado: acepta tarjetas de referencia inyectadas en el prompt para fundamentar lecturas.
- Abstencion calibrada: declara explicitamente cuando no puede determinar una lectura, en lugar de fabricar datos.
- Anti-alucinacion: tasa de fabricacion del 2,50 % y 0,00 % de identificadores de catalogo falsos tipo `U+1792D` segun la evaluacion del autor.
- Conversacional, con plantilla de chat de Qwen3.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Edicion filologica asistida: el modelo genera glosas interlineales de Leipzig sobre manuscritos tangut y permite al filologo revisar propuestas de lectura con la post-verificacion determinista de `\glb`.
- Traduccion de sutras budistas tangut a chino moderno: con tarjetas RAG del Buddhist Lexicon v2.3 inyectadas, mantiene terminologia tecnica y alcanza un 54,11 % en el conjunto de 80 items de running-text budista en zero-shot.
- Analisis morfologico verbal en corpus historicos: `verb_morphology` obtuvo 61,25 % en el conjunto retenido de 40 items, util para construir paradigmas verbales y concordancias.
- Anotacion sintactica para corpus UD: `ud_parse` permite preanotar dependencias sobre `UD_Tangut-MiCA` antes de la revision humana.
- Restauracion de fragmentos danados: `cloze_restore` completa lagunas en ediciones de Ezang 15 o Juyongguan con propuestas verificables.
- Docencia e investigacion en linguistica historica: el modelo sirve como tutor interactivo que se abstiene cuando no tiene evidencia, evitando propagar lecturas inventadas a estudiantes.
- Construccion de bases de datos lexicograficas: extraccion asistida de entradas con identificador de caracter y lectura fonologica, sin fabricacion de catalogos.
- Evaluacion de tecnicas anti-alucinacion: el pipeline de siete verificadores y los conjuntos de evaluacion publicados permiten reproducir experimentos de RLVR en dominios de bajos recursos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, comparando `rlvr-v2`, `sft-v3` y `rlvr-v3`:

| Benchmark / metrica | rlvr-v2 | sft-v3 | rlvr-v3 |
|---|---:|---:|---:|
| Puntuacion anti-alucinacion (40 items) | 25,13 % | 96,50 % | 98,25 % (+73,12 pts) |
| Tasa de alucinacion / fabricacion (↓) | 70,00 % | 5,00 % | 2,50 % (-67,50 pts) |
| Tasa de identificador falso `U+1792D` (↓) | 47,50 % | 0,00 % | 0,00 % (-47,50 pts) |
| Tasa de abstencion calibrada (↑) | 0,00 % | 100,00 % | 100,00 % |
| Running-text budista multigenero zero-shot (80 items) | 52,01 % | 54,49 % | 54,11 % (0,00 % fabricacion RAG) |
| Buddhist Lexicon v2.3 retenido (60 items) | 52,65 % | 61,63 % (+8,98) | 61,28 % (+8,63) |
| Morfologia verbal v3.2 retenida (40 items) | 58,53 % | 61,25 % (+2,72) | 61,25 % (+2,72) |
| Media macro verbo + budista | 55,59 % | 61,44 % (+5,85) | 61,27 % (+5,68) |
| Leilin V4 retenido (30 items): boilerplate / arcaico / v3 legacy (↓) | 0 % / 0 % / 0 % | 0 % / 0 % / 0 % | 0 % / 0 % / 0 % |

No se han publicado resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9 GB para los 4.441.898.496 parametros mas overhead de activaciones; el repositorio ocupa 8,9 GB en safetensors.
- GPU recomendadas: NVIDIA A100-SXM4-40GB es la plataforma usada por el autor para CPT, SFT y GRPO. Para inferencia basta una GPU con 16 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bfloat16 (RTX 4090, RTX 4080, RTX 3090 con cuantizacion). Con cuantizacion de 8 bits o 4 bits cabe en GPUs de 12 GB y 8 GB respectivamente, aunque no se documentan recetas de cuantizacion especificas.
- Opciones de despliegue: transformers (metodo documentado en la model card, con `trust_remote_code=True`), y por compatibilidad de formato safetensors y arquitectura Qwen3, TGI y vLLM; no se documenta soporte verificado de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El pipeline RAG recomendado (`tangut_rag.py`, `infer_grounded.py`) anade requisitos de CPU y memoria para el indice de tarjetas de referencia, no cuantificados en la model card.

## Comparativa con modelos similares

No se han identificado modelos publicos comparables especializados en tangut con documentacion de benchmarks; la comparativa se establece frente a su propio linaje y frente a su modelo base.

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia |
|---|---|---|---|---|
| vyutpatti-tangut-4b-rlvr-v3 | 4,44B | no disponible | 98,25 % anti-alucinacion; 61,25 % morfologia verbal | Apache-2.0 |
| vyutpatti-tangut-4b-rlvr-v2 | 4,44B (asumido) | no disponible | 25,13 % anti-alucinacion; 70,00 % fabricacion | Apache-2.0 (asumido) |
| vyutpatti-tangut-4b-sft-v3 | 4,44B (asumido) | no disponible | 96,50 % anti-alucinacion; 61,63 % lexico budista | Apache-2.0 (asumido) |
| Qwen/Qwen3-4B (base) | 4,44B | no disponible | sin evaluacion en tangut | Apache-2.0 |

## Limitaciones y advertencias

- El modelo esta especializado en tangut y budismo historico; fuera de ese dominio su rendimiento depende del modelo base Qwen3-4B y no se ha evaluado.
- Los benchmarks publicados son conjuntos propios del autor (40, 60, 80 y 30 items) y no han sido replicados de forma independiente; los tamanos de muestra son pequenos.
- El rendimiento absoluto en tareas de traduccion budista ronda el 54-61 %, por lo que requiere revision humana en produccion.
- La model card recomienda explicitamente el uso con RAG anclado y post-verificacion `\glb`; sin ese pipeline, la tasa de fabricacion puede degradarse.
- El corpus de entrenamiento se declara 100 % Open-Safe, pero la licencia Apache-2.0 no exime de verificar derechos sobre ediciones filologicas concretas en usos comerciales.
- El modelo puede heredar sesgos de Qwen3-4B y del corpus budista historico, incluidos sesgos de traduccion hacia terminologia china establecida.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- La model card menciona etiquetas think de Qwen3; el ejemplo desactiva el razonamiento con `enable_thinking=False`, pero no se evalua el efecto de activarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validacion comunitaria publica.
- Fecha de creacion y actualizacion en 2026-12-28, posteriores a la fecha de esta consulta segun metadatos del Hub; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-rlvr-v3
- Coleccion Vyutpatti Tangut Philology Suite: https://huggingface.co/collections/XiajieGuo/vyutpatti-tangut-philology-suite-6b2f81106960db7e8e54f00f
- Repositorio de codigo y benchmarks: https://github.com/LeonieGUO/vyutpatti-tangut
- Script RAG: https://github.com/LeonieGUO/vyutpatti-tangut/blob/main/src/tangut_llm/tangut_rag.py
- Script de inferencia anclada: https://github.com/LeonieGUO/vyutpatti-tangut/blob/main/src/tangut_llm/infer_grounded.py
- Workbench Vyutpatti: https://github.com/LeonieGUO/vyutpatti
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
