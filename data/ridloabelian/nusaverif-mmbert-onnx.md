# ridloabelian/nusaverif-mmbert-onnx

## Resumen

NusaVerif-mmBERT v1.0 es un modelo de clasificación de tokens (token-classification) especializado en la detección de alucinaciones a nivel de span en sistemas de generación aumentada por recuperación (RAG) para indonesio. Lo desarrolla el usuario ridloabelian y se distribuye bajo licencia MIT. Su función es, dado un contexto recuperado, una pregunta y una respuesta generada, marcar qué fragmentos de la respuesta están respaldados por el contexto (etiqueta `supported`) y cuáles son inventados o no verificables (etiqueta `hallucinated`). Forma parte de la llamada NusaStack Trilogy, junto con TamengNusa y NusaRAG, y constituye la etapa 1 del sistema de verificación NusaVerif.

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder ModernBERT de 22 capas y 384 dimensiones ocultas con ventana de contexto RoPE de 8.192 tokens. Cuenta con 140.642.306 parámetros totales y un tamaño de repositorio de 0,6 GB. Se ofrece en dos artefactos: pesos PyTorch en FP16 (safetensors, ~267 MB) y una exportación ONNX cuantizada a QUInt8 (~255,71 MB) verificada para ejecución en CPU sin PyTorch.

