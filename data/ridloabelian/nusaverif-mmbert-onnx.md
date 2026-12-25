# ridloabelian/nusaverif-mmbert-onnx

## Resumen

NusaVerif-mmBERT v1.0 es un modelo de clasificación de tokens (detección de tramos de texto alucinado) desarrollado por ridloabelian, afinado a partir de jhu-clsp/mmBERT-small. Su propósito es localizar a nivel de carácter los fragmentos no soportados o fabulados (cifras, referencias legales, negaciones, afirmaciones sin respaldo) que un generador de respuestas produce sobre un contexto recuperado en un sistema RAG en indonesio. Se trata de la primera etapa del sistema de verificación NusaVerif, integrado en la trilogía NusaStack.

El modelo emplea la arquitectura ModernBertForTokenClassification con 22 capas, dimensión oculta de 384 y 140.642.306 parámetros totales, con una ventana de contexto RoPE de 8.192 tokens. Se distribuye en dos formatos: pesos PyTorch en FP16 (model.safetensors, unos 267 MB) y un artefacto ONNX cuantizado a QUInt8 (255,71 MB) verificado para ejecución en CPU sin PyTorch.

Es relevante porque combina etiquetado a nivel de token con contexto largo, algo poco habitual en detectores de fidelidad RAG (que suelen truncar a 512 tokens), y porque su artefacto int8 mantiene paridad casi exacta con FP16 (tasa de cambio de etiquetas 0,0000, similitud coseno de probabilidades 0,999998), lo que permite desplegarlo en CPU con onnxruntime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (jhu-clsp/mmBERT-small, 22 capas, dimensión oculta 384, RoPE) |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (validado hasta 2.048 tokens en evaluación y ONNX CPU) |
| Tipos de cuantizacion | ONNX QUInt8 (int8) y FP16 en safetensors |
| Idiomas soportados | indonesio (id), javanés (jv), sundanés (su), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch FP16) y ONNX (QUInt8) |
| Etiquetas | 0 = supported, 1 = hallucinated |
| Umbral recomendado | 0,40 (calibrado sobre 600 filas de validación no vistas; val_score = 0,9657) |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un transformer tipo encoder (ModernBERT) de 22 capas y 384 dimensiones ocultas, adaptado a clasificación de tokens. Se afinó con entropía cruzada asimétrica por token (weight = [1.0, 1.4], ignore_index = -100), lo que penaliza más los falsos negativos en la clase "hallucinated". El entrenamiento empleó 7.200 filas totales: 4.800 de ridloabelian/nusaverif-bench repartidas en 56 clústeres de entrenamiento, más 2.400 pares de anclaje extraídos de TyDiQA-ID en Wikipedia indonesia con cero fuga de datos. No hay solapamiento de clúster, contexto ni respuesta con las particiones de validación y prueba.

La entrada sigue el formato "Konteks:\n...\n\nPertanyaan:\n..." frente a la respuesta generada, de modo que el modelo detecta tramos problemáticos dentro de la respuesta condicionados al contexto y la pregunta. El artefacto ONNX int8 se verificó con la variante C5_gather_only_int8, con paridad frente a FP16: token_flip_rate 0,0000, prob_cosine_sim 0,999998 y caída de F1 de 0,0000. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Detección a nivel de token y localización de tramos por carácter de contenido alucinado en respuestas RAG.
- Detección específica de fabricaciones numéricas y legales (cifras, artículos, referencias).
- Detección de negaciones y afirmaciones no soportadas por el contexto.
- Razonamiento sobre contextos largos (ventana RoPE de 8.192 tokens; evaluación con documentos de 750 palabras o más).
- Clasificación binaria por token (supported / hallucinated) con umbral calibrado.
- Ejecución en CPU sin PyTorch mediante onnxruntime + numpy + tokenizador BPE puro en Python.
- Soporte multilingüe para indonesio, javanés, sundanés e inglés.
- No es un modelo generativo ni un NLI general: no produce texto, no usa tool calling y no gestiona agentes multi-paso.

