# Zesearch/Zevo-Medicine-L4

## Resumen

Zevo-Medicine-L4 es un adaptador LoRA de tipo DPO (Direct Preference Optimization) desarrollado por Zesearch sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Forma parte de la familia Zevo, un conjunto de modelos producidos mediante lo que el autor denomina "evolucion autonoma de modelos" en nivel de autonomia L4, donde el sistema Zevo selecciona el modelo base, el metodo de entrenamiento, los datos y los detalles de ejecucion. El checkpoint publicado corresponde a la iteracion 9 de la ejecucion con ID `42922e27-6f42-46bd-acbe-450902d603d7`, seleccionada por validacion y no necesariamente la ultima entrenada.

El modelo esta especializado en el dominio de la medicina y se distribuye como adaptador PEFT (no incluye los pesos del modelo base). La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only de 7.000 millones de parametros con 32.768 tokens de contexto nativo, capacidades multilingues (aunque el adaptador solo declara ingles) y soporte de tool calling. El adaptador anade preferencias de estilo y razonamiento clinico orientadas a tareas de respuesta a preguntas medicas de opcion multiple.

La relevancia del modelo reside en su enfoque de publicacion: frente a los modelos medicos tradicionales, Zevo expone la traza completa de la ejecucion (journal de experimentos e historial de entrenamiento) y publica metricas de validacion y test por separado, con la advertencia explicita de que los conjuntos no son intercambiables. Aun asi, se trata de un modelo de investigacion con cero descargas y cero likes en el momento de la consulta, sin uso comercial validado mas alla de lo que permita la licencia Apache 2.0 del adaptador y la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7.000 millones (modelo base); el adaptador LoRA anade una fraccion no especificada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible en la model card; el adaptador se distribuye en safetensors (FP16/BF16 segun base) |
| Idiomas soportados | en (ingles declarado); el base soporta mas idiomas pero el adaptador no los declara |
| Licencia | apache-2.0 (adaptador); sujeta ademas a la licencia del modelo base Qwen2.5-7B-Instruct |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atencion por ventanas deslizantes combinada con atencion completa, RoPE, SwiGLU y normalizacion RMSNorm. El metodo de entrenamiento seleccionado por el sistema Zevo para esta iteracion es DPO (Direct Preference Optimization), aplicado sobre el checkpoint base para alinear las respuestas hacia preferencias clinicas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset de preferencias ni si hubo etapas previas de SFT; solo indica que la iteracion 9 fue la seleccionada por validacion y que los resultados de test se evaluaron de forma independiente sin usarse para la seleccion del checkpoint.

El proceso de "evolucion autonoma" en nivel L4 implica que el propio sistema Zevo eligio el modelo base, el metodo (DPO), los datos y los hiperparametros. La model card no especifica innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el adaptador hereda las capacidades del base y solo modifica el comportamiento mediante preferencias. El repositorio ocupa 0,3 GB, coherente con un adaptador LoRA y no con pesos completos.

## Capacidades

- Generacion de texto y respuesta a preguntas de opcion multiple en el dominio medico, con instruccion de sistema para razonar de forma concisa y terminar con una linea "Final Answer: X".
- Razonamiento clinico basado en conocimiento biomedico, orientado a benchmarks como MedQA, MedMCQA, PubMedQA y MMLU-Med.
- Capacidades heredadas de Qwen2.5-7B-Instruct: generacion de codigo, matematicas, tool calling y function calling (no reentrenadas especificamente por el adaptador).
- Soporte de conversaciones multi-turno mediante el chat template de Qwen2.5.
- Capacidad multilingue limitada al ingles en la declaracion del adaptador; el base soporta mas idiomas pero el adaptador no los declara.
- No declara modo thinking, vision ni audio.

## Casos de uso

