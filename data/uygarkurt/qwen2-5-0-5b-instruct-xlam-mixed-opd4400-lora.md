# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd4400-lora

## Resumen

El modelo `uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd4400-lora` es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. Lo desarrolla Uygar Kurt en el marco de su proyecto Post-Training Lab, y su objetivo concreto es especializar un modelo pequeno en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes. El entrenamiento emplea destilacion on-policy (OPD), donde un profesor congelado de mayor tamano (Qwen2.5-3B-Instruct) transmite sus distribuciones de probabilidad al estudiante sobre respuestas generadas por este mismo.

La relevancia del modelo reside en que demuestra que es posible obtener mejoras medibles en function calling sobre un modelo de 0,5 mil millones de parametros con solo 4.400 actualizaciones de OPD y 1,9 horas de entrenamiento en una GPU de consumo. Frente al modelo base, el adaptador mejora la exactitud de tool-call de 62,61% a 66,26% en xLAM ETC, la precision de nombre de funcion de 86,57% a 90,93% y el BFCL single-turn de 50,28% a 55,13%, a costa de una ligera perdida en capacidades generales como MMLU o MATH-500.

Se distribuye exclusivamente como pesos de adaptador PEFT (safetensors), no como modelo completo, y esta pensado para cargarse sobre Qwen2.5-0.5B-Instruct mediante la libreria `peft`. La licencia no esta declarada en la informacion disponible, y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct), adaptador LoRA sobre atencion y proyecciones |
| Parametros totales | 0,5 mil millones (modelo base); el adaptador LoRA anade un numero reducido de parametros no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base al que se fusione) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. El adaptador no modifica la arquitectura base: se inyectan matrices de bajo rango en las capas del modelo original, de modo que en inferencia debe cargarse junto con los pesos completos de Qwen2.5-0.5B-Instruct. El pipeline declarado es `text-generation` y la libreria de carga es `peft`.

El entrenamiento se realizo con destilacion on-policy (OPD): el estudiante genera respuestas y aprende a imitar las probabilidades por token que produce un profesor congelado, Qwen2.5-3B-Instruct, sobre esas mismas respuestas. Se ejecutaron 4.400 actualizaciones de OPD sobre el dataset `uygarkurt/xlam-tool-calling-mixed`, con un tiempo de bucle de entrenamiento de 1,9 horas (excluyendo carga de modelo, preparacion de datos y evaluacion externa). El dataset combina ejemplos de tool calling con casos de abstencion cuando las herramientas ofrecidas son irrelevantes. No se menciona el uso de RLHF o DPO. El objetivo del entrenamiento es doble: estructurar correctamente las llamadas a funciones y aprender a rechazar herramientas no pertinentes.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Tool calling / function calling estructurado: genera llamadas a funciones con nombre y argumentos, evaluado con las metricas xLAM ETC y xLAM FNA.
- Abstencion ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar funciones cuando las ofrecidas no encajan con la peticion.
- Razonamiento basico y matematicas elementales, con rendimiento inferior al del modelo base en MMLU y MATH-500.
- Seguimiento de instrucciones a nivel basico (IFEval), con una ligera degradacion respecto al base.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se declara soporte de vision, audio, modo thinking ni razonamiento multi-paso agentico avanzado.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el adaptador puede decidir que funcion invocar en un agente pequeno desplegado en entornos con recursos limitados, gracias a su tamano de 0,5B y a su entrenamiento especifico en function calling.
- Filtrado de llamadas irrelevantes: en pipelines donde se ofrece un catalogo amplio de herramientas, la capacidad de abstencion entrenada reduce invocaciones erroneas cuando ninguna funcion aplica, lo que evita errores en cascada.
- Prototipado rapido de agentes en GPU de consumo: al ser un adaptador LoRA sobre un modelo de 0,5B, se puede cargar y evaluar en una unica GPU consumer, lo que facilita iterar sobre esquemas de herramientas antes de pasar a modelos mayores.
- Clasificacion y extraccion de parametros en formularios: el modelo puede mapear lenguaje natural a argumentos estructurados de una funcion, util para tareas de extraccion de entidades en backend.
- Evaluacion comparativa de tecnicas de post-entrenamiento: sirve como referencia reproducible para estudiar el efecto de la destilacion on-policy en modelos pequenos, dado que la model card publica metricas antes y despues del entrenamiento.
- Base para fine-tuning adicional: al ser un adaptador PEFT, se puede combinar o continuar entrenando con otros adaptadores para dominios especificos sin reentrenar el modelo completo.
- Docencia e investigacion en entornos academicos: su bajo coste de entrenamiento (1,9 horas) y su tamano permiten reproducir el experimento en laboratorios con hardware modesto.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las cifras son porcentajes. La primera fila es el modelo base Qwen2.5-0.5B-Instruct y la segunda el adaptador OPD tras 4.400 actualizaciones.

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct (base) | — | 42,04% | 15,80% | 26,80% | 62,61% | 86,57% | 50,28% | 77,78% | 66,93% | — |
| OPD (este adaptador) | OPD 4.400 | 41,97% | 15,20% | 26,62% | 66,26% | 90,93% | 55,13% | 83,33% | 60,43% | 1,9 |