## Casos de uso

- Verificación de respuestas RAG en producción: el modelo compara la respuesta generada con el contexto recuperado y marca los tramos fabulados antes de mostrar la salida al usuario, con ventana de 8.192 tokens que evita el truncado de evidencias largas.
- Auditoría de cifras y referencias legales: detecta números y citas normativas inventadas en informes generados, con Char-Span F1 de 0,9761 en fabricaciones numéricas y legales.
- Control de fidelidad en asistentes sobre base documental indonesia: integrado en un pipeline de post-procesado que resalta fragmentos con probabilidad superior a 0,40 y permite reintentar la generación.
- Despliegue en CPU de bajo coste: el ONNX QUInt8 (255,71 MB) se ejecuta con onnxruntime y numpy sin PyTorch, adecuado para entornos sin GPU o con presupuesto reducido.
- Monitorización de derivas de calidad en sistemas LLM: al etiquetar minúsculas contra el contexto, permite medir tasas de alucinación por lote sobre bases de preguntas y respuestas en indonesio.
- Filtrado previo en evaluación de conjuntos de datos: aplicar el detector sobre respuestas generadas para etiquetar automáticamente pares problema-respuesta no fieles antes de construir benchmarks o datasets de ajuste.
- Detección de negaciones y contradicciones extrínsecas: en respuestas médicas o legales, marcar frases que niegan datos presentes en el contexto, con Char-Span F1 de 0,9611 en esta categoría.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (dataset ridloabelian/nusaverif-bench; Kicaulah/rag-faithfulness-benchmark; mteb/indonli test_expert):

| Modelo | Numeric & Legal (n=400) Ex-Macro F1 / Char-Span F1 | Negation & Unsupported (n=400) Ex-Macro F1 / Char-Span F1 | Long-Context >=750w (n=300) Ex-Macro F1 / Char-Span F1 | Kicaulah rag-faithfulness (n=93) Ex-Macro F1 / ROC-AUC | mteb/indonli test_expert (n=2.040) Ex-Macro F1 / ROC-AUC |
|---|---:|---:|---:|---:|---:|
| jhu-clsp/mmBERT-small sin afinar | 0,3333 / 0,1463 | 0,3333 / 0,1695 | 0,3333 / 0,1616 | 0,5360 / 0,4233 | 0,3525 / 0,5099 |
| MoritzLaurer/mDeBERTa-v3-base-mnli-xnli (512 tokens) | 0,7251 / no disponible | 0,7520 / no disponible | 0,3407 / no disponible | 0,6171 / 0,7604 | 0,7966 / 0,8742 |
| KRLabsOrg/lettucedect-v2-mmbert-base | 0,8519 / 0,7967 | 0,7659 / 0,5998 | 0,8897 / 0,7197 | 0,5828 / 0,8233 | 0,6855 / 0,7411 |
| NusaVerif-mmBERT v1.0 (FP16) | 0,9775 / 0,9761 | 0,9675 / 0,9611 | 0,9800 / 0,9824 | 0,6702 / 0,8196 | 0,5325 / 0,5480 |
| NusaVerif-mmBERT v1.0 (QUInt8 ONNX, C5) | 0,9775 / 0,9761 | 0,9675 / 0,9611 | 0,9800 / 0,9824 | 0,6702 / 0,8189 | 0,5319 / 0,5477 |

Ventajas declaradas frente a lettuce-detect-v2: +17,94 puntos de Char-Span F1 en fabricaciones numéricas y legales, +36,13 en negación extraspectiva y +26,27 en contexto largo. Advertencia del autor: mDeBERTa-v3-mnli-xnli, embutido en 512 tokens, cae a 0,3407 Macro F1 en documentos largos porque la evidencia queda truncada. NusaVerif-mmBERT es peor en el conjunto NLI de mteb/indonli (0,5325 frente a 0,7966), lo que refleja su especialización en detección de tramos RAG y no en implicación semántica generalista.

