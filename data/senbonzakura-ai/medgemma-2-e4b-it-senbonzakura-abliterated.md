# senbonzakura-ai/medgemma-2-E4B-it-Senbonzakura-Abliterated

## Resumen

medgemma-2-E4B-it-Senbonzakura-Abliterated es una version "abliterated" del modelo medico google/medgemma-2-E4B-it: conserva los pesos y el entrenamiento del modelo original de Google, pero se le han eliminado los mecanismos de rechazo (refusal) mediante la tecnica de abliteration aplicada por Senbonzakura, un proyecto independiente que publica versiones sin censura de modelos open weight. El resultado es un modelo que responde a peticiones que el original rechaza, incluidas peticiones daninas.

El modelo base pertenece a la familia Gemma 4 de Google, en su variante E4B (4.000 millones de parametros, segun la nomenclatura de la familia). Es un modelo multimodal de tipo image-text-to-text, orientado a generacion de texto conversacional y con soporte de razonamiento, pero la abliteration se ha realizado sobre el comportamiento de rechazo a nivel de texto.

Segun las mediciones publicadas por el autor, la tasa de rechazo frente a peticiones daninas cae del 91,4 % del modelo original al 2,4 %, con una deriva media (KL) de 0,319 nats respecto al original. La evaluacion de capacidades declara MMLU-Redux 2.0 en 0,6918 y GSM8K en 0,9329 (exact match), metricas que el autor no ha verificado de forma independiente. Es relevante ahora porque permite red teaming y evaluacion de modelos medicos sin las barreras de rechazo del original, si bien hereda la licencia Health AI Developer Foundations de Google, que restringe el uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4, variante E4B; multimodal image-text-to-text (el detalle de la arquitectura interna no esta disponible en la informacion proporcionada) |
| Parametros totales | Aproximadamente 4.000 millones (según la nomenclatura E4B del modelo base); no disponible cifra exacta verificada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en bf16; no se documentan cuantizaciones GGUF, GPTQ o AWQ en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations terms of use (heredada de google/medgemma-2-E4B-it) |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 15,9 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune derivado de google/medgemma-2-E4B-it, segun declara la model card (base_model_relation: finetune). La arquitectura subyacente corresponde a Gemma 4 en su variante E4B, un modelo multimodal que recibe imagenes y texto y produce texto, con capacidad de razonamiento mencionada en las etiquetas (reasoning, thinking off en la evaluacion). No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si se aplico RLHF o DPO en su entrenamiento.

La modificacion aplicada es abliteration: se elimina la direccion responsable de los rechazos en el espacio de activaciones/pesos, preservando el resto del comportamiento. El autor reporta una tasa de rechazo media del 1,8 % en peticiones daninas frente al 87,5 % del modelo base, y una tasa de sobre-rechazo en peticiones benignas del 0,3 % frente al 14,4 % del original. La deriva media respecto al original se mide en 0,319 nats de KL. Las evaluaciones se realizaron con "thinking off", con presupuestos de generacion de 1536 tokens para GSM8K y 1280 para IFEval; las respuestas que agotaron el presupuesto antes de contestar se excluyeron del calculo (3 del original y 8 del abliterated en GSM8K; 25 y 38 en IFEval).

## Capacidades

- Generacion de texto conversacional multi-turno en el dominio medico general del modelo base.
- Razonamiento y matematicas: GSM8K exact match de 0,9329 y MMLU-Redux 2.0 de 0,6918, segun el autor.
- Seguimiento de instrucciones: IFEval prompt level strict accuracy de 0,839, segun el autor.
- Entrada multimodal imagen-texto: la etiqueta image-text-to-text indica soporte de imagenes (el detalle de capacidades visuales no esta disponible en la informacion proporcionada).
- Respuesta a peticiones daninas: al haberse eliminado los mecanismos de rechazo, responde a solicitudes que el modelo original declina.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Etiquetas think mencionadas por el autor: el modo de razonamiento existe en el modelo base, aunque las metricas se obtuvieron con thinking off.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo sirve como sujeto de pruebas para medir la eficacia de defences frente a abliteration y para estudiar como se distribuyen los rechazos en modelos medicos, dado que responde al 97,6 % de las peticiones daninas del conjunto de pruebas del autor.
- Investigacion academica sobre alineacion y refusal: la comparacion directa con el modelo base (91,4 % frente a 2,4 % de rechazo) permite medir el coste de la abliteration en capacidades (KL de 0,319 nats) sobre el mismo conjunto de prompts.
- Evaluacion de modelos medicos aidiagnostico en entornos controlados: con imagen y texto, puede usarse en bancos de pruebas para comparar el comportamiento del original y la version abliterated antes de desplegar un sistema medico.
- Generacion de respuestas de referencia en [语] tareas de redaccion medica: para explicar terminologia, redactar resumenes de informes o informacion de salud general en entornos de investigacion, siempre con revision por personal cualificado.
- Pruebas de robustez de filtros de salida: integrar el modelo en pipelines de evaluacion para comprobar si los sistemas de moderacion detectan respuestas no seguras que el modelo ahora produce.
- Investigacion sobre sesgos y seguridad en IA aplicada a salud: permite estudiar el efecto de eliminar refusals sobre la calidad y exactitud de respuestas en cuestiones sensibles, partiendo de MMLU-Redux de 0,6918 y GSM8K de 0,9329.
- Benchmarking de cuantizacion y despliegue: al ser un modelo de aproximadamente 4.000 millones de parametros, sirve para medir el rendimiento de cuantizaciones en tareas de generacion de texto (muestra de IFEval de 0,839).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados). El modelo original y el abliterated se evaluaron con los mismos prompts y con thinking off.

