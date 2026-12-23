# Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview

## Resumen

NeuralTranslate Nahuatl Qwen3.5-4B RL11 (Wave-3 GSPO Champion, Preview) es un modelo de traduccion automatica especializado en nahuatl y sus variantes vivas, desarrollado por Thermostatic mediante ajuste fino con aprendizaje por refuerzo (GSPO) sobre el modelo base Qwen/Qwen3.5-4B. El modelo traduce entre espanol o ingles y varias variantes del nahuan (nhe, nhw, azz, nlv, nhn, nci, ppl, entre otras), con especial enfasis en la direccion espanol a nahuatl y en el cumplimiento de la ortografia INALI.

Con 4.539.265.536 parametros (aproximadamente 4,5 mil millones) y un repositorio de 9,1 GB en formato safetensors, el modelo se posiciona como una alternativa compacta frente a sistemas de traduccion de mayor tamano como MADLAD-400 o el propio modelo de 35B-A3B del mismo autor. Su relevancia radica en que alcanza 32,42 de ChrF en el benchmark oficial AmericasNLP es→nah, superando en 5,17 puntos el SOTA publicado en 2023 (27,25), y en que sirve como columna vertebral para otros modelos del ecosistema Tlahtolli (embeddings y sintesis).

Se trata de una version preview, por lo que el propio autor recomienda migrar a la variante KLSDOA para obtener la mayor precision en traduccion de un solo disparo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 (aproximadamente 4,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se asume bf16/fp16 por el tamano del repo de 9,1 GB) |
| Idiomas soportados | nah, nhe, nhw, azz, nlv, nhn, nci, ppl, es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,5B de parametros, y se ajusta mediante un pipeline de post-entrenamiento en varias etapas. La etapa final documentada es RL11 (Wave-3), basada en GSPO (Group Sequence Policy Optimization), una variante de aprendizaje por refuerzo aplicada sobre un "Stage-2 SFT Soup" previo. El autor reporta una mejora de +2,06 chrF++ respecto al modelo SFT de etapa 2, lo que situa el modelo en 34,22 en el conjunto de desarrollo sin fuga de datos y 33,72 en el conjunto de test bloqueado.

El entrenamiento se realizo sobre corpus nahuan seculares y vivos auditados, con un 0% de objetivos sinteticos en nahuatl y un 0% de fuga de benchmarks, verificado mediante LeakGuardV4 (deduplicacion NFKD + INALI contra todos los splits de desarrollo, test y contraste). El conjunto de evaluacion de desarrollo comprende 14 splits y 2.100 frases (AmericasNLP 2021 dev es↔nah y Meta BOUQuET dev en tres variedades vivas: nhe, azz, nlv, por direccion es y en). El test bloqueado, nunca utilizado durante el entrenamiento ni la seleccion de hiperparametros, comprende 12 splits y 3.600 frases de Meta BOUQuET test. El autor indica que el modelo se ejecuta con `enable_thinking=False` en los ejemplos de inferencia, lo que sugiere que el modelo base dispone de etiquetas think que se desactivan para la tarea de traduccion.

## Capacidades

- Traduccion automatica entre espanol o ingles y multiples variantes del nahuan (nah, nhe, nhw, azz, nlv, nhn, nci, ppl), en ambas direcciones.
- Traduccion con variante explicita indicada en el prompt (por ejemplo, "nahuatl de la Huasteca Oriental (nhe)").
- Generacion de texto conversacional y formato de chat mediante plantilla de chat.
- Soporte de decodificacion greedy y de generacion multi-borrador (multi-draft) con reordenacion mediante un modelo de estimacion de calidad (QE-4B), segun los resultados reportados.
- Capacidad de traduccion en dos direcciones con rendimiento asimetrico: mejor en nahuatl→espanol/ingles (38,54 en dev) que en espanol/ingles→nahuatl (29,90 raw / 33,15 con normalizacion INALI en dev).
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Traduccion de documentacion oficial y administrativa al nahuatl: el modelo puede traducir textos del espanol a variedades especificas indicadas en el prompt, con normalizacion ortografica INALI, lo que resulta adecuado para materiales publicos dirigidos a comunidades nahuahablantes.
- Localizacion de interfaces y contenidos digitales: integrable en pipelines de localizacion para generar versiones en nahuatl de cadenas de texto, con la ventaja de un modelo de 4,5B que cabe en una GPU de consumo.
- Traduccion inversa de corpus historicos o etnograficos: la direccion nahuatl→espanol obtiene 38,54 chrF++ en desarrollo, el mejor resultado del modelo, lo que lo hace util para digitalizar y traducir textos en nahuatl moderno.
- Sistemas de atencion ciudadana multilingue: el modelo puede gestionar peticiones en espanol y responder en la variante de nahuatl del usuario, aprovechando su formato conversacional y su soporte de plantilla de chat.
- Investigacion en traduccion de lenguas de bajos recursos: sirve como punto de partida reproducible (licencia Apache 2.0, pesos abiertos) para experimentos de ajuste fino con GSPO u otras tecnicas de RL en lenguas indigenas.
- Generacion de datos paralelos: el modelo puede producir traducciones candidatas para construir corpus paralelos espanol-nahuatl, que luego se filtran con el modelo de reordenacion QE-4B del mismo ecosistema.
- Evaluacion comparativa de sistemas de traduccion: al publicar resultados con el pipeline exacto de sacrebleu y prompts sin modificar, permite reproducir y comparar frente a MADLAD-400 o ByT5-Large en tareas de lenguas indigenas.

