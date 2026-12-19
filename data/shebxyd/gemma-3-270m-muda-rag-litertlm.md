# shebxyd/gemma-3-270m-muda-rag-litertlm

## Resumen

`shebxyd/gemma-3-270m-muda-rag-litertlm` es una exportación en formato LiteRT/TFLite del modelo `shebxyd/gemma-3-270m-muda-rag`, un ajuste fino de `google/gemma-3-270m` orientado a tareas de generación aumentada por recuperación (RAG) en dispositivos móviles y entornos edge. El modelo está diseñado como un "motor RAG mudo": responde de forma directa a partir del contexto proporcionado, sin muletillas conversacionales, y se abstiene con la etiqueta `NO_DATA` cuando la información no está en el contexto.

La relevancia de esta ficha radica en que combina un modelo base pequeño (270 millones de parámetros) con una cuantización dinámica a int8 y un runtime optimizado para móvil (LiteRT-LM), lo que permite ejecutar inferencia local en dispositivos con recursos limitados. El modelo soporta español e inglés y está pensado para integrarse en aplicaciones de recuperación documental en el propio dispositivo, sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3 270M) |
| Parametros totales | 270 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (kv_cache_max_len); prefill_seq_lens=256 |
| Tipos de cuantizacion | dynamic_int8 |
| Idiomas soportados | es, en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | LiteRT / TFLite (litert-lm) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `google/gemma-3-270m`, un transformer pequeño de 270 millones de parámetros. Sobre esa base, el autor entrenó una variante especializada en RAG con el dataset `shebxyd/nori-dataset-muda-no_conversational`, que según la model card está orientado a respuestas directas sin conversación superfluas y a la abstención mediante `NO_DATA` cuando el contexto no contiene la respuesta.

La exportación a LiteRT/TFLite se realizó con `litert-torch` 0.9.0 en un entorno Python 3.12 con `torch` 2.8.0 y `torchao` 0.14.1, aplicando cuantización `dynamic_int8`. El formato de prompt esperado es `<ctx> {context} </ctx> <q> {question} </q> <ans>`, lo que estructura la entrada como contexto recuperado seguido de la pregunta. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto extractiva a partir de un contexto proporcionado (RAG).
- Abstención explícita con la etiqueta `NO_DATA` cuando la respuesta no está en el contexto.
- Respuestas directas sin muletillas conversacionales (modo "mudo").
- Soporte multilingüe limitado a español e inglés.
- Ejecución en dispositivo mediante LiteRT-LM (mobile / edge).
- No se dispone de información sobre soporte de tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso

- **Asistente de consulta documental en móvil:** la aplicación recupera fragmentos de documentos locales, los inserta en `<ctx>` y formula la pregunta en `<q>`. El modelo responde de forma extractiva o devuelve `NO_DATA`, lo que permite mostrar al usuario una respuesta fiable sin inventar información.
- **Búsqueda semántica offline en aplicaciones de campo:** técnicos o agentes que trabajan sin conectividad pueden consultar manuales locales embebidos en la app; el modelo cabe en el dispositivo gracias a la cuantización int8.
- **Chatbot de atención al cliente con base de conocimiento acotada:** al limitarse a responder desde el contexto recuperado y abstenerse cuando no hay datos, reduce el riesgo de respuestas inventadas en dominios regulados.
- **Extracción de respuestas en pipelines de formularios:** el modelo puede rellenar campos a partir de contexto recuperado, usando el formato `<ctx>/<q>/<ans>` como contrato de entrada y salida.
- **Prototipado de RAG en edge sin infraestructura:** útil para validar flujos de recuperación y prompting en dispositivos antes de escalar a modelos mayores en servidor.
- **Filtrado de consultas sin respuesta:** el comportamiento de abstención `NO_DATA` permite construir un clasificador previo que decide si merece la pena invocar un modelo mayor en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada en la model card es una "prueba de silencio" con 5 preguntas conversacionales, con resultado `4/5 PASS`, que evalúa la capacidad de abstenerse o no responder de forma conversacional. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- **VRAM estimada:** al tratarse de un modelo de 270M en int8 dinámico, el peso ronda los 0,3 GB; el repositorio ocupa 0,6 GB. La memoria de trabajo depende del KV cache (hasta 1024 tokens).
- **GPU recomendadas:** no aplica para el runtime objetivo (LiteRT-LM está pensado para CPU/NPU/GPU móvil). En escritorio podría ejecutarse en cualquier GPU consumer, pero no es el escenario de uso previsto.
- **Consumer GPU:** sí cabe en cualquier GPU consumer, aunque el formato LiteRT/TFLite no es el habitual para GPU de escritorio.
- **Opciones de despliegue:** LiteRT-LM / TFLite (runtime nativo para Android/iOS). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| shebxyd/gemma-3-270m-muda-rag-litertlm | 270M | 1024 | LiteRT/TFLite | Gemma | RAG edge, abstención `NO_DATA` |
| google/gemma-3-270m | 270M | no disponible en esta ficha | safetensors/GGUF | Gemma | Modelo base generalista |
| shebxyd/gemma-3-270m-muda-rag | 270M | no disponible en esta ficha | safetensors | Gemma | Ajuste RAG sin exportar a LiteRT |

La comparativa se limita a las variantes del mismo linaje; no se dispone de datos de benchmarks para comparar rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- **Sesgos:** no se han documentado sesgos específicos; al derivar de Gemma 3, hereda los sesgos del modelo base.
- **Alucinación:** el diseño busca reducirla mediante abstención `NO_DATA`, pero no hay evaluación sistemática publicada más allá de la prueba de silencio de 5 preguntas.
- **Contexto:** ventana de 1024 tokens, insuficiente para documentos largos; obliga a trocear el contexto recuperado.
- **Idioma:** solo español e inglés; el rendimiento en otros idiomas no está garantizado.
- **Licencia:** sujeta a Gemma Terms of Use; es necesario revisar las restricciones de uso comercial antes de desplegar en producción.
- **Madurez:** el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día; no hay evidencia de uso en producción ni de mantenimiento continuado.
- **Formato:** el formato LiteRT/TFLite limita las opciones de despliegue fuera de entornos móviles o edge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shebxyd/gemma-3-270m-muda-rag-litertlm
- Modelo base del ajuste: https://huggingface.co/shebxyd/gemma-3-270m-muda-rag
- Modelo original: https://huggingface.co/google/gemma-3-270m
- Dataset de validación: https://huggingface.co/datasets/shebxyd/nori-dataset-muda-no_conversational
