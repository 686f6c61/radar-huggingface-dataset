# sag-uniroma2/FrameGemma-3-4b-it-FN17-Multilingual

## Resumen

FrameGemma-3-4b-it-FN17-Multilingual es un ajuste fino por LoRA del modelo google/gemma-3-4b-it, desarrollado por el grupo SAG de la Università degli Studi di Roma Tor Vergata (sag-uniroma2). El modelo adapta el Gemma 3 de 4.300 millones de parametros a tareas de semantica de marcos (frame semantics) derivadas de FrameNet 1.7, con datos de instrucciones en ingles, italiano y urdu. Forma parte del estudio FrameLLaMA-Multilingual, publicado en Findings of EACL 2027, que investiga como el idioma de los datos de entrenamiento afecta al razonamiento semantico cross-lingue.

El modelo resuelve tareas de inferencia de lenguaje natural (NLI) y respuesta a preguntas sobre marcos semanticos: definiciones de marcos, elementos de marco, unidades lexicas, ejemplos anotados y relaciones entre marcos. Se entreno sobre 827.700 instancias (276.000 por idioma) que cubren 1.221 marcos de FrameNet y 40 familias de tareas, con preguntas abiertas, de si/no y de eleccion multiple.

Es relevante ahora porque el paper compara este modelo de 4B con el de 12B de la misma familia y documenta un resultado contraintuitivo: en el modelo pequeno la adaptacion reduce la precision en NLI, mientras que en el de 12B la mejora ligeramente. El modelo se publica por completitud y para permitir la comparacion, no como una mejora de rendimiento sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 3), con torre de vision congelada |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso configura max_model_len=4096) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en, it, ur |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (transformers); adaptador LoRA fusionado en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer decoder-only de 4.300 millones de parametros con capacidades multimodales (image-text-to-text) y una torre de vision que en este ajuste se mantiene congelada. La adaptacion consiste en un LoRA de rango 8, alpha 8 y dropout 0,1 aplicado sobre las proyecciones de self-attention del modelo de lenguaje. El adaptador se fusiona posteriormente en el modelo base, por lo que el checkpoint publicado contiene los pesos completos y no requiere cargar el adaptador por separado. Se utiliza la plantilla de chat de Gemma 3.

Los datos de entrenamiento provienen del dataset FrameLLaMA-Multilingual-Instructions (train_multilingual.json, 827.700 instancias), construido a partir de FrameNet 1.7 con 1.221 marcos y 40 familias de tareas. Cada instancia tiene los campos Instruction, Question, Answer y Task Family. Los textos en italiano y urdu son traducciones automaticas en las que los nombres de FrameNet (por ejemplo, Killing o Victim) se mantienen sin traducir. No se documenta en la informacion disponible el uso de RLHF o DPO; el ajuste es supervisado sobre datos de instrucciones. La configuracion de entrenamiento esta disponible en el repositorio GitHub del proyecto (configs/adaptation/).

## Capacidades

- Generacion de texto conversacional con la plantilla de chat de Gemma 3 (un turno de usuario en la evaluacion).
- Razonamiento semantico sobre marcos de FrameNet: definiciones de marcos, elementos de marco, unidades lexicas, ejemplos anotados y relaciones entre marcos.
- Inferencia de lenguaje natural (NLI) en ingles, italiano y urdu, con salida restringida a las etiquetas E (entailment), C (contradiction) y N (neutral).
- Respuesta a preguntas en formato abierto, de si/no y de eleccion multiple sobre contenido frame-semantico.
- Capacidades multilingues limitadas a los tres idiomas de entrenamiento (en, it, ur).
- Capacidades multimodales heredadas del modelo base (image-text-to-text), aunque la torre de vision no se ajusto y la evaluacion del paper se centra en texto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de adaptacion cross-lingue: el modelo sirve como punto de comparacion frente al Gemma 3 4B base y al modelo de 12B de la misma familia para estudiar el efecto del tamano en la adaptacion frame-semantica.
- Clasificacion NLI en italiano: con el prompt del paper y temperatura 0, el modelo emite una unica letra (E, C o N), lo que permite integrarlo en pipelines de evaluacion de inferencia sobre pares premisa-hipotesis en italiano.
- Anotacion asistida de marcos semanticos: dado un texto y una definicion de marco, el modelo puede responder preguntas sobre elementos de marco y unidades lexicas, apoyando tareas de anotacion en linguistica computacional.
- Investigacion en semantica de marcos: permite reproducir los experimentos de FrameLLaMA-Multilingual sobre el subconjunto de 4B y validar los resultados de las tablas del paper.
- Docencia y prototipado en PLN: al ser un modelo de 4B con licencia Gemma, es adecuado para entornos academicos que necesitan un modelo pequeno ajustado a una tarea semantica concreta.
- Generacion de preguntas y respuestas sobre FrameNet: el dataset de entrenamiento cubre 40 familias de tareas, lo que permite generar items de evaluacion sobre marcos, elementos y relaciones para construir bancos de preguntas.
- Despliegue en infraestructura modesta: con 4.300 millones de parametros y pesos en safetensors, puede servirse con vLLM en una unica GPU, como muestra el ejemplo del autor con max_model_len=4096.

