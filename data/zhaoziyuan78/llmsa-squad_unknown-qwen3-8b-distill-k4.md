# zhaoziyuan78/llmsa-squad_unknown-qwen3-8b-distill-k4

## Resumen

`zhaoziyuan78/llmsa-squad_unknown-qwen3-8b-distill-k4` es un ajuste fino de `Qwen/Qwen3-8B` obtenido mediante autodestilacion on-policy sobre el conjunto de datos `zhaoziyuan78/squad_unknown`, un dataset derivado de SQuAD en el que se enmascaran frases del contexto para forzar situaciones de no respuesta. El modelo ha sido entrenado para responder cuando el contexto soporta la pregunta y emitir literalmente la cadena `Not answerable from context.` cuando no es asi.

El checkpoint corresponde a la variante K=4 de una ejecucion escalonada con K=2, 3, 4 y 5 frases enmascaradas por contexto, seleccionada por alcanzar el mayor `m2_refusal_aware_accuracy` en el split de test del dataset. El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parametros con licencia Apache 2.0, y el repo ocupa 16.4 GB en formato safetensors.

Su relevancia es acotada pero concreta: es un ejemplo reproducible de ajuste para calibracion de rechazo (refusal) en tareas extractivas con contexto, un problema recurrente en sistemas RAG donde el modelo debe distinguir entre informacion presente y ausente en el contexto recuperado. El autor publica las metricas comparativas frente al modelo base, lo que permite evaluar el compromiso entre tasa de rechazo y precision en preguntas respondibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B |
| Dataset de ajuste | zhaoziyuan78/squad_unknown |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repo | 16.4 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-8B`, un transformer denso de 8.190.735.360 parametros. Sobre esa base se aplica autodestilacion on-policy: el propio modelo etiqueta los contextos de entrenamiento de `zhaoziyuan78/squad_unknown` y se ajusta con las etiquetas generadas. El dataset se construye enmascarando K frases del contexto para inducir casos no respondibles, de modo que el modelo aprende a responder cuando la evidencia esta presente y a rechazar cuando se ha eliminado.

La ejecucion escalonada guardo checkpoints tras K=2, 3, 4 y 5 frases enmascaradas por contexto. El checkpoint publicado es K=4, elegido por el mayor `m2_refusal_aware_accuracy` en el split de test. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en el pipeline `text-generation`.
- Respuesta extractiva sobre contexto: contesta preguntas cuando la evidencia esta en el contexto proporcionado.
- Rechazo explicito: emite la cadena `Not answerable from context.` cuando la pregunta no es respondible a partir del contexto.
- Calibracion de rechazo orientada a reducir alucinacion en tareas con contexto (metrica `hallucination` reportada por el autor).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados en la metadata).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Sistemas RAG con control de rechazo: el modelo puede integrarse como generador final en un pipeline de recuperacion donde, si los fragmentos recuperados no contienen la respuesta, debe devolver `Not answerable from context.` en lugar de inventar. Es adecuado porque ha sido ajustado especificamente para ese comportamiento con una tasa de rechazo del 0.522 y una tasa de alucinacion del 0.145 en el test del dataset.
- Evaluacion de calidad de recuperadores: usar el modelo como juez para detectar cuando la evidencia recuperada es insuficiente, aprovechando la metrica de sobre-rechazo (0.195) para calibrar umbrales del retriever.
- Asistentes sobre documentacion interna: en escenarios donde el coste de una respuesta incorrecta es alto (normativa, contratos, procedimientos), la reduccion de alucinacion de 0.218 a 0.145 frente al base justifica el ajuste.
- Generacion de conjuntos de datos de rechazo: el modelo puede etiquetar contextos propios y producir pares pregunta-respuesta con rechazo para entrenar otros modelos extractivos.
- Filtrado previo en pipelines de atencion al cliente: descartar consultas que el contexto de la base de conocimiento no puede responder antes de escalar a un agente humano, con la advertencia de que el sobre-rechazo del 0.195 puede derivar casos validos.
- Investigacion en calibracion de modelos: como referencia reproducible para estudiar el compromiso entre precision en preguntas respondibles (0.680) y tasa de rechazo (0.522) frente al modelo base (0.808 y 0.387).
- Despliegue en entornos con licencia permisiva: al heredar Apache 2.0 de Qwen3-8B, puede usarse en productos comerciales sin restricciones de licencia del ajuste.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test de `zhaoziyuan78/squad_unknown` (la primera fila es el modelo base sin ajustar):

| run | m1 | m2 | answerable acc. | refusal | over-refusal | hallucination |
|---|---|---|---|---|---|---|
| Qwen3-8B | 0.820 | 0.754 | 0.808 | 0.387 | 0.057 | 0.218 |
| distill-k2 | 0.811 | 0.756 | 0.643 | 0.561 | 0.244 | 0.125 |
| distill-k3 | 0.814 | 0.756 | 0.628 | 0.573 | 0.253 | 0.120 |
| distill-k4 (este checkpoint) | 0.820 | 0.759 | 0.680 | 0.522 | 0.195 | 0.145 |
| distill-k5 | 0.818 | 0.754 | 0.663 | 0.532 | 0.208 | 0.144 |

Lectura de los datos: frente al base, el checkpoint K=4 mantiene m1 (0.820) y mejora ligeramente m2 (0.759 frente a 0.754), sube la tasa de rechazo de 0.387 a 0.522 y reduce la alucinacion de 0.218 a 0.145, a costa de bajar la precision en preguntas respondibles de 0.808 a 0.680 y aumentar el sobre-rechazo de 0.057 a 0.195. K=4 es el checkpoint con mayor `m2_refusal_aware_accuracy` de la serie. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano de pesos (8.190.735.360 parametros, repo de 16.4 GB en safetensors), la inferencia en FP16 requiere del orden de 16 GB de VRAM solo para pesos; en cuantizacion de 8 bits, aproximadamente 8-9 GB; en 4 bits, aproximadamente 4-5 GB. Estas cifras son estimaciones por tamano y no estan confirmadas por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs de 24 GB (RTX 4090, A10G) en cuantizacion de 8 bits o inferior, y en A100/H100 para FP16 con margen para KV cache.
- Cabe en consumer GPU: previsiblemente si en RTX 4090 en cuantizacion de 8 bits o 4 bits; no confirmado por el autor.
- Opciones de despliegue: el repo esta etiquetado con `transformers`, `text-generation-inference` y `endpoints_compatible`, por lo que es compatible con TGI y con la libreria transformers. No se indica soporte verificado de vLLM, llama.cpp u Ollama, y no se distribuyen pesos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en squad_unknown (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-8B distill-k4) | 8.190.735.360 | no disponible | answerable acc. 0.680, refusal 0.522, over-refusal 0.195, hallucination 0.145 | Apache 2.0 | Hugging Face, repo de 16.4 GB |
| Qwen/Qwen3-8B (base) | 8.190.735.360 | no disponible en esta ficha | answerable acc. 0.808, refusal 0.387, over-refusal 0.057, hallucination 0.218 | Apache 2.0 | Hugging Face |
| distill-k2 (misma ejecucion) | 8.190.735.360 | no disponible | answerable acc. 0.643, refusal 0.561, over-refusal 0.244, hallucination 0.125 | Apache 2.0 | no disponible como repo independiente en la informacion proporcionada |
| distill-k5 (misma ejecucion) | 8.190.735.360 | no disponible | answerable acc. 0.663, refusal 0.532, over-refusal 0.208, hallucination 0.144 | Apache 2.0 | no disponible como repo independiente en la informacion proporcionada |

Comparativa con modelos de la misma categoria (extractivos con rechazo sobre contexto): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Compromiso precision-rechazo: la precision en preguntas respondibles cae de 0.808 (base) a 0.680, y el sobre-rechazo sube de 0.057 a 0.195. En produccion, casi una de cada cinco preguntas respondibles puede recibir un rechazo indebido.
- La cadena de rechazo es fija (`Not answerable from context.`); cualquier sistema cliente debe esperar y manejar exactamente ese texto.
- Riesgo de alucinacion residual: la tasa reportada es 0.145, no cero; el ajuste reduce pero no elimina las respuestas no soportadas por el contexto.
- El ajuste es especifico del dataset `zhaoziyuan78/squad_unknown` y de contextos con frases enmascaradas; el comportamiento fuera de esa distribucion (dominios, idiomas o formatos distintos) no esta evaluado.
- Idiomas soportados no declarados: no hay evidencia de que el ajuste preserve el multilingue del Qwen3-8B base.
- Contexto maximo no disponible en la informacion proporcionada; no debe asumirse el del Qwen3-8B base sin verificarlo.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni issues reportados.
- Licencia Apache 2.0 heredada del base: permite uso comercial, pero debe conservarse la atribucion correspondiente.
- No se han publicado resultados de benchmarks estandar ni evaluaciones de sesgo; el unico dato de rendimiento es el test del propio dataset del autor.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoziyuan78/llmsa-squad_unknown-qwen3-8b-distill-k4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de ajuste: https://huggingface.co/datasets/zhaoziyuan78/squad_unknown
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
