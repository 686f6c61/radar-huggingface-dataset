# Thermostatic/neuraltranslate-nahuatl-byt5-large-preview

## Resumen

NeuralTranslate Nahuatl ByT5-Large Preview es un modelo de traduccion automatica neuronal encoder-decoder de tipo byte-level, desarrollado por el usuario Thermostatic y afinado a partir de `google/byt5-large`. Su proposito es la traduccion entre castellano e ingles y ocho variedades de la familia linguistica nahua (nahuatl clasico y moderno, pipil y otras variantes identificadas por codigos ISO como `nah`, `nhe`, `nhw`, `azz`, `nlv`, `nhn`, `nci` y `ppl`). El modelo emplea una arquitectura T5 sin tokenizador (ByT5), lo que le permite procesar texto a nivel de byte y manejar de forma robusta ortografias ruidosas, variantes no vistas y diacriticos poco consistentes.

Con 1.228.183.552 parametros (aproximadamente 1,23 mil millones) y un tamano de repositorio de 4,9 GB en formato safetensors, se posiciona como una alternativa compacta frente a modelos de traduccion multilingue de mayor tamano como MADLAD-400. Segun la model card, alcanza 29,36 chrF++ en un conjunto de desarrollo sin fuga de datos y 29,07 chrF++ en el test bloqueado de Meta BOUQuET, superando a MADLAD-400-10B-MT en +11,89 chrF++ y al SOTA publicado de AmericasNLP 2023 en +1,55 chrF. Es relevante ahora porque cubre un nicho de lenguas indigenas con pocos recursos donde los modelos generalistas rinden mal, y lo hace con una huella de memoria moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder byte-level (ByT5) |
| Parametros totales | 1.228.183.552 (1,23B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `max_length=512` en entrada y `max_new_tokens=256` en salida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo usa `torch.bfloat16`) |
| Idiomas soportados | nah, nhe, nhw, azz, nlv, nhn, nci, ppl, es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 4,9 GB) |

## Arquitectura y entrenamiento

El modelo es un ByT5-Large: un transformer encoder-decoder de tipo T5 que opera directamente sobre bytes UTF-8 en lugar de sobre tokens subword. Al prescindir de tokenizador, evita problemas de segmentacion en lenguas con ortografia variable o poco normalizada, algo especialmente util en nahuatl, donde conviven convenciones coloniales, modernas e INALI. La model card no detalla el numero de cabezas de atencion ni la dimension oculta, pero al derivar de `google/byt5-large` se corresponde con la configuracion estandar de ese checkpoint.

El entrenamiento se describe en dos fases. La primera es un preentrenamiento continuado (CPT) con corrupcion de spans a nivel de byte sobre 307.000 documentos nahuas, aplicando el esquema de Xue et al. 2022 con un 15 % de ruido y una longitud media de span de 20 bytes. La segunda fase es un ajuste supervisado de traduccion automatica (MT SFT) sobre 143.258 pares paralelos con fuga cero, usando `label_smoothing=0.1`. La model card declara un 0 % de objetivos sinteticos en nahuatl y un 0 % de fuga de benchmarks, verificado con un pipeline propio denominado LeakGuardV4 con deduplicacion NFKD e INALI frente a todos los splits de desarrollo, test y contraste. No se menciona el uso de RLHF ni DPO en esta variante.

## Capacidades

- Traduccion automatica bidireccional entre castellano o ingles y ocho variedades nahuas (`es↔nah`, `en↔nah` y variantes `nhe`, `azz`, `nlv`, etc.).
- Procesamiento byte-level sin tokenizador, lo que aporta robustez ante erratas, variantes ortograficas y caracteres diacriticos inconsistentes.
- Generacion de texto condicionada por prompt con prefijo del tipo `translate es to nah (azz): ...`.
- Decodificacion configurable: la model card reporta resultados con `beam=5` y modo greedy, y menciona reranking externo con un modelo de calidad (`Tlahtolli-QE-4B`) que mejora +0,36 chrF++ sobre beam-8 top-1.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al conjunto de idiomas listado; no hay indicacion de soporte para otras lenguas fuera de las diez declaradas.

## Casos de uso

- Traduccion de documentacion administrativa y educativa al nahuatl: el modelo puede traducir textos en castellano a variedades modernas (`nhe`, `azz`, `nlv`) para programas publicos o materiales escolares, aprovechando su robustez ante ortografias no normalizadas.
- Digitalizacion y traduccion de corpus coloniales: al operar a nivel de byte, tolera grafias historicas irregulares y diacriticos inconsistentes, lo que facilita traducir actas, cronicas o testamentos en nahuatl clasico hacia castellano.
- Sistemas de atencion ciudadana bilingue: integrado como servicio de traduccion en un backend (por ejemplo, con `transformers` y `AutoModelForSeq2SeqLM`), permite atender consultas en nahuatl y responder en castellano con latencia moderada en GPU pequena.
- Herramientas de preservacion linguistica: generacion de pares paralelos y glosarios para variedades con pocos recursos, usando el modelo como traductor base y un modelo de calidad (QE) para filtrar y priorizar candidatos.
- Investigacion en traduccion de lenguas indigenas: el modelo sirve como linea base reproducible con metricas publicadas (chrF++ en dev y test bloqueado, ChrF oficial de AmericasNLP) para comparar nuevas tecnicas de aumento de datos o ajuste fino.
- Despliegue en entornos con recursos limitados: con 1,23B parametros y pesos en bfloat16 (aproximadamente 2,5 GB), cabe en GPU de consumo y en CPU para traduccion por lotes no interactiva, lo que lo hace viable en laboratorios o instituciones sin infraestructura de gran escala.
- Traduccion de subtitulos o contenido breve en ingles hacia nahuatl: el soporte `en↔nah` permite localizar material audiovisual o articulos divulgativos a variedades nahuas concretas.

