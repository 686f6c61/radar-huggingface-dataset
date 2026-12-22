# slmagents/slm-hspnet-sentence-pointer

## Resumen

HSPNet (`SLMSentencePointer`) es un modelo de question-answering jerárquico de cuatro niveles desarrollado por `slmagents`, especializado en RAG sin generación autorregresiva. En lugar de encadenar un reranker cross-encoder con un LLM generativo, el modelo predice directamente los `sentence_ids` relevantes de un corpus candidato y, opcionalmente, los offsets exactos a nivel de palabra y carácter dentro de esas frases, devolviendo respuestas con procedencia literal verificable.

Se construye sobre el encoder `mixedbread-ai/mxbai-embed-large-v1` (369 millones de parámetros) y añade cabezales específicos: un encoder de ventana de 24 capas, un grafo transformer bidireccional de 4 capas entre documentos, un decodificador de punteros autorregresivo de 2 capas y un cabezal de span de offsets a nivel de palabra. El resultado es un modelo de 369,19 millones de parámetros, con pesos en safetensors FP16 (0,7 GB de repositorio), licencia MIT y pipeline `question-answering` en inglés.

Su relevancia actual reside en la promesa de coste cero en tokens y latencia de subsegundo en CPU estándar: el autor reporta 326,7 ms p50 sobre 629 frases candidatas (11.151 tokens) y 698,6 ms p50 sobre 1.887 frases multi-banco (34.120 tokens) en un Apple M5 de 4 hilos, sin GPU. Es un enfoque alternativo a los pipelines RAG clásicos para dominios regulados donde la fidelidad factual es crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de punteros jerárquica de 4 niveles sobre encoder transformer (base `mixedbread-ai/mxbai-embed-large-v1`) |
| Parametros totales | 369.188.399 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera sobre ventanas de frases candidatas; el benchmark reporta 34.120 tokens de corpus candidato) |
| Tipos de cuantizacion | FP16 (safetensors y ONNX), INT8 (ONNX dinámico), Q8_0 / Q4_0 / F16 (GGUF), 8-bit affine (MLX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16), ONNX (INT8 y FP16), GGUF, MLX 8-bit |
| Libreria | safetensors |
| Pipeline | question-answering |
| Modelo base | mixedbread-ai/mxbai-embed-large-v1 |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

HSPNet es una red de punteros de offsets jerárquica de cuatro niveles empaquetada dentro de SLMAgents 2.1 bajo el identificador `slm_sentence_pointer`. El nivel 1 es un encoder de ventana de 24 capas inicializado desde `mixedbread-ai/mxbai-embed-large-v1` que empaqueta la consulta junto con ventanas de múltiples frases en memoria lineal O(N), incorporando embeddings de rol discursivo (`HEADER`, `BULLET`, `EXCEPTION`, `PRONOUN`) y de slab numérico (`IN_RANGE`, `BELOW_MIN`, `ABOVE_MAX`). El nivel 2 es un transformer de grafo bidireccional de 4 capas entre documentos con sesgo de atención `same_doc_matrix` invariante al orden de los chunks y una cabeza de veredicto de 6 clases (`DIRECT`, `YES`, `NO`, `CONDITIONAL`, `AMBIGUOUS`, `UNANSWERABLE`).

El nivel 3 es un decodificador de punteros autorregresivo de 2 capas que predice `sentence_ids` ordenados hasta `[STOP]`, combinando fusión Product-of-Experts con la salida del nivel 1, cobertura de sub-consultas unigrama/bigrama y supresión de duplicados léxicos y numéricos. El nivel 4 es un cabezal de span de offsets a nivel de palabra (`WordOffsetSpanPointer`) que predice `(token_start_logits, token_end_logits, joiner_logits)` para localizar el inicio y fin exactos de la respuesta dentro de la frase y unir los fragmentos con conectores discursivos. El autor reporta 96,39 % de Word-Span IoU y 94,29 % de precisión en el joiner.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo se distribuye en cinco formatos (ONNX INT8, GGUF, MLX 8-bit, safetensors FP16 y ONNX FP16) bajo el mismo identificador de autor.

## Capacidades

- Question-answering extractivo sobre corpus de frases candidatas, sin generación autorregresiva de tokens.
- Modo `offset`: predice `sentence_ids` en orden discursivo y localiza offsets de palabra y carácter (`word_start -> word_end`, `start_offset -> end_offset`, `passage_start_offset -> passage_end_offset`) para devolver prosa fluida con procedencia literal.
- Modo `sentence`: devuelve frases completas del corpus en orden cronológico o procedimental, con anclaje de referencias anafóricas y cláusulas de excepción legal.
- Clasificación de veredicto en 6 clases (`DIRECT`, `YES`, `NO`, `CONDITIONAL`, `AMBIGUOUS`, `UNANSWERABLE`).
- Ordenación procedimental de fragmentos dispersos entre múltiples documentos.
- Supresión de duplicados léxicos y numéricos durante el decodificado de punteros.
- Inferencia en CPU sin GPU, con latencias de subsegundo según el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad nativa; el ordenamiento procedimental es la única forma de multi-paso documentada.
- Capacidades multilingües: limitadas al inglés (`en`).
- Capacidades especiales: coste cero en tokens de API, sin reranker, sin alucinación numérica o factual según el autor.

## Casos de uso

