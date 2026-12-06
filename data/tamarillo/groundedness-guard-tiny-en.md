# Tamarillo/groundedness-guard-tiny-en

## Resumen

Tamarillo/groundedness-guard-tiny-en es un modelo de clasificación de tokens especializado en detectar alucinaciones y verificar la fidelidad (groundedness) de respuestas generadas por LLM respecto a un contexto de referencia. Lo desarrolla Tamarillo y se construye sobre el encoder jhu-clsp/ettin-encoder-32m (32 millones de parámetros), un transformer encoder de tipo ModernBERT. Su función es doble: localizar a nivel de token y de span exacto los fragmentos alucinados de una respuesta y emitir una puntuación calibrada de consistencia a nivel de documento o de claim.

El modelo resuelve un problema concreto en pipelines RAG y en agentes: comprobar si lo que el LLM ha respondido está realmente respaldado por el contexto recuperado. A diferencia de clasificadores de groundedness puramente a nivel de secuencia, este devuelve etiquetas por token (0: supported, 1: hallucinated) y, mediante una agregación Top-6 Log-Mean-Exp, una probabilidad calibrada de que la respuesta sea consistente con el contexto. Es la variante tiny de una familia de tres tamaños (32M, 140,6M y 307,5M), la única exclusivamente en inglés.

La relevancia actual viene de su tamaño reducido y su despliegue sin trust_remote_code: con 32 millones de parámetros y pesos ONNX verificados, se puede ejecutar en CPU en decenas de milisegundos y en el navegador vía transformers.js, lo que lo hace utilizable como guardrail de bajo coste en producción y en observabilidad de agentes. La versión v2 mejora de forma sustancial las métricas de la v1 (por ejemplo, RAGTruth_test pasa de 0,716 a 0,871 AUC) y añade retención de profundidad de contexto hasta 3.200 tokens con una caída de solo 0,022 AUC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado hasta 3.584 tokens, evaluado hasta 4.096 tokens sobre backbone de 8K |
| Tipos de cuantizacion | ONNX FP32 (122,4 MB); no se detallan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Tarea | token-classification (span detection de alucinaciones) |
| Etiquetas | id2label = {0: supported, 1: hallucinated} |
| Requiere trust_remote_code | No |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parámetros (ettin-encoder-32m) con una cabeza de clasificación de tokens de dos clases. Se entrenó con truncamiento de contexto hasta 3.584 tokens y se evaluó hasta 4.096 tokens sobre un backbone con ventana de 8K. La salida por token se convierte en una puntuación de consistencia a nivel de documento mediante una agregación Top-6 Log-Mean-Exp (beta=2,0) sobre las logits relativas de la clase hallucinated, lo que reduce el ruido de tokens aislados. La localización de spans se obtiene agrupando tokens contiguos marcados como alucinados y mapeándolos a offsets de caracteres.

El entrenamiento combina varios conjuntos orientados a detección de alucinaciones y fidelidad: ParticleMedia/RAGTruth, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, alisawuffles/WANLI, nyu-mll/multi_nli, McGill-NLP/FaithDial, lytang/C2D-and-D2C-MiniCheck, Salesforce/summedits y s-nlp/PsiloQA. La versión tiny se destila a partir de Tamarillo/groundedness-guard-base v2 mediante una técnica denominada CORTEX-LS-SpanKD (destilación de spans con log-sum). No se especifica en la información disponible el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Detección de alucinaciones a nivel de token y de span de caracteres exacto (etiquetas supported/hallucinated).
- Puntuación calibrada de groundedness a nivel de documento o de claim (1 - sigmoid(Top-6 LME) o 1 - max P(hallucinated)).
- Verificación de fidelidad en pipelines RAG: comprobar si una respuesta está respaldada por el contexto recuperado.
- Forense de agentes y observabilidad: localizar qué fragmentos concretos de una salida no están soportados por las fuentes.
- Compatibilidad drop-in con KRLabsOrg/lettucedect-v2-mmbert-base (mismas etiquetas 0/1).
- Ejecución en CPU con ONNX Runtime y en navegador con transformers.js.
- Idiomas: únicamente inglés.
- No dispone de generación de texto, tool calling ni capacidades multimodales: es un clasificador, no un modelo generativo.

## Casos de uso

