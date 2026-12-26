# slmagents/slm-hspnet-sentence-pointer-onnx

## Resumen

HSPNet (`SLMSentencePointer`) es un modelo de question-answering en inglés desarrollado por `slmagents` que implementa una red neuronal de punteros jerárquica de cuatro niveles (`HierarchicalSentencePointer`). En lugar de generar texto de forma autorregresiva, localiza y selecciona oraciones candidatas dentro de un corpus documental y devuelve identificadores de oración y desplazamientos exactos de palabra y carácter, lo que permite construir respuestas extractivas sin coste de tokens.

La versión publicada en este repositorio es la variante cuantizada en INT8 y exportada a ONNX para inferencia íntegra en CPU. Se compone de cuatro grafos ONNX dinámicos (`level1_window_encoder_int8`, `level2_global_graph_int8`, `level3_pointer_decoder_int8` y `level4_word_offset_span_int8`) que ocupan 353,2 MB en disco y se ejecutan con ONNX Runtime sin necesidad de GPU.

Su relevancia para desarrolladores e investigadores radica en que propone una alternativa al pipeline clásico de RAG con reordenador cross-encoder más decodificador autoregresivo: el autor informa de una latencia p50 de 326,7 ms sobre 629 oraciones candidatas (11.151 tokens) con un 100,0 % de acierto reportado, y de 698,6 ms sobre 1.887 oraciones (34.120 tokens) con un 98,6 % de acierto, en un procesador de cuatro núcleos. El encuadre declarado es enterprise RAG, con énfasis en dominios bancarios y esquemas de cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de punteros jerárquica de 4 niveles (encoder de ventana de 24 capas, transformador de grafo de oraciones de 4 capas, decodificador de punteros de 2 capas y cabeza de spans de offset de palabra) |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como ventana de contexto en tokens; el autor reporta procesamiento de hasta 1.887 oraciones y 34.120 tokens en una prueba de estrés |
| Tipos de cuantizacion | INT8 (4 grafos ONNX dinámicos en este repositorio); en la matriz de distribución del autor también figuran FP16, Q8_0, Q4_0 y 8-bit affine para MLX |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (este repositorio); el autor publica además variantes en GGUF, MLX 8-bit y SafeTensors FP16 |

## Arquitectura y entrenamiento

El modelo se estructura en cuatro grafos ONNX encadenados. El primer nivel (`level1_window_encoder_int8.onnx`, 321,1 MB) es un encoder de 24 capas inicializado a partir de `mixedbread-ai/mxbai-embed-large-v1`, que codifica la consulta junto con ventanas multitutor en memoria lineal `O(N)` e incorpora embeddings de rol discursivo (HEADER, BULLET, EXCEPTION, PRONOUN) y de franja numérica (IN_RANGE, BELOW_MIN, ABOVE_MAX). El segundo nivel (`level2_global_graph_int8.onnx`, 12,7 MB) es un transformador de grafo bidireccional de 4 capas sobre oraciones con sesgo de atención `same_doc_matrix` invariante al orden de los fragmentos, más una cabeza de veredicto de 6 clases (DIRECT, YES, NO, CONDITIONAL, AMBIGUOUS, UNANSWERABLE).

Los niveles tercero y cuarto completan la salida. `level3_pointer_decoder_int8.onnx` (8,7 MB) es un decodificador de conjunto de punteros y ordenación procedimental de 2 capas que predice `sentence_ids` ordenados hasta la etiqueta de parada, combinando fusión Product-of-Experts del nivel 1, cobertura de subconsultas por unigramas y bigramas y supresión de duplicados léxicos y numéricos. `level4_word_offset_span_int8.onnx` (10,8 MB) predice los logits `(token_start_logits, token_end_logits, joiner_logits)` para recortar sub-oraciones y enlazarlas con conectores gramaticales; el autor reporta un 96,39 % de IoU de span de palabra y un 94,29 % de precisión de joiner.