- Atención al cliente en banca: el modelo responde consultas sobre manuales de productos (préstamos hipotecarios, cuentas de ahorro, depósitos a plazo fijo) devolviendo frases literales del manual con offsets exactos, lo que permite auditar la respuesta contra el documento fuente sin riesgo de cifras inventadas.
- Cumplimiento normativo y auditoría: al devolver siempre texto verbatim con `sentence_ids` y offsets de carácter, un revisor puede verificar cada afirmación contra el manual original sin revisar una generación libre.
- RAG empresarial multi-documento: con 1.887 frases candidatas (34.120 tokens) en 698,6 ms p50 en CPU, el modelo sirve consultas sobre varios manuales fusionados sin necesidad de infraestructura GPU ni coste por token.
- Asistentes de procedimientos operativos: el modo `sentence` con ordenación procedimental y anclaje de referencias anafóricas permite responder "¿cómo se hace X?" devolviendo los pasos en orden correcto, incluyendo encabezados padre y elementos hijo.
- Despliegue en edge y entornos sin GPU: los formatos GGUF (Q4_0 de 220 MB) y ONNX INT8 (353 MB) permiten ejecutar el modelo en portátiles, CPUs ARM64 o dispositivos sin acelerador, con latencias de subsegundo.
- Fine-tuning e investigación en PyTorch: la versión safetensors FP16 (704 MB) permite reentrenar los cabezales sobre dominios específicos (seguros, telecomunicaciones, salud) partiendo del encoder `mxbai-embed-large-v1`.
- Aplicaciones Apple Silicon: la variante MLX 8-bit (375 MB, `group_size=64`) está pensada para memoria unificada de M1 a M5, útil para prototipos locales en mac.

## Benchmarks y rendimiento

Los datos provienen de los benchmarks publicados por el autor en la model card, ejecutados en un Apple M5 con 4 hilos de rendimiento fijados, `n_gpu_layers=0` y 0 GPU. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Escenario | Frases candidatas | Tokens | Latencia p50 | Precisión | Hardware |
|---|---|---|---|---|---|
| Suite de 629 frases | 629 | 11.151 | 326,7 ms | 100,0 % | Apple M5, CPU, 4 hilos |
| Suite multi-banco (6 manuales, 30 consultas) | 1.887 | 34.120 | 698,6 ms | 98,6 % | Apple M5, CPU, 4 hilos |

El autor afirma que el modelo es entre 12,3 y 21,5 veces más rápido que SLMs generativos locales en CPU pura con reranker, con coste de 0,00 en tokens y 0,0 % de alucinación numérica o factual. Estas cifras no han sido verificadas de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, el modelo FP16 ocupa aproximadamente 704 MB de pesos más activaciones, por lo que cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: no se especifican en la model card; el modelo está optimizado para CPU y no requiere GPU.
- Cabe en consumer GPU: sí, en cualquier GPU de consumo con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.) usando safetensors FP16 u ONNX FP16.
- Opciones de despliegue: PyTorch (safetensors), ONNX Runtime (INT8 y FP16, con soporte CUDA, TensorRT, CoreML y DirectML), llama.cpp u otro runtime GGUF, MLX en Apple Silicon, y el paquete SLMAgents 2.1 del autor.
- Latencia y throughput estimados: 326,7 ms p50 para 629 frases y 698,6 ms p50 para 1.887 frases en Apple M5 de 4 hilos; no se reporta throughput en tokens por segundo porque el modelo no genera tokens autorregresivamente.
- Memoria RSS pico: aproximadamente 1,29 a 1,89 GB en la variante ONNX INT8 según el autor.

## Comparativa con modelos similares

No se dispone de comparativas directas con modelos equivalentes en la información proporcionada. La model card menciona comparaciones agregadas frente a "SLMs generativos locales en CPU con reranker" (12,3x a 21,5x más rápido), pero no identifica los modelos concretos ni sus cifras. Como referencia estructural, el modelo base `mixedbread-ai/mxbai-embed-large-v1` es un encoder de 335 millones de parámetros orientado a embeddings y recuperación, mientras que HSPNet añade cabezales de puntero y offset para responder preguntas sin generación.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSPNet (`slm-hspnet-sentence-pointer`) | Red de punteros jerárquica | 369 M | No disponible | MIT | Hugging Face (safetensors, ONNX, GGUF, MLX) |
| `mixedbread-ai/mxbai-embed-large-v1` | Encoder de embeddings | ~335 M | No disponible | MIT (según el autor base) | Hugging Face |
| SLMs generativos locales en CPU (no identificados) | LLM generativo | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo soporta inglés (`en`); no se documenta cobertura multilingüe.
- Está diseñado para question-answering extractivo sobre un corpus de frases candidatas predefinido; no genera texto libre ni responde preguntas fuera del corpus.
- La precisión reportada (100,0 % y 98,6 %) procede de benchmarks del propio autor sobre manuales bancarios; no hay validación independiente en la información disponible.
- El rendimiento depende de la calidad del corpus candidato y del preprocesado de frases; un corpus mal segmentado degradará la recuperación.
- No se documentan sesgos conocidos, pero al estar entrenado sobre manuales bancarios, su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: el autor afirma 0,0 % en cifras y hechos, pero el modelo puede seleccionar frases irrelevantes o mal ordenadas si la consulta es ambigua o el corpus contiene información contradictoria.
- La licencia MIT permite uso comercial sin restricciones documentadas, pero conviene verificar las condiciones del modelo base `mxbai-embed-large-v1`.
- El modelo tiene 26 descargas y 0 likes en el momento de la consulta; es un proyecto reciente con poca validación comunitaria.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso más allá del ordenamiento procedimental de frases.

## Enlaces

- Repositorio principal (safetensors FP16): https://huggingface.co/slmagents/slm-hspnet-sentence-pointer
- Variante ONNX INT8: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx
- Variante GGUF: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-gguf
- Variante MLX 8-bit: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-mlx-8bit
- Variante ONNX FP16: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx-fp16
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1
- Repositorio SLMAgents 2.1: https://github.com/t00114218-stack/SLMAgents