- Guardrail en pipelines RAG: antes de devolver una respuesta al usuario, comparar la respuesta con los documentos recuperados y descartar o marcar los spans no soportados (por ejemplo, cifras o afirmaciones inventadas), usando la puntuación calibrada como umbral de aceptación.
- Observabilidad de agentes: registrar en producción qué fragmentos de las respuestas de un agente no están respaldados por el contexto de las herramientas, para auditar y depurar comportamientos.
- Verificación de resúmenes: comprobar resúmenes automáticos contra el documento fuente y localizar frases que introducen información no presente en el original (entrenado con SummEval y SummEdits).
- Filtrado de datos sintéticos: detectar afirmaciones no soportadas en datasets generados por LLM antes de usarlos para entrenamiento o evaluación.
- Moderación de contenido factual en atención al cliente: validar respuestas generadas contra la base de conocimiento y bloquear las que contengan datos no verificados.
- Evaluación de sistemas de QA sobre documentos: puntuar automáticamente la fidelidad de respuestas en benchmarks internos con un coste de cómputo bajo (CPU, decenas de milisegundos por muestra).
- Despliegue en el navegador o en el edge: usar la variante ONNX con transformers.js para resaltar spans alucinados en una interfaz de revisión sin backend de GPU.

## Benchmarks y rendimiento

Datos publicados en la model card (métrica AUC con agregación Top-6 LME salvo donde se indique):

| Benchmark | Resultado |
|---|---|
| RAGTruth_test (in-distribution) | 0,871 AUC / 0,743 Hal F1 |
| PsiloQA EN (in-distribution) | 0,955 |
| EN Char-Span F1 | 0,642 (v1: 0,559) |
| SummEval (0-shot OOD estricto) | 0,580 |
| FRANK (0-shot OOD estricto) | 0,760 |
| WikiBio-GPT3 (0-shot OOD estricto) | 0,765 |
| Media 3 suites OOD estricto | 0,702 |
| Media 4-core | 0,744 |
| Retención de profundidad 250→3.200 tokens | -0,022 AUC |

Latencia ONNX CPU FP32 (122,4 MB): 11,1 ms a 64 tokens, 82,0 ms a 512 tokens y 798,2 ms a 2.048 tokens.

## Requisitos de hardware

- Inferencia en CPU: modelo ONNX FP32 de 122,4 MB; latencias de 11,1 ms (64 tokens) a 798,2 ms (2.048 tokens) en CPU.
- GPU: no requiere GPU; cualquier GPU con suficiente memoria para el modelo en FP32 (del orden de cientos de MB) es más que suficiente, aunque no se publican cifras de throughput en GPU.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en dispositivos de gama baja.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime en CPU, transformers.js en navegador; no se mencionan vLLM, TGI ni llama.cpp (no aplicables a un encoder de clasificación).
- Throughput: no disponible más allá de las latencias ONNX CPU indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/groundedness-guard-tiny-en | 32,0M | EN | 3.584 tok entrenamiento / 4.096 eval | Apache-2.0 | Span-level + score calibrado, ONNX |
| Tamarillo/groundedness-guard-small | 140,6M | 14 idiomas | no disponible | no disponible | Misma familia v2 |
| Tamarillo/groundedness-guard-base | 307,5M | 14 idiomas | no disponible | no disponible | Profesor del que se destila el tiny |
| vectara/hallucination_evaluation_model | no disponible | no disponible | no disponible | no disponible | 3,4× más grande según la model card |
| KRLabsOrg/lettucedect-v2-mmbert-base | no disponible | no disponible | no disponible | no disponible | Compatible drop-in (etiquetas 0/1) |

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, a diferencia de las variantes small y base de la misma familia (14 idiomas).
- Es un clasificador de fidelidad respecto a un contexto dado; no verifica la veracidad absoluta de una afirmación frente al mundo, solo si está respaldada por el contexto proporcionado.
- Ventana de contexto limitada: entrenado hasta 3.584 tokens y evaluado hasta 4.096; con truncamiento "only_first" el contexto puede recortarse en documentos largos.
- Riesgo de falsos positivos y negativos en spans cortos o con paráfrasis; la agregación Top-6 LME mitiga el ruido pero no lo elimina.
- Rendimiento OOD estricto moderado en SummEval (0,580 AUC): la generalización a dominios muy distintos del entrenamiento no es alta.
- No se publican análisis de sesgos; al ser un modelo entrenado sobre datasets en inglés, puede heredar sesgos de esos corpus.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrecen garantías; conviene validar en el dominio propio antes de producción.
- No es un modelo generativo: no puede usarse para producir texto, razonar ni invocar herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Variante small: https://huggingface.co/Tamarillo/groundedness-guard-small
- Variante base: https://huggingface.co/Tamarillo/groundedness-guard-base
- Demo interactiva (ONNX en navegador): https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset RAGTruth: https://huggingface.co/datasets/ParticleMedia/RAGTruth
- Dataset WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
- Dataset MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
- Dataset FaithDial: https://huggingface.co/datasets/McGill-NLP/FaithDial
- Dataset SummEdits: https://huggingface.co/datasets/Salesforce/summedits
- Dataset PsiloQA: https://huggingface.co/datasets/s-nlp/PsiloQA
- Modelo compatible lettucedect-v2: https://huggingface.co/KRLabsOrg/lettucedect-v2-mmbert-base
