# Platoverse/granite-embedding-reranker-english-r2-onnx-fp16

## Resumen
`Platoverse/granite-embedding-reranker-english-r2-onnx-fp16` es una exportación a ONNX Runtime FP16 del cross-encoder `ibm-granite/granite-embedding-reranker-english-r2` de IBM, un reranker de pasajes en inglés basado en ModernBERT con 149,6 millones de parámetros. El modelo recibe un par `(query, pasaje)` y devuelve una puntuación escalar de relevancia, lo que permite reordenar de forma fina el top-20 de candidatos obtenido por búsqueda densa o léxica en pipelines RAG y motores de búsqueda documental.

El paquete combina dos grafos pequeños con un único fichero de pesos externo compartido (`model.onnx_data`, 267,36 MiB con lineales en FP16 y embeddings de tokens cuantizados en INT8 por bloques), de modo que puede ejecutarse en WebGPU o en CPU sin PyTorch, `transformers` ni código remoto. La ventana de contexto de esta exportación es de hasta 512 tokens por par `(query, pasaje)`, menor que los 8.192 tokens del modelo original.

Es relevante por su combinación de licencia Apache-2.0 en pesos y entrenamiento sin el conjunto MS-MARCO (no comercial), lo que lo hace apto para uso comercial y para despliegues totalmente offline en un portátil, una GPU pequeña o una CPU, con un tamaño de descarga operativa de 271 MiB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT cross-encoder (`ModernBertForSequenceClassification`), atención global alterna (cada tercer nivel) con ventana deslizante local de 128 tokens y pruning de `[CLS]` en el nivel 21 |
| Parametros totales | 149,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512 tokens combinados por par `(query, pasaje)` en esta exportación ONNX (el modelo PyTorch original soporta hasta 8.192 tokens) |
| Tipos de cuantizacion | FP16 en lineales del transformer; INT8 afín con bloques de 16 en embeddings de tokens; RoPE precalculada `[1, 512, 32]` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_adapter.onnx` para WebGPU/GPU, `model_processor.onnx` para CPU y `model.onnx_data` compartido) |

## Arquitectura y entrenamiento
El modelo base es un cross-encoder ModernBERT de 149,6 millones de parámetros que procesa conjuntamente la consulta y cada pasaje candidato, lo que permite atención directa entre tokens de la query y del documento y produce una puntuación escalar de relevancia por par. La salida es por defecto una probabilidad sigmoide en `(0, 1)`, o el logit crudo `float32` con `activation="logits"`. La exportación mantiene los tensores de RoPE precalculados a 512 posiciones, lo que explica la diferencia de ventana frente al modelo original.

Los pesos son los de IBM (`ibm-granite/granite-embedding-reranker-english-r2`, revisión `d09d3d69`), entrenados según la model card sin el dataset MS-MARCO (no comercial) y con corpus abiertos y datos propios con permisos de IBM. La exportación dual-stub, el cargador de fichero único y la suite de verificación son de Platoverse, bajo la misma licencia. Los detalles de entrenamiento adicionales (número de tokens, composición exacta del dataset y si hubo RLHF o DPO) no están disponibles en la información proporcionada.

La verificación reportada en la model card muestra que el stub de CPU concuerda con la referencia PyTorch cuantizada del bundle con `max |Δlogit| ≤ 2,15e-6` (`Spearman = 1,000000`) y con PyTorch FP32 sin cuantizar con `max |Δsigmoid| = 3,14e-4` (`Spearman = 0,999986–1,000000`, sin NaN) sobre 96 pares académicos de 27 a 512 tokens. En ONNX Runtime 1.32.0 (Windows, RTX 2060 con WebGPU Direct3D 12 frente a CPU Intel Core i7-9750H) ambos stubs concuerdan con `Spearman = 1,000000` (`max |Δsigmoid| = 7,95e-4`) en 24 pares cortos y con `max |Δsigmoid| = 4,33e-4` en 9 pares largos de hasta 512 tokens.

## Capacidades
- Reranking de pasajes en inglés: puntuación escalar por par `(query, pasaje)`, por defecto en forma de sigmoide en `(0, 1)` o como logit crudo `float32`.
- Segunda etapa de recuperación (second-stage retrieval) sobre shortlists generadas por búsqueda densa o léxica.
- Procesamiento de secuencias de hasta 512 tokens combinando consulta y pasaje.
- Ejecución offline sin PyTorch, `transformers`, CUDA ni servidores de modelo, con ONNX Runtime en CPU o en WebGPU.
- Compatibilidad con Text Embeddings Inference y con `endpoints_compatible` según las etiquetas del repositorio.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento; es exclusivamente un cross-encoder de ranking.

## Casos de uso
- RAG sobre documentación interna: el modelo reordena el top-20 recuperado por un encoder denso antes de inyectar los pasajes al LLM, mejorando la precisión del contexto seleccionado sin salir de la máquina.
- Búsqueda documental en portátil o estación sin GPU dedicada: al ejecutarse en CPU con ONNX Runtime y un peso de 271 MiB, permite reordenar resultados en equipos de investigadores con hardware modesto.
- Procesamiento de manuscritos no publicados, notas clínicas o bibliotecas de laboratorio: el pipeline offline evita enviar datos a APIs externas y elimina cuotas por consulta.
- Integración en entornos web de cliente mediante WebGPU: el stub `model_adapter.onnx` permite reordenar localmente en el navegador o en aplicaciones de escritorio Electron sobre Direct3D 12 sin servidor.
- Relectura iterativa de candidatos: la latencia baja en GPU pequeña permite reformular la pregunta y volver a puntuar los mismos 20 candidatos tantas veces como requiera el flujo.
- Función de reranking en servicios de Text Embeddings Inference: el formato ONNX y las etiquetas de compatibilidad permiten servirlo junto a un encoder denso en el mismo endpoint.
- Evaluación académica de recuperación en inglés: útil para experimentos de BEIR o MIRACL con presupuesto computacional reducido y sin dependencias de PyTorch.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks completos en la información disponible. La model card menciona puntuaciones de BEIR y MIRACL en inglés publicadas por IBM para el modelo base, pero no incluye los valores numéricos en el texto extraído.

Los únicos datos medidos en la exportación son de latencia y fidelidad numérica:

| Métrica | Valor |
|---|---|
| Latencia en RTX 2060 mobile con WebGPU Direct3D 12 (6 GiB), 16 pares de 128 tokens | 268 ms |
| Latencia en la misma GPU, 16 pares de 256 tokens | 671 ms |
| Latencia en la misma GPU, 16 pares de 511 tokens | 1,56 s |
| `max |Δlogit|` frente a PyTorch cuantizado (CPU, ONNX Runtime 1.23.2) | ≤ 2,15e-6 (Spearman 1,000000) |
| `max |Δsigmoid|` frente a PyTorch FP32 sin cuantizar | 3,14e-4 (Spearman 0,999986–1,000000) |
| Diferencia de logit por pruning de `[CLS]` en el nivel 21 | 3,58e-7 |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el peso externo ocupa 267,36 MiB (FP16 en lineales, INT8 en embeddings), por lo que la huella de memoria es muy inferior a 1 GiB incluso con overhead de activaciones.
- GPU recomendadas: cualquier GPU compatible con WebGPU; se ha verificado en una RTX 2060 mobile con Direct3D 12 (6 GiB). Compatibilidad con Linux Vulkan y macOS Metal pendiente de pruebas de hardware según la model card.
- Cabe en GPU de consumo: sí, con amplio margen; en una RTX 2060 mobile puntúa 16 pares de 511 tokens en 1,56 s.
- Opciones de despliegue: ONNX Runtime 1.32.0 en CPU (Python 3.11+, `arm64` en macOS); `onnxruntime-ep-webgpu` 0.6.0 para WebGPU en Windows; Text Embeddings Inference según las etiquetas del repositorio; también hay un harness Rust offline en CPU.
- Latencia y throughput medidos: 268 ms para 16 pares de 128 tokens en RTX 2060 mobile con WebGPU Direct3D 12 (aproximadamente 60 pares por segundo en ese tamaño de secuencia); 671 ms para 16 pares de 256 tokens; 1,56 s para 16 pares de 511 tokens. No hay cifras publicadas de throughput en CPU ni en servidores con GPUs de datacenter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Platoverse/granite-embedding-reranker-english-r2-onnx-fp16 | 149,6 M | 512 tokens por par | Apache-2.0 | ONNX FP16/INT8, ejecución CPU y WebGPU | Objeto de esta ficha; entrenado sin MS-MARCO según la model card |
| ibm-granite/granite-embedding-reranker-english-r2 | 149,6 M | Hasta 8.192 tokens | Apache-2.0 | PyTorch (`transformers`) | Modelo base; contextos largos que esta exportación ONNX no cubre |
| bge-reranker-large | 560 M | No disponible en la información proporcionada | No disponible en la información proporcionada | PyTorch, ONNX, GGUF | Citado en la model card como cross-encoder de mayor tamaño que el modelo granite; requiere más memoria |

No se dispone de puntuaciones comparativas de BEIR o MIRACL en la información proporcionada para establecer una clasificación numérica entre estos modelos.

## Limitaciones y advertencias
- Solo inglés: la model card y las etiquetas del repositorio indican `en`; el rendimiento en otros idiomas no está evaluado.
- Contexto reducido en esta exportación: la ventana de 512 tokens por par es significativamente menor que los 8.192 tokens del modelo PyTorch original; los pasajes largos deben truncarse o dividirse.
- Entrenado sin MS-MARCO, lo que puede suponer diferencias de comportamiento respecto a rerankers entrenados con ese corpus en dominios web generales.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; al ser entrenado con datos abiertos y corpus de IBM, pueden aparecer sesgos presentes en esas fuentes.
- Riesgo de alucinación no aplicable como generador de texto, pero la puntuación de relevancia puede asignar valores altos a pasajes no relevantes en consultas ambiguas o con vocabulario fuera de dominio.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento del modelo base si el despliegue tiene requisitos de auditoría.
- Pruebas de hardware incompletas: la model card indica que macOS Metal y Linux Vulkan están pendientes de verificación, por lo que esos backends no tienen garantía de paridad numérica.
- La arquitectura exige ONNX Runtime 1.32.0 (y `arm64` en macOS); versiones anteriores solo están verificadas parcialmente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Platoverse/granite-embedding-reranker-english-r2-onnx-fp16
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-embedding-reranker-english-r2
- Paper de referencia (arXiv:2508.21085): https://arxiv.org/abs/2508.21085
- Encoder denso mencionado en la model card: https://huggingface.co/Platoverse/pplx-embed-v2-context-0.6b-onnx-int8
- Figura de comparación en SVG: assets/granite_r2_onnx_card_figure.svg (ruta relativa dentro del repositorio)
- Documentación de verificación: VERIFICATION.md (ruta relativa dentro del repositorio)
