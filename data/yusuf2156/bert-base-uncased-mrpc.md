# yusuf2156/bert-base-uncased-mrpc

## Resumen

`bert-base-uncased-mrpc` es un ajuste fino (fine-tuning) del modelo `google-bert/bert-base-uncased` sobre la tarea MRPC (Microsoft Research Paraphrase Corpus) del conjunto de evaluación GLUE. Lo publica el usuario `yusuf2156` como parte de una práctica académica (EEE 486/586, Assignment 2, Part 1) y está pensado exclusivamente para la detección de paráfrasis: clasificar si dos frases son semánticamente equivalentes.

El modelo es un transformer encoder de tipo BERT en su configuración base, con 109.483.778 parámetros totales y una longitud máxima de secuencia de 128 tokens durante el ajuste. Utiliza la representación del token `[CLS]` y una cabeza de clasificación de `BertForSequenceClassification` con dropout de 0,3. Se entrenó durante 5 épocas con AdamW (learning rate 5e-05, weight decay 0,01, 10 % de warm-up y decaimiento lineal), batch size 32 y semilla 101.

Su relevancia es limitada y muy acotada: no es un modelo generalista sino un clasificador binario de paráfrasis para inglés, con 0 descargas y 0 likes en el momento de la consulta. Es útil como referencia educativa o como componente ligero en un pipeline de deduplicación o comparación de frases, pero no debe confundirse con un modelo generativo ni usarse fuera de su tarea de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, bidireccional) con cabeza de clasificación de secuencia |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia durante el ajuste) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (el modelo base es inglés; la model card no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención (configuración base estándar). Sobre esa base se añade la cabeza de clasificación de `BertForSequenceClassification`, que toma la representación del token `[CLS]` de la última capa y la proyecta a dos clases (paráfrasis / no paráfrasis) mediante una capa densa con dropout de 0,3.

El ajuste fino se realizó sobre MRPC del conjunto GLUE, con 5 épocas, AdamW con learning rate 5e-05, weight decay 0,01, 10 % de warm-up y decaimiento lineal, batch size 32 y semilla 101. La longitud máxima de secuencia fue de 128 tokens. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de MRPC, ni si se aplicaron técnicas de RLHF/DPO (no procede en un clasificador de este tipo). No se declaran innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación binaria de pares de frases: determina si dos oraciones son paráfrasis (equivalentes semánticamente) o no.
- Detección de similitud semántica a nivel de oración en inglés, limitada a pares de frases de hasta 128 tokens combinados.
- Salida de logits y probabilidades por clase mediante la cabeza de `BertForSequenceClassification`.
- No soporta generación de texto, razonamiento multi-paso, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para uso agéntico ni multi-step reasoning.
- Capacidades multilingües: no disponibles; el modelo base es `bert-base-uncased` (inglés, sin distinción de mayúsculas).
- No dispone de modo de razonamiento (thinking mode), audio ni otras capacidades especiales.

## Casos de uso

- Deduplicación de pares de preguntas frecuentes (FAQ): dado un par de preguntas candidatas, el clasificador indica si son equivalentes semánticamente, lo que permite fusionar entradas duplicadas en una base de conocimiento. Es adecuado por su bajo coste computacional y su entrenamiento específico en MRPC.
- Verificación de reescrituras en pipelines de generación: comprobar si una paráfrasis generada por otro modelo conserva el significado de la frase original antes de publicarla. El modelo actúa como filtro binario de fidelidad semántica.
- Detección de plagio a nivel de frase: comparar oraciones de dos documentos para señalar posibles reformulaciones. La ventana de 128 tokens cubre frases individuales, que es el caso de uso natural de MRPC.
- Enrutamiento de consultas en atención al cliente: decidir si una consulta entrante coincide con una intención ya catalogada, redirigiendo al flujo adecuado sin necesidad de un modelo generativo.
- Evaluación de sistemas de traducción o resumen: medir si una salida reformulada mantiene el significado de la referencia mediante clasificación de pares, como métrica complementaria a BLEU o ROUGE.
- Filtrado de datos sintéticos: en la construcción de datasets, descartar pares de ejemplos que sean paráfrasis redundantes para reducir duplicidad en el corpus de entrenamiento.
- Componente educativo o de referencia: servir como ejemplo reproducible de ajuste fino de BERT sobre GLUE en cursos y prácticas, dado que la model card documenta hiperparámetros completos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exactitud de validación (408 pares) | 88,73 % |
| Exactitud de test (1.725 pares) | 85,16 % |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni otros benchmarks generales. Los únicos datos disponibles son las exactitudes sobre MRPC indicadas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (109,5 M parámetros × 4 bytes), más activaciones y overhead; en la práctica, menos de 1 GB para lotes pequeños.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos; en la práctica, menos de 1 GB con overhead.
- Cabe holgadamente en cualquier GPU de consumo: GTX 1060 6 GB, RTX 3060, RTX 4090, etc. También puede ejecutarse en CPU para volúmenes moderados.
- GPU recomendadas para producción de alto throughput: T4, A10G, L4 o A100 si se procesan lotes grandes; para un clasificador de este tamaño, la GPU no suele ser el cuello de botella.
- Opciones de despliegue: Hugging Face `transformers` (PyTorch), `text-classification` pipeline, ONNX Runtime, TorchScript, y servidores de inferencia como TGI o vLLM (aunque vLLM está orientado a generación; para clasificación conviene `transformers` o ONNX). No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, en GPU moderna se espera un throughput de miles de pares por segundo con lotes grandes, pero es una estimación, no un dato publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yusuf2156/bert-base-uncased-mrpc | 109,5 M | 128 tokens | Clasificación de paráfrasis (MRPC) | apache-2.0 | Hugging Face, 0 descargas |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base (MLM), ajustable | apache-2.0 | Hugging Face, ampliamente usado |
| textattack/bert-base-uncased-MRPC | 110 M | 512 tokens | Clasificación de paráfrasis (MRPC) | apache-2.0 | Hugging Face, referencia habitual en GLUE |
| roberta-base (ajustado a MRPC) | 125 M | 512 tokens | Clasificación de paráfrasis (MRPC) | MIT | Hugging Face, múltiples variantes |

La comparativa se basa en características conocidas de los modelos citados; no se dispone de resultados de benchmarks de `yusuf2156/bert-base-uncased-mrpc` frente a estas alternativas más allá de las exactitudes propias sobre MRPC. La diferencia principal frente a `textattack/bert-base-uncased-MRPC` es la longitud máxima de secuencia (128 frente a 512) y el origen académico del ajuste.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de `bert-base-uncased`, hereda los sesgos presentes en los corpus web con los que se preentrenó el modelo base; la model card no documenta análisis de sesgo.
- Riesgo de alucinación: no aplica en sentido generativo, pero el clasificador puede producir falsos positivos y falsos negativos en pares de frases ambiguos o con negaciones.
- Limitación de contexto: la longitud máxima de secuencia es de 128 tokens, insuficiente para párrafos largos; los pares que la excedan se truncarán y perderán información.
- Limitación de idioma: el modelo base es inglés sin distinción de mayúsculas; no se declara soporte para otros idiomas y su uso en castellano u otras lenguas no está validado.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificación, pero conviene conservar el aviso de licencia y atribución.
- Caveat para producción: con 0 descargas y 0 likes, el modelo no tiene validación comunitaria; para producción conviene preferir variantes contrastadas como `textattack/bert-base-uncased-MRPC` o reentrenar y evaluar sobre datos propios.
- El ajuste se realizó en un contexto académico con hiperparámetros documentados, pero sin validación cruzada ni análisis de robustez frente a dominios distintos de MRPC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusuf2156/bert-base-uncased-mrpc
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE (MRPC): https://huggingface.co/datasets/nyu-mll/glue
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Referencia de ajuste a MRPC (textattack): https://huggingface.co/textattack/bert-base-uncased-MRPC