- Evaluacion de investigacion en evolucion autonoma de modelos: el modelo sirve como caso de estudio reproducible para analizar como un sistema autonomo selecciona base, metodo y datos, gracias a la publicacion del journal de ejecucion y el historial de entrenamiento.
- Preguntas medicas de opcion multiple en entornos academicos: el adaptador esta disenado explicitamente para responder cuestionarios tipo MedQA/MedMCQA con formato de respuesta final controlado, lo que facilita la evaluacion automatica.
- Generacion de respuestas clinicas de referencia para comparar con modelos base: al ser un adaptador DPO sobre Qwen2.5-7B-Instruct, permite medir el efecto del alineamiento por preferencias en tareas medicas frente al base sin adaptar.
- Prototipado de asistentes de triaje o consulta medica en fase de investigacion: con la advertencia de que no sustituye el juicio profesional, puede usarse para generar borradores de respuestas que un experto revise.
- Analisis de literatura biomedica asistido: el modelo puede resumir y responder preguntas sobre abstracts y articulos (PubMedQA), integrable en pipelines de revision con supervision humana.
- Benchmarking interno de modelos medicos: sirve como referencia de un pipeline DPO autonomo para comparar contra modelos medicos entrenados de forma convencional en las mismas suites de validacion y test.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; validacion y test usan conjuntos distintos y no son comparables entre si):

| Metrica | Puntuacion (%) |
|---|---:|
| Media suite validacion | 60,07 |
| Media suite test | 69,27 |
| Baseline inicial Test (comparacion paper) | 67,92 |
| Human Ref. Test (comparacion paper) | 65,19 |

| Benchmark de validacion | Puntuacion (%) |
|---|---:|
| CareQA | 73,70 |
| MedExQA | 76,38 |
| MedXpertQA-Text | 13,07 |
| HEAD-QA-en | 77,12 |

| Benchmark de test | Puntuacion (%) |
|---|---:|
| MedQA-US | 64,02 |
| MedMCQA | 59,16 |
| PubMedQA | 74,80 |
| MMLU-Med | 79,10 |

Nota: la model card advierte que las comparaciones con baseline y Human Ref. pueden implicar modelos base distintos y que el baseline Medicine L2 marcado queda excluido de la media. El rendimiento en MedXpertQA-Text (13,07 %) es notablemente bajo frente al resto de la suite.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar Qwen2.5-7B-Instruct en precision completa (aprox. 14-16 GB en BF16/FP16) mas el adaptador LoRA (0,3 GB). Con cuantizacion 4-bit del base, el conjunto puede caber en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en FP16 con contexto largo; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) en FP16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza el base a 4-bit (por ejemplo, mediante bitsandbytes o GGUF del base).
- Opciones de despliegue: transformers + peft (segun el ejemplo de la model card), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama fusionando el adaptador en el base y convirtiendo a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Medicine-L4 | 7B (base) + LoRA | 32.768 (heredado) | Adaptador DPO medico sobre Qwen2.5 | apache-2.0 (adaptador) | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32.768 | Modelo generalista con tool calling | apache-2.0 | Hugging Face, ampliamente usado |
| Modelos medicos de 7B tipo Meditron o BioMistral | 7B | variable (4k-8k) | Preentrenamiento o fine-tuning en corpus medico | variable (a menudo no comercial) | Hugging Face |

No se dispone de resultados de benchmarks comparables directamente entre estos modelos en la informacion proporcionada; la model card solo ofrece comparaciones internas con baseline y Human Ref. del propio paper de Zevo.

## Limitaciones y advertencias

- El modelo se publica para investigacion sobre evolucion autonoma de modelos; no esta validado para uso clinico ni sustituye el juicio de un profesional medico.
- Riesgo de alucinacion: la model card advierte que las salidas pueden ser incorrectas o sesgadas en entradas arbitrarias, y que las puntuaciones no establecen fiabilidad fuera de la suite evaluada.
- Rendimiento bajo en MedXpertQA-Text (13,07 %), lo que sugiere dificultades en preguntas medicas de mayor complejidad o expertas.
- Solo declara soporte de ingles; el uso en castellano u otros idiomas no esta garantizado por el adaptador.
- Licencia: el adaptador es Apache 2.0, pero el uso queda sujeto ademas a la licencia y terminos del modelo base Qwen2.5-7B-Instruct; conviene revisar ambas para uso comercial.
- No incluye los pesos del base; es imprescindible cargar exactamente Qwen/Qwen2.5-7B-Instruct para que el adaptador funcione.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa independiente.
- Las comparaciones con baseline y Human Ref. pueden mezclar modelos base distintos, segun advierte la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Medicine-L4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Ejecucion publica (journal y historial): https://console.zevoai.dev/runs/42922e27-6f42-46bd-acbe-450902d603d7?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Medicine: https://huggingface.co/collections/Zesearch/zevo-medicine-6b14a9ed8661322c18331034