## Requisitos de hardware

- VRAM estimada para inferencia FP16: alrededor de 0,6 GB de pesos (267 MB) más activaciones; en práctica cabe con holgura en cualquier GPU con 8 GB o más.
- GPU recomendadas: innecesarias; el formato ONNX QUInt8 (255,71 MB) está pensado para CPU con onnxruntime. Para lotes grandes o baja latencia, cualquier GPU moderna (RTX 3060 en adelante) es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4-8 GB; el despliegue natural es CPU.
- Opciones de despliegue: onnxruntime (vía inference_example.py con numpy y tokenizador BPE puro en Python) y transformers con PyTorch. Compatible con endpoints en el Hub (etiqueta endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Requisito de memoria de contexto: ventana validada hasta 2.048 tokens en CPU ONNX; la arquitectura soporta hasta 8.192, lo que aumenta el consumo de memoria proporcionalmente a la longitud de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaVerif-mmBERT v1.0 (este) | ~140,6 M | 8.192 (validado a 2.048) | Detección de tramos de alucinación en RAG en indonesio | MIT | Hugging Face, formatos safetensors y ONNX QUInt8 |
| KRLabsOrg/lettucedect-v2-mmbert-base | no disponible en la información | no disponible en la información | Detección de alucinación RAG multimodal (inglés) | no disponible | Hugging Face |
| MoritzLaurer/mDeBERTa-v3-base-mnli-xnli | no disponible en la información | 512 tokens | NLI multilingüe de tres clases | no disponible | Hugging Face |
| jhu-clsp/mmBERT-small (base) | ~140,6 M | 8.192 | Encoder multilingüe moderno | no disponible | Hugging Face |

## Limitaciones y advertencias

- Especialización acotada: está entrenado como detector de tramos sobre el formato "Konteks: ... Pertanyaan: ..." frente a una respuesta generada; no debe usarse como clasificador NLI generalista. En mteb/indonli obtiene 0,5325 frente a 0,7966 de un modelo NLI dedicado.
- Idiomas: aunque declara id, jv, su e inglés, el entrenamiento se basa en datos indonesios (Wikipedia y TyDiQA-ID); su rendimiento real en javanés y sundanés no está verificado en los benchmarks disponibles.
- Riesgo de alucinación del propio detector: la etiqueta depende del umbral (0,40 recomendado); un contexto ruidoso o ambiguo puede generar falsos positivos o negativos, y el modelo no explica por qué un tramo es falso.
- Sin validación independiente: los resultados de benchmarks están declarados por el autor con verified: false en el model-index; no consta replicación externa.
- Longitud: el autor advierte que la evaluación y el ONNX CPU están validados hasta 2.048 tokens; el resto del contexto de 8.192 no está verificado experimentalmente en el artefacto publicado.
- Licencia MIT: no impone restricciones comerciales, pero conviene comprobar la licencia del modelo base jhu-clsp/mmBERT-small, cuyo dato de licencia no figura en la información disponible.
- Desempeño débil en tareas generales: fuera de RAG/verificación de tramos, su precisión es baja; no lo use como clasificador genérico ni como evaluador de factualidad sin el formato esperado.
- Sin soporte de generación, herramientas ni agentes; es un modelo solo de clasificación de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaverif-mmbert-onnx
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/nusaverif-bench
- Referencia de la trilogía NusaStack: https://huggingface.co/ridloabelian
- Benchmark NusaRAG: https://huggingface.co/datasets/ridloabelian/nusarag-bench
- Kicaulah rag-faithfulness-benchmark: https://huggingface.co/datasets/Kicaulah/rag-faithfulness-benchmark (referencia del autor)
- lettuce-detect-v2-mmbert-base: https://huggingface.co/KRLabsOrg/lettucedect-v2-mmbert-base (referencia del autor)
- mDeBERTa-v3-base-mnli-xnli: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli (referencia del autor)
- Paper (arXiv:2612.31735): https://arxiv.org/abs/2612.31735 (referencia del autor)
