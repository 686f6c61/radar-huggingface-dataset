# Tom09S/wikimind-4-100M-chat-rag-4k

## Resumen

WikiMind 4 100M Chat + RAG es un modelo de generación de texto en francés desarrollado por Tom09S, entrenado desde cero (from-scratch) sobre una arquitectura tipo Llama de aproximadamente 101 millones de parámetros, complementada con una tabla de memoria n-gram (engram) de 134 millones de entradas. El modelo está especializado en dos tareas: conversación multi-turno en francés y generación aumentada por recuperación (RAG) sobre documentos, con un formato explícito de citación de fuentes y capacidad de rechazo cuando la respuesta no está presente en los documentos proporcionados.

Su relevancia radica en que aborda el problema del RAG de bajo coste computacional: en lugar de depender de un modelo grande con ventana de contexto amplia, combina un transformer compacto con un índice BM25 externo y una memoria n-gram que permite recuperar turnos anteriores de la conversación. El contexto se ha extendido a 4096 tokens mediante ajuste de la base RoPE a 50 000. El modelo está pensado para ejecutarse en CPU con caché KV, alcanzando 32,7 tokens por segundo en ese entorno.

La licencia es CC-BY-SA 4.0 y el modelo no es compatible con llama.cpp ni GGUF, lo que limita su despliegue a los scripts de inferencia propios del autor (`wm_infer.py`, `wm_rag.py`, `wm_chat.py`). El repositorio ocupa 1,4 GB e incluye pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (from-scratch) con memoria n-gram (engram) auxiliar |
| Parametros totales | 101.028.864 (aprox. 101M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (base RoPE 50 000) |
| Tipos de cuantizacion | No disponible (no compatible con GGUF/llama.cpp) |
| Idiomas soportados | Francés (fr) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un núcleo transformer decoder-only de estilo Llama con aproximadamente 101M de parámetros y una tabla de memoria n-gram (engram) de 134M de entradas. Esta tabla actúa como memoria asociativa que permite recuperar información de turnos de conversación anteriores y de pasajes de documentos, complementando la ventana de contexto de 4096 tokens. La extensión de contexto se logra ajustando la base RoPE a 50 000.

El entrenamiento se realizó en dos fases: primero un ajuste supervisado (SFT 2) sobre conversaciones francesas limpias, y después un ajuste específico para tareas de pregunta-respuesta sobre fuentes documentales, con instrucción de citar fuentes en formato `[n]` y de rechazar responder cuando la información no está en las fuentes. Los datos de entrenamiento declarados son: rag_frenchqa (53,6M tokens), openhermes (10,1M tokens), french_instruct (7,8M tokens), smoltalk2 (5,0M tokens) e identite (0,0M tokens). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en francés con soporte multi-turno.
- Generación aumentada por recuperación (RAG) sobre documentos de cualquier tamaño mediante índice BM25 externo (`wm_rag.py`).
- Citación de fuentes en formato `[n]` dentro de las respuestas.
- Rechazo explícito cuando las fuentes no contienen la respuesta (tasa de rechazo correcto medida de 0,972 sobre 240 casos).
- Recuperación de turnos anteriores de la conversación mediante la memoria n-gram.
- Instrucciones de sistema para restringir la respuesta exclusivamente a las fuentes proporcionadas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente documental de bajo coste: el modelo responde preguntas sobre un corpus de documentos indexado con BM25, citando el pasaje fuente y rechazando responder cuando no hay evidencia, lo que lo hace adecuado para entornos con recursos limitados en CPU.
- Chatbot de atención al cliente en francés: gestiona conversaciones multi-turno con contexto de 4096 tokens y recupera turnos previos mediante la memoria n-gram, sin necesidad de GPU.
- Búsqueda semántica asistida sobre archivos grandes: con `--chat --docs mes_documents/` el modelo localiza el pasaje correcto en documentos de cualquier tamaño (tasa de acierto de pasaje medida de 0,9).
- Prototipado de pipelines RAG: sirve como banco de pruebas para evaluar formatos de citación, instrucciones de sistema y estrategias de rechazo antes de escalar a modelos mayores.
- Despliegue en entornos con privacidad estricta: al ejecutarse en CPU con scripts locales, los documentos no salen del equipo, lo que encaja en contextos con requisitos de confidencialidad.
- Educación y demostración: modelo pequeño y reproducible desde cero útil para estudiar el efecto de la memoria n-gram y del ajuste RoPE en tareas de recuperación.
- Generación de respuestas extractivas con trazabilidad: la combinación de citación y rechazo permite construir respuestas auditables sobre normativa o documentación interna en francés.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| chat_termine_par_EOS | 0,8 |
| chat_disclaimers_IA | 0 |
| rag_reponse_correcte | 0,203 |
| rag_bonne_citation | 0,586 |
| rag_refus_correct_sans_reponse | 0,972 |
| rag_n | 240 |
| long_tokens_indexes | 8319 |
| long_recherche_trouve_bon_passage | 0,9 |
| long_reponse_correcte | 0,183 |
| cpu_tok_s_cache_kv | 32,7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son internas del autor y miden comportamiento conversacional, calidad de citación, rechazo y velocidad en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado; el modelo está diseñado para ejecutarse en CPU con caché KV.
- GPU recomendadas: no se especifican; por tamaño (101M de parámetros) cabría en cualquier GPU consumer, pero no se documenta soporte CUDA ni despliegue con vLLM, TGI o llama.cpp.
- Cabe en GPU consumer: sí por tamaño, aunque el autor solo documenta ejecución en CPU.
- Opciones de despliegue: scripts propios `wm_infer.py` (inferencia y chat), `wm_rag.py` (índice BM25) y `wm_chat.py` (formato de chat RAG). No compatible con llama.cpp ni GGUF.
- Latencia y throughput: 32,7 tokens por segundo en CPU con caché KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| WikiMind 4 100M Chat + RAG | ~101M + 134M n-gram | 4096 | fr | CC-BY-SA 4.0 | Scripts propios, CPU |
| TinyLlama 1.1B | 1,1B | 2048 | en (multilingüe limitado) | Apache 2.0 | llama.cpp, vLLM, GGUF |
| SmolLM2 135M | 135M | 8192 | en (multilingüe limitado) | Apache 2.0 | llama.cpp, GGUF, transformers |

La comparación es aproximada: WikiMind 4 se distingue por su especialización en francés y RAG con citación, pero carece del ecosistema de despliegue y del soporte multilingüe de las alternativas. No se dispone de benchmarks comunes para comparar rendimiento de forma directa.

## Limitaciones y advertencias

- Solo soporta francés; no se documenta capacidad multilingüe.
- Tasa de respuesta correcta en RAG baja (0,203) y en preguntas largas (0,183), lo que limita su uso en producción sin verificación humana.
- No compatible con llama.cpp ni GGUF, lo que restringe las opciones de despliegue y cuantización.
- Licencia CC-BY-SA 4.0: permite uso comercial pero obliga a compartir obras derivadas bajo la misma licencia y a atribuir.
- Riesgo de alucinación inherente a modelos pequeños; el mecanismo de rechazo mitiga pero no elimina el problema.
- Ventana de contexto de 4096 tokens, insuficiente para documentos muy extensos sin el índice BM25 externo.
- Sin datos de sesgos conocidos ni evaluaciones de seguridad publicadas.
- Modelo con 0 descargas y 0 likes en Hugging Face; sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tom09S/wikimind-4-100M-chat-rag-4k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