Notas sobre la evaluacion: xLAM ETC es exactitud exacta de llamada a herramienta; xLAM FNA es exactitud del nombre de funcion. Las puntuaciones xLAM usan el split de test del dataset mixto, con 2.546 ejemplos evaluados y 743 descartados por el limite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en precision FP16 ocupa aproximadamente 1 GB; en cuantizacion de 8 bits alrededor de 0,5 GB, y en 4 bits en torno a 0,3 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU consumer moderna sirve, incluidas RTX 3060, RTX 4060, RTX 4090, asi como GPUs de datacenter A100 o H100 si se requiere mayor throughput.
- Cabe holgadamente en GPU consumer: si, incluso en GPUs con 8 GB o menos, al tratarse de un modelo de 0,5B.
- Opciones de despliegue: transformers con `peft` para cargar el adaptador, fusion del adaptador con el modelo base para exportar a GGUF y usar llama.cpp u Ollama, y vLLM o TGI si se fusiona previamente el adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento reportado de 1,9 horas en una GPU de consumo sugiere que la inferencia es viable en tiempo real en hardware modesto, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B-Instruct + LoRA OPD) | 0,5B + LoRA | no disponible (base: hasta 32.768) | Si, especializado con abstencion | no disponible | Hugging Face (48 descargas) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | hasta 32.768 | Si, generico | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct (profesor) | 3B | hasta 32.768 | Si, generico | Apache 2.0 (segun el modelo base) | Hugging Face |
| xLAM-1B (Salesforce) | 1B | no disponible | Si, especializado | CC-BY-NC-4.0 (segun la version publica) | Hugging Face |

El adaptador mejora al modelo base en las metricas de tool calling (xLAM ETC +3,65 puntos, xLAM FNA +4,36 puntos, BFCL +4,85 puntos) y en relevancia (+5,55 puntos), pero empeora en irrelevancia (-6,50 puntos), MMLU (-0,07), MATH-500 (-0,60) e IFEval (-0,18). Frente al profesor de 3B no se dispone de comparacion directa en la informacion proporcionada. La comparacion con xLAM-1B se ofrece como referencia de categoria, pero no se aportan cifras de benchmarks equivalentes en esta ficha.

## Limitaciones y advertencias

- La licencia no esta declarada en la model card, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia antes de un despliegue en produccion.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente.
- El adaptador debe cargarse sobre Qwen2.5-0.5B-Instruct; no es un modelo autonomo y no funcionara sin los pesos base.
- La capacidad de abstencion mejora en relevancia pero empeora en irrelevancia (de 66,93% a 60,43%), por lo que el modelo puede invocar herramientas cuando no deberia en algunos casos.
- Riesgo de alucinacion inherente a un modelo de 0,5B, especialmente en razonamiento y matematicas, donde las puntuaciones son bajas (MATH-500 en torno al 15%).
- La evaluacion xLAM descarta 743 de los 3.289 ejemplos por el limite de 640 tokens de prompt, lo que puede sesgar las metricas hacia entradas cortas.
- Las metricas BFCL son agregados propios del estudio, no los oficiales del benchmark, y no son directamente comparables con resultados publicados por terceros.
- El modelo base Qwen2.5-0.5B-Instruct tiene sesgos conocidos de los datos de preentrenamiento web; el adaptador no los corrige y puede heredarlos.
- El numero de descargas (48) y la ausencia de likes indican una adopcion muy limitada; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd4400-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor congelado: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper citado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
