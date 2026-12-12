# Platoverse/granite-embedding-reranker-english-r2-onnx-fp16

## Resumen

Platoverse/granite-embedding-reranker-english-r2-onnx-fp16 es una exportación ONNX Runtime del reranker cross-encoder ibm-granite/granite-embedding-reranker-english-r2 de IBM, preparada por el proyecto Platoverse para su uso en Platonic Search. El modelo original es un cross-encoder basado en arquitectura ModernBERT que puntúa pares consulta-pasaje para reordenar resultados de búsqueda; esta versión lo empaqueta en formato ONNX con pesos FP16 e INT8 en el vocabulario, pensado para ejecución en navegador mediante WebGPU y en CPU.

El bundle se compone de dos stubs de grafo pequeños que comparten un único fichero de pesos externo de 280.347.648 bytes, con un total de 280.513.206 bytes (267,52 MiB) en tres ficheros. Un stub está optimizado para WebGPU (516 nodos, opset 23 con MultiHeadAttention de com.microsoft) y el otro para CPU (464 nodos, opset 23 puro con atención fusionada). Ambos aplican una poda de la capa 21 sobre el token [CLS].

La relevancia de esta ficha es práctica: permite desplegar un reranker de calidad en entornos sin GPU dedicada o directamente en el cliente, con paridad numérica verificada frente a la referencia PyTorch y aceleraciones de entre 1,25x y 3,21x respecto a una exportación ONNX de fichero único anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (ModernBERT, según tags del autor) |
| Parametros totales | no disponible (pesos compartidos de 280.347.648 bytes en FP16/INT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con pares de 27 a 512 tokens) |
| Tipos de cuantizacion | FP16 en lineales del transformer; INT8 block-16 en tok_embeddings; FP32 en normas, cabeza y sesgo del clasificador |
| Idiomas soportados | inglés (el nombre del modelo base indica english; no se detalla lista adicional) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_adapter.onnx, model_processor.onnx y model.onnx_data externo) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder de IBM de la familia Granite Embedding, con arquitectura ModernBERT según las etiquetas del autor. La tarea es text-ranking: recibe un par consulta-pasaje y produce una puntuación de relevancia mediante una cabeza de clasificación. Esta exportación no reentrena el modelo, sino que transforma los grafos para dos entornos de ejecución: un stub para WebGPU con 516 nodos, opset 23 y operadores MultiHeadAttention y RotaryEmbedding de com.microsoft, y un stub para CPU con 464 nodos en opset 23 puro, atención fusionada y Gelu fusionado. Ambos stubs podan la capa 21 para extraer el token [CLS] y comparten los mismos pesos externos.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF o DPO; esa información pertenece a la model card del modelo base de IBM y no se incluye en la información proporcionada. La innovación técnica destacable de esta exportación es la separación en dos stubs con pesos compartidos, la ausencia total de operadores MatMulNBits y DequantizeLinear en los grafos, y la verificación de paridad numérica frente a la referencia FP16+INT8 y frente a PyTorch FP32.

## Capacidades

- Puntuación de relevancia de pares consulta-pasaje (reranking) para pipelines de búsqueda y recuperación de información.
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU: el stub de GPU despacha 505 de 518 nodos en WebGPU.
- Ejecución en CPU con el stub model_processor.onnx, pensado para entornos sin acelerador gráfico.
- Inferencia por lotes con tamaños M de 1, 4, 16 y 32 verificados sin NaN.
- Invariancia de lote en CPU: diferencia máxima de 2,38e-7 entre M=1 y M=32.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; es un modelo exclusivamente de ranking.
- Capacidad multilingüe: no disponible; el modelo base está etiquetado como english.

## Casos de uso

- Reordenación de resultados en buscadores web: tras una recuperación inicial por embeddings, el cross-encoder puntúa cada par consulta-documento y reordena el top-k; su ejecución en WebGPU permite hacerlo en el cliente sin enviar consultas al servidor.
- Búsqueda semántica en aplicaciones de escritorio o extensiones de navegador: el bundle de 267,52 MiB y la compatibilidad con ONNX Runtime Web lo hacen viable para desplegar el reranking íntegramente en el navegador del usuario.
- Sistemas de preguntas y respuestas sobre documentación técnica: el modelo puntúa pasajes candidatos recuperados por un retriever y selecciona los más relevantes para el contexto del generador.
- Filtrado de resultados en catálogos internos: en entornos con CPU únicamente, el stub model_processor.onnx ofrece latencias de 9,52 s para lotes de 16 pares en un i7-9750H, adecuado para reordenaciones por lotes no interactivas.
- Evaluación de calidad de recuperación en pipelines de CI: el modelo puede actuar como juez de relevancia en tests automatizados de sistemas RAG, aprovechando la paridad numérica verificada frente a PyTorch.
- Búsqueda federada o con requisitos de privacidad: al ejecutarse localmente, evita enviar consultas y documentos a servicios externos, lo que encaja en despliegues con datos sensibles.
- Prototipado rápido de motores de búsqueda en el navegador: la integración con Platonic Search y el formato ONNX permiten montar un demo funcional sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, etc.) en la información disponible, ya que se trata de un modelo de ranking. Los datos de rendimiento publicados son de paridad y velocidad:

| Metrica | Resultado |
|---|---|
| Paridad model_processor.onnx (CPU) vs. referencia FP16+INT8 | <= 1,19e-6, Spearman = 1,000000 |
| Paridad model_processor.onnx (CPU) vs. PyTorch FP32 | <= 1,28e-3, Spearman = 0,999986–1,000000, diferencia máxima sigmoide 3,14e-4 |
| Paridad model_adapter.onnx (WebGPU, RTX 2060) | Spearman = 0,99913–1,000000, 0 NaN |
| Invariancia de lote CPU (M=1 vs. M=32) | <= 2,38e-7 |
| Latencia WebGPU RTX 2060, M=1 | 89,3 ms |
| Latencia WebGPU RTX 2060, M=16 | 1.342,7 ms |
| Latencia WebGPU RTX 2060, M=32 | 3.196,2 ms |
| Latencia CPU i7-9750H, M=16 | 9,52 s (frente a 30,53 s de la exportación anterior) |
| Aceleración vs. model_fp16.onnx anterior | 1,25x–2,14x en WebGPU; 1,33x–3,21x en CPU |

## Requisitos de hardware

- VRAM estimada: el payload de pesos es de 280.347.648 bytes (unos 267 MiB); en FP16 con pesos compartidos, la huella en GPU ronda los 280 MB más las activaciones del lote.
- GPU verificada: NVIDIA RTX 2060 con WebGPU 0.6.0 y ONNX Runtime 1.32.0, con 505 de 518 nodos despachados en WebGPU.
- Cabe en GPUs de consumo: cualquier GPU con soporte WebGPU y al menos unos 512 MB de memoria libre debería poder alojar los pesos; no se han publicado pruebas en otras GPUs.
- CPU: verificado en Intel i7-9750H con el stub model_processor.onnx.
- Opciones de despliegue: ONNX Runtime 1.32.0 con WebGPU 0.6.0 para el stub de GPU; ONNX Runtime en CPU para el stub de procesador. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un cross-encoder.
- Latencia y throughput: 89,3 ms por par en RTX 2060 WebGPU con M=1; 9,52 s para 16 pares en i7-9750H.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Platoverse/granite-embedding-reranker-english-r2-onnx-fp16 | no disponible (payload de 267,52 MiB) | no disponible | ONNX (FP16/INT8) | Apache-2.0 | Hugging Face |
| ibm-granite/granite-embedding-reranker-english-r2 | no disponible | no disponible | safetensors (PyTorch) | Apache-2.0 | Hugging Face |
| Exportación previa model_fp16.onnx (mencionada en la model card) | no disponible | no disponible | ONNX de fichero único (299,88 MB) | Apache-2.0 | no disponible como repositorio separado |

No se dispone de datos de benchmarks de calidad para comparar rendimiento entre estas variantes; la comparación disponible se limita a velocidad y paridad numérica, donde esta exportación supera a la anterior en 1,25x–3,21x.

## Limitaciones y advertencias

- Modelo exclusivamente de ranking: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Idioma: el modelo base está etiquetado como english; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto: no documentada; las pruebas se hicieron con pares de 27 a 512 tokens, por lo que no hay evidencia más allá de ese rango.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir puntuaciones de relevancia erróneas en dominios alejados del entrenamiento original.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución a IBM y a la versión original.
- La paridad verificada se limita a 96 pares académicos y a los entornos probados (RTX 2060 WebGPU, i7-9750H CPU); no hay garantías en otras configuraciones.
- El autor reporta 0 descargas y 0 likes, por lo que el soporte comunitario es mínimo.
- Dependencia de versiones concretas: ONNX Runtime 1.32.0 y WebGPU 0.6.0; otras versiones pueden alterar el rendimiento o la paridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Platoverse/granite-embedding-reranker-english-r2-onnx-fp16
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-reranker-english-r2
- Proyecto Platonic Search: https://github.com/Platoverse/Platonic-Search
- Commit del modelo base referenciado: d09d3d6971b689bf9c23839e45a470874d46e13a