No se proporciona en la información disponible el detalle del corpus de entrenamiento (número de tokens, composición del dataset) ni si se emplearon técnicas de RLHF o DPO. La model card describe dos modos de operación: `mode="offset"`, que devuelve spans de palabra y de carácter ensamblados con conectores discursivos, y `mode="sentence"`, que devuelve oraciones completas del documento fuente en orden cronológico o procedimental, aplicando reglas de completitud para listas y excepciones legales.

## Capacidades

- Question answering extractivo sobre corpus documental, devolviendo la oración o el span fuente exacto en lugar de texto generado.
- Predicción de identificadores de oración en orden discursivo lógico a través de documentos dispersos.
- Localización de offsets a nivel de sub-oración (palabras y caracteres) con inicio y fin de pasaje.
- Clasificación de veredicto de respuesta en 6 clases, incluyendo la categoría UNANSWERABLE.
- Cobertura de consultas compuestas mediante fusión de subconsultas BM25F en la etapa 0.
- Supresión de duplicados léxicos y numéricos durante la selección de oraciones.
- Modo de salida estrictamente verbatim para escenarios con requisitos de cumplimiento.
- Inferencia sin generación autorregresiva, con coste de tokens cero y sin reordenador externo.
- Ejecución íntegra en CPU mediante ONNX Runtime (4 hilos en la configuración medida por el autor).
- No se documentan capacidades de tool calling, function calling, visión, audio ni razonamiento multi-paso conversacional.

## Casos de uso

- Atención al cliente sobre normativa bancaria: el modelo localiza en manuales de producto la oración y el span exactos que responden a una consulta sobre plazos o condiciones, con trazabilidad verificable al documento fuente y sin coste por token en producción.
- Verificación de cumplimiento normativo: el modo `mode="sentence"` obliga a recuperar listas completas y cláusulas de excepción (`However`, `Unless`, `No penalty`), lo que resulta adecuado para auditorías que exigen citar el texto íntegro de la cláusula.
- Búsqueda sobre conocimiento interno multibanca: la etapa de grafos incorpora un sesgo `same_doc_matrix` invariante al orden de fragmentos, lo que permite indexar manuales de varios productos y bancos en un mismo índice sin que el orden de troceado altere el resultado.
- Extracción estructurada de campos concretos: los offsets de palabra y carácter permiten devolver exactamente un tramo de la cláusula (por ejemplo, un porcentaje, un plazo o un importe mínimo) a un pipeline posterior sin posprocesar texto libre.
- Filtrado previo a un modelo generativo: la clasificación de veredicto en 6 clases, incluida UNANSWERABLE, permite descartar consultas fuera de dominio antes de invocar una LLM generativa, reduciendo el gasto por token.
- Despliegue en entornos sin GPU: al ejecutarse con ONNX Runtime en un procesador x86-64 o ARM64 de cuatro núcleos y 1,29-1,89 GB de RSS máximo, encaja en infraestructura corporativa sin aceleradores dedicados.
- Sistemas de respuesta con requisito de cero alucinación numérica: al emitir spans verbatim del documento fuente, las cifras y hechos devueltos no pueden diferir del texto indexado.

## Benchmarks y rendimiento

Los resultados publicados por el autor (ejecutados en vivo en CPU Apple M5, 4 hilos, `n_gpu_layers=0`) son los siguientes:

| Suite | Oraciones | Tokens | Latencia p50 | Precision |
|---|---:|---:|---:|---:|
| Consulta sobre 629 oraciones candidatas | 629 | 11.151 | 326,7 ms | 100,0 % |
| Estrés multicentro (6 manuales, 30 consultas) | 1.887 | 34.120 | 698,6 ms | 98,6 % |

El autor declara además una velocidad 12,3x-21,5x superior frente a SLM generativos locales en CPU y reordenadores, así como un 0,0 % de alucinación numérica o factual.

| Componente HSPNet | Metrica | Valor |
|---|---|---|
| `level4_word_offset_span_int8` | Word-span IoU | 96,39 % |
| `level4_word_offset_span_int8` | Joiner accuracy | 94,29 % |

La información disponible no incluye comparativas tabuladas contra modelos concretos con cifras por fila para el conjunto de pruebas de 1.887 oraciones y 30 consultas, por lo que no se reproducen valores que no estén publicados.

