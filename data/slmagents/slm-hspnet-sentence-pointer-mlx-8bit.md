# slmagents/slm-hspnet-sentence-pointer-mlx-8bit

## Resumen
HSPNet (SLMSentencePointer) es una red neuronal de punteros jerárquica de 4 niveles desarrollada por slmagents, orientada a responder preguntas sobre corpus documentales sin generar texto de forma autorregresiva. En lugar de un pipeline de reranker cross-encoder más un LLM generativo, predice identificadores de frase ordenados y, opcionalmente, offsets de palabra y carácter dentro de esas frases, lo que elimina el coste por token y reduce el riesgo de alucinación factual.

Esta ficha corresponde a la variante cuantizada a 8 bits en formato MLX para Apple Silicon (grupo afín de 64), con 104.121.127 parámetros y un tamaño de repositorio de 0,4 GB. El modelo base es slmagents/slm-hspnet-sentence-pointer (FP16 en SafeTensors) y está pensado para RAG empresarial en CPU/unified memory, con etiquetas declaradas de "generation-free-rag", "reranker-free" y "zero-token-cost".

La relevancia actual radica en su propuesta de despliegue local en Apple Silicon: el autor reporta latencias p50 de 326,7 ms sobre 629 frases candidatas (11.151 tokens) y de 698,6 ms sobre 1.887 frases (34.120 tokens) en un CPU de 4 núcleos, con 100,0 % y 98,6 % de precisión respectivamente según sus propias mediciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de punteros jerárquica de 4 niveles (HSPNet / HierarchicalSentencePointer): encoder de ventana de 24 capas, transformer de grafo bidireccional de 4 capas, decoder de punteros autorregresivo de 2 capas y cabeza de span de offsets de palabra |
| Parametros totales | 104.121.127 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens declarada; el autor reporta evaluación sobre ventanas de hasta 34.120 tokens en 1.887 frases candidatas |
| Tipos de cuantizacion | 8-bit afín con group_size=64 (esta variante); el autor publica además INT8 ONNX, GGUF Q8_0/Q4_0/F16, FP16 SafeTensors y FP16 ONNX |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (MLX, 8-bit) |

## Arquitectura y entrenamiento
El modelo se compone de cuatro grafos especializados. El nivel 1 es un encoder de ventana de 24 capas inicializado desde mixedbread-ai/mxbai-embed-large-v1 que procesa la consulta junto con ventanas de múltiples frases en memoria lineal O(N), incorporando embeddings de rol discursivo (HEADER, BULLET, EXCEPTION, PRONOUN) y de tramo numérico (IN_RANGE, BELOW_MIN, ABOVE_MAX). El nivel 2 es un transformer de grafo de frases bidireccional de 4 capas entre documentos, con sesgo de atención same_doc_matrix invariante al orden de troceado y una cabeza de veredicto de 6 clases (DIRECT, YES, NO, CONDITIONAL, AMBIGUOUS, UNANSWERABLE).

El nivel 3 es un decoder de punteros autorregresivo de 2 capas que predice sentence_ids ordenados hasta [STOP], con fusión Product-of-Experts del nivel 1, cobertura de subconsulta por unigramas y bigramas, y supresión de duplicados léxicos y numéricos. El nivel 4 es una cabeza de span de offsets de palabra y joiner discursivo que predice (token_start_logits, token_end_logits, joiner_logits), con 96,39 % de Word-Span IoU y 94,29 % de exactitud de joiner según el autor. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades
- Respuesta a preguntas extractiva sobre corpus documentales sin generación autorregresiva de texto.
- Modo offset: predice sentence_ids ordenados y extrae spans a nivel de palabra y carácter (word_start/word_end, start_offset/end_offset, passage_start_offset/passage_end_offset), cosiendo los fragmentos con conectores discursivos gramaticales.
- Modo sentence: devuelve frases completas en orden cronológico o procedimental, con cumplimiento de jerarquía lista-cabecera a escenario-hijo, anclas anafóricas hacia atrás y cláusulas de excepción legal obligatorias.
- Clasificación de veredicto en 6 clases, incluida la detección de preguntas no respondibles (UNANSWERABLE) y ambiguas.
- Ordenación procedimental de frases dispersas entre varios documentos.
- Supresión de duplicados léxicos y numéricos durante la decodificación de punteros.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Atención al cliente bancaria sobre manuales de producto: el modelo localiza y ordena las frases relevantes de manuales de préstamos, cuentas y depósitos, devolviendo texto verbatim con procedencia, lo que resulta adecuado cuando se exige trazabilidad factual y coste cero por token.
- Cumplimiento normativo y cláusulas de excepción: el modo sentence fuerza la inclusión de cabeceras de lista y cláusulas de excepción legal ("However / Unless / No penalty"), útil para respuestas regulatorias donde omitir una excepción es un riesgo.
- RAG empresarial en Apple Silicon sin GPU: al ejecutarse en MLX 8-bit con 0,4 GB de pesos, permite desplegar búsqueda y respuesta sobre miles de frases candidatas en un portátil con memoria unificada, sin depender de APIs en la nube.
- Sistemas de preguntas frecuentes con detección de no respondible: la cabeza de veredicto de 6 clases permite rechazar consultas fuera del corpus en lugar de forzar una respuesta inventada.
- Extracción de campos y rangos numéricos: los embeddings de tramo numérico (IN_RANGE, BELOW_MIN, ABOVE_MAX) y la cabeza de offsets permiten devolver el fragmento exacto que contiene una cifra o condición, útil en tablas de tipos de interés y límites.
- Ordenación de procedimientos multi-documento: el decoder de punteros ordena frases dispersas en varios manuales según secuencia lógica, aplicable a guías de onboarding o checklists operativos.
- Evaluación de calidad de recuperación: puede usarse como componente de selección de frases candidatas en pipelines de RAG existentes, sustituyendo a un cross-encoder reranker.

## Benchmarks y rendimiento
Los datos disponibles provienen de mediciones del propio autor, ejecutadas en un CPU Apple M5 con 4 hilos de rendimiento y n_gpu_layers=0. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Escenario | Frases candidatas | Tokens | Latencia p50 | Precisión reportada |
|---|---|---|---|---|
| Suite multi-banco (6 manuales, 30 consultas) | 1.887 | 34.120 | 698,6 ms | 98,6 % |
| Consulta sobre conjunto reducido | 629 | 11.151 | 326,7 ms | 100,0 % |

| Componente | Métrica reportada |
|---|---|
| Level 4 WordOffsetSpanPointer | 96,39 % Word-Span IoU |
| Level 4 joiner | 94,29 % exactitud |
| Comparación declarada | 12,3x–21,5x más rápido que SLMs generativos locales en CPU pura con reranker |

## Requisitos de hardware
- VRAM/memoria: pesos de 375 MB en MLX 8-bit; el autor reporta un pico de RSS de aproximadamente 1,29–1,89 GB para la variante ONNX INT8 equivalente.
- GPU recomendadas: no requiere GPU; está orientado a CPU y a memoria unificada de Apple Silicon (M1, M2, M3, M4, M5).
- Cabe en GPU de consumo: sí, en cualquier equipo con unos 2 GB de memoria libre, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: MLX (esta variante), ONNX Runtime (variantes INT8 y FP16), ecosistema GGUF (Q8_0, Q4_0, F16) y PyTorch con SafeTensors FP16 para ajuste e investigación.
- Latencia y throughput: p50 de 326,7 ms sobre 629 frases y 698,6 ms sobre 1.887 frases en CPU Apple M5 de 4 hilos; no se reporta throughput en tokens por segundo porque el modelo no genera tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| slm-hspnet-sentence-pointer-mlx-8bit | 104,1 M | Hasta 34.120 tokens evaluados en 1.887 frases | Punteros jerárquicos sin generación | MIT | Hugging Face, formato MLX |
| slm-hspnet-sentence-pointer (FP16) | 104,1 M | Igual | Igual, precisión FP16 | MIT | Hugging Face, SafeTensors |
| slm-hspnet-sentence-pointer-onnx (INT8) | 104,1 M | Igual | Igual, 4 grafos ONNX dinámicos | MIT | Hugging Face, ONNX |
| slm-hspnet-sentence-pointer-gguf | 104,1 M | Igual | Igual, Q8_0/Q4_0/F16 | MIT | Hugging Face, GGUF |

No se dispone en la información proporcionada de comparativas con modelos de la misma categoría de otros autores (cross-encoders reranker o SLMs generativos); las alternativas listadas son variantes de formato del mismo modelo base.

## Limitaciones y advertencias
- Solo soporta inglés; no se declara cobertura multilingüe.
- No es un modelo generativo: no puede redactar respuestas libres ni resumir; su salida se limita a frases o spans del corpus.
- Riesgo de alucinación declarado como 0,0 % en hechos numéricos por el autor, pero las métricas son autoinformadas y no han sido verificadas de forma independiente.
- El rendimiento depende de la calidad del troceado en frases y de la recuperación previa de candidatas; errores en la segmentación afectan directamente al resultado.
- Las cifras de latencia y precisión se obtuvieron en hardware Apple M5 con 4 hilos; en CPU x86 o ARM64 de gama baja los tiempos pueden diferir.
- Licencia MIT: permite uso comercial sin restricciones, pero no se declara garantía alguna sobre exactitud en dominios distintos al bancario evaluado.
- El repositorio tiene 33 descargas y 0 likes, por lo que la validación comunitaria es muy limitada.
- No se documentan sesgos conocidos ni datos de entrenamiento, lo que dificulta auditar su comportamiento fuera de distribución.

## Enlaces
- Hugging Face (esta variante): https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-mlx-8bit
- Modelo base FP16: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer
- Variante ONNX INT8: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx
- Variante ONNX FP16: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-onnx-fp16
- Variante GGUF: https://huggingface.co/slmagents/slm-hspnet-sentence-pointer-gguf
- Repositorio SLMAgents 2.1: https://github.com/t00114218-stack/SLMAgents
- Encoder base citado: mixedbread-ai/mxbai-embed-large-v1 (disponible en Hugging Face)
