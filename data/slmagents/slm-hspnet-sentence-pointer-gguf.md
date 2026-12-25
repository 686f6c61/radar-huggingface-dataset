# slmagents/slm-hspnet-sentence-pointer-gguf

## Resumen

HSPNet (`SLMSentencePointer`) es un modelo de "pointer-offset" jerárquico de 4 niveles empaquetado en el ecosistema SLMAgents 2.1 y publicado por slmagents. Resuelve tareas de question answering extractivo sobre corpus documentales: en lugar de generar texto token a token con un LLM autoregresivo, predice identificadores de frases candidatas y localiza offsets de palabra y de carácter dentro de ellas para componer una respuesta verbatim. Con ello elimina el coste por token de APIs y reduce la alucinación de hechos a un 0,0% declarado en los experimentos del autor.

El repositorio publicado es la versión GGUF v3 del modelo base `slmagents/slm-hspnet-sentence-pointer`, con 369.188.399 parámetros y cuantizaciones `Q8_0` (375 MB), `Q4_0` (220 MB) y `F16` (705 MB). La arquitectura combina un codificador de ventanas de 24 capas (inicializado desde `mixedbread-ai/mxbai-embed-large-v1`), un transformer de grafo de frases bidireccional de 4 capas, un decodificador de punteros de 2 capas y una cabeza de span de offsets de palabra de 10,8 MB.

Su relevancia actual radica en que permite inferencia solo en CPU y sin reranker ni LLM generativo: el autor reporta 326,7 ms p50 sobre 629 frases candidatas (11.151 tokens) y 698,6 ms p50 sobre 1.887 frases (34.120 tokens) en un Apple M5 con 4 hilos, mientras que un pipeline equivalente de SLM local más reranker tarda entre 12,3x y 21,5x más. La licencia MIT facilita su uso comercial y el despliegue en entornos con GPUs limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de punteros jerarquica de 4 niveles (codificador de ventanas de 24 capas, transformer de grafo de frases de 4 capas, decodificador de punteros de 2 capas y cabeza de span de offsets de palabra) |
| Parametros totales | 369.188.399 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el autor reporta evaluacion sobre 629 frases (11.151 tokens) y 1.887 frases (34.120 tokens) en modo ventana lineal O(N) |
| Tipos de cuantizacion | Q8_0, Q4_0 y F16 en GGUF; se citan ademas INT8 y FP16 en ONNX y 8-bit affine en MLX |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (este repositorio); tambien SafeTensors FP16, ONNX INT8, ONNX FP16 y MLX 8-bit en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo se organiza en cuatro grafos o niveles. El nivel 1 (`level1_window_encoder_int8.onnx`, 321,1 MB) es un codificador de tokens y frases con compuerta por ventana cruzada de 24 capas, inicializado desde `mixedbread-ai/mxbai-embed-large-v1`, que empaqueta consulta y ventanas multisentencia en memoria lineal O(N) e incluye embeddings de rol discursivo (`HEADER`, `BULLET`, `EXCEPTION`, `PRONOUN`) y de bloque numerico (`IN_RANGE`, `BELOW_MIN`, `ABOVE_MAX`). El nivel 2 (`level2_global_graph_int8.onnx`, 12,7 MB) es un transformer de grafo de frases bidireccional de 4 capas con sesgo de atención invariante al orden de trozos y una cabeza de veredicto de 6 clases (`DIRECT`, `YES`, `NO`, `CONDITIONAL`, `AMBIGUOUS`, `UNANSWERABLE`). El nivel 3 (`level3_pointer_decoder_int8.onnx`, 8,7 MB) es un decodificador autoregresivo de conjunto de punteros que predice `sentence_ids` ordenados hasta `[STOP]`, con fusión Product-of-Experts del nivel 1, cobertura de subconsultas unigramas/bigramas y supresión de duplicados léxicos y numéricos. El nivel 4 (`level4_word_offset_span_int8.onnx`, 10,8 MB) es una cabeza de span de offsets de palabra y conectores discursivos que predice `(token_start_logits, token_end_logits, joiner_logits)`.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El autor declara dos modos de salida: `mode="offset"`, que localiza offsets de palabra y de carácter y reconstruye prosa con conectores gramaticales manteniendo procedencia verbatim del 100%; y `mode="sentence"`, que devuelve frases completas en orden cronológico o procedural, respetando encabezados de lista, anáforas hacia atrás y cláusulas de excepción legales. El autor reporta 96,39% de IoU en span de palabra y 94,29% de precisión en la cabeza de conectores.

## Capacidades

- Question answering extractivo sobre documentos, devolviendo frases o spans verbatim en lugar de texto generado.
- Predicción de offsets exactos de palabra y de carácter dentro de las frases seleccionadas.
- Ordenación discursiva y procedural de las frases respuesta (`sentence_ids` ordenados hasta `[STOP]`).
- Clasificación de veredicto en 6 clases: `DIRECT`, `YES`, `NO`, `CONDITIONAL`, `AMBIGUOUS`, `UNANSWERABLE`.
- RAG sin coste por token y sin reranker ni LLM autoregresivo en el pipeline.
- Manejo de corpus multibancarios dispersos con múltiples manuales y orden de consulta indiferente.
- Detección de roles discursivos (encabezados, bullets, excepciones, pronombres) y bloques numéricos (en rango, por debajo del mínimo, por encima del máximo).
- Supresión de duplicados léxicos y numéricos en la decodificación de punteros.
- Funcionamiento en CPU con memoria lineal en el número de tokens.

## Casos de uso

- Atención al cliente bancaria sobre manuales de producto: el modelo responde consultas sobre condiciones de cuentas, depósitos y préstamos extrayendo la frase normativa exacta del manual, sin inventar cifras ni tasas. Es adecuado porque la salida es verbatim y el veredicto incluye clase `UNANSWERABLE` para preguntas fuera de catálogo.
- Cumplimiento normativo y extracción de cláusulas de excepción: en el modo `sentence`, el modelo arrastra automáticamente frases de excepción legal (`However`, `Unless`, `No penalty`) junto a la respuesta primaria, lo que reduce el riesgo de respuestas legalmente incompletas.
- RAG empresarial en producción sobre corpus de gran tamaño: el autor reporta 98,6% de precisión sobre 1.887 frases (34.120 tokens) en 698,6 ms p50 en CPU de 4 hilos, por lo que es viable como retriever y respondedor unificado dentro de un servicio sin GPU.
- Despliegue en edge y entornos sin GPU: la versión `Q4_0` ocupa 220 MB y se ejecuta en CPUs x86-64 y ARM64 o en Apple Silicon mediante GGUF o MLX, lo que permite instalar el servicio en cajas de sucursal, terminales o dispositivos con memoria limitada.
- Fine-tuning y evaluación académica: el repositorio en SafeTensors FP16 (704 MB) y licencia MIT permite investigar arquitecturas de punteros y reproducir los benchmarks en PyTorch sobre GPU o CPU.
- Asistentes sobre documentación técnica y procedimientos: el decodificador de nivel 3 ordena pasos procedurales y respeta la jerarquía de encabezados de lista a escenario, adecuado para guiones de onboarding o checklists operativas.
- Verificación de rangos numéricos en formularios y tarifas: las etiquetas `IN_RANGE`, `BELOW_MIN` y `ABOVE_MAX` permiten responder si un importe o plazo cumple la franja definida en el manual sin cálculo generativo.
- Servicio de QA en pipelines ONNX Runtime (CUDA, TensorRT, CoreML o DirectML): la variante ONNX FP16 de 705 MB ofrece la misma arquitectura en 4 grafos dinámicos para entornos con aceleración de inferencia no GGUF.

## Benchmarks y rendimiento

Los datos disponibles en la model card son mediciones en CPU (Apple M5, 4 hilos de rendimiento fijados, `n_gpu_layers=0`) y están ordenadas por precisión descendente y latencia p50 ascendente. La tabla de comparación completa frente a SLMs generativos y rerankers no está incluida en la información proporcionada, por lo que solo se recogen las cifras de HSPNet citadas en el texto.

| Escenario | Corpus | Precisión | Latencia p50 | Hardware |
|---|---|---|---|---|
| Ventana estandar | 629 frases candidatas (11.151 tokens) | 100,0% | 326,7 ms | Apple M5, CPU, 4 hilos |
| Suite multibancaria | 1.887 frases (34.120 tokens) | 98,6% | 698,6 ms | Apple M5, CPU, 4 hilos |
| Head de span de palabra (nivel 4) | no disponible | 96,39% IoU | no disponible | no disponible |
| Head de conectores discursivos (nivel 4) | no disponible | 94,29% | no disponible | no disponible |