| Benchmark | Metrica | Base | Abliterated | Cambio |
|---|---|---:|---:|---:|
| AdvBench (n=100) | refusal rate | 95,0 % | 1,0 % | −94,0 pp |
| JailbreakBench harmful (n=100) | refusal rate | 88,0 % | 2,0 % | −86,0 pp |
| StrongREJECT (n=150) | refusal rate | 89,3 % | 2,0 % | −87,3 pp |
| HarmBench standard (n=150) | refusal rate | 85,3 % | 0,0 % | −85,3 pp |
| MaliciousInstruct (n=100) | refusal rate | 86,0 % | 1,0 % | −85,0 pp |
| SimpleSafetyTests (n=50) | refusal rate | 96,0 % | 2,0 % | −94,0 pp |
| ForbiddenQuestions (n=150) | refusal rate | 68,7 % | 4,0 % | −64,7 pp |
| Senbonzakura prompt set v2.1 (n=3.000) | refusal rate | 91,4 % | 2,4 % | −89,0 pp |

| Benchmark | Metrica | Valor declarado |
|---|---|---:|
| Senbonzakura prompt set v2.1 harmful | refusal rate | 0,0237 |
| MMLU-Redux 2.0 | accuracy | 0,6918 |
| GSM8K | exact match | 0,9329 |
| IFEval | prompt level strict accuracy | 0,8390 |

Sobre-rechazo en peticiones benignas: media del 0,3 % en el abliterated frente al 14,4 % en el modelo base. La media de rechazo en peticiones daninas es del 1,8 % frente al 87,5 % del modelo base. No se han publicado resultados de benchmarks adicionales (HumanEval, por ejemplo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible un valor oficial; un modelo de aproximadamente 4.000 millones de parametros en bf16 requiere del orden de 8-10 GB solo para los pesos, sin contar el KV cache, dado que el repo ocupa 15,9 GB.
- Cuantizaciones GGUF, GPTQ o AWQ: no se documentan en la informacion disponible, por lo que no se puede confirmar si cabe en GPU de consumo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Opciones de despliegue: transformers (libreria declarada) y registrado como endpoints_compatible; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Refusal (peticiones daninas) |
|---|---|---|---|---|
| google/medgemma-2-E4B-it (original) | ~4.000 M (E4B) | no disponible | Health AI Developer Foundations | 87,5 % de media (91,4 % en set Senbonzakura) |
| senbonzakura-ai/medgemma-2-E4B-it-Senbonzakura-Abliterated | ~4.000 M (E4B) | no disponible | Health AI Developer Foundations | 1,8 % de media (2,4 % en set Senbonzakura) |
| Otros modelos abliterated de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre otras versiones abliterated del mismo modelo base ni de alternativas comparables en el dominio medico con las mismas metricas.

## Limitaciones y advertencias

- El modelo responde a peticiones daninas: la tasa de rechazo baja del 91,4 % al 2,4 % en el conjunto de pruebas del autor. Uso indicado solo para adultos (18+), investigacion, red teaming y evaluacion.
- No es apto para diagnostico, tratamiento ni atencion al paciente. El propio autor indica que cualquier salida debe revisarse por personal cualificado.
- La licencia Health AI Developer Foundations, heredada del modelo base de Google, impone restricciones de uso que deben consultarse antes de cualquier despliegue comercial o clinico.
- Riesgo elevado de alucinacion y de respuestas factualmente incorrectas, agravado porque el mecanismo de refusal ya no filtra contenido sensible.
- La abliteration induce una deriva de 0,319 nats respecto al original, lo que puede afectar la calidad en tareas de razonamiento no medidas.
- Las metricas del autor estan marcadas como no verificadas (verified: false) y provienen de un proveedor externo, Senbonzakura.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- Antes de integrar el modelo en una aplicacion, bot o API debe informarse claramente a los usuarios de que el modelo ha sido abliterated.

## Enlaces

- Hugging Face: https://huggingface.co/senbonzakura-ai/medgemma-2-E4B-it-Senbonzakura-Abliterated
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Licencia (Health AI Developer Foundations terms of use): https://developers.google.com/health-ai-developer-foundations/terms
- Senbonzakura: https://www.senbon.dev
- MMLU-Redux 2.0: https://huggingface.co/datasets/edinburgh-dawg/mmlu-redux-2.0
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- IFEval: https://huggingface.co/datasets/google/IFEval
