# Yrkelia/Qwen2.5-14B-1M-Plume4o-BF16-v1

## Resumen

Yrkelia/Qwen2.5-14B-1M-Plume4o-BF16-v1 es un ajuste fino (finetune) del modelo Qwen/Qwen2.5-14B-Instruct-1M, publicado por el usuario Yrkelia en Hugging Face. Se trata de una variante derivada de la version "abliterated" de huihui-ai, un proceso de abliteracion que elimina los rechazos (refusals) del modelo original mediante la manipulacion de las direcciones de activacion asociadas a comportamientos de negativa. El resultado es un modelo de chat sin censura, orientado a generacion de texto conversacional.

El modelo conserva la arquitectura y el tamano del Qwen2.5-14B-Instruct-1M original: un transformer denso de aproximadamente 14.770 millones de parametros (14,77B), con una ventana de contexto extendida de hasta 1 millon de tokens, heredada del modelo base. Los pesos se distribuyen en formato safetensors y BF16, con un tamano de repositorio de 29,6 GB. La licencia declarada es Apache 2.0.

Su relevancia es limitada y muy especifica: se trata de un modelo derivado de un derivado, sin descargas ni interacciones registradas en el momento de la consulta, y sin documentacion tecnica propia mas alla de la model card heredada del modelo abliterated de huihui-ai. Resulta util para experimentacion con modelos sin filtros de rechazo y contexto largo, pero no para entornos de produccion que requieran garantias de seguridad o trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2), decodificador autoregresivo |
| Parametros totales | 14.770.033.664 (14,77B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1.000.000 tokens (heredado del modelo base Qwen2.5-14B-Instruct-1M) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el repositorio publica pesos en BF16. Compatible con cuantizacion estandar (GGUF, AWQ, GPTQ) por derivar de Qwen2, aunque no se documenta |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2, con 14,77B de parametros y atencion causal estandar. Hereda del Qwen2.5-14B-Instruct-1M la ventana de contexto de 1 millon de tokens, que en el modelo original se logra mediante tecnicas de escalado de posiciones (RoPE) y entrenamiento especifico con secuencias largas. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion exacta del dataset.

El proceso de abliteracion, documentado en el repositorio remove-refusals-with-transformers de Sumandora, identifica las direcciones de activacion responsables de los rechazos y las elimina mediante proyeccion ortogonal, sin reentrenamiento adicional. Sobre esta base, el autor Yrkelia publica un ajuste etiquetado como "Plume4o", del que no se documenta ni el dataset, ni el metodo de entrenamiento (SFT, DPO, RLHF), ni los hiperparametros utilizados. La model card del repositorio es practicamente identica a la del modelo abliterated de huihui-ai y no aporta detalles sobre el finetune propio.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y respuesta a instrucciones heredadas del Qwen2.5-14B-Instruct-1M.
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas en este finetune).
- Manejo de contexto muy largo: hasta 1 millon de tokens, util para documentos extensos o conversaciones prolongadas.
- Comportamiento sin rechazos (uncensored): no aplica filtros de negativa ante peticiones que el modelo original rechazaria.
- Soporte de tool calling y function calling: probable por herencia del modelo base, aunque no se documenta explicitamente en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este finetune concreto.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el modelo base Qwen2.5 soporta mas idiomas.

## Casos de uso

- Experimentacion con modelos sin filtros: el modelo permite investigar el comportamiento de un LLM sin mecanismos de rechazo, util para estudiar sesgos, alineacion y seguridad en entornos controlados.
- Procesamiento de documentos muy extensos: con 1 millon de tokens de contexto, puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos en una sola pasada.
- Analisis de conversaciones largas: adecuado para resumir o extraer informacion de historiales de chat o transcripciones de varias horas sin truncar el contexto.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo donde el modelo original aplicaria filtros de contenido.
- Prototipado de asistentes conversacionales: sirve como base para experimentar con personalidad y estilo conversacional en ingles antes de decidir una arquitectura definitiva.
- Investigacion sobre abliteracion y finetuning: permite comparar el comportamiento del modelo base, la version abliterated y este finetune para evaluar el impacto de cada transformacion.
- Evaluacion de robustez y red teaming: util para probar defensas y filtros externos en pipelines que necesiten un modelo generador sin restricciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni ninguna otra metrica, ni para este finetune ni para el modelo abliterated del que deriva.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 29,6 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 40-48 GB de VRAM para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 15-16 GB para los pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 8-9 GB para los pesos, aunque el contexto de 1M tokens dispara el consumo de cache KV.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para BF16 con contexto largo; RTX 4090 (24 GB) solo en cuantizacion de 8 o 4 bits y con contextos reducidos.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizacion de 4-8 bits y contextos limitados; el contexto completo de 1M tokens no es viable en hardware de consumo.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (existe una version del modelo abliterated base en Ollama: huihui_ai/qwen2.5-1m-abliterated:14b).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Yrkelia/Qwen2.5-14B-1M-Plume4o-BF16-v1 | 14,77B | 1M tokens | Apache 2.0 | Finetune de un abliterated; sin benchmarks ni descargas |
| huihui-ai/Qwen2.5-14B-Instruct-1M-abliterated | 14,77B | 1M tokens | Apache 2.0 | Modelo abliterated del que deriva; disponible en Ollama |
| Qwen/Qwen2.5-14B-Instruct-1M | 14,77B | 1M tokens | Apache 2.0 | Modelo base original, con alineacion y filtros de rechazo |
| Qwen/Qwen2.5-14B-Instruct | 14,77B | 32.768 tokens (ampliable) | Apache 2.0 | Version estandar sin contexto extendido a 1M |

La comparativa se limita a la familia Qwen2.5-14B porque no se dispone de datos de rendimiento de este finetune que permitan contrastarlo con modelos de otros autores.

## Limitaciones y advertencias

- Modelo sin censura: la abliteracion elimina los rechazos, por lo que puede generar contenido danino, ilegal o eticamente problematico sin filtro interno. No es adecuado para aplicaciones de cara al publico sin capas de seguridad externas.
- Alucinacion: al igual que el modelo base, puede inventar hechos, citas o referencias; el finetune no documenta mitigaciones adicionales.
- Idiomas: la model card declara unicamente ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior al del modelo base multilingue.
- Contexto de 1M tokens: el consumo de memoria y la latencia crecen de forma significativa con contextos muy largos; la calidad de recuperacion en ventanas extremas no esta documentada para este finetune.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad legal del contenido generado recae en el desplegador.
- Falta de documentacion: no se detalla el dataset de finetune, el metodo de entrenamiento ni los hiperparametros, lo que dificulta reproducir o auditar el modelo.
- Madurez: cero descargas y cero interacciones en el momento de la consulta; no hay evidencia de uso en produccion ni validacion por terceros.
- Procedencia: deriva de un modelo abliterated de terceros (huihui-ai), no del Qwen original, lo que anade una capa de transformacion no auditada por el equipo de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yrkelia/Qwen2.5-14B-1M-Plume4o-BF16-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Modelo abliterated de origen: https://huggingface.co/huihui-ai/Qwen2.5-14B-Instruct-1M-abliterated
- Repositorio de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Version en Ollama: https://ollama.com/huihui_ai/qwen2.5-1m-abliterated
- Licencia: https://huggingface.co/huihui-ai/Qwen2.5-14B-Instruct-1M-abliterated/blob/main/LICENSE
