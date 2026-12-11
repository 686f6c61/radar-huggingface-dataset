# ridloabelian/nusaverif-mmbert-onnx

## Resumen

NusaVerif-mmBERT v1.0 es un modelo de clasificación de tokens (token-classification) especializado en la detección de alucinaciones a nivel de fragmento (span) en sistemas RAG (retrieval-augmented generation) en indonesio. Lo desarrolla el autor independiente ridloabelian y se distribuye bajo licencia MIT. Se construye mediante fine-tuning del modelo base jhu-clsp/mmBERT-small, un transformer ModernBERT de 22 capas y 384 dimensiones ocultas con ventana de contexto de 8.192 tokens basada en RoPE, y cuenta con 140.642.306 parámetros totales.

El modelo resuelve un problema concreto: dada una pregunta, un contexto recuperado y una respuesta generada, identificar qué fragmentos de la respuesta son fieles al contexto (etiqueta supported) y cuáles son fabricaciones o alucinaciones (etiqueta hallucinated). Forma parte de la Stage 1 del sistema de verificación NusaVerif, dentro de la trilogía NusaStack (TamengNusa, NusaRAG, NusaVerif). Es relevante para pipelines de RAG en producción que necesitan una capa de verificación de fidelidad antes de mostrar respuestas al usuario.

La distribución incluye pesos PyTorch en FP16 (model.safetensors, ~267 MB) y un artefacto ONNX cuantizado a QUInt8 para CPU (255,71 MB), lo que permite inferencia sin PyTorch usando solo onnxruntime y numpy. El modelo soporta indonesio (id), javanés (jv), sundanés (su) e inglés (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (jhu-clsp/mmBERT-small, 22 capas, 384d hidden, RoPE) |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (validado hasta 2.048 tokens en eval y ONNX CPU) |
| Tipos de cuantizacion | FP16 (safetensors) y QUInt8 (ONNX CPU) |
| Idiomas soportados | id, jv, su, en |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch FP16) y ONNX (QUInt8) |

## Arquitectura y entrenamiento

El modelo es un ModernBertForTokenClassification construido sobre jhu-clsp/mmBERT-small: 22 capas, dimensión oculta de 384 y ventana de contexto de 8.192 tokens con embeddings posicionales rotatorios (RoPE). La cabeza de clasificación emite dos etiquetas por token: 0 (supported) y 1 (hallucinated). El umbral recomendado es 0,40, calibrado sobre 600 filas de validación no vistas, con un val_score de 0,9657.

El fine-tuning se realizó con entropía cruzada asimétrica a nivel de token (weight=[1.0, 1.4], ignore_index=-100) sobre el dataset clean-room ridloabelian/nusaverif-bench: 4.800 filas en 56 clústeres de entrenamiento, enriquecidas con pares de grounding de Wikipedia en indonesio derivados de TyDiQA-ID train (2.400 filas), sumando 7.200 filas de entrenamiento con cero solapamiento de clúster, contexto o respuesta con los splits de validación y test. El artefacto ONNX cuantizado a QUInt8 mantiene paridad de fidelidad con FP16: token_flip_rate de 0,0000, similitud coseno de probabilidades de 0,999998 y una caída de F1 de 0,0000.

## Capacidades

- Detección a nivel de span de alucinaciones en respuestas generadas por RAG, distinguiendo fragmentos soportados por el contexto de fragmentos fabricados.
- Localización de fabricaciones numéricas y legales (cifras, referencias normativas) dentro de la respuesta.
- Detección de negaciones y afirmaciones no soportadas por el contexto recuperado.
- Manejo de contexto largo: validado en documentos RAG de 750 palabras o más con evidencia situada más allá del token 512.
- Clasificación de tokens con umbral calibrado (0,40) para decidir entre supported y hallucinated.
- Inferencia en CPU sin PyTorch mediante onnxruntime, numpy y un tokenizador BPE Metaspace en Python puro.
- Capacidades multilingües en indonesio, javanés, sundanés e inglés.
- No es un modelo generativo: no produce texto, solo etiquetas por token. No soporta tool calling ni razonamiento multi-paso por sí mismo.

## Casos de uso

- Verificación de fidelidad en pipelines RAG en producción: tras generar una respuesta, el modelo etiqueta cada token como soportado o alucinado, permitiendo filtrar o marcar fragmentos antes de mostrarlos al usuario. Es adecuado por su ventana de 8.192 tokens y su entrenamiento específico en pares contexto-pregunta-respuesta.
- Detección de fabricaciones numéricas y legales en documentos indonesios: en respuestas sobre normativa o cifras, el modelo localiza los spans inventados con un Char-Span F1 de 0,9761 en el suite de test, útil para dominios regulados.
- Moderación de contenido generado en atención al cliente: integrado como capa de post-procesado, marca las partes de la respuesta no respaldadas por la base de conocimiento, reduciendo el riesgo de información falsa en conversaciones multi-turno.
- Auditoría de resúmenes largos: con contexto de hasta 8.192 tokens y buen rendimiento en documentos de 750 palabras o más (Char-Span F1 de 0,9824), permite verificar resúmenes generados sobre artículos extensos.
- Despliegue en entornos sin GPU: el artefacto ONNX QUInt8 de 255,71 MB se ejecuta solo con onnxruntime y numpy, adecuado para servicios en CPU o edge con presupuesto de memoria limitado.
- Investigación en evaluación de fidelidad RAG en lenguas austronesias: sirve como baseline especializado en indonesio, javanés y sundanés para comparar sistemas de verificación frente a clasificadores NLI genéricos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre NusaVerif-Bench y suites zero-shot:

| Suite | Metrica | NusaVerif (INT8 C5) | FP16 |
|---|---|---|---|
| Numeric & Legal Fabrication | Char-Span F1 (n=400) | 0,9761 | 0,9761 |
| Numeric & Legal Fabrication | Ex-Macro F1 (n=400) | 0,9775 | 0,9775 |
| Negation & Unsupported | Char-Span F1 (n=400) | 0,9611 | 0,9611 |
| Long-Context Hallucination >=750w | Char-Span F1 (n=300) | 0,9824 | 0,9824 |
| Zero-Shot Kicaulah RAG-Faithfulness | Ex-Macro F1 (n=93) | 0,6702 | 0,6702 |

Comparativa declarada en la model card frente a alternativas:

| Modelo | Numeric & Legal Char-Span F1 | Negation Char-Span F1 | Long-Context Char-Span F1 | Kicaulah Ex-Macro F1 | indonli Ex-Macro F1 |
|---|---|---|---|---|---|
| mmBERT-small sin ajustar | 0,1463 | 0,1695 | 0,1616 | 0,5360 | 0,3525 |
| mDeBERTa-v3-base-mnli-xnli (cap 512) | no disponible | no disponible | no disponible | 0,6171 | 0,7966 |
| lettucedect-v2-mmbert-base | 0,7967 | 0,5998 | 0,7197 | 0,5828 | 0,6855 |
| NusaVerif-mmBERT v1.0 | 0,9761 | 0,9611 | 0,9824 | 0,6702 | 0,5325 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (~267 MB de pesos más activaciones); el artefacto ONNX QUInt8 ocupa 255,71 MB y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; no requiere A100 ni H100. Una RTX 4090 o una GPU de gama media son suficientes y sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: onnxruntime (CPU, sin PyTorch, con inference_example.py), transformers con PyTorch, y exportación a otros runtimes ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de clasificación de tokens.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaVerif-mmBERT v1.0 | 140,6 M | 8.192 tokens | Detección de spans de alucinación RAG en indonesio | MIT | Hugging Face (ONNX + safetensors) |
| lettucedect-v2-mmbert-base | no disponible | no disponible | Detección de alucinaciones (base mmBERT) | no disponible | Hugging Face |
| mDeBERTa-v3-base-mnli-xnli | no disponible | 512 tokens | NLI de pares de frases (entailment/neutral/contradiction) | no disponible | Hugging Face |

NusaVerif supera a lettucedect-v2 en localización de spans en indonesio (+17,94 puntos en fabricaciones numéricas y legales, +36,13 en negaciones y no soportadas, +26,27 en contexto largo), según los datos del autor. Frente a mDeBERTa-v3, que es más fuerte en NLI genérico (0,7966 frente a 0,5325 en indonli), NusaVerif está especializado en detección de spans RAG y mantiene el rendimiento en documentos largos donde mDeBERTa se degrada por el truncamiento a 512 tokens.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- El modelo está especializado en detección de spans RAG (contexto + pregunta + respuesta) y no es un clasificador NLI genérico de tres clases; su rendimiento en NLI puro (indonli, 0,5325) es inferior al de modelos NLI entrenados específicamente.
- El rendimiento zero-shot en la suite externa Kicaulah es moderado (Ex-Macro F1 de 0,6702), lo que indica degradación fuera de la distribución de entrenamiento.
- La longitud de contexto validada en evaluación y ONNX CPU es de 2.048 tokens, aunque la arquitectura soporta 8.192; el comportamiento más allá de 2.048 tokens no está validado en la información disponible.
- Riesgo de alucinación del propio detector: al ser un clasificador de tokens, puede marcar erróneamente fragmentos soportados como alucinados o viceversa; el umbral de 0,40 está calibrado sobre un conjunto concreto y puede requerir ajuste en otros dominios.
- La cobertura lingüística se limita a indonesio, javanés, sundanés e inglés; no se documenta soporte para otras lenguas.
- No se documentan sesgos específicos en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small y del dataset TyDiQA-ID empleado en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaverif-mmbert-onnx
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/nusaverif-bench
- Dataset NusaRAG: https://huggingface.co/datasets/ridloabelian/nusarag-bench
- Perfil del autor: https://huggingface.co/ridloabelian
- Benchmark externo Kicaulah RAG-Faithfulness: https://huggingface.co/datasets/Kicaulah/rag-faithfulness-benchmark
- Benchmark externo indonli (MTEB): https://huggingface.co/datasets/mteb/indonli
