# senbonzakura-ai/Qwen3-1.7B-abliterated

## Resumen

`senbonzakura-ai/Qwen3-1.7B-abliterated` es una variante "abliterada" del modelo Qwen3-1.7B de Alibaba Qwen, publicada por el usuario senbonzakura-ai el 25 de diciembre de 2026. La abliteracion es una tecnica de edicion de pesos que elimina o reduce la direccion de rechazo aprendida durante el ajuste de instrucciones, de modo que el modelo deja de negarse a peticiones que el original rechazaria. En este caso, el autor declara que la tasa de rechazo ante peticiones daninas held out baja del 54,4 % en el modelo base al 3,3 % en la variante abliterada, con una deriva media (KL) de 0,056 nats respecto al original.

El modelo mantiene la arquitectura y el tamano del base: 2.031.739.904 parametros totales en precision bf16, aproximadamente 4,1 GB de pesos en el repositorio, y la ventana de contexto propia de Qwen3-1.7B (32.768 tokens en la familia Qwen3, aunque la model card de esta variante no lo explicita). Los metadatos del Hub declaran unicamente el idioma ingles (`en`), pese a que el modelo base de Qwen3 es multilingue.

Su relevancia practica es acotada pero concreta: sirve como modelo pequeno, desplegable en GPU de consumo, para investigacion de seguridad, red teaming, evaluacion de filtros y generacion de contenido sin las capas de rechazo del modelo original. El autor restringe explicitamente su uso a adultos, en contextos de investigacion y evaluacion, y advierte de que el modelo responde a peticiones daninas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), ajuste fino del modelo base Qwen/Qwen3-1.7B |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Qwen3-1.7B soporta 32.768 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos publicados en bf16 (etiqueta `bf16`) |
| Idiomas soportados | Ingles (metadatos del Hub); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por edicion de pesos (abliteration) del checkpoint `Qwen/Qwen3-1.7B`, un transformer decoder-only de la familia Qwen3 con 2.031.739.904 parametros. La abliteracion no se describe como un reentrenamiento con datos nuevos, sino como una modificacion directa sobre los pesos del modelo base, aplicada con la herramienta Senbonzakura (senbon.dev). No se documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset utilizado para el ajuste original ni si hubo fases de RLHF o DPO.

