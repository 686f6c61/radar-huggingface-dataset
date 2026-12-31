# wlsdnn12/meddroid-v9-complex-ok

## Resumen

MedDroid-v9 OK v3 es un ajuste fino continuado de MedDroid-v9, un adaptador LoRA montado sobre `google/medgemma-4b-it`. Lo publica el usuario de Hugging Face `wlsdnn12` (Kaggle `ogjinu9`) como participante del Kaggle MedDroid-v9 Hackathon en la tarea "Second Opinion" de IA offline para casos clinicos complejos. El entregable es un unico GGUF fusionado en cuantizacion Q4_K_M, compatible con `llama.cpp` estandar y ejecutable sin conexion.

El modelo recibe un caso clinico y devuelve dos salidas estructuradas en JSON: un diagnostico diferencial (`p_dx`) y una lista de preguntas y pruebas adicionales (`p_qt`). La receta v3 amplia el rango LoRA de 8 a 32, entrena sobre 4.000 filas derivadas de 2.000 casos del split de entrenamiento de MedCaseReasoning y sustituye los distractores lexicos por alternativas dentro del mismo capitulo ICD-10, evitando colapsos como listar variantes tipograficas de la misma enfermedad.

Su relevancia es acotada pero clara: demuestra un flujo completo de ajuste fino con QLoRA de 4 bits, fusion y cuantizacion reproducible en una sola GPU T4 de Kaggle, con evaluacion contra el arnes oficial del certamen y sin dependencia de APIs en la nube. Es un modelo de investigacion y soporte a la decision, no una herramienta de diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 3 (arquitectura declarada en el GGUF: `gemma3`), derivado de MedGemma-4B-it con adaptador LoRA fusionado |
| Parametros totales | No indicado de forma verificada; el modelo base es MedGemma-4B-it (4B) y el autor advierte de que el recuento de parametros no esta verificado |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de inferencia recomendada (`n_ctx=8192`) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado, receta estandar de `llama-quantize`, sin imatrix ni overrides de tensor) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `hai-def-terms-of-use` (Health AI Developer Foundations Terms of Use, Google) |
| Formato de pesos | GGUF v3 (`meddroid-v9-ok-v3.Q4_K_M.gguf`, 2.489.902.656 bytes, sha256 `1d5438f76ed91792ac59f106f2913f30904c782ea15275accc515e182366c20b`) |

## Arquitectura y entrenamiento

El modelo parte de `google/medgemma-4b-it` y del adaptador LoRA `CryptoGod97/meddroid-v9-lora`. El ajuste continuado v3 amplia el rango LoRA de 8 a 32: las 8 filas ya entrenadas se copian bit a bit, las nuevas filas A se inicializan con uniforme(+-1/sqrt(in)) y las nuevas columnas B a cero, de modo que la salida del adaptador en el paso 0 coincide con v9. El alpha sube de 16 a 64 para mantener la escala efectiva alpha/r = 2.

El entrenamiento usa QLoRA de 4 bits con perdida restringida a la respuesta del asistente (`train_on_responses_only`, enmascarando todo lo anterior a `<start_of_turn>model\n`), `max_seq` 3072, 1 epoca (250 pasos), lr 1e-4 con decaimiento coseno y 10 pasos de calentamiento, batch efectivo 16, `adamw_8bit`, `weight_decay` 0.01 y semilla 42, en una unica GPU T4 de Kaggle. La perdida de entrenamiento final fue 0.1448 en 2,69 horas.

Los datos de SFT son 4.000 filas (2.000 casos x 2 llamadas: `p_dx` y `p_qt`) construidas por script de reglas a partir del split de entrenamiento de MedCaseReasoning (zou-lab, licencia MIT), seleccionando 2.000 de 3.139 casos mapeados a ICD-10-CM 2025. No se usaron modelos profesor ni pacientes sinteticos, y los ficheros `val.parquet`, `test.parquet` y `test_cases_20.jsonl` se excluyeron con verificacion de solapamiento cero por PMCID y por texto normalizado. Los distractores del diferencial no comparten token clave con la respuesta, pertenecen al mismo capitulo ICD-10 (8.000 de 8.000 slots) y, cuando ambos codigos son especificos, se toman primero del mismo bloque ICD-10 de 3 caracteres (746 slots, 9,3 %, 282 casos). La fusion se realizo con `save_pretrained_gguf` de Unsloth con `quantization_method="q4_k_m"` sobre llama.cpp b13729 y posterior `llama-quantize` para Q4_K_M. La plantilla de chat de Gemma se conserva en los metadatos del GGUF (`tokenizer.chat_template`, 1.517 caracteres).

## Capacidades