## Benchmarks y rendimiento

Resultados de precision en NLI (accuracy) reportados en el paper (tablas 4, 7 y 8). Los valores mejores que el modelo base aparecen en negrita en la model card; en este modelo pequeno no hay ninguno.

| Setting | Modelo | XNLI-EN | XNLI-UR | MT-MNLI-IT | Avg. |
|---|---|---:|---:|---:|---:|
| Zero-shot | Base (Gemma 3 4B it) | 0,73 | 0,48 | 0,64 | 0,62 |
| Zero-shot | Este modelo | 0,66 | 0,48 | 0,56 | 0,57 |
| Three-shot | Base (Gemma 3 4B it) | 0,76 | 0,52 | 0,66 | 0,65 |
| Three-shot | Este modelo | 0,72 | 0,48 | 0,61 | 0,60 |

El autor indica explicitamente que, para este modelo de 4B, la adaptacion reduce la precision en NLI, mientras que el modelo de 12B de la misma familia mejora ligeramente. Con solo dos tamanos comparados, no se puede inferir una ley de escalado general. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 4.300 millones de parametros en precision completa (fp16/bf16) requiere del orden de 8,6 GB solo para los pesos, a los que hay que sumar cache KV y overhead; el tamano del repositorio es de 8,6 GB.
- GPU recomendadas: no especificadas por el autor. El ejemplo de uso emplea vLLM, que requiere GPU. Por tamano, una A100, H100 o L40S son opciones holgadas; una RTX 4090 (24 GB) deberia poder alojar el modelo en bf16 con contexto moderado.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 16-24 GB en bf16 o cuantizado, aunque el autor no publica requisitos oficiales ni variantes cuantizadas.
- Opciones de despliegue: vLLM (documentado en la model card con LLM y SamplingParams); transformers (libreria declarada); text-generation-inference (tag endpoints_compatible). No se documentan GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NLI Avg. (zero-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrameGemma-3-4b-it-FN17-Multilingual | 4,3B | no disponible | 0,57 | Gemma | Hugging Face (108 descargas) |
| google/gemma-3-4b-it (base) | 4,3B | no disponible | 0,62 | Gemma | Hugging Face |
| Modelo de 12B de la familia FrameLLaMA-Multilingual | no disponible | no disponible | mejora ligera sobre su base (segun el paper) | Gemma | referenciado en el paper |

La comparativa se limita a los modelos evaluados en el paper. No se dispone de datos de otros modelos NLI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- En el modelo de 4B la adaptacion empeora la precision en NLI respecto al modelo base en las tres configuraciones evaluadas; el autor lo publica por completitud y comparacion, no como mejora.
- Los textos en italiano y urdu son traducciones automaticas de los datos en ingles, con los nombres de FrameNet sin traducir; esto puede introducir artefactos de traduccion.
- La evaluacion se limita a tres idiomas (en, it, ur) y a tareas NLI y QA frame-semanticas; no hay datos de rendimiento en otras tareas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un ajuste sobre un modelo de 4B, es esperable en generacion abierta, aunque el uso recomendado restringe la salida a una letra.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Gemma Terms of Use: impone restricciones para uso comercial que deben revisarse antes de desplegar el modelo en produccion.
- La torre de vision esta congelada, por lo que las capacidades multimodales no se han adaptado a la tarea frame-semantica.
- El contexto maximo no se declara en la model card; el ejemplo de vLLM fija max_model_len=4096, que no debe confundirse con el contexto nativo del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sag-uniroma2/FrameGemma-3-4b-it-FN17-Multilingual
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/sag-uniroma2/FrameLLaMA-Multilingual-Instructions
- Repositorio GitHub: https://github.com/crux82/FrameLLaMA-Multilingual
- Paper (Findings of EACL 2027): Multilingual Frame-Semantic Adaptation for Cross-Lingual Semantic Reasoning, Shahid Iqbal Rai, Roberto Basili, Danilo Croce
- Trabajo previo (ACL 2026, solo ingles): https://aclanthology.org/2026.acl-short.55/
- Codigo del trabajo previo: https://github.com/crux82/FrameLLaMA
- vLLM: https://github.com/vllm-project/vllm
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