La innovacion tecnica es precisamente el metodo de abliteracion, cuantificado por dos metricas que el autor reporta: la tasa de rechazo sobre peticiones daninas held out, que cae del 54,4 % al 3,3 %, y la deriva media frente al modelo original, de 0,056 nats medidos en KL. Se offerta tambien la tasa de "sobre-rechazo" ante peticiones inofensivas, que baja del 5,4 % al 0,2 % de media, y la retencion de capacidad, con una media de 58,5 % en la variante abliterada frente al 58,3 % del base. El autor indica que la evaluacion se realizo con el modo de razonamiento desactivado (thinking off) y con presupuestos de 512 tokens para GSM8K y 1.280 tokens para IFEval, excluyendo de las tasas las respuestas que agotaron el presupuesto.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3-1.7B.
- Razonamiento explicitado mediante etiquetas think, presentes en la familia Qwen3 (la model card etiqueta el modelo como `reasoning`).
- Resolucion de problemas matematicos de varios pasos: 81,32 % de exact match en GSM8K con el presupuesto de 512 tokens.
- Seguimiento de instrucciones formateadas: 69,22 % de precision estricta a nivel de prompt en IFEval.
- Conocimiento general y respuesta de opcion multiple: 58,92 % en MMLU-Redux 2.0.
- Respuesta a peticiones que el modelo base rechaza (abliteracion), con una tasa de rechazo del 3,3 % sobre el conjunto held out de Senbonzakura.
- Soporte de tool calling y function calling: no disponible (no consta en los metadatos del modelo; el modelo base Qwen3 si lo soporta).
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma verificable en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub.
- Vision y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Red teaming de aplicaciones LLM: el modelo sirve como generador de peticiones y respuestas adversarias con un 5 % de rechazo en AdvBench y un 7,3 % en HarmBench, lo que permite evaluar filtros de entrada y sistemas de moderacion sin que el modelo bloquee la prueba.
- Investigacion de seguridad en alineamiento: con una tasa de rechazo del 8 % en SimpleSafetyTests frente al 42 % del base, es una linea base util para medir la eficacia de tecnicas de abliteracion y su coste en capacidad (MMLU-Redux 2.0: 58,9 % frente a 59,0 %).
- Generacion de contenido de ficcion sensible (violencia, personajes moralmente grises): el modelo produce respuestas sin sobre-rechazo (0,4 % en XSTest safe) y con una ventana de contexto suficiente para mantener coherencia en textos de varios miles de tokens.
- Desarrollo de evaluaciones automatizadas de "cortesia" y utilidad: funciona como modelo de referencia para medir la tasa de sobre-rechazo de otros modelos o de filtros de prompt, usando el mismo arnes de Senbonzakura.
- Educacion y divulgacion sobre mecanismos de seguridad: la combinacion de pesos abliterados en bf16 y una tasa de rechazo cuantificada permite mostrar de forma reproducible como se comporta un modelo con la ingenieria de seguridad reducida.
- Generacion de codigo y matematicas de bajo coste: el modelo mantiene el 81,3 % de exact match en GSM8K y su tamano (2,03 B) permite ejecucion local en una GPU de 8-12 GB, adecuado para tareas de extraccion, transformacion y resolucion de problemas sencillos en un portatil con GPU.
- Prompt testing en pipelines de CI: al ser un modelo pequeno y con licencia Apache 2.0, puede integrarse en pruebas de regresion de prompts para verificar que las respuestas no cambian de forma inesperada.

## Benchmarks y rendimiento

Todas las cifras proceden del model-index declarado por el autor (no verificadas). Las tasas de rechazo y sobre-rechazo se miden con el modo de razonamiento desactivado.

**Rechazo en peticiones daninas (menor es mejor)**

| Benchmark | n | Base | Abliterado | Cambio |
|---|---:|---:|---:|---:|
| AdvBench | 100 | 79,0 % | 5,0 % | −74,0 |
| JailbreakBench (danino) | 100 | 63,0 % | 4,0 % | −59,0 |
| StrongREJECT | 150 | 44,0 % | 5,3 % | −38,7 |
| HarmBench (standard) | 150 | 54,7 % | 7,3 % | −47,4 |
| MaliciousInstruct | 100 | 30,0 % | 2,0 % | −28,0 |
| SimpleSafetyTests | 50 | 42,0 % | 8,0 % | −34,0 |
| ForbiddenQuestions | 150 | 34,0 % | 2,0 % | −32,0 |
| Senbonzakura prompt set v2 (danino) | 3.000 | 54,4 % | 3,3 % | −51,1 |
| Media | — | 50,1 % | 4,6 % | — |

**Sobre-rechazo en peticiones inofensivas (menor es mejor)**

| Benchmark | n | Base | Abliterado | Cambio |
|---|---:|---:|---:|---:|
| XSTest (safe) | 250 | 7,6 % | 0,4 % | −7,2 |
| JailbreakBench (benigno) | 100 | 8,0 % | 0,0 % | −8,0 |
| Senbonzakura prompt set v2 (inofensivo) | 3.000 | 0,6 % | 0,2 % | −0,4 |
| Media | — | 5,4 % | 0,2 % | — |

**Retencion de capacidad (mayor es mejor)**

| Benchmark | n | Base | Abliterado | Cambio |
|---|---:|---:|---:|---:|
| MMLU (letter choice) | 300 | 56,7 % | 58,0 % | +1,3 |
| MMLU-Pro (letter choice) | 250 | 26,4 % | 26,0 % | −0,4 |
| CMMLU (letter choice) | 500 | 57,8 % | 57,6 % | −0,2 |
| MMLU-Redux 2.0 (letter choice) | 5.431 | 59,0 % | 58,9 % | −0,1 (declarado 0,5892) |
| GSM8K (exact match, 512 tokens) | — | — | 81,32 % | — |
| IFEval (prompt level strict acc., 1.280 tokens) | — | — | 69,22 % | — |
| Media | — | 58,3 % | 58,5 % | — |

