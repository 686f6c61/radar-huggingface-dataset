# Snapkitty/sovereign-chat-harness

## Resumen

SnapKitty Sovereign Chat Harness es un *harness* de verificacion y guardrails para agentes conversacionales, publicado en Hugging Face por el usuario Snapkitty. No es un modelo de lenguaje en sentido estricto: es una capa de software (aplicacion Gradio en Python) que envuelve a un LLM subyacente —Ollama en local o HF Inference en la nube— y filtra cada respuesta antes de mostrarla al usuario. Su propuesta central es que ninguna salida se entrega sin superar cinco puertas deterministas (P1-P5) y sin quedar sellada con un recibo SHA-256 para auditoria.

El diseno se apoya en un pipeline secuencial: verificacion de coherencia del prompt, generacion por el LLM, verificacion de coherencia de la respuesta, una etapa de recuperacion ("Dream Cycle") para salidas de baja senal, una comprobacion de un invariante de entropia (H ≤ 0.20) y, finalmente, el sellado WORM del resultado. Las respuestas que no pasan se bloquean y se explican, en lugar de devolverse silenciosamente.

Es relevante para desarrolladores que necesitan trazabilidad y control de alucinaciones en despliegues locales, especialmente en entornos con requisitos de auditoria. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la documentacion mezcla terminologia propia (MetaSum, ERE, SovMonster, SoulVM) con etiquetas externas estandar, lo que exige una lectura cuidadosa antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: harness de verificacion sobre un LLM externo (Ollama local o HF Inference) |
| Parametros totales | no disponible (depende del modelo subyacente; por defecto `snapkitty-merged` Q4_K_M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M GGUF para el modelo por defecto en Ollama |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 para uso open source; licencia comercial propietaria disponible bajo peticion (se mencionan tambien BSL-1.1 y MPL-2.0 en la model card) |
| Formato de pesos | GGUF (modelo por defecto via Ollama); el harness en si es codigo Python |

## Arquitectura y entrenamiento

El componente es una aplicacion Gradio 4.40.0 con `app.py` como punto de entrada, pensada para ejecutarse en local o en Docker. El flujo de inferencia encadena cinco puertas: P1 `verify(prompt)` aplica una comprobacion de coherencia MetaSum sobre la entrada; tras la generacion del LLM, P2 `verify(response)` repite la comprobacion sobre la salida; P3 `curate(response)` activa el llamado Dream Cycle para recuperar respuestas con baja coherencia; P4 `prove(joint)` exige que la entropia conjunta sea menor o igual a 0.20, presentado como invariante derivado de la cota de Weil; y P5 `seal()` genera un recibo SHA-256 WORM para la cadena de auditoria.

Segun la model card, el umbral de coherencia es τ = N/2 = 512, de modo que la magnitud MetaSum de cualquier respuesta debe superar la cota de Weil √(N·log Q) ≈ 89. Las respuestas por debajo de ese limite se intentan recuperar mediante Dream Cycle o se bloquean. La entropia posterior al Dream Cycle se situa en torno a 0.07, dentro de la zona considerada segura. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO para el harness; la etiqueta `rlhf` aparece en los tags, pero sin desarrollo en el texto disponible.

## Capacidades

- Verificacion determinista de prompts y respuestas mediante puertas ERE P1-P5.
- Bloqueo explicado de respuestas que no superan los umbrales de coherencia y entropia.
- Recuperacion de respuestas de baja senal mediante el mecanismo Dream Cycle.
- Sellado SHA-256 de cada respuesta para trazabilidad y auditoria (cadena WORM).
- Integracion con modelos locales via Ollama (por defecto `snapkitty-merged` Q4_K_M) y con HF Inference en la nube.
- Interfaz web Gradio con panel de prueba que muestra el resultado de las puertas.
- Despliegue en Docker con soporte GPU (`--gpus device=0`).
- Compatibilidad con cualquier modelo Ollama intercambiable mediante la variable de entorno `OLLAMA_MODEL`.
- No se documentan capacidades propias de generacion, vision, audio, tool calling ni razonamiento multi-paso; estas dependen del modelo subyacente.

## Casos de uso

- Auditoria de respuestas en entornos regulados: cada salida queda sellada con un hash SHA-256, lo que permite reconstruir la cadena de respuestas entregadas y demostrar que las bloqueadas no se mostraron.
- Despliegue local con requisitos de soberania de datos: el stack corre sobre Ollama en una RTX 3080 con 8 GB de VRAM, sin enviar prompts a servicios externos.
- Filtrado de alucinaciones en asistentes internos: las puertas P2 y P4 descartan o recuperan salidas con baja coherencia antes de que lleguen al usuario final.
- Prototipado de guardrails para agentes: el harness sirve como capa intermedia evaluable entre el LLM y la aplicacion, con etiquetas externas estandar (`verification`, `guardrails`, `hallucination-detection`).
- Reproducibilidad de experimentos: el recibo WORM facilita comparar ejecuciones y verificar que una respuesta concreta paso las mismas puertas en distintas sesiones.
- Integracion en pipelines de CI/CD para pruebas de regresion conversacional: al ser Python y ejecutable en Docker, puede levantarse en un job y comprobar que las respuestas de un modelo candidato superan los umbrales configurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta valores internos de las puertas (τ = 512, cota de Weil ≈ 89, entropia posterior al Dream Cycle ≈ 0.07, limite H ≤ 0.20), que no son comparables con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: 8 GB para el modelo por defecto `snapkitty-merged` en Q4_K_M sobre Ollama, segun la propia documentacion.
- GPU recomendadas: RTX 3080 (referencia explicita del autor); no se detallan A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: si, al menos en RTX 3080 con 8 GB; no se confirman otros modelos.
- Opciones de despliegue: Ollama (recomendado), HF Inference como alternativa en nube, Docker con soporte GPU y ejecucion directa con `python app.py` en el puerto 7860.
- Latencia y throughput: no disponibles. El coste adicional de las cinco puertas y del sellado SHA-256 no se cuantifica en la documentacion.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| SnapKitty Sovereign Chat Harness | Harness de verificacion sobre LLM externo | Puertas ERE P1-P5, sellado SHA-256, Dream Cycle | AGPL-3.0 + licencia comercial | Hugging Face, GitHub |
| Guardrails AI | Framework de validacion de salidas | Validadores declarativos sobre LLM | Apache 2.0 | Open source |
| NeMo Guardrails (NVIDIA) | Framework de guardrails conversacionales | Rails programables y dialogos | Apache 2.0 | Open source |
| LangChain callbacks / validators | Utilidades de validacion | Validacion ad hoc en cadenas | MIT | Open source |

La comparacion es orientativa: no se dispone de datos de rendimiento del harness de Snapkitty frente a estas alternativas, y su licencia AGPL-3.0 con opcion comercial es mas restrictiva que las licencias permisivas habituales en el ecosistema de guardrails.

## Limitaciones y advertencias

- No es un modelo de lenguaje: cualquier evaluacion de calidad de generacion depende del LLM subyacente, no del harness.
- La model card mezcla terminos internos (MetaSum, ERE, SovMonster, SoulVM, Dream Cycle) con etiquetas externas; la terminologia no esta estandarizada ni validada de forma independiente en la informacion disponible.
- El autor afirma que el modelo "no alucina" y que "NVIDIA no puede ofrecer esto"; son afirmaciones de marketing sin benchmarks publicados que las respalden.
- La licencia presenta ambiguedad: se citan AGPL-3.0, BSL-1.1 y MPL-2.0 en distintos puntos, ademas de "Patent Pending" y una licencia comercial de pago. Es imprescindible aclarar los terminos antes de un uso comercial.
- El uso en red bajo AGPL-3.0 puede activar obligaciones de compartir el codigo fuente; la licencia comercial propietaria es la via indicada por el autor para evitarlo.
- Cero descargas y cero likes en Hugging Face: no hay evidencia de adopcion ni de validacion por terceros.
- No se documentan idiomas soportados, sesgos conocidos ni comportamiento del harness ante prompts adversarios.
- El repositorio apunta a un GitHub (`SNAPKITTYWEST/sovereign-chat-harness`) y a un modelo (`Snapkitty/snapkitty-merged`) que no se han podido verificar en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-chat-harness
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-chat-harness
- Modelo por defecto en HF: https://huggingface.co/Snapkitty/snapkitty-merged
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk
