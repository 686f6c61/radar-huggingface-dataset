# tokyotech-llm/GPT-OSS-Swallow-20B-RL-v0.2

## Resumen

GPT-OSS-Swallow-20B-RL-v0.2 es la variante final del ajuste por refuerzo (RL) de la familia GPT-OSS-Swallow v0.2, un conjunto de modelos de 20.914.757.184 parametros (aproximadamente 20,9 mil millones) desarrollado por tokyotech-llm (Swallow LLM, Instituto de Tecnologia de Tokio) para ingles y japones. Parte del modelo base GPT-OSS-20B y se construye sobre el checkpoint de SFT GPT-OSS-Swallow-20B-SFT-v0.2.1, al que anade una etapa de aprendizaje por refuerzo con datos verificables.

El modelo resuelve dos carencias de GPT-OSS-20B en el ambito japones: una competencia limitada en japonese y traduccion japones-ingles, y la ausencia de soporte de llamada a herramientas. La familia v0.2 incorpora datos de tareas agenticas en el entrenamiento, contexto extendido hasta 131.072 tokens (128k) y mejoras en tareas de ingenieria de software y busqueda profunda que, segun el autor, superan ligeramente a GPT-OSS-20B y se aproximan a Nemotron 3.5 Lightning.

Es relevante ahora porque la version v0.2 se publico el 24 de diciembre de 2026 y representa el estado del arte abierto en modelos bilingues japones-ingles de tamano medio con ventana de 128k, sin variantes cuantizadas oficiales y bajo licencia Apache 2.0, lo que facilita su uso comercial. El repositorio ocupa 41,9 GB en el Hub y lleva 3 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-OSS (arquitectura del modelo gpt-oss; el autor remite a la model card de GPT-OSS y al paper arXiv:2508.10925, sin detallar la estructura interna) |
| Parametros totales | 20.914.757.184 (aproximadamente 20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128k), tras extension de contexto (CLE) |
| Tipos de cuantizacion | no disponible (el autor indica que no se publican variantes cuantizadas oficiales) |
| Idiomas soportados | Ingles y japones (en, ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, tipo gpt_oss) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GPT-OSS-20B; el autor no describe la estructura interna en su model card y remite a la documentacion de gpt-oss y al articulo arXiv:2508.10925 para los detalles de arquitectura y tokenizador. La version RL se obtiene a partir del checkpoint SFT GPT-OSS-Swallow-20B-SFT-v0.2.1 y se alinea mediante aprendizaje por refuerzo con recompensas verificables (RLVR) y datos sinteticos.

El entrenamiento de la familia se divide en tres etapas. El preentrenamiento continuo (CPT) se realizo con NVIDIA Megatron-Bridge, con longitud de contexto de 32.768 tokens y aproximadamente 335,5 mil millones de slots de tokens de entrada, usando Wikipedia japonesa 2503 y Swallow Corpus Version 3.2 (con contenido japones sintetico) entre otros corpora. A esto se anadio la extension de contexto (CLE) hasta 131.072 tokens. Los datos de SFT y RL usan los conjuntos tokyotech-llm/swallow-code-v2, swallow-math-v2, lmsys-chat-1m-synth, Swallow-Nemotron-Post-Training-Dataset-v1, guru-RL-92k-synth e IF_multi_constraints_upto5_curated, e incluyen datos de tareas agenticas que habilitan la llamada a herramientas.

La innovacion destacable es la combinacion de extension de contexto hasta 128k, datos agenticos para llamada a funciones, y RL para tareas de ingenieria de software y busqueda profunda. El autor advierte que no entreno con variaciones del parametro de "reasoning effort" y recomienda fijarlo en `medium` en inferencia; las etiquetas think del modelo deben gestionarse mediante la plantilla de chat.

## Capacidades