## Benchmarks y rendimiento

La model card reporta una tabla comparativa evaluada con el mismo pipeline de `sacrebleu` y prompts por defecto. Los datos relevantes para este modelo son los siguientes (chrF++ salvo indicacion):

| Modelo | Parametros | Decodificacion | Dev ALL (14 splits) | Dev →NAH (Raw / INALI) | Dev NAH→ | Locked Test ALL (3.600 sents) | Test →NAH (Raw / INALI) | Test NAH→ | AMNLP es→nah (ChrF) |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| ByT5-Large Preview (este modelo) | 1,23B | beam=5 | 29,36 | 25,47 / 27,90 | 33,25 | 29,07 | 25,15 / 27,42 | 32,99 | 28,80 |
| AmericasNLP 2023 SOTA publicado | — | — | — | — | — | — | — | — | 27,25 |
| google/madlad400-3b-mt | 3B | beam=4 | 18,34 | 15,19 / 17,16 | 21,49 | 17,54 | 14,16 / 16,40 | 20,92 | 18,69 |
| google/madlad400-10b-mt | 10B | beam=4 | 17,75 | 16,09 / 17,84 | 19,41 | 17,18 | 15,45 / 17,34 | 18,91 | 17,95 |

La model card tambien menciona que con reranking mediante `Tlahtolli-QE-4B` el modelo alcanza 29,55 chrF++ en desarrollo (+0,36 sobre beam-8 top-1). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo esta orientado exclusivamente a traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en bfloat16 o float16 para los pesos; con overhead de activaciones y beams, entre 3 y 4 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3060, RTX 4060, RTX 4090; tambien A100, H100 o L4 para despliegue en servidor.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo, RTX 3050 8GB, RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (ejemplo oficial en la model card); no se documentan conversiones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI, aunque al ser un T5 estandar es compatible con frameworks que soportan encoder-decoder de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card menciona que es adecuado para CPU o GPU pequenas, pero no aporta cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (chrF++ dev / test) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| NeuralTranslate Nahuatl ByT5-Large Preview | 1,23B | no disponible | 29,36 / 29,07 | Apache 2.0 | Hugging Face |
| NeuralTranslate Nahuatl Qwen3.5-4B KL-SDOA Preview | 4B | no disponible | 35,33 / 35,06 | no disponible en la informacion | Hugging Face |
| NeuralTranslate Nahuatl 35B-A3B Preview | 35B (3B activos) | no disponible | 34,44 (MBR@8) / 33,34 | no disponible en la informacion | Hugging Face |
| google/madlad400-3b-mt | 3B | no disponible | 18,34 / 17,54 | Apache 2.0 (segun el modelo base) | Hugging Face |
| google/madlad400-10b-mt | 10B | no disponible | 17,75 / 17,18 | Apache 2.0 (segun el modelo base) | Hugging Face |

El ByT5-Large es la opcion mas ligera del ecosistema NeuralTranslate y ofrece una calidad muy superior a MADLAD-400 pese a tener menos parametros, a costa de quedar por debajo del modelo Qwen3.5-4B del mismo autor (aproximadamente 6 chrF++ menos). Su ventaja frente a los modelos basados en Qwen es el enfoque byte-level y la ausencia de tokenizador, que simplifica el manejo de ortografias ruidosas.

## Limitaciones y advertencias

- La model card etiqueta el modelo como "preview", por lo que puede haber cambios en versiones posteriores y no se garantiza estabilidad de la API ni de los pesos.
- Riesgo de alucinacion en traduccion: como todo modelo seq2seq, puede generar traducciones plausibles pero incorrectas en frases largas o con vocabulario especializado; la model card no reporta tasas de error humano.
- Cobertura limitada a diez idiomas y a las variedades nahuas declaradas; no se garantiza buen rendimiento en otras lenguas indigenas ni en nahuatl con ortografias muy alejadas de las del entrenamiento.
- Sesgos conocidos: no se documentan analisis de sesgo en la informacion proporcionada; el corpus de entrenamiento procede de fuentes seculares auditadas, pero no se detalla su composicion demografica ni dialectal completa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `google/byt5-large` tiene su propia licencia que conviene verificar antes de redistribuir o desplegar en produccion.
- Limitaciones de contexto: no se especifica la longitud maxima de contexto; el ejemplo usa 512 bytes de entrada, y al ser byte-level la longitud efectiva en caracteres es menor que en modelos con tokenizador.
- El rendimiento reportado depende de prompts especificos (`translate es to nah (azz): ...`); usar otros formatos puede degradar la calidad.
- No se documentan resultados de benchmarks fuera de traduccion, por lo que no debe asumirse capacidad de razonamiento, codigo o matematicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-byt5-large-preview
- Modelo base: https://huggingface.co/google/byt5-large
- Modelo flagship 4B del mismo autor: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-klsdoa-preview
- Modelo MADLAD-400-3B-MT: https://huggingface.co/google/madlad400-3b-mt
- Modelo MADLAD-400-10B-MT: https://huggingface.co/google/madlad400-10b-mt