## Requisitos de hardware

- VRAM: no aplica; la variante de este repositorio está declarada para inferencia en CPU con ONNX Runtime.
- Memoria del paquete: 353,2 MB en disco (4 grafos ONNX INT8).
- Memoria residente: entre 1,29 GB y 1,89 GB de RSS máximo según el autor.
- GPU recomendadas: no se requieren. Las variantes FP16 ONNX y SafeTensors FP16 están orientadas a ONNX Runtime CUDA, TensorRT, CoreML, DirectML y PyTorch en GPU.
- CPU: el autor documenta latencia sub-segundo en un CPU de 4 núcleos (Apple M5 con 4 hilos de rendimiento fijados); para x86-64 y ARM64 el público objetivo.
- Opciones de despliegue: ONNX Runtime (formato de este repositorio), GGUF como alternativa en ecosistemas `gguf`/llama.cpp, MLX 8-bit en Apple Silicon y PyTorch con SafeTensors para investigación y ajuste fino.
- Latencia observada: 326,7 ms p50 sobre 629 oraciones (11.151 tokens) y 698,6 ms p50 sobre 1.887 oraciones (34.120 tokens) en la configuración citada.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Enfoque | Formato | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| slmagents/slm-hspnet-sentence-pointer-onnx | Puntero jerárquico sin generación | ONNX INT8 | 353,2 MB en disco | No disponible; probado hasta 34.120 tokens | MIT | Hugging Face |
| slmagents/slm-hspnet-sentence-pointer | Puntero jerárquico (FP16) | SafeTensors | 704 MB | No disponible; probado hasta 34.120 tokens | MIT | Hugging Face |
| slmagents/slm-hspnet-sentence-pointer-gguf | Puntero jerárquico (Q8_0/Q4_0/F16) | GGUF | 220-705 MB | No disponible; probado hasta 34.120 tokens | MIT | Hugging Face |
| slmagents/slm-hspnet-sentence-pointer-mlx-8bit | Puntero jerárquico (8-bit affine) | MLX | 375 MB | No disponible; probado hasta 34.120 tokens | MIT | Hugging Face |

En la información disponible no figuran modelos externos comparables ejecutados con cifras propias; las alternativas documentadas son las cinco variantes de formato del mismo HSPNet publicadas por el autor.

## Limitaciones y advertencias

- Idioma: el modelo declara únicamente inglés (`en`); no hay información de soporte bilingüe o multilingüe.
- Naturaleza extractiva: no genera texto nuevo; responde devolviendo oraciones o spans del corpus indexado. Si la respuesta no está literalmente en el corpus, el modelo solo puede emitir UNANSWERABLE.
- Riesgo de alucinación: el autor declara 0,0 % de alucinación numérica y factual por construcción, pero esto no cubre errores de selección de la oración correcta ni de ranking cuando hay oraciones candidatas muy similares.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Dominio de evaluación: las cifras publicadas provienen de manuales bancarios (Kotak Mahindra Bank, IDFC FIRST Bank) y de una prueba de estrés de 30 consultas, por lo que la generalización a otros dominios no está respaldada por datos proporcionados.
- Métricas auto-declaradas: los benchmarks proceden del propio autor, con 4 hilos fijados en un Apple M5 y sin protocolo de evaluación independiente detallado.
- Contexto: no se publica un límite formal de ventana de contexto; la escalabilidad observada es de 1.887 oraciones en una ejecución, y el comportamiento por encima de ese volumen no está documentado.
- Licencia: MIT, sin restricciones declaradas para uso comercial.
- Integración: el uso requiere implementar el pipeline de troceado en oraciones, indexación de etapas (BM25F en etapa 0) y parseo de identificadores y offsets; no es un modelo invocable como chat sin ese andamiaje.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx
- Modelo base FP16: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer
- Variante GGUF: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-gguf
- Variante MLX 8-bit: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-mlx-8bit
- Variante ONNX FP16: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx-fp16
- Repositorio SLMAgents 2.1: https://github.com/SLMAgentsLab/SLMAgents
- Encoder base declarado: `mixedbread-ai/mxbai-embed-large-v1`
