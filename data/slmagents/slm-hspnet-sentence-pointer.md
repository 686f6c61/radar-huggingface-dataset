# slmagents/slm-hspnet-sentence-pointer

## Resumen

HSPNet (`SLMSentencePointer`) es un modelo de question answering extractivo desarrollado por slmagents que implementa una red neuronal de punteros jerárquica de cuatro niveles sobre el encoder `mixedbread-ai/mxbai-embed-large-v1`. Su propósito es resolver RAG empresarial sin generación autorregresiva: en lugar de un pipeline de dos etapas (reranker cross-encoder más LLM generativo), el modelo selecciona oraciones candidatas, las ordena según el discurso lógico y extrae los offsets exactos de palabras y caracteres de la respuesta. El resultado es una respuesta verbatim con procedencia trazable y sin coste de tokens.

El modelo tiene 369.188.399 parámetros en pesos completos y se distribuye en múltiples formatos (SafeTensors FP16, GGUF Q8_0/Q4_0/F16, ONNX INT8/FP16 y MLX 8-bit). Está orientado a inferencia en CPU: según la model card, responde sobre 629 oraciones candidatas (11.151 tokens) en 326,7 ms de p50 con un 100,0 % de precisión, y sobre 1.887 oraciones multi-banco (34.120 tokens) en 698,6 ms de p50 con un 98,6 % de precisión, en una CPU de 4 núcleos.

Su relevancia actual radica en que elimina dos costes habituales en RAG empresarial: el reranker dedicado y la generación de tokens por API, manteniendo la fidelidad factual al devolver fragmentos literales de la fuente. La licencia es MIT y el modelo está etiquetado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de punteros jerárquica de 4 niveles (encoder de 24 capas + transformer de grafo de 4 capas + decoder de punteros de 2 capas + cabeza de spans por offset) |
| Parametros totales | 369.188.399 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija; la model card reporta evaluación sobre hasta 34.120 tokens en 1.887 oraciones candidatas mediante ventanas lineales O(N) |
| Tipos de cuantizacion | FP16 (SafeTensors y ONNX), INT8 (ONNX, 4 grafos dinámicos), GGUF Q8_0 / Q4_0 / F16, MLX 8-bit afín (group_size=64) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | SafeTensors, ONNX, GGUF, MLX |

## Arquitectura y entrenamiento

HSPNet se organiza en cuatro grafos especializados. El nivel 1 (`level1_window_encoder_int8.onnx`, 321,1 MB) es un encoder de 24 capas inicializado desde `mixedbread-ai/mxbai-embed-large-v1` que empaqueta consulta y ventanas multi-oración en memoria lineal O(N), con embeddings de rol discursivo (HEADER, BULLET, EXCEPTION, PRONOUN) y de bloque numérico (IN_RANGE, BELOW_MIN, ABOVE_MAX). El nivel 2 (`level2_global_graph_int8.onnx`, 12,7 MB) es un transformer de grafo bidireccional de 4 capas sobre oraciones, con sesgo de atención `same_doc_matrix` invariante al orden de los fragmentos y una cabeza de veredicto de 6 clases (DIRECT, YES, NO, CONDITIONAL, AMBIGUOUS, UNANSWERABLE). El nivel 3 (`level3_pointer_decoder_int8.onnx`, 8,7 MB) es un decoder autorregresivo de conjuntos de punteros que predice `sentence_ids` ordenados hasta `[STOP]`, fusionando con Product-of-Experts la salida del nivel 1, cobertura de subconsultas unigrama/bigrama y supresión de duplicados léxicos y numéricos. El nivel 4 (`level4_word_offset_span_int8.onnx`, 10,8 MB) predice `token_start_logits`, `token_end_logits` y `joiner_logits` para localizar el span exacto de la respuesta.

El modelo ofrece dos modos de salida: `mode="offset"`, que reconstruye prosa fluida cosiendo los spans extraídos con conectores gramaticales, y `mode="sentence"`, que devuelve las oraciones completas en orden cronológico o procedimental. La model card no detalla el volumen ni la composición del dataset de entrenamiento, ni indica si se empleó RLHF o DPO; tampoco se documenta la estrategia de ajuste fino sobre el modelo base. Los únicos datos de ajuste disponibles son la referencia al base model y las métricas de evaluación reportadas sobre manuales bancarios.

## Capacidades

- Question answering extractivo con veredicto de respuesta: clasifica entre DIRECT, YES, NO, CONDITIONAL, AMBIGUOUS y UNANSWERABLE.
- Selección y ordenación de oraciones candidatas mediante punteros autorregresivos sobre conjuntos de documentos dispersos.
- Extracción de offsets exactos a nivel de palabra y de carácter (`word_start -> word_end`, `start_offset -> end_offset`).
- Reconstrucción de prosa con conectores discursivos en modo offset o devolución verbatim en modo sentence.
- Respeto de estructuras documentales: cabeceras de lista, escenarios hijo, checklists y cláusulas de excepción legal.
- Manejo de anclas anafóricas hacia atrás (referencias del tipo "as mentioned above").
- Codificación de razonamiento numérico mediante embeddings de bloque numérico (rangos, mínimos y máximos).
- Eliminación de duplicados léxicos y numéricos en la selección de oraciones.
- No dispone de capacidades de generación de código, visión, audio, tool calling ni razonamiento multi-paso libre; el modelo no es un LLM generativo.
- Sin coste de tokens en inferencia y sin reranker externo.

## Casos de uso

- Atención al cliente bancaria sobre manuales de producto: el modelo localiza en manuales de cuentas, depósitos y préstamos la cláusula exacta aplicable a la consulta del cliente, devolviendo texto verbatim con offset de carácter para auditar la fuente y evitar respuestas inventadas.
- Búsqueda de cumplimiento normativo en documentación interna: ante preguntas sobre condiciones, penalizaciones o excepciones, el modelo selecciona las oraciones con rol EXCEPTION y verifica condiciones mediante la cabeza de veredicto CONDITIONAL.
- Asistentes de soporte en kiosco o terminal con CPU: al ejecutarse en CPU con latencias de 326,7 ms p50 sobre 629 oraciones, es adecuado para despliegues sin GPU en sucursales o dispositivos de borde con presupuesto de memoria limitado.
- Generación de respuestas de FAQ sin coste de API: sustituye un pipeline de reranker más LLM generativo por una única pasada de punteros, reduciendo el coste de tokens a cero en consultas de alto volumen.
- Extracción de campos y valores concretos en documentos financieros: el nivel 4 devuelve offsets de palabra y carácter, lo que permite resaltar el dato exacto en la interfaz del usuario y encadenarlo a validaciones posteriores.
- Automatización de checklists y procedimientos: el modo sentence impone la completitud de cabecera de lista a escenario hijo, útil para generar guías paso a paso a partir de manuales operativos.
- Auditoría y trazabilidad de respuestas: al no haber generación libre, cada fragmento de la respuesta procede literalmente de una oración del corpus, lo que facilita el registro de evidencia y la revisión regulatoria.
- Integración en entornos Apple Silicon: la variante MLX 8-bit (375 MB) permite ejecutar el modelo íntegramente en memoria unificada de equipos M1 a M5 para prototipos y pruebas locales.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card y se ejecutaron en una CPU Apple M5 con 4 hilos de rendimiento fijados y `n_gpu_layers=0`.

| Escenario | Oraciones / tokens | Latencia p50 | Precisión |
|---|---|---|---|
| Suite de 629 oraciones candidatas | 629 / 11.151 | 326,7 ms | 100,0 % |
| Suite multi-banco de 6 manuales, 30 consultas | 1.887 / 34.120 | 698,6 ms | 98,6 % |
| Word-Span IoU (nivel 4) | No disponible | No disponible | 96,39 % |
| Joiner Accuracy (nivel 4) | No disponible | No disponible | 94,29 % |

La model card indica además una aceleración de 12,3x a 21,5x frente a SLMs generativos locales en CPU con reranker, si bien la tabla completa con los modelos comparados no está incluida en la información proporcionada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se requiere GPU. En ONNX INT8 el consumo en disco es de 353,2 MB y el pico de RSS reportado es de aproximadamente 1,29 a 1,89 GB en CPU.
- GPU recomendadas: no hay recomendaciones específicas de GPU; el modelo está optimizado para CPU. Las variantes ONNX FP16 y SafeTensors FP16 pueden ejecutarse en CUDA o TensorRT, pero la model card no publica cifras de rendimiento en GPU.
- Cabida en GPU de consumo: sí, con la variante FP16 de 704 MB cabe en cualquier GPU de consumo con al menos 2 GB de VRAM; las variantes GGUF Q4_0 (220 MB) y Q8_0 (375 MB) son las más ligeras.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, CoreML, DirectML), llama.cpp para GGUF, MLX para Apple Silicon y PyTorch para SafeTensors FP16. La integración de referencia es el paquete SLMAgents 2.1 (`slm_sentence_pointer`).
- Latencia y throughput: 326,7 ms p50 sobre 629 oraciones y 698,6 ms p50 sobre 1.887 oraciones en CPU M5 de 4 hilos. No se reporta throughput (consultas por segundo) ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSPNet (`slmagents/slm-hspnet-sentence-pointer`) | 369,2 M | Hasta 34.120 tokens evaluados (ventana O(N)) | 98,6–100 % de precisión; 326,7–698,6 ms p50 en CPU | MIT | Hugging Face, 5 formatos (SafeTensors, ONNX INT8/FP16, GGUF, MLX) |
| Base encoder `mixedbread-ai/mxbai-embed-large-v1` | No disponible en la información proporcionada | No disponible | No disponible | No disponible | Hugging Face |
| Pipeline cross-encoder reranker más LLM generativo local | No disponible | No disponible | 12,3x–21,5x más lento según la model card | No disponible | Múltiples proveedores |

No se dispone de cifras concretas de los modelos comparados en la información proporcionada, por lo que esta tabla indica únicamente los modelos citados en la model card y el estado de los datos disponibles.

## Limitaciones y advertencias

- El modelo está entrenado y etiquetado solo para inglés; no se garantiza calidad en castellano u otros idiomas.
- Es un modelo extractivo: no genera texto nuevo, por lo que no puede responder preguntas cuya respuesta no esté contenida literalmente en las oraciones candidatas.
- El veredicto UNANSWERABLE depende de la calibración de la cabeza de 6 clases; no se publican tasas de falsos positivos ni de falsos negativos por clase.
- El modo offset reconstruye prosa con conectores gramaticales insertados; aunque la model card declara procedencia verbatim del 100 % de los hechos, la fluidez puede degradarse en respuestas con múltiples saltos discursivos.
- Las métricas reportadas (100,0 % y 98,6 %) se han medido sobre manuales bancarios; no se documenta la generalización a otros dominios.
- No existe información sobre el dataset de entrenamiento, sesgos conocidos ni estrategia de ajuste, lo que dificulta evaluar riesgos de sesgo en producción.
- El modelo no soporta tool calling ni agentes, y no debe usarse como componente generativo en pipelines que esperen texto libre.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base `mxbai-embed-large-v1` tiene su propia licencia que no se detalla en la información proporcionada; conviene verificarla antes de redistribuir derivados.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/slmagents/slm-hspnet-sentence-pointer)
- [SLMAgents (paquete de integración)](https://github.com/SLMAgentsLab/SLMAgents)
- [Variante ONNX INT8](https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx)
- [Variante GGUF](https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-gguf)
- [Variante MLX 8-bit](https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-mlx-8bit)
- [Variante ONNX FP16](https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx-fp16)
- [Modelo base mixedbread-ai/mxbai-embed-large-v1](https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1)