- Generacion de texto generica en japones e ingles.
- Razonamiento con modo de esfuerzo de razonamiento (recomendado `medium`; el modelo usa etiquetas think internamente).
- Generacion de codigo, con enfasis en datos de codigo (swallow-code-v2) y tareas de ingenieria de software.
- Matematicas, apoyadas en swallow-math-v2 y datos RL verificables.
- Llamada a herramientas (tool calling / function calling) y tareas agenticas en los modelos SFT y RL; el autor senala que la usabilidad practica sigue siendo limitada.
- Razonamiento en multiples pasos y tareas de busqueda profunda (deep search), donde el modelo RL supera ligeramente a GPT-OSS-20B.
- Capacidades multilingues japones-ingles, con mejoras en traduccion japones-ingles respecto a v0.1.
- Ventana de contexto de 128k tokens para conversaciones y documentos extensos.
- Instrucciones con restricciones multiples hasta 5 (dataset IF_multi_constraints_upto5_curated).

## Casos de uso

- Atencion al cliente bilingue japones-ingles: el modelo puede mantener conversaciones multi-turno extensas gracias a su ventana de 131.072 tokens, lo que permite adjuntar historiales largos y documentacion de producto sin resumen previo.
- Asistentes de codigo en produccion: al soportar tool calling y estar entrenado con datos de ingenieria de software, puede integrarse en pipelines de CI/CD para explicar errores, sugerir parches y invocar utilidades de diagnostico mediante la plantilla de chat y el parser de herramientas de vLLM.
- Traduccion profesional japones-ingles: la mejora en capacidades de traduccion japones-ingles frente a la version v0.1 lo hace adecuado para documentacion tecnica, correos y localizacion con contexto largo, donde la ventana de 128k conserva el documento completo.
- Busqueda profunda y agentes de investigacion: las tareas de busqueda profunda del modelo RL, comparables a Nemotron 3.5 Lightning y superiores a GPT-OSS-20B segun el autor, encajan en agentes que consultan varias fuentes y sintetizan resultados.
- Razonamiento matematico asistido en educacion japonesa: los datos swallow-math-v2 y el RL verificable permiten generar explicaciones paso a paso en japones, manteniendo el modo de razonamiento `medium`.
- Asistente de viajes y planificacion (ejemplo de la model card): vulne en japonese peticiones de itinerarios de un dia, y la ventana de contexto permite integrar guias largas y preferencias del usuario.
- Generacion de texto con restricciones multiples (hasta 5): util para generacion de informes donde se imponen formatos y condiciones simultaneas, gracias al dataset IF_multi_constraints_upto5_curated.

## Benchmarks y rendimiento

