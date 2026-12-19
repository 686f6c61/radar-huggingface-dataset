# Tamarillo/ai-text-forensics-guard-tiny-en

## Resumen

Tamarillo/ai-text-forensics-guard-tiny-en es un clasificador binario de texto en inglés desarrollado por Tamarillo, especializado en la detección forense de texto generado por IA. Se construye sobre el encoder ModernBERT de 32 millones de parámetros jhu-clsp/ettin-encoder-32m mediante destilación de dos profesores y se distribuye con licencia Apache-2.0. Su objetivo es ofrecer una alternativa rápida y ligera a los detectores de mayor tamaño, pensada para ejecutarse en CPU como sidecar o directamente en el navegador vía ONNX y transformers.js.

La arquitectura es un transformer encoder de la familia ModernBERT con cabeza de clasificación de secuencia (`ModernBertForSequenceClassification`), contexto nativo RoPE de 8.192 tokens y entrenamiento efectivo hasta 2.048 tokens. Con 32,0 millones de parámetros y exportaciones FP32 (122,4 MB), FP16 (61,3 MB) e INT8 (67,2 MB), el modelo prioriza latencia baja (8,65 ms en CPU a 64 tokens) y robustez frente a ataques de "humanización" por paráfrasis, con una tasa de falsos positivos reducida sobre escritura humana no nativa (ESL).

Es relevante ahora porque los detectores de texto IA suelen fallar en entornos OOD (modelos no vistos, dominios no vistos y ataques de paráfrasis) y penalizan desproporcionadamente a escritores no nativos. Este modelo declara un ROC-AUC medio de 0,9756 en la suite OOD-6 y un FPR@0,50 del 3,8 % sobre ensayos IELTS de hablantes ESL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (encoder transformer, RoPE nativo 8.192 tokens) |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 nativos RoPE |
| Tipos de cuantizacion | FP32, FP16, INT8 (exportaciones ONNX) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32, FP16, INT8) |

## Arquitectura y entrenamiento

El modelo parte del backbone jhu-clsp/ettin-encoder-32m, un encoder ModernBERT de 32 millones de parámetros. Sobre él se añade una cabeza de clasificación binaria con pooling medio (`classifier_pooling="mean"`), salida `0: human` y `1: ai_generated`, sin requerir `trust_remote_code`. El contexto nativo RoPE es de 8.192 tokens, aunque el entrenamiento se realizó hasta 2.048 tokens.

El entrenamiento emplea una destilación "born-again" de dos profesores con pesos 0,50 para `base-en` v3 (con SVD de esfuerzo) y 0,50 para `tiny-en` v2.1, complementada con feature-KD de la penúltima capa a 1.024 dimensiones (peso 0,30), KL emparejada sobre textos humanizados (peso 0,30) y BCE con ponderación de falsos positivos (`fp_weight=1,40`) para reducir el FPR. Los datos proceden de los conjuntos Tamarillo/ai-text-forensics-2026, liamdugan/raid, yaful/MAGE y ChristophSchuhmann/essays-with-instructions.

## Capacidades

- Clasificación binaria de texto en inglés: humano frente a generado por IA.
- Detección robusta en escenarios fuera de distribución: modelos no vistos, dominios no vistos (recetas, poesía) y ataques de paráfrasis o "humanización".
- Manejo de documentos largos de hasta 2.048 tokens entrenados (8.192 nativos).
- Evaluación de escritura humana no nativa (ESL) con baja tasa de falsos positivos.
- Exportaciones ONNX con paridad del 100 % entre FP32, FP16 e INT8, aptas para inferencia en navegador con transformers.js.
- Integración directa con la librería transformers y con text-embeddings-inference; compatible con endpoints.
- No dispone de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un clasificador puro.

## Casos de uso

- Moderación de contenido en plataformas: filtrar en tiempo real envíos sospechosos de texto generado por IA usando la exportación INT8 (8,65 ms en CPU a 64 tokens), lo que permite procesar miles de documentos por segundo por núcleo.
- Detección en el navegador: integrar el ONNX FP16 (61,3 MB) vía transformers.js para analizar redacciones o formularios sin enviar datos al servidor, reduciendo exposición de privacidad.
- Verificación académica: comprobar ensayos y trabajos con contexto de hasta 2.048 tokens, con especial cuidado en no penalizar a estudiantes ESL gracias al FPR@0,50 del 3,8 % declarado en IELTS.
- Sidecar de bajo coste en pipelines editoriales: añadir una señal de riesgo de IA antes de publicar contenido, con latencia de milisegundos y sin GPU.
- Investigación en forense de texto: usar el modelo como línea base ligera y reproducible sobre el dataset abierto Tamarillo/ai-text-forensics-2026 para comparar ataques de humanización.
- Filtrado de datos sintéticos en curación de datasets: descartar muestras generadas por LLM antes de entrenar otros modelos, aprovechando su robustez en dominios no vistos.
- Auditoría de reseñas y comentarios: detectar reseñas generadas automáticamente en e-commerce o foros, con la ventaja de ejecutarse en CPU y sin coste de GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la suite OOD-6 y evaluaciones de justicia y contexto largo:

| Metrica | Valor |
|---|---|
| OOD-6 Mean ROC-AUC | 0,9756 |
| OOD-6 Mean TPR@5% FPR | 0,89068 |
| OOD RAID Unseen Domains ROC-AUC | 0,8943 |
| OOD RAID Unseen Domains TPR@5% FPR | 0,5467 |
| OOD Long-Context Tail Stress ROC-AUC | 0,8662 |
| OOD IELTS ESL Human FPR@0,50 (menor es mejor) | 0,0383 |

La model card menciona además, en texto, mejoras frente a la versión anterior: RAID Unseen Domains de 0,868 a 0,894 AUC y de 0,413 a 0,547 TPR@5 %; dmitva External Essays de 0,962 a 0,980 AUC; y Long-Context Tail Stress de 0,858 a 0,866 AUC. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantización (32 millones de parámetros; FP32 ~122 MB de pesos, FP16 ~61 MB, INT8 ~67 MB).
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta consumer (RTX 3060, RTX 4090) es sobrada; en servidor, A100 o H100 no aportan ventaja significativa por el tamaño reducido.
- Cabe en cualquier GPU consumer y también en CPU de portátil.
- Opciones de despliegue: transformers, text-embeddings-inference, ONNX Runtime, transformers.js (navegador WASM); no se menciona soporte explícito de vLLM, llama.cpp ni Ollama (no aplica a un encoder de clasificación).
- Latencia y throughput declarados: 8,65 ms en CPU a 64 tokens (INT8), 8,95 ms (FP32); el modelo `base-en` de 395,8 M tarda 159 ms en las mismas condiciones, lo que supone unas 18 veces más lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OOD-6 ROC-AUC | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/ai-text-forensics-guard-tiny-en (este) | 32,0 M | 2.048 entrenados / 8.192 nativos | 0,9756 | Apache-2.0 | 8,65 ms CPU @ 64 tok; ESL FPR@0,50 3,8 % |
| Tamarillo/ai-text-forensics-guard-base-en v3 | 395,8 M | no disponible | 0,9751 | Apache-2.0 | 159 ms CPU @ 64 tok; Long-Context Tail AUC 0,924 |
| Tamarillo/ai-text-forensics-guard-small-en | 149,6 M | no disponible | no disponible | Apache-2.0 | 52 ms CPU |
| desklib (detector de texto IA) | no disponible | no disponible | no disponible | no disponible | ESL FPR@0,50 49,5 % según la model card |
| fakespot (detector de texto IA) | no disponible | no disponible | no disponible | no disponible | ESL FPR@0,50 24,8 % según la model card |

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está evaluado ni es objetivo del modelo.
- Es un clasificador binario: no explica por qué un texto se etiqueta como IA ni localiza fragmentos generados.
- Riesgo de alucinación no aplica como tal, pero sí de falsos positivos y falsos negativos; el FPR@0,50 sobre IELTS ESL es del 3,8 %, no cero, y el TPR@5 % en dominios no vistos de RAID cae al 54,7 %.
- Los benchmarks son declarados por el autor y figuran como no verificados en el model-index.
- El contexto de entrenamiento es de 2.048 tokens; textos más largos requieren truncado o segmentación, aunque el RoPE nativo llegue a 8.192.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las licencias de los datasets de entrenamiento (RAID, MAGE, essays-with-instructions) si se redistribuye el modelo en productos regulados.
- No es un detector universal: su rendimiento puede degradarse frente a modelos generadores nuevos o ataques de humanización no representados en el entrenamiento.
- No ofrece calibración de probabilidades más allá del softmax sin temperatura (T=1,0) usado en la evaluación; para umbrales de producción conviene recalibrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset forense abierto: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Suite multimodal forense: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Dataset essays-with-instructions: https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions
