# Tom09S/wikimind-4-100M-chat-sft1

## Resumen

WikiMind 4 100M Chat (SFT 1) es un modelo de conversación en francés desarrollado por Tom09S, construido desde cero sobre una arquitectura híbrida que combina un núcleo tipo Llama de aproximadamente 101 millones de parámetros con una tabla de memoria n-gram (denominada "engram") de 134 millones de parámetros. El modelo parte de la base Tom09S/wikimind-4-100M-engram-v6 y se ha afinado mediante SFT sobre conversaciones en francés, aplicando la pérdida únicamente sobre los turnos de respuesta del asistente.

El modelo aborda el problema de dotar a un modelo de conversación de tamaño reducido con capacidad de recuperación de conocimiento factual mediante una memoria n-gram externa, en lugar de depender exclusivamente de los pesos del transformer. Está pensado explícitamente para su uso con fuentes proporcionadas (RAG), dado que el autor advierte que con ~100M de parámetros el modelo inventa hechos con facilidad.

Es relevante ahora por su enfoque poco habitual (memoria n-gram acoplada a un transformer pequeño) y por su orientación a inferencia en CPU, con un rendimiento medido de 12,3 tokens por segundo sin caché. El formato de conversación es `[BOS] <|user|> pregunta <|assistant|> respuesta [EOS]` y no es compatible con llama.cpp ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (~101M) + tabla de memoria n-gram "engram" (134M) |
| Parametros totales | 101.028.864 (según safetensors; la model card indica ~101M en el núcleo más 134M en la tabla n-gram) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no compatible con GGUF / llama.cpp) |
| Idiomas soportados | francés (fr) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un núcleo transformer de estilo Llama de aproximadamente 101 millones de parámetros con una tabla de memoria n-gram de 134 millones de parámetros, un componente que el autor denomina "engram". Esta memoria n-gram se hereda de la base Tom09S/wikimind-4-100M-engram-v6 y actúa como un mecanismo de recuperación asociativa sobre secuencias de tokens, complementando la capacidad paramétrica del transformer. El entrenamiento se ha realizado desde cero (from-scratch) para el núcleo, seguido de un ajuste supervisado (SFT) sobre conversaciones en francés con la pérdida calculada exclusivamente sobre las respuestas del asistente.

Los datos de SFT provienen de varias fuentes con los siguientes volúmenes en tokens: openhermes (71,4M), french_instruct (50,4M), smoltalk2 (18,0M), tulu3_instruct (6,9M), croissant (5,8M), aya (0,2M) e identite (0,0M). No se especifica en la información disponible si hubo RLHF o DPO posteriores, ni el número total de tokens de preentrenamiento del núcleo. El formato de conversación es `[BOS] <|user|> pregunta <|assistant|> respuesta [EOS]`, gestionado mediante el script `wm_chat.py`.

## Capacidades

- Generación de texto conversacional en francés, con formato de turnos usuario/asistente.
- Ajuste específico para chat mediante SFT con pérdida solo en respuestas.
- Recuperación de conocimiento factual a través de la memoria n-gram (engram) acoplada al transformer.
- Uso previsto con fuentes externas proporcionadas (RAG) para mitigar la invención de hechos.
- Inferencia en CPU mediante el script `wm_infer.py --model . --chat`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente conversacional en francés sobre CPU: el modelo puede desplegarse en un PC sin GPU usando `wm_infer.py --chat`, con un rendimiento medido de 12,3 tokens por segundo sin caché, adecuado para prototipos y entornos con recursos limitados.
- Generación aumentada por recuperación (RAG) en francés: dado que el autor advierte de la tendencia a inventar hechos, el modelo encaja en pipelines donde se le inyectan documentos o fragmentos como contexto antes de responder.
- Experimentación académica con memorias n-gram: sirve como banco de pruebas para estudiar cómo una tabla engram de 134M complementa a un transformer de ~101M en tareas de recuperación factual.
- Chatbot de dominio cerrado: con un corpus acotado proporcionado en el prompt, puede gestionar preguntas frecuentes o consultas sobre documentación interna en francés.
- Evaluación de técnicas de SFT con pérdida solo en respuestas: útil para reproducir y comparar metodologías de ajuste conversacional en modelos pequeños.
- Prototipado rápido de interfaces de chat: el formato de turnos definido y los scripts de inferencia permiten integrar el modelo en demos locales sin infraestructura de GPU.
- Investigación sobre eficiencia en CPU: con 12,3 tok/s sin caché, es un caso práctico para medir el impacto de la memoria n-gram en latencia y throughput en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye únicamente métricas internas de generación:

| Metrica | Valor |
|---|---|
| Proporcion de respuestas terminadas con EOS | 0,6 |
| Proporcion de respuestas en bucle | 0,05 |
| Longitud media en tokens | 118,5 |
| Throughput en CPU sin cache (tok/s) | 12,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está orientado a ejecución en CPU.
- GPU recomendadas: no disponible; no se documenta despliegue en GPU.
- Cabe en GPU de consumo: no se especifica, aunque por tamaño (~101M en safetensors, repo de 1,9 GB) cabría en cualquier GPU de consumo moderna si se habilitara soporte; no obstante, no se documenta.
- Opciones de despliegue: `wm_infer.py` (script propio del autor) en CPU; no compatible con llama.cpp ni GGUF; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 12,3 tokens por segundo en CPU sin caché (dato medido por el autor).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría (modelos conversacionales en francés de ~100M de parámetros o arquitecturas con memoria n-gram).

## Limitaciones y advertencias

- Con ~100M de parámetros, el modelo inventa hechos con facilidad; el propio autor recomienda usarlo con fuentes proporcionadas (RAG).
- Solo soporta francés; no se documentan capacidades multilingües.
- Un 40% de las respuestas no terminan con EOS (part_reponses_terminees_par_EOS = 0,6) y un 5% entran en bucle, lo que puede requerir control de generación en producción.
- No es compatible con llama.cpp ni con GGUF, lo que limita las opciones de despliegue y cuantización estándar.
- Licencia cc-by-sa-4.0: permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones para productos propietarios.
- No se documenta longitud de contexto, sesgos conocidos ni comportamiento fuera del dominio conversacional.
- El repositorio no registra descargas ni likes, lo que sugiere un modelo reciente y sin validación comunitaria externa.

## Enlaces

- Hugging Face: https://huggingface.co/Tom09S/wikimind-4-100M-chat-sft1
- Modelo base: https://huggingface.co/Tom09S/wikimind-4-100M-engram-v6
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