## Benchmarks y rendimiento

Los resultados publicados por el autor, evaluados con el mismo pipeline de sacrebleu y prompts por defecto sin modificar, son los siguientes (chrF++ salvo indicacion):

| Modelo | Parametros | Decodificacion | Dev ALL (14 splits) | Dev →NAH (Raw / INALI) | Dev NAH→ | Test bloqueado ALL (3.600 frases) | Test →NAH (Raw / INALI) | Test NAH→ | AMNLP es→nah (ChrF) |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| Routed KL-SDOA v2-337 + v2-318 | 2×4B | Greedy | 35,64 | 32,21 / 33,75 | 39,06 | 35,23 | 32,27 / 33,37 | 38,18 | 31,37 |
| KL-SDOA v2-318 (monolitico) | 4B | Greedy | 35,33 | 31,61 / 33,09 | 39,06 | 35,06 | 31,95 / 32,91 | 38,18 | 30,54 |
| KL-SDOA v2-337 (especialista →NAH) | 4B | Greedy | 35,12 | 32,21 / 33,75 | 38,03 | 34,84 | 32,27 / 33,37 | 37,41 | 31,37 |
| EvoMerge-4B Round-2 | 4B | Greedy | 35,01 | 30,92 / 32,96 | 39,09 | no disponible | no disponible | no disponible | 30,72 |
| NeuralTranslate 35B-A3B Preview | 35B (3B activos) | MBR@8 | 34,44 | 29,34 / 32,85 | 39,53 | 33,34 | 28,45 / 32,13 | 38,24 | 34,93 |
| EvoMerge-4B Round-1 | 4B | Greedy | 34,33 | 30,31 / 33,45 | 38,35 | no disponible | no disponible | no disponible | 32,20 |
| RL11-4B Preview (este modelo) | 4B | Greedy | 34,22 | 29,90 / 33,15 | 38,54 | 33,72 | 29,71 / 32,92 | 37,74 | 32,42 |
| NeuralTranslate 35B-A3B Preview | 35B (3B activos) | Greedy | 33,94 | 28,58 / 32,15 | 39,30 | 32,84 | 27,84 / 31,47 | 37,84 | 33,94 |
| Qwen3.5-4B Preview (Stage-2 Soup) | 4B | Greedy | 32,16 | 26,18 / 29,27 | 38,15 | 32,12 | 27,22 / 30,00 | 37,02 | no disponible |
| ByT5-Large Preview | 1,23B | beam=5 | 29,36 | 25,47 / 27,90 | 33,25 | 29,07 | 25,15 / 27,42 | 32,99 | 28,80 |
| SOTA publicado AmericasNLP 2023 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 27,25 |
| google/madlad400-3b-mt | 3B | beam=4 | 18,34 | 15,19 / 17,16 | 21,49 | 17,54 | 14,16 / 16,40 | 20,92 | 18,69 |
| google/madlad400-10b-mt | 10B | beam=4 | 17,75 | 16,09 / 17,84 | 19,41 | 17,18 | 15,45 / 17,34 | 18,91 | 17,95 |

Resultados adicionales reportados para este modelo:

| Metrica | Valor |
|---|---|
| Multi-draft SEL32_OOF (QE-4B reranked) en test bloqueado, ALL | 34,94 |
| Multi-draft →NAH | 30,84 |
| Multi-draft NAH→ | 39,05 |
| Intervalo de confianza al 95% frente a greedy | [+0,99, +1,40] |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9-10 GB para los 4,54B de parametros, mas el overhead de activaciones y KV cache. El repositorio ocupa 9,1 GB.
- En cuantizacion de 8 bits, el peso del modelo rondaria los 4,5-5 GB; en 4 bits, unos 2,5-3 GB. No obstante, el autor no publica cuantizaciones oficiales.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) permite ejecutar el modelo en bf16 con holgura; una RTX 4080 (16 GB) o RTX 4070 Ti (12 GB) es suficiente en bf16 para secuencias cortas o en cuantizacion de 8 bits; una RTX 4060 Ti (16 GB) o RTX 3060 (12 GB) requiere cuantizacion.
- GPU de datacenter: A100 40/80 GB, H100 80 GB y L40S son compatibles sin restricciones.
- Opciones de despliegue: el ejemplo oficial usa `transformers >= 5.0` con `AutoModelForImageTextToText` y `trust_remote_code=True`, lo que implica que el modelo se carga con la clase de modelo multimodal de transformers aunque la tarea es de texto. No se documentan integraciones con vLLM, TGI, llama.cpp u Ollama, y no hay GGUF publicado.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El ejemplo de generacion usa `max_new_tokens=160` y decodificacion greedy, lo que sugiere respuestas cortas de traduccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Test bloqueado ALL / AMNLP ChrF) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| RL11-4B Preview (este modelo) | 4,54B | no disponible | 33,72 / 32,42 | Apache 2.0 | Hugging Face, safetensors |
| KL-SDOA v2-318 (mismo autor) | 4B | no disponible | 35,06 / 30,54 | Apache 2.0 (segun el ecosistema) | Hugging Face, safetensors |
| NeuralTranslate 35B-A3B Preview (mismo autor) | 35B (3B activos) | no disponible | 33,34 / 34,93 | Apache 2.0 (segun el ecosistema) | Hugging Face |
| google/madlad400-3b-mt | 3B | no disponible | 17,54 / 18,69 | Apache 2.0 | Hugging Face, abierto |
| google/madlad400-10b-mt | 10B | no disponible | 17,18 / 17,95 | Apache 2.0 | Hugging Face, abierto |
| ByT5-Large Preview | 1,23B | no disponible | 29,07 / 28,80 | Apache 2.0 | Hugging Face |

La comparativa muestra que el modelo supera ampliamente a MADLAD-400 (tanto en version 3B como 10B) en todas las metricas de traduccion al nahuatl y desde el nahuatl, pese a tener un tamano intermedio. Frente a ByT5-Large, gana en todas las direcciones y en el benchmark AmericasNLP. Dentro del ecosistema del mismo autor, el modelo queda por debajo de las variantes KL-SDOA y EvoMerge en chrF++ general, pero obtiene un ChrF AmericasNLP (32,42) superior al de KL-SDOA v2-318 (30,54) y v2-337 (31,37), aunque inferior al del modelo 35B-A3B (34,93). El modelo de 35B-A3B, pese a tener 35B parametros totales con 3B activos, obtiene resultados generales ligeramente inferiores en test bloqueado (33,34 frente a 33,72), lo que refuerza la eficiencia del ajuste RL sobre 4B.

## Limitaciones y advertencias

- Es una version preview: el propio autor recomienda usar KLSDOA para la mayor precision de traduccion de un solo disparo, por lo que no debe considerarse la version final del modelo.
- Rendimiento asimetrico: la direccion →NAH es notablemente inferior (29,71 raw / 32,92 INALI en test) a la direccion NAH→ (37,74), por lo que la traduccion hacia nahuatl requiere normalizacion INALI para alcanzar resultados competitivos.
- Cobertura limitada de variedades: el modelo se evalua en tres variedades vivas (nhe, azz, nlv) y declara soporte para otras (nah, nhw, nhn, nci, ppl), pero el rendimiento por variedad individual no se detalla completamente en la informacion disponible.
- Riesgo de alucinacion en traduccion: como todo modelo generativo, puede producir traducciones plausibles pero incorrectas, especialmente en frases largas o fuera del dominio de entrenamiento.
- Sesgos de dominio: el entrenamiento usa corpus nahuan seculares y vivos; el rendimiento en textos historicos, religiosos o tecnicos especializados no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene sus propios terminos que deben verificarse antes de redistribuir derivados.
- Requisito tecnico: la carga requiere `transformers >= 5.0` y `trust_remote_code=True` con la clase `AutoModelForImageTextToText`, lo que puede complicar el despliegue en entornos con versiones anteriores.
- No hay cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo sin conversion manual.
- No se documenta la longitud de contexto del modelo, dato relevante para tareas de traduccion de documentos largos.
- El autor indica que las etiquetas think del modelo base se desactivan en inferencia; si se activan, el comportamiento no esta documentado.
- El modelo no esta evaluado en tareas distintas de la traduccion; no debe asumirse capacidad de razonamiento, codigo o tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview
- Modelo recomendado por el autor (KLSDOA): https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-klsdoa-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- AmericasNLP (benchmark oficial): https://americasnlp.github.io/2021/ (referencia del benchmark citado; no se proporciona enlace directo en la informacion disponible)
- Meta BOUQuET (dataset de evaluacion): no se proporciona enlace directo en la informacion disponible