- Generacion de texto en ingles con plantilla de chat de Gemma (`<start_of_turn>user ... <end_of_turn> <start_of_turn>model`).
- Razonamiento diagnostico diferencial: emite una salida JSON estruturada (`p_dx`) con alternativas de diagnostico ordenadas.
- Generacion de preguntas y pruebas adicionales: segunda salida JSON (`p_qt`) orientada a peticiones de informacion y test complementarios.
- Cumplimiento de formato estricto: en la evaluacion publicada de 20 casos, 0 errores y 0 problemas de formato; `validate(out, case) == []` verificado durante la construccion de objetivos.
- Ejecucion completamente offline con `llama.cpp` o `llama-cpp-python`, sin llamadas a API en tiempo de inferencia.
- Capacidades multimodales del modelo base: no descritas en la informacion disponible para esta variante; el pipeline declarado es `text-generation`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso fuera del flujo de dos llamadas (`p_dx` y `p_qt`): no disponible.
- Modo de pensamiento explicito: no disponible.

## Casos de uso

- Segunda opinion sobre un caso clinico textual: el modelo recibe el caso y devuelve un diferencial en JSON con alternativas pertenecientes a un mismo capitulo ICD-10, util para que un facultativo contrastre su hipotesis principal con opciones plausibles y no meras variantes lexicas.
- Generacion de anamnesis y pruebas complementarias: la salida `p_qt` produce preguntas y tests que el profesional puede revisar para completar la informacion del caso antes de cerrar el diagnostico.
- Prototipado de asistentes clinicos offline: al ejecutarse con `llama.cpp` y un GGUF Q4_K_M de 2,49 GB, permite desplegar un asistente en equipos sin conectividad o en entornos con requisitos de privacidad estrictos, sin enviar datos de pacientes a servicios en la nube.
- Evaluacion comparativa de modelos medicos en entornos academicos: sirve como referencia reproducible en tareas de razonamiento diagnostico con el arnes `meddroid_eval.py`, util para comparar recetas de ajuste fino (v1, v2, v3) sobre la misma base.
- Investigacion sobre control de distractores en generacion estructurada: el diseño de distractores no lexicos (0 de 8.000 slots comparten token clave con la respuesta) es un caso de estudio practico para quienes ajustan modelos en tareas de clasificacion diferencial con salida JSON.
- Integracion en pipelines de formacion clinica: en simulaciones docentes, el modelo puede proponer diferenciales y peticiones de pruebas sobre casos de MedCaseReasoning, siempre con revision humana y sin uso asistencial.
- Filtrado previo de casos en estudios retrospectivos: con temperatura 0.2 y contexto de 8192 tokens, puede procesar informes clinicos largos y devolver etiquetas JSON estructuradas aptas para agregacion en bases de datos de investigacion.

## Benchmarks y rendimiento

Evaluacion con el arnes oficial `meddroid_eval.py` del paquete de datos del certamen, sin modificar, sobre `test_cases_20.jsonl` (20 casos, semilla 42), GGUF Q4_K_M, `llama-cpp-python` 0.3.37 (cu124, GPU T4), temperatura 0.2, top_k 40, top_p 0.95, `n_ctx` 8192. Metrica: `word_match_rank` top-1/3/5 y problemas de formato detectados por `validate()`.

Conjunto publicado de 20 casos:

| Modelo | n | Errores | Problemas de formato | Top-1 | Top-3 | Top-5 | s/caso |
|---|---|---|---|---|---|---|---|
| Baseline: MedDroid-v9 (`starter-evaluate`, ejecucion del autor) | 20 | 0 | 10/20 | 30,0 % | 45,0 % | 50,0 % | 24,5 |
| v1 (2.000 casos, distractores sesgados, retirado) | 16 | 4 | 0/16 | 20,0 % | 25,0 % | 25,0 % | 26,0 |
| v2 (4.000 casos, distractores equilibrados) | 20 | 0 | 0/20 | 25,0 % | 40,0 % | 40,0 % | 22,9 |
| **v3 (este modelo, distractores no lexicos)** | 20 | 0 | 0/20 | 30,0 % | 35,0 % | 35,0 % | 21,9 |

Conjunto de validacion retenido de 60 casos (de `val.parquet`, semilla 42, mismo filtro de longitud que el cargador del arnes, nunca entrenado; mismos 60 casos para ambos modelos):