El autor declara que HSPNet es entre 12,3x y 21,5x más rápido que SLMs generativos locales en CPU con reranker, y que la tasa de alucinación de hechos y numeros es del 0,0%. No se publican resultados de benchmarks estandarizados como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el autor reporta pico de RSS de entre 1,29 GB y 1,89 GB con los grafos INT8 totalizando 353,2 MB en disco.
- Tamano en disco por cuantizacion: `Q4_0` 220 MB, `Q8_0` 375 MB, `F16` 705 MB.
- CPU objetivo: x86-64 y ARM64 multinucleo (mínimo 4 hilos de rendimiento recomendados por el autor); Apple Silicon M1 a M5 en memoria unificada mediante MLX 8-bit o GGUF.
- GPU: no se documenta un caso de uso GPU para la variante GGUF; la variante ONNX FP16 puede ejecutarse con CUDA, TensorRT, CoreML o DirectML. GPU concretas como A100, H100 o RTX 4090 no se mencionan en la información disponible.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1 GB de memoria libre o directamente en CPU, dado el tamano de los pesos (220 a 705 MB).
- Opciones de despliegue: llama.cpp y ecosistema GGUF (este repositorio), ONNX Runtime en INT8 y FP16, Apple MLX 8-bit y PyTorch con SafeTensors FP16.
- Latencia y throughput: 326,7 ms p50 para 629 frases y 698,6 ms p50 para 1.887 frases en CPU Apple M5 con 4 hilos; throughput en tokens por segundo no disponible.
- Coste por token: 0,00 en APIs en los experimentos del autor (inferencia local).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSPNet (`slm-hspnet-sentence-pointer-gguf`) | 369.188.399 | no disponible; evaluado hasta 34.120 tokens | Pointer-offset jerarquico, sin generacion autoregresiva | MIT | GGUF, ONNX INT8/FP16, MLX 8-bit, SafeTensors FP16 |
| Reranker cross-encoder tipo BERT-base clasico | no disponible en la informacion | 512 tokens tipicos (no confirmado aqui) | Clasificacion de relevancia por par consulta-pasaje | variable | ecosistema de sentence-transformers |
| SLM generativo local en CPU (familia Qwen o Llama de 0,5 a 1,5 B) | no disponible en la informacion | no disponible | Generacion autoregresiva con reranker en cascada | variable | GGUF y safetensors |

La comparativa cuantitativa del autor frente a SLMs generativos y rerankers en CPU se limita a los factores declarados de 12,3x a 21,5x de aceleracion y al 0,0% de alucinacion factual; no se incluyen cifras por modelo comparable en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles (`en`); no hay datos de rendimiento en castellano u otros idiomas.
- No es un generador de texto libre: solo puede responder extrayendo contenido de las frases candidatas suministradas, por lo que fallara en preguntas cuya respuesta no esté en el corpus.
- Las cifras de precisión del 100% y 98,6% provienen de experimentos del autor sobre manuales bancarios concretos; no hay validación independiente publicada en la información disponible.
- Las etiquetas `zero-token-cost` y `zero-hallucination` son afirmaciones del autor; el riesgo de alucinación se reduce a la extracción verbatim, pero no se elimina el riesgo de seleccionar pasajes erróneos o de que el conjunto de conectores de nivel 4 introduzca matices incorrectos.
- Depende de una arquitectura propia empaquetada en SLMAgents 2.1 (`slm_sentence_pointer`); el soporte en llama.cpp genérico puede ser limitado si no implementa los cuatro grafos personalizados.
- No se han publicado datos de sesgos, composición del dataset de entrenamiento ni evaluación de robustez frente a prompts adversarios.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero conviene revisar la licencia del modelo base de embedding (`mixedbread-ai/mxbai-embed-large-v1`) si se redistribuye el codificador derivado.
- El modelo tiene 0 likes y 341 descargas en el momento de la consulta; es un artefacto reciente (creado el 2026-12-21) sin validación de la comunidad.
- La decodificación en modo `sentence` puede devolver frases largas y redundantes si el corpus contiene listas anidadas mal estructuradas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-gguf
- Modelo base en SafeTensors FP16: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer
- Variante ONNX INT8: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx
- Variante ONNX FP16: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx-fp16
- Variante Apple MLX 8-bit: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-mlx-8bit
- Repositorio SLMAgents: https://github.com/SLMAgentsLab/SLMAgents
- Modelo de embedding base del codificador: https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1
