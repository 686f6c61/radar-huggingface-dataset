# TahaRauf/granite-embedding-reranker-english-r2-onnx-fp16

## Resumen

`TahaRauf/granite-embedding-reranker-english-r2-onnx-fp16` es una exportación a ONNX Runtime del cross-encoder de reordenación `ibm-granite/granite-embedding-reranker-english-r2` de IBM, optimizada para ejecutarse en navegador y en GPU mediante WebGPU. El autor, TahaRauf, publica un paquete de tres ficheros (dos grafos ONNX pequeños y un fichero de pesos compartido de 280 MB) que implementa un reordenador de pasajes en inglés con cuantización mixta FP16/INT8.

El modelo resuelve la segunda etapa de un pipeline de búsqueda: dado un par consulta-pasaje, devuelve una puntuación de relevancia. Su relevancia radica en que permite ejecutar un reranker de arquitectura ModernBERT (base del modelo de IBM) íntegramente en el cliente, sin servidor, con paridad numérica verificada frente a la referencia en PyTorch FP32 (Spearman entre 0,999986 y 1,000000) y aceleraciones de 1,25x a 3,21x frente a una exportación ONNX de fichero único.

El paquete está pensado para el proyecto Platonic Search y se distribuye bajo licencia Apache 2.0, con soporte exclusivo para inglés y sin datos publicados de parámetros totales del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT (encoder transformer con RotaryEmbedding) |
| Parámetros totales | no disponible (el fichero de pesos ocupa 280.347.648 bytes en FP16/INT8 mixto) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con pares de 27 a 512 tokens) |
| Tipos de cuantización | FP16 en lineales del transformer, INT8 con bloques de 16 en `tok_embeddings`, FP32 en normas, cabeza y sesgo del clasificador |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (dos grafos: `model_adapter.onnx` para WebGPU y `model_processor.onnx` para CPU) más `model.onnx_data` compartido |
| Librería | onnxruntime (verificado con ORT 1.32.0 y WebGPU 0.6.0) |
| Tamaño del repo | 0,6 GB |
| Pipeline | text-ranking |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-embedding-reranker-english-r2`, un cross-encoder de la familia Granite Embedding de IBM construido sobre ModernBERT. La exportación de TahaRauf mantiene la topología del transformer pero reorganiza la ejecución en dos stubs de grafo que comparten un único fichero de pesos externo:

- `model_adapter.onnx` (84.913 bytes): stub para WebGPU con 516 nodos, opset 23 más la extensión `com.microsoft:MultiHeadAttention`, 44 operadores `RotaryEmbedding`, 89 pesos MatMul compartidos en FP16 y poda de `[CLS]` en la capa 21. Despacha 505 de 518 nodos en WebGPU.
- `model_processor.onnx` (80.645 bytes): stub para CPU con 464 nodos, opset 23 puro de `ai.onnx`, 22 operaciones `Attention(23)` fusionadas, 22 `Gelu` y la misma poda de `[CLS]` en la capa 21.
- `model.onnx_data` (280.347.648 bytes): pesos lineales FP16 del transformer, `tok_embeddings` en INT8 con bloques de 16 (58.023.936 bytes), normas y cabeza en FP32, y sesgo del clasificador de -0,011851035.

No hay operadores `MatMulNBits` ni `DequantizeLinear` en el grafo, lo que reduce el coste de dequantización en tiempo de ejecución. El payload total del modelo son 280.513.206 bytes (267,52 MiB). El autor no documenta datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esa información corresponde al modelo base de IBM y no se reproduce en esta ficha.

## Capacidades

- Reordenación de pasajes: puntúa pares consulta-pasaje y devuelve una puntuación de relevancia (cabeza de clasificación con sigmoide).
- Ejecución en navegador mediante WebGPU y ONNX Runtime Web, con fallback a CPU.
- Ejecución en CPU con grafos fusionados (`Attention(23)`, `Gelu`) para despliegues sin GPU.
- Invariancia de lote: diferencia máxima de 2,38e-7 entre M=1 y M=32 en CPU.
- Paridad numérica verificada: Spearman de 1,000000 frente a la referencia FP16+INT8-vocab y de 0,999986 a 1,000000 frente a PyTorch FP32.
- Soporte de lotes de hasta M=32 en la evaluación publicada.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento: es un modelo de ranking puro.

## Casos de uso

- Búsqueda en el navegador sin servidor: integrar el modelo en una aplicación web con WebGPU para reordenar resultados de una búsqueda local o de un índice estático, manteniendo los datos del usuario en el cliente.
- Reordenación en pipelines RAG: usar el cross-encoder como segunda etapa tras un retriever bi-encoder, puntuando los 20 a 50 candidatos recuperados antes de pasarlos al generador.
- Búsqueda documental en intranet o escritorio: desplegar el modelo en CPU con `model_processor.onnx` para reordenar consultas sobre corpus internos sin exponer datos a servicios externos.
- Filtrado de resultados en motores de búsqueda de código o documentación: reordenar coincidencias léxicas para priorizar fragmentos relevantes en inglés.
- Evaluación de calidad de recuperación: usar las puntuaciones sigmoideas como señal para calibrar umbrales de relevancia en conjuntos de evaluación académicos (el autor reporta 96 pares con longitudes de 27 a 512 tokens).
- Aplicaciones de escritorio o extensiones de navegador: empaquetar el modelo de 267,52 MiB en una extensión que reordene resultados de búsqueda o historial local sin backend.
- Sistemas de recomendación de contenido textual: puntuar pares consulta-documento en tiempo real en entornos con GPU de gama media (el autor reporta 89,3 ms a M=1 en una RTX 2060).

## Benchmarks y rendimiento

El autor publica métricas de paridad y velocidad, no benchmarks académicos estándar (MMLU, HumanEval, etc.). Los datos disponibles son:

| Métrica | Resultado |
|---|---|
| Paridad CPU vs. referencia FP16+INT8-vocab | diferencia <= 1,19e-6, Spearman = 1,000000 |
| Paridad CPU vs. PyTorch FP32 | diferencia <= 1,28e-3, Spearman 0,999986–1,000000, diferencia máxima de sigmoide 3,14e-4 |
| Paridad WebGPU (RTX 2060) vs. referencia | Spearman 0,99913–1,000000, 0 NaN |
| Invariancia de lote CPU (M=1 vs. M=32) | <= 2,38e-7 |
| Latencia WebGPU RTX 2060, M=1 | 89,3 ms |
| Latencia WebGPU RTX 2060, M=16 | 1.342,7 ms |
| Latencia WebGPU RTX 2060, M=32 | 3.196,2 ms |
| Aceleración vs. `model_fp16.onnx` en RTX 2060 WebGPU | 1,25x–2,14x |
| Aceleración vs. `model_fp16.onnx` en CPU i7-9750H | 1,33x–3,21x (9,52 s vs. 30,53 s a M=16) |

No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el payload de pesos es de 267,52 MiB, por lo que la inferencia cabe holgadamente en GPUs con 2 GB o más de VRAM; el grafo WebGPU añade overhead mínimo.
- GPU recomendadas: cualquier GPU con soporte WebGPU (RTX 2060 verificada por el autor, RTX 4090, A100, H100); en CPU funciona con `model_processor.onnx`.
- Cabe en GPU de consumo: sí, en cualquier GPU con WebGPU; el autor verificó una RTX 2060.
- Opciones de despliegue: ONNX Runtime (1.32.0) con WebGPU 0.6.0 para navegador y GPU, ONNX Runtime CPU para servidor o escritorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo es un cross-encoder, no un LLM generativo).
- Latencia y throughput: 89,3 ms por par en RTX 2060 WebGPU a M=1; 1.342,7 ms a M=16; 3.196,2 ms a M=32; 9,52 s a M=16 en CPU i7-9750H.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| granite-embedding-reranker-english-r2-onnx-fp16 (este) | Cross-encoder ONNX FP16/INT8 | no disponible | Apache 2.0 | Hugging Face, ONNX Runtime |
| ibm-granite/granite-embedding-reranker-english-r2 | Cross-encoder PyTorch (modelo base) | no disponible | Apache 2.0 | Hugging Face |
| BAAI/bge-reranker-base | Cross-encoder | 512 tokens | MIT | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | Cross-encoder | 512 tokens | Apache 2.0 | Hugging Face |

La ventaja diferencial de esta exportación frente al modelo base es la ejecución en navegador con WebGPU y la cuantización mixta FP16/INT8 con paridad verificada. Frente a rerankers como `bge-reranker-base` o `ms-marco-MiniLM-L-6-v2`, el modelo de IBM se apoya en ModernBERT con RotaryEmbedding y una ventana de contexto mayor, aunque no se han publicado comparativas directas de calidad entre ellos en la información disponible.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe documentado.
- Es un modelo de ranking, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No se documentan datos de entrenamiento, sesgos ni evaluación de alucinación; al ser un cross-encoder, el riesgo de alucinación se limita a puntuaciones mal calibradas, no a texto inventado.
- La calidad de reordenación depende de la etapa de recuperación previa; el modelo no recupera documentos por sí mismo.
- La cuantización INT8 de `tok_embeddings` introduce una diferencia máxima de 3,14e-4 en la sigmoide frente a FP32, despreciable para ranking pero a tener en cuenta en umbrales muy ajustados.
- La licencia Apache 2.0 permite uso comercial con atribución; el autor exige mantener la atribución a IBM y el aviso de licencia.
- El modelo está verificado con ONNX Runtime 1.32.0 y WebGPU 0.6.0; versiones distintas pueden requerir reexportación o ajustes de opset.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- El autor no publica la longitud máxima de contexto soportada; los experimentos se limitan a 512 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/TahaRauf/granite-embedding-reranker-english-r2-onnx-fp16
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-reranker-english-r2
- Proyecto Platonic Search: https://github.com/Platoverse/Platonic-Search
- Commit upstream del modelo base: d09d3d6971b689bf9c23839e45a470874d46e13a
