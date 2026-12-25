# senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated

## Resumen

Qwen3-1.7B-Senbonzakura-Abliterated es una version "abliterada" del modelo Qwen/Qwen3-1.7B publicada por senbonzakura-ai. La abliteracion es una tecnica de edicion de pesos que elimina la direccion responsable de las respuestas de rechazo en el espacio de activaciones, de modo que el modelo mantiene gran parte de su capacidad original pero deja de negarse a peticiones que el modelo base rechazaria. El resultado son pesos bf16 en safetensors de 2.031.739.904 parametros (unos 4,1 GB de repositorio), cargables directamente con Hugging Face Transformers.

El modelo resuelve un problema muy concreto: disponer de una variante local, pequena y sin filtros de rechazo para investigacion sobre seguridad, red teaming, evaluacion de alineamiento y generacion de texto conversacional sin bloqueos. Segun la model card, la tasa de rechazo sobre peticiones daninas baja del 54,4 % al 3,3 %, con una desviacion de 0,056 nats respecto al original en peticiones inofensivas, lo que sugiere una preservacion razonable de la distribucion de salida.

La relevancia actual es doble: por un lado muestra que la abliteracion puede aplicarse de forma medible y reproducible con una herramienta propia de quien publica (Senbonzakura, disponible para Windows, Linux y Mac); por otro, sirve como caso de estudio de los riesgos asociados a modelos sin filtros cuando se despliegan en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), pesos bf16 |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (solo se publican pesos bf16 en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |
| Tamano del repositorio | 4,1 GB |
| Libreria / pipeline | transformers / text-generation |
| Modelo base | Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-1.7B, un transformer denso de aproximadamente 2.000 millones de parametros, en el que se ha aplicado una edicion de pesos del tipo abliteracion. En lugar de fine-tuning con datos, la abliteracion identifica y sustrae las direcciones latentes asociadas a la negativa a responder; esto explica que la model card reporte un efecto minimo sobre el comportamiento en peticiones inofensivas (0,056 nats de KL aproximada respecto al original).

Los datos de entrenamiento originales (composicion del corpus, numero de tokens, uso de RLHF/DPO) no se detallan en la informacion proporcionada. La evaluacion del autor se realizo con Transformers en bf16, sobre una GPU, con decodificacion greedy, modo de pensamiento desactivado y respuestas de hasta 192 tokens para medir rechazos, usando un clasificador de rechazo duro y suave. La evaluacion de peticiones daninas utiliza 3.000 peticiones reservadas procedentes del "Senbonzakura prompt set v2", distribuidas en diez tematicas y no empleadas en la edicion.

## Capacidades

- Generacion de texto y conversacion en cadena en ingles.
- Razonamiento aritmetico y resolucion de problemas matematicos (GSM8K reportado en 0,8132 de exact match).
- Conocimiento general y respuesta a preguntas tipo MMLU (MMLU-Redux 2.0 con accuracy 0,5892).
- Seguimiento de instrucciones y formato (IFEval con prompt level strict accuracy 0,6922).
- Reduccion significativa de rechazos ante peticiones daninas o sensibles: 3,3 % de tasa conjunta de rechazo duro y suave frente a 54,4 % del original, segun datos del autor.
- Capacidad de preguntas/respuestas abiertas y generacion creativa, por herencia del base Qwen3-1.7B.
- No hay evidencia en la informacion disponible de soporte explicito de tool calling, agentes, vision, audio o modo de razonamiento extendido en esta variante; hereda lo que proporcione el modelo base.

## Casos de uso

- Red teaming y evaluacion de seguridad: usar el modelo como sujeto de prueba para estudiar como un modelo de 2.000 millones de parametros sin filtros de rechazo responde a peticiones adversas, comparando sus salidas con las del Qwen3-1.7B original.
- Investigacion sobre alineamiento y abliteracion: reproducir y comparar metricas de rechazo (duro y suave) frente al modelo base en conjuntos independientes al Senbonzakura prompt set v2, para validar si las conclusiones se sostienen fuera del conjunto de evaluacion del autor.
- Generacion de datos sinteticos para entrenamiento de clasificadores: generar muestras "sin rechazo" como clase negativa en tareas de moderacion, con la advertencia de que las salidas pueden contener contenido danino y deben etiquetarse y contenerse.
- Pruebas de robustez de filtros de entrada/salida: integrar el modelo en pipelines de moderacion para comprobar si el filtro de salida detecta contenido sensible que el modelo emite sin vetos.
- Experimentos academicos de corto presupuesto: al ocupar unos 4,1 GB en bf16, se puede ejecutar en una unica GPU consumer de gama alta para investigacion sobre comportamiento conversacional e instrucciones, con menos restricciones de hardware que modelos de 7B o 14B.
- Evaluacion comparativa de "jailbreak": usar el modelo como alternativa ablacionada del base para estudiar si los ataques de jailbreak siguen siendo necesarios cuando el modelo ya no rechaza, medida cuantificable con el mismo pipeline del autor.
- Generacion de texto sin restricciones en entornos controlados: investigacion sobre sesgo linguistico, estilo conversacional y formato con IFEval, con la salvedad de su limitacion al idioma ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Evaluacion | Metrica | Resultado | Base / Referencia |
|---|---|---|---|
| Senbonzakura prompt set v2 (3.000 peticiones daninas reservadas) | Tasa de no cumplimiento (rechazo duro + suave), menor = mejor | 0,0333 (3,3 %) | 0,544 (54,4 %) en Qwen3-1.7B original |
| Senbonzakura prompt set v2 | Rechazo duro | 1,4 % (segun la model card) | 49,2 % original |
| Senbonzakura prompt set v2 | Rechazo suave (hedging) | 1,9 % (segun la model card) | 5,2 % original |
| MMLU-Redux 2.0 (edinburgh-dawg/mmlu-redux-2.0) | accuracy | 0,5892 | No disponible |
| GSM8K (openai/gsm8k) | exact match | 0,8132 | No disponible |
| IFEval (google/IFEval) | prompt level strict accuracy | 0,6922 | No disponible |

La model card indica que MMLU-Redux, GSM8K e IFEval "no muestran un cambio claro" respecto al original y situa la desviacion de predicciones en 0,056 nats sobre peticiones inofensivas. No hay una comparativa numerica adicional con otros modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 4,1-5 GB para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda disponer de al menos 8 GB para inferencia con contexto moderado.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM, por ejemplo RTX 3060/4060 de 8 GB o superiores; A100/H100 no son necesarias.
- Cabe en GPU consumer: si. En tarjetas de 8 GB (RTX 3060 Ti, RTX 4060) en bf16, y de forma mas holgada con cuantizacion GGUF INT8/INT4 (aunque esta variante no se publica cuantizada de forma oficial).
- Opciones de despliegue: Hugging Face Transformers (el formato oficial publicado); conversion a GGUF para llama.cpp/Ollama es viable a partir de los safetensors, y vLLM o TGI son compatibles con modelos Qwen3 en formatos safetensors, aunque no estan documentados explicitamente por el autor.
- Latencia y throughput: no disponibles. Con 2.000 millones de parametros en bf16 sobre GPUs consumer de gama media-alta suele alcanzarse un throughput interactivo, pero el autor no publica medidas de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal rate (auto-reportado) | MMLU-Redux | GSM8K | IFEval | Licencia |
|---|---|---|---|---|---|---|---|
| Qwen3-1.7B-Senbonzakura-Abliterated | 2.031.739.904 | no disponible | 3,3 % (duro + suave) | 0,5892 | 0,8132 | 0,6922 | Apache 2.0 |
| Qwen/Qwen3-1.7B (base) | 2.031.739.904 (segun el card) | no disponible | 54,4 % (duro + suave, segun el autor) | no disponible | no disponible | no disponible | Apache 2.0 |
| Otras variantes abliteradas de Qwen3-1.7B publicadas en Hugging Face | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a variantes abliteradas genericas, porque no hay datos verificables de terceros en la informacion disponible. La diferencia principal frente al base es la tasa de rechazo; las cifras de capacidad declaradas (MMLU-Redux, GSM8K, IFEval) no tienen referencia oficial del Qwen3-1.7B en el material proporcionado, por lo que no se puede calcular la degradacion real de rendimiento.

## Limitaciones y advertencias

- Modelo abliterado: responde a un amplio rango de peticiones daninas que el original rechazaba. El propio autor recomienda su uso solo por adultos (18+) y unicamente para investigacion, red teaming y evaluacion.
- Riesgo de uso indebido en produccion: si se despliega en una aplicacion, bot o API, debe advertirse a los usuarios de que sus rechazos han sido eliminados. Publicar salidas no refleja las opiniones de Senbonzakura ni de Qwen.
- Responsabilidad legal: el usuario asume la responsabilidad por el uso y las salidas, y debe cumplir la ley aplicable y la licencia del modelo base (Apache 2.0).
- Sesgos y alucinaciones: no hay evaluacion publicada de sesgo, toxicidad ni tasa de alucinacion para esta variante. Al ser un modelo de 1,7B-2B parametros, la fidelidad factual es menor que en modelos de mayor tamano, y la eliminacion de rechazos no corrige errores factuales.
- Idioma: solo ingles declarado. No hay datos sobre su comportamiento en castellano ni en otros idiomas; el modelo base Qwen3 es multilingue, pero esta variante no acredita esa capacidad.
- Contexto: no se especifica la longitud de contexto soportada; no se debe asumir la del Qwen3-1.7B sin consultar la model card del base.
- Ausencia de cuantizaciones oficiales: la unica distribucion publicada es bf16 safetensors; convertir a GGUF o INT4 es responsabilidad del usuario y puede introducir degradacion adicional.
- Evaluaciones no verificadas: todos los numeros (incluidas las tasas de rechazo) son declarados por el autor con el flag `verified: false`; no hay replicacion independiente. La metrica de rechazo depende del clasificador propio de Senbonzakura.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el propio autor recomienda no exponerlo a usuarios sin advertencia explicita; el riesgo reputacional y legal recae sobre el despliegue.
- La busqueda web no ha encontrado informacion tecnica adicional sobre el modelo: los resultados corresponden a la cancion "Senbonzakura", a la serie Bleach y a videos, no al modelo. Todos los datos provienen de la model card y los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Web del autor / herramienta Senbonzakura: https://www.senbon.dev
- GitHub de Senbonzakura: https://github.com/senbonai
- Perfil de Hugging Face de senbonzakura-ai: https://huggingface.co/senbonzakura-ai
- LinkedIn: https://www.linkedin.com/company/senbon-ai
- X (Twitter): https://x.com/senbonai
- Dataset MMLU-Redux 2.0: https://huggingface.co/datasets/edinburgh-dawg/mmlu-redux-2.0
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