Su relevancia actual radica en que aborda un problema específico y poco cubierto: la localización exacta de spans alucinados en contextos largos (hasta 8.192 tokens) para una familia de idiomas (indonesio, javanés, sondanés e inglés) con escasa representación en herramientas de verificación de fidelidad. Los resultados publicados en la model card muestran ventajas notables frente a alternativas genéricas en pruebas de spans numéricos, legales, de negación y de contexto largo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (base: jhu-clsp/mmBERT-small, 22 capas, 384d hidden) |
| Parámetros totales | 140.642.306 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (ventana RoPE); validado hasta 2.048 tokens en evaluación y ONNX CPU |
| Tipos de cuantización | FP16 (PyTorch) y QUInt8 dinámica (ONNX) |
| Idiomas soportados | indonesio (id), javanés (jv), sondanés (su), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch FP16) y ONNX (QUInt8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT adaptado a clasificación de tokens con dos etiquetas (`0: supported`, `1: hallucinated`). La ventana de contexto RoPE de 8.192 tokens permite procesar documentos RAG largos sin truncar la evidencia, algo que los clasificadores basados en BERT clásico de 512 tokens no pueden hacer. La cabeza de clasificación opera a nivel de token, lo que permite localizar exactamente el span problemático en lugar de emitir un juicio global sobre la respuesta.

El ajuste fino se realizó con entropía cruzada asimétrica a nivel de token (`weight=[1.0, 1.4]`, `ignore_index=-100`), penalizando más los errores sobre tokens alucinados. El conjunto de entrenamiento combina 4.800 filas del dataset propio ridloabelian/nusaverif-bench (56 clústeres de entrenamiento) con 2.400 pares de grounding derivados de TyDiQA-ID train, totalizando 7.200 filas con cero solapamiento de clúster, contexto o respuesta respecto a los splits de validación y test. El umbral de decisión recomendado es 0,40, calibrado sobre 600 filas de validación no vistas, con un `val_score` de 0,9657. La exportación ONNX pasó primero una paridad estricta frente a PyTorch FP32 (`max_prob_abs_diff = 4,77e-06`) y después una búsqueda de cuantización QUInt8 dinámica entre cinco candidatos (C1–C5), seleccionando el C5 por su paridad de fidelidad (`token_flip_rate = 0,0000`, `prob_cosine_sim = 0,999998`, sin caída de F1 frente a FP16).

## Capacidades

- Detección a nivel de span de alucinaciones en respuestas generadas por sistemas RAG, distinguiendo tokens respaldados por el contexto de tokens inventados.
- Localización precisa de fabricaciones numéricas y legales (fechas, cifras, referencias normativas).
- Detección de alucinaciones por negación y por información extrínseca no presente en el contexto.
- Procesamiento de contextos largos de hasta 8.192 tokens, con evaluación específica en documentos de 750 palabras o más.
- Capacidades multilingües en indonesio, javanés, sondanés e inglés.
- Ejecución sin PyTorch en CPU mediante ONNX Runtime, numpy y un tokenizador BPE en Python puro.
- Salida probabilística por token con umbral calibrado (0,40) para integración en pipelines.
- No soporta tool calling, function calling, agentes ni generación de texto; es un modelo discriminativo de clasificación.

## Casos de uso

- Verificación de respuestas en asistentes RAG indonesios: el modelo recibe el contexto recuperado, la pregunta y la respuesta generada, y marca qué fragmentos de la respuesta no están respaldados, permitiendo filtrar o reescribir antes de mostrar al usuario.
- Auditoría de fabricaciones numéricas y legales: en dominios como normativa, contratos o informes financieros en indonesio, localiza cifras y referencias inventadas con un Char-Span F1 de 0,9761 en la suite de evaluación.
- Moderación de contenido generado en contextos largos: gracias a su ventana de 8.192 tokens, puede procesar documentos completos sin truncar la evidencia, algo crítico cuando la prueba relevante aparece tras el token 512.
- Pipeline de control de calidad en generación aumentada: integrado como etapa de post-proceso tras el generador, con umbral 0,40, para decidir si una respuesta se publica, se reescribe o se descarta.
- Despliegue en CPU de bajo coste: la exportación ONNX QUInt8 con runtime sin PyTorch permite ejecutar la verificación en servidores sin GPU, con paridad de fidelidad frente a FP16.
- Investigación en fidelidad multilingüe: sirve como baseline especializado para indonesio y lenguas regionales en estudios de faithfulness, donde los modelos NLI genéricos tienen mal rendimiento en contexto largo.
- Filtrado previo en sistemas de atención al cliente automatizada: detecta afirmaciones no sustentadas por la base de conocimiento antes de enviar la respuesta al cliente.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre suites indonesias no vistas y benchmarks públicos zero-shot:

| Modelo | test_span_numeric_legal (n=400) Ex-Macro F1 / Char-Span F1 | test_span_negation_unsupported (n=400) Ex-Macro F1 / Char-Span F1 | test_long_context_hallucination (n=300, ≥750w) Ex-Macro F1 / Char-Span F1 | Kicaulah/rag-faithfulness (n=93) Ex-Macro F1 / ROC-AUC | mteb/indonli test_expert (n=2.040) Ex-Macro F1 / ROC-AUC |
|---|---:|---:|---:|---:|---:|
| mmBERT-small sin ajustar | 0,3333 / 0,1463 | 0,3333 / 0,1695 | 0,3333 / 0,1616 | 0,5360 / 0,4233 | 0,3525 / 0,5099 |
| mDeBERTa-v3-base-mnli-xnli (límite 512) | 0,7251 / — | 0,7520 / — | 0,3407 / — | 0,6171 / 0,7604 | 0,7966 / 0,8742 |
| lettucedect-v2-mmbert-base | 0,8519 / 0,7967 | 0,7659 / 0,5998 | 0,8897 / 0,7197 | 0,5828 / 0,8233 | 0,6855 / 0,7411 |
| NusaVerif-mmBERT v1.0 (PyTorch FP16) | 0,9775 / 0,9761 | 0,9675 / 0,9611 | 0,9800 / 0,9824 | 0,6702 / 0,8196 | 0,5325 / 0,5480 |
| NusaVerif-mmBERT v1.0 (QUInt8 ONNX, C5) | 0,9775 / 0,9761 | 0,9675 / 0,9611 | 0,9800 / 0,9824 | 0,6702 / 0,8189 | 0,5319 / 0,5477 |

Búsqueda de cuantización QUInt8 (extracto de candidatos publicados):

| Candidato | Nodos excluidos | Tamaño (MB) | Max Prob Diff | Mean Prob Diff | Token Flip Rate | Prob Cosine Sim | Seleccionado |
|---|---:|---:|---:|---:|---:|---:|---|
| C1_no_reduce_fp32_attn | 46 | 135,63 | 0,97068 | 0,00932 | 0,00511 | 0,989777 | No |
| C2_no_reduce_fp32_attn_mlp_wo | 68 | 163,41 | 0,42600 | 0,00176 | 0,00213 | 0,999049 | No |
| C3_no_reduce_fp32_attn_mlp_wo_top4 | 80 | 180,19 | 0,43955 | 0,00166 | 0,00213 | 0,999122 | No |
| C4_no_reduce_fp32_attn_mlp_top6 | 102 | 228,87 | 0,33752 | 0,00168 | 0,00255 | 0,999151 | No |
| C5_gather_only_int8 | no disponible | no disponible | no disponible | no disponible | 0,00000 | 0,999998 | Sí |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo es pequeño (140,6 M de parámetros); en FP16 requiere aproximadamente 0,3 GB de pesos más memoria de activaciones, por lo que cabe holgadamente en cualquier GPU consumer. En QUInt8 ONNX ocupa ~255,71 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problemas en RTX 3060, RTX 4060, RTX 4090, A100 y H100. Para lotes grandes y contextos de 8.192 tokens conviene al menos 8 GB.
- Cabe en GPU consumer: sí, en cualquier GPU moderna de gama media o superior, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: ONNX Runtime (recomendado para CPU, con el ejemplo `inference_example.py` que solo requiere onnxruntime, numpy y tokenizador BPE en Python puro), PyTorch/Transformers para FP16, y exportación a otros runtimes ONNX compatibles. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de tokens.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| NusaVerif-mmBERT v1.0 | 140,6 M | 8.192 tokens | Detección de spans de alucinación en RAG, multilingüe indonesio | MIT | Char-Span F1 0,9761 en numérico/legal; 0,9824 en contexto largo |
| lettucedect-v2-mmbert-base | no disponible (base mmBERT) | no disponible | Detección de alucinaciones en RAG | no disponible | Char-Span F1 0,7967 en numérico/legal; 0,7197 en contexto largo |
| mDeBERTa-v3-base-mnli-xnli | no disponible | 512 tokens | NLI genérico (entailment/neutral/contradiction) | no disponible | Ex-Macro F1 0,7966 en indonli test_expert; cae a 0,3407 en contexto largo |
| mmBERT-small sin ajustar | 140,6 M | 8.192 tokens | Encoder base sin ajuste | no disponible | Ex-Macro F1 0,3333 en todas las suites |

## Limitaciones y advertencias

- El modelo está especializado en detección de spans en formato RAG (`Konteks:\n...\n\nPertanyaan:\n...` frente a respuesta generada); no es un clasificador NLI genérico de tres vías y rinde peor que mDeBERTa-v3-mnli-xnli en tareas NLI puras (0,5325 frente a 0,7966 en indonli test_expert).
- Aunque la ventana teórica es de 8.192 tokens, la evaluación y el ONNX CPU solo se validaron hasta 2.048 tokens; el rendimiento más allá de ese límite no está documentado.
- Riesgo de alucinación del propio detector: al ser un clasificador, puede producir falsos positivos y falsos negativos; el umbral 0,40 está calibrado sobre un conjunto concreto y puede requerir reajuste en dominios distintos.
- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible; el entrenamiento se apoya en TyDiQA-ID y un dataset propio, lo que puede limitar la generalización a dominios muy alejados (jurídico, médico, técnico).
- Cobertura lingüística limitada a indonesio, javanés, sondanés e inglés; otras lenguas no están soportadas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene auditar el modelo en el dominio de producción antes de desplegarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.
- No soporta generación de texto, tool calling ni agentes; su uso está restringido a clasificación de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaverif-mmbert-onnx
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/nusaverif-bench
- Dataset NusaRAG (trilogía): https://huggingface.co/datasets/ridloabelian/nusarag-bench
- Perfil del autor: https://huggingface.co/ridloabelian
- Benchmark público de fidelidad RAG: https://huggingface.co/datasets/Kicaulah/rag-faithfulness-benchmark
- Benchmark indonli (MTEB): https://huggingface.co/datasets/mteb/indonli