| Modelo | n | Errores | Problemas de formato | Top-1 | Top-3 | Top-5 | s/caso |
|---|---|---|---|---|---|---|---|
| v2 | 60 | 0 | 0/60 | 20,0 % | 21,7 % | 21,7 % | 18,3 |
| **v3** | 60 | 0 | 1/60 | 23,3 % | 26,7 % | 28,3 % | 20,8 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no publicada. El fichero Q4_K_M ocupa 2.489.902.656 bytes (unos 2,49 GB); con el contexto de 8192 tokens, la KV cache y los buffers de ejecucion anaden una cantidad de memoria no especificada en la documentacion. El autor indica que el ajuste se hizo en una T4 de Kaggle y la evaluacion se ejecuto en T4 con `llama-cpp-python` 0.3.37 (cu124).
- GPU recomendadas: T4 (verificada por el autor); cualquier GPU con memoria suficiente para un modelo de 2,49 GB en Q4_K_M mas KV cache, no detallada.
- Cabe en GPU de consumo: si, por el tamano del fichero (2,49 GB), en tarjetas consumer con 6-8 GB o mas; no se cita un modelo concreto verificado por el autor.
- Opciones de despliegue: `llama.cpp`, `llama-cpp-python` (ejemplo del autor: `Llama(model_path=..., n_ctx=8192, n_gpu_layers=-1)`), y cualquier runtime que consuma GGUF; el chat template de Gemma va incluido en los metadatos del GGUF.
- Parametros de inferencia recomendados: temperatura 0.2, top_k 40, top_p 0.95, `n_ctx` 8192.
- Latencia y throughput: no publicados de forma directa. El tiempo medio por caso reportado en la evaluacion es de 21,9 s/caso en la tarea de 20 casos y 20,8 s/caso en la validacion de 60 casos (T4, cuantizacion Q4_K_M, arnes del certamen).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el arnes (top-1 / top-3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 OK v3 (este) | Base 4B, no verificado | 8192 (config. de inferencia) | 30,0 % / 35,0 % (20 casos); 23,3 % / 26,7 % (60 casos val.) | HAI-DEF Terms of Use | GGUF Q4_K_M en Hugging Face |
| MedDroid-v9 baseline | Base 4B | No disponible | 30,0 % / 45,0 % (20 casos) | HAI-DEF Terms of Use | `CryptoGod97/meddroid-v9-lora` (LoRA) |
| MedGemma-4B-it | 4B | No disponible en la informacion | No disponible | HAI-DEF Terms of Use | `google/medgemma-4b-it` |
| MedDroid-v9 OK v2 | Base 4B | No disponible | 25,0 % / 40,0 % (20 casos); 20,0 % / 21,7 % (60 casos val.) | HAI-DEF Terms of Use | No consta como publicacion independiente |

## Limitaciones y advertencias

- Aviso explicito del autor: uso solo en investigacion, no para asistencia a pacientes. Es soporte a la decision para un facultativo cualificado, no un diagnostico.
- El modelo solo maneja ingles; no hay soporte multilingue declarado.
- El contexto de inferencia recomendado es de 8192 tokens; no se documenta comportamiento mas alla de esa longitud.
- Rendimiento medido en conjuntos pequenos (20 casos de test y 60 de validacion); el top-1 del 30 % en test no permite extraer conclusiones robustas de generalizacion.
- En la validacion de 60 casos se registro 1 problema de formato sobre 60, pese a que el test de 20 casos dio 0.
- Riesgo de alucinacion: al ser un modelo de 4B ajustado sobre datos de casos, puede generar codigos o alternativas ICD-10 plausibles pero incorrectas; los objetivos de entrenamiento restringen la estructura JSON, no la veracidad clinica.
- La receta de distractores limita la diversidad lexica de las alternativas (mismo capitulo ICD-10, sin tokens compartidos con la respuesta), lo que sesga la distribucion de salidas hacia codigos del mismo bloque.
- Licencia HAI-DEF Terms of Use: hay que revisar las condiciones de uso comercial y las obligaciones de atribucion antes de cualquier despliegue fuera de investigacion.
- El recuento de parametros no esta verificado y el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de ese dato.
- El modelo deriva de un adaptador LoRA de terceros (`CryptoGod97/meddroid-v9-lora`); las condiciones de la licencia de MedGemma-4B-it y del adaptador aplican en cascada.
- No hay soporte documentado de tool calling, agentes, vision ni modo de razonamiento explicito en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/wlsdnn12/meddroid-v9-complex-ok
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Adaptador LoRA de partida: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Licencia HAI-DEF Terms of Use: https://developers.google.com/health-ai-developer-foundations/terms
- Dataset de casos (MedCaseReasoning train split, via paquete del certamen): `meddroid97/meddroid-v9-hackathon-data` (`train.parquet`); no se proporciona URL directa en la informacion disponible
- Codigo de construccion de datos (`build_sft.py`): incluido en el cuaderno publico de Kaggle del autor; no se proporciona URL directa en la informacion disponible
