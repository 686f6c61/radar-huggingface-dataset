# turkishai/ufakzeka-2-base

## Resumen

ufakzeka-2-base es el modelo base de ufakzeka-2, un modelo de lenguaje con sesgo hacia el turco y 1.507.483.456 parámetros (aproximadamente 1,51 mil millones), desarrollado por ufak AI a partir de Qwen/Qwen3.5-2B-Base. Consiste en el checkpoint resultante de sustituir el vocabulario original del modelo Qwen por uno de 65.536 tokens que incorpora 20.000 tokens nuevos aprendidos de texto turco, y continuar el preentrenamiento con 35.000 millones de tokens, aproximadamente el 70 % de ellos en turco.

El modelo se distribuye en bf16 para transformers y corresponde al paso 33.378 del entrenamiento. No ha recibido entrenamiento de chat, instrucciones, preferencias ni aprendizaje por refuerzo: es un modelo de continuación de texto sin plantilla de chat. Su relevancia radica en que ofrece un punto de partida adaptado al turco para preentrenamiento continuado, ajuste fino e investigación, y sirve de base para todas las etapas de postentrenamiento del modelo conversacional ufakai/ufakzeka-2.

El repositorio ocupa 3,0 GB y la licencia es Apache 2.0. Según la model card, el vocabulario reconstruido y los filtros de datos y entrenamiento están disponibles en un repositorio de código público, y existe un artículo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformers); detalles internos no disponibles |
| Parametros totales | 1.507.483.456 (aprox. 1,51 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este checkpoint; no se publica GGUF del modelo base |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B-Base y conserva su parte de texto. La intervención principal es la reconstrucción del vocabulario: se reemplazó por uno de 65.536 tokens que añade 20.000 tokens nuevos aprendidos de texto turco. A continuación se realizó un preentrenamiento continuado con 35.000 millones de tokens, aproximadamente el 70 % en turco, hasta el paso 33.378.

Los conjuntos de datos declarados incluyen HuggingFaceFW/fineweb-2, HuggingFaceFW/fineweb-edu, HuggingFaceTB/finemath, openbmb/UltraData-Stack-v3-L2, HPLT/HPLT3.0, HPLT/DocHPLT-v3-clean, HuggingFaceFW/finepdfs-edu, turkish-nlp-suite/AkademikDerlem, BILGEM-AI/BILGE-Synthetic-Stories, BILGEM-AI/BILGE-Synthetic-Web, BILGEM-AI/BILGE-Synthetic-Math, epfml/FineWeb2-HQ-QA, nvidia/OpenMathReasoning y nvidia/Nemotron-SFT-Math-v4. No se ha aplicado RLHF, DPO ni ningún otro entrenamiento de preferencias o instrucciones.

## Capacidades

- Continuación de texto en turco e inglés (modelo base, sin instrucciones).
- Generación de texto libre a partir de un prefijo; en el ejemplo de la model card completa correctamente la concordancia de persona verbal en turco.
- Conocimiento del turco reforzado mediante vocabulario ampliado y preentrenamiento continuado mayoritariamente en turco.
- Capacidades matemáticas en turco superiores al modelo base original en las pruebas citadas (GSM8K-TR, matemáticas turcas no vistas, gsm8k-tr few-shot).
- Capacidades de razonamiento y sentido común en turco superiores al modelo original en ARC-TR, HellaSwag-TR, PIQA-TR y XCOPA tr.
- Comprensión lectora en turco medida con XQuAD-tr (mejor F1 que el modelo original).
- No soporta chat, tool calling, function calling ni agentes: no se ha entrenado para ello y no incluye plantilla de chat.
- No dispone de entrenamiento de seguridad.

## Casos de uso

- Preentrenamiento continuado en turco: el modelo es un punto de partida ya adaptado al turco (vocabulario ampliado y 35.000 millones de tokens vistos), por lo que se puede seguir entrenando con corpus específicos de dominio sin partir de un modelo genérico.
- Ajuste fino supervisado para tareas turcas concretas: por ejemplo, clasificación o generación de textos administrativos, educativos o periodísticos, aprovechando el vocabulario turco ampliado.
- Investigación lingüística sobre morfología turca: el modelo completa concordancias de persona y afijos; puede usarse para estudiar cómo modela la morfología con el conjunto turkish-nlp-suite/turkish-morph-analysis.
- Generación de texto en turco para análisis exploratorio: continuación de frases y párrafos para evaluar estilos o patrones lingüísticos en corpus de investigación.
- Base para construir un modelo conversacional: es el punto de partida del que se derivaron todas las etapas de postentrenamiento de ufakai/ufakzeka-2; sirve para reproducir o modificar ese proceso.
- Evaluación comparativa de tokenizadores: permite comparar el efecto de un vocabulario de 65.536 tokens con 20.000 tokens turcos frente al vocabulario original de Qwen3.5-2B-Base.
- Investigación sobre matemáticas en turco: los datos incluyen FineMath, OpenMathReasoning y Nemotron-SFT-Math-v4, y el modelo supera al original en GSM8K-TR y matemáticas turcas no vistas.

## Benchmarks y rendimiento

Resultados publicados en la model card (modelo base, formulario de continuación):

| Benchmark | ufakzeka-2-base | Qwen3.5-2B-Base sin podar |
|---|---|---|
| MBPP+ (pass@1) | 4,0 | 43,4 |
| HumanEval+ | 17,1 | 29,3 |
| XQuAD-tr: "metinde yok" en preguntas sin respuesta (4 ejemplos, %) | 23,0 | 90,7 |

Otros datos citados sin cifras: el modelo está por debajo de Qwen3.5-2B-Base en todas las tareas en inglés y de código evaluadas, en Global-MMLU tr, en Belebele y en la respuesta "metinde yok" a preguntas sin respuesta de XQuAD-tr; está por encima en ARC-TR, GSM8K-TR, HellaSwag-TR, PIQA-TR, XCOPA tr, gsm8k-tr few-shot, matemáticas turcas no vistas y XQuAD-tr F1, y a la par en TurkishMMLU. Un cooldown de la misma longitud sobre los datos principales alcanza MBPP+ 23,0 y 39,3 % de "metinde yok". El modelo conversacional ufakai/ufakzeka-2 alcanza MBPP+ 39,2, HumanEval+ 29,3 y 99,7 % de "metinde yok" tras el postentrenamiento. No se publican más cifras numéricas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,51 mil millones de parámetros en bf16, los pesos ocupan aproximadamente 3,0 GB; el checkpoint se distribuye en bf16 (tamaño del repo: 3,0 GB). No se dispone de cuantizaciones oficiales del modelo base.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16 en inferencia básica (por ejemplo, RTX 3060, RTX 4060, RTX 4090, A100, H100); en GPU consumer cabe con holgura.
- Despliegue: transformers es la librería declarada; no se publica GGUF del modelo base (los GGUF existen solo para el modelo conversacional ufakai/ufakzeka-2-GGUF). No se detallan opciones como vLLM, TGI, llama.cpp u Ollama para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ufakzeka-2-base | 1,51 mil millones | no disponible | Apache 2.0 | Base turco-primero, vocabulario 65.536 tokens, sin postentrenamiento |
| Qwen/Qwen3.5-2B-Base | no disponible | no disponible | no disponible en la informacion proporcionada | Modelo original; mejor en código e inglés, peor en varias tareas turcas según la model card |
| ufakai/ufakzeka-2 | no disponible | no disponible | no disponible en la informacion proporcionada | Versión chat del mismo modelo; MBPP+ 39,2, HumanEval+ 29,3, "metinde yok" 99,7 % |

No se dispone de datos comparativos de otros modelos turcos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin postentrenamiento: no sigue instrucciones, no tiene plantilla de chat y no debe usarse como asistente conversacional. Para chat debe usarse ufakai/ufakzeka-2.
- Rendimiento débil en código en formato de continuación: MBPP+ 4,0 % pass@1 y HumanEval+ 17,1, muy por debajo del Qwen3.5-2B-Base sin podar.
- Está por debajo del modelo original en todas las tareas en inglés y de código evaluadas, en Global-MMLU tr, en Belebele y en la detección de preguntas sin respuesta en XQuAD-tr.
- Rara vez indica que una respuesta no está en el texto: solo en el 23,0 % de preguntas sin respuesta de XQuAD-tr con cuatro ejemplos, frente al 90,7 % del modelo original.
- Contaminación de datos: HellaSwag-TR se solapa con sus datos de preentrenamiento, por lo que su puntuación no mide generalización.
- Como todo modelo entrenado con texto web, puede completar con datos erróneos y reproducir sesgos de sus datos de entrenamiento.
- No tiene entrenamiento de seguridad.
- No se publica GGUF del modelo base.
- Licencia Apache 2.0: no se indican restricciones adicionales de uso comercial en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/ufakzeka-2-base
- Repositorio original de pesos: https://huggingface.co/ufakai/ufakzeka-2-base
- Versión concreta del repositorio original: https://huggingface.co/ufakai/ufakzeka-2-base/tree/cc5362653ba9920eed418db871296eadf66fadcf
- Modelo chat derivado: https://huggingface.co/ufakai/ufakzeka-2
- GGUF del modelo chat: https://huggingface.co/ufakai/ufakzeka-2-GGUF
- Repositorio de código: https://github.com/ufakai/ufakzeka-2
- Artículo (arXiv): https://arxiv.org/abs/2612.39131
- Tarjeta de prueba: https://turkishai-blog.static.hf.space/kartlar/ufakzeka-2-base.html
- Artículo de blog relacionado: https://turkishai-blog.static.hf.space/posts/turkcede-bir-ek.html
- Lista de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Conjunto de datos de análisis morfológico: https://huggingface.co/datasets/turkish-nlp-suite/turkish-morph-analysis
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