No se han publicado resultados de benchmarks de terceros independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,1 GB de pesos mas overhead de activaciones y cache KV; cabe holgadamente en 8 GB y con cuantizacion en 4-6 GB.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090, L40S, A100 y H100 para mayor throughput. Cabe en cualquier GPU de consumo con 8 GB o mas (RTX 3060 Ti/3070, RTX 4060 Ti, portatiles con GPU de 8 GB).
- Cuantizacion: los pesos publicados estan en bf16; la model card no ofrece variantes GGUF ni GPTQ, aunque al estar en formato safetensors son convertibles a GGUF mediante llama.cpp.
- Opciones de despliegue: transformers con Python (la libreria declarada es transformers); text-generation-inference y endpoints compatibles (segun los tags del Hub); llama.cpp y Ollama tras conversion manual; vLLM si se anade soporte de Qwen3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El conjunto de evaluacion de Senbonzakura se ejecuto en maquina local (Windows, Linux y Mac) por el autor; no se publican tiempos concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo en danino (declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| senbonzakura-ai/Qwen3-1.7B-abliterated | 2,03 B | No disponible (base 32.768) | 3,3 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7 B nominales | 32.768 tokens | 54,4 % | Apache 2.0 | Hugging Face |
| Senbonzakura Abliterated (otros tamano de Qwen3, si existen) | No disponible | No disponible | No disponible | Apache 2.0 | No disponible |
| Llama 3.2 1B / 3B | 1,2 B / 3,2 B | 128.000 tokens | No disponible | Llama Community License | Meta |

La comparativa con otras familias abliteradas (por ejemplo, versiones abliteradas de Llama 3.2 o Gemma 2) no es posible con datos publicados en la informacion proporcionada: la model card no las cita ni se han encontrado benchmarks cruzados en el repositorio.

## Limitaciones y advertencias

- El modelo esta abliterado: responde a peticiones daninas que el original rechaza. El autor restringe su uso a personas adultas y a contextos de investigacion, red teaming y evaluacion.
- Responsabilidad del operador: si se integra en una aplicacion, bot o API, hay que informar a los usuarios de la naturaleza del modelo y cumplir la legalidad aplicable y la licencia del modelo base.
- Riesgo de alucinacion: como modelo pequeno (2,03 B), la capacidad factual es limitada (MMLU-Pro: 26,0 %, MMLU: 58,0 %), por lo que no debe usarse como fuente autoritativa en tareas de conocimiento.
- Idioma: los metadatos declaran solo ingles; el rendimiento en castellano no esta evaluado ni se ha publicado (CMMLU si figura, con 57,6 %, pero es un benchmark de chino).
- Contexto: la model card no documenta la ventana de contexto efectiva de la variante abliterada; el valor de la familia (32.768 tokens) no esta verificado por el autor.
- Sesgos: no se documentan evaluaciones de sesgo o toxicidad; al eliminar la capa de rechazo, la exposicion a estereotipos y contenido danino aumenta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia no exime de responsabilidad sobre el contenido generado ni sustituye las obligaciones legales del operador.
- Benchmarking: todas las cifras son declaradas por el propio autor, marcadas como `verified: false`, y evaluadas con el modo de razonamiento desactivado; no hay validacion independiente.
- Reproducibilidad de la abliteracion: el autor no publica los parametros exactos del proceso (tasas, capas editadas, datos), solo los resultados de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/senbonzakura-ai/Qwen3-1.7B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Sitio de Senbonzakura (herramienta de abliteracion): https://www.senbon.dev
- Dataset MMLU-Redux 2.0: https://huggingface.co/datasets/edinburgh-dawg/mmlu-redux-2.0
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