El autor no publica tablas numericas en la model card; remite a la evaluacion en la Swallow LLM Leaderboard y a graficos en el repositorio (comparativas de tareas no agenticas y agenticas en japones e ingles). Las notas metodologicas indican que las tareas no agenticas se evaluaron con esfuerzo de razonamiento `medium` para GPT-OSS y GPT-OSS-Swallow, y que las tareas agenticas usan esfuerzo `high` para GPT-OSS-20B y `medium` para los demas modelos con resultados agenticos.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | no disponible | remite al leaderboard |
| HumanEval | no disponible | remite al leaderboard |
| GSM8K | no disponible | remite al leaderboard |
| Tareas japonesas (no agenticas y agenticas) | no disponible (solo graficos en el repo) | esfuerzo `medium` |
| Tareas inglesas (no agenticas y agenticas) | no disponible (solo graficos en el repo) | esfuerzo `medium` |
| Ingenieria de software y busqueda profunda | ligeramente superior a GPT-OSS-20B y comparable a Nemotron 3.5 Lightning | afirmacion del autor sin cifras |

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la infografia; con 20.914.757.184 parametros en precision FP16/BF16 el peso ocupa aproximadamente 41,9 GB (tamano del repo), por lo que la inferencia sin cuantizar exige mas de 40 GB de VRAM.
- GPU recomendadas: no especificadas por el autor. Orientativamente, la version sin cuantizar encaja en GPU con 80 GB (A100 80GB, H100 80GB) con margen limitado para KV cache a 128k; en configuraciones grandes de context puede requerir paralelismo de tensor.
- Cabida en GPU consumer: no disponible (no se publican variantes cuantizadas oficiales). Con cuantizacion de terceros (GGUF/AWQ/FP8) podria encajar en RTX 4090 de 24 GB, pero es un dato no confirmado por el autor.
- Opciones de despliegue: vLLM es la opcion recomendada por el autor, con `--max-model-len 131072`; para tool calling, `--enable-auto-tool-choice --tool-call-parser openai`. Compatible con la API de OpenAI y EJEMPLOS con el SDK `openai`. Otras opciones (llama.cpp, Ollama, TGI) no estan validadas por el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-Swallow-20B-RL-v0.2 | 20.914.757.184 | 131.072 | ligeramente superior a GPT-OSS-20B en SWE y busqueda profunda; comparable a Nemotron 3.5 Lightning (sin cifras) | Apache 2.0 | Hugging Face, transformers, vLLM |
| GPT-OSS-20B (base y docente) | no disponible | 131.072 segun el autor | menor en japones y en tareas agenticas que la version Swallow RL | no disponible en la informacion | no disponible |
| GPT-OSS-Swallow-20B-SFT-v0.2.1 | 20,9 mil millones (misma familia) | 131.072 | sin RL; sin resultados detallados publicados | Apache 2.0 | Hugging Face |
| GPT-OSS-Swallow-20B-CPT-v0.2 | 20,9 mil millones (misma familia) | 131.072 | sin SFT ni RL; sin tool calling | Apache 2.0 | Hugging Face |
| Nemotron 3.5 Lightning | no disponible | no disponible | referencia de comparacion del autor en SWE y busqueda profunda | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo esta sesgado hacia ingles y japones y carece de entrenamiento documentado en otros idiomas.
- Riesgo de alucinacion: no evaluado en la model card; aplicar las precauciones habituales de produccion.
- Limitaciones de contexto o idioma: la ventana maxima es de 131.072 tokens solo si el servidor se configura con `--max-model-len 131072`; fuera de ingles y japones no hay garantias de calidad.
- Control de esfuerzo de razonamiento: el autor advierte que no se entreno con variaciones del parametro y recomienda fijarlo en `medium`; cambiarlo puede dar resultados inestables. Las etiquetas think deben respetarse mediante la plantilla de chat.
- Tool calling: aunque soportado en SFT y RL, el autor reconoce que la usabilidad practica sigue siendo limitada y que el modelo CPT no lo soporta; para agentes en produccion conviene validar el comportamiento real.
- Cuantizacion y despliegue: no hay variantes cuantizadas oficiales; el uso en GPU consumer depende de conversiones de terceros no validadas.
- Licencia: Apache 2.0 permite uso comercial; aun asi, revisar las licencias de los datasets de entrenamiento si se redistribuye.
- Advertencia de evaluacion: las cifras comparativas de GPT-OSS-20B en tareas agenticas usan esfuerzo `high` frente a `medium` del resto, lo que dificulta una comparacion directa.
- Falta de datos: no se publican cifras numericas de benchmarks, VRAM ni latencia en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tokyotech-llm/GPT-OSS-Swallow-20B-RL-v0.2
- Proyecto GPT-OSS-Swallow: https://swallow-llm.github.io/gptoss-swallow.en.html
- Swallow LLM Leaderboard: https://swallow-llm.github.io/leaderboard/
- Coleccion GPT-OSS-Swallow v0.2: https://huggingface.co/collections/tokyotech-llm/gpt-oss-swallow-v02
- Coleccion GPT-OSS-Swallow v0.1: https://huggingface.co/collections/tokyotech-llm/gpt-oss-swallow-v01
- Modelo CPT v0.2: https://huggingface.co/tokyotech-llm/GPT-OSS-Swallow-20B-CPT-v0.2
- Modelo SFT v0.2.1: https://huggingface.co/tokyotech-llm/GPT-OSS-Swallow-20B-SFT-v0.2.1
- Paper GPT-OSS (arXiv:2508.10925): https://arxiv.org/abs/2508.10925
- Paper Swallow Corpus (arXiv:2404.17733): https://arxiv.org/abs/2404.17733
- Contacto: swallow[at]nlp.c.titech.ac.jp
