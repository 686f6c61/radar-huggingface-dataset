# TDV/PhoBERT-base-v2-hospital-nlu-vi

## Resumen

PhoBERT-base-v2-hospital-nlu-vi es un modelo de clasificación de intenciones (intent detection) para un asistente de voz desplegado en un entorno hospitalario vietnamita, concretamente para el proyecto Robo-helper-in-Hospital. Lo desarrolla el usuario TDV como fine-tuning del modelo base `vinai/phobert-base-v2`, un transformer encoder basado en RoBERTa preentrenado específicamente para vietnamita. El modelo resuelve el problema de mapear transcripciones de voz (incluidas transcripciones ruidosas procedentes de ASR) a una de 20 intenciones posibles dentro del dominio hospitalario, con una clase adicional de rechazo (`unknown`) calibrada mediante umbral de confianza.

La relevancia del modelo radica en su robustez frente a ruido: no solo se evalúa sobre transcripciones limpias, sino también sobre salidas reales de un sistema ASR (PhoASR-whisper-small-hospital-vi con LoRA v2) en condiciones de ruido babble a distintos niveles de SNR y distancia al micrófono. Con 135 millones de parámetros y un contexto de 256 tokens (PhoBERT-base-v2), es un modelo compacto pensado para inferencia en el propio robot o en un servicio de baja latencia, no para generación de texto general.

El modelo se publica como un artefacto cerrado de un pipeline concreto: incluye `label_map.json` (20 clases) y `threshold.json` (umbral calibrado de 0,35) y está diseñado para ser "drop-in compatible" con el módulo `sim_vision/python/nlu/phobert_intent.py`. No es un modelo de propósito general ni un chat model.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa / PhoBERT-base-v2), clasificación de secuencias |
| Parametros totales | 135.013.652 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (heredada de PhoBERT-base-v2; en el ejemplo de uso se trunca a 64) |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | text-classification (intent detection, 20 clases + rechazo `unknown`) |
| Modelo base | vinai/phobert-base-v2 |
| Dataset de entrenamiento | notworLe/robo-helper-hospital-vi-asr |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificación sobre `vinai/phobert-base-v2`, un encoder tipo RoBERTa entrenado con 135M de parámetros para vietnamita. La cabeza de clasificación produce logits sobre 20 intenciones; la decisión final aplica un umbral de confianza calibrado (0,35) por debajo del cual la predicción se reetiqueta como `unknown`, lo que permite rechazar consultas fuera de dominio (OOD).

El entrenamiento parte de un pool híbrido de 1.504 muestras y 20 clases que combina: plantillas `seed.csv` filtradas por similitud Levenshtein ≥ 0,90, slots de `hospital_map.json`, consultas sintéticas `unknown` OOD y el Gold Train (946 clips con ground-truth limpio más transcripciones ASR LoRA v2 en condiciones `clean_1m` y `babble_10dB_2m`). El preprocesado usa segmentación de palabras con `underthesea` en Python puro (sin dependencia de Java). El mejor trial de Optuna (#9) empleó `lr=5,18e-5`, `batch_size=16`, `weight_decay=1,23e-4`, `warmup_ratio=0,0827`, `label_smoothing=0,0569`, CrossEntropy ponderada por clase (pesos entre 0,22 y 3,27), scheduler coseno y umbral de confianza 0,35 calibrado sobre validación compuesta más OOD (Macro-F1 95,22%). No se documenta uso de RLHF ni DPO, algo esperable en un encoder de clasificación.

## Capacidades

- Clasificación de intenciones en vietnamita sobre 20 clases del dominio hospitalario (asistente de voz de robot).
- Detección de consultas fuera de dominio mediante umbral de confianza calibrado (`unknown`).
- Robustez frente a ruido: entrenado y evaluado con transcripciones ASR reales en condiciones `clean_1m`, `babble_10dB_2m` y `babble_20dB_1m`.
- Generalización a hablantes no vistos: validación cruzada agrupada por hablante (18 hablantes no vistos, 1.201 clips).
- Integración con pipeline ASR: pensado para consumir salidas de `TDV/PhoASR-whisper-small-hospital-vi`.
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto libre: es exclusivamente un clasificador.
- Capacidad multilingüe limitada al vietnamita.

## Casos de uso

- Control por voz de un robot hospitalario: el modelo recibe la transcripción segmentada del ASR y devuelve la intención (p. ej., consultar ubicación de un departamento, solicitar un objeto), permitiendo al robot ejecutar la acción correspondiente sin intervención humana.
- Enrutado de peticiones en un asistente de voz sanitario: con 20 clases y rechazo `unknown`, sirve para derivar consultas a módulos especializados (información, navegación, logística) y descartar peticiones fuera de alcance.
- Despliegue en el propio robot con recursos limitados: sus 135M de parámetros y contexto de 256 tokens permiten inferencia en CPU o GPU de gama baja con latencia baja, algo crítico en robótica móvil.
- Filtro de seguridad en entornos ruidosos: el umbral calibrado de 0,35 y el entrenamiento con ruido babble permiten rechazar entradas degradadas en lugar de responder erróneamente, reduciendo acciones no deseadas del robot.
- Benchmark interno de robustez ASR-NLU: sirve como referencia para comparar nuevas versiones del ASR o del clasificador bajo condiciones controladas de WER y SNR.
- Base para transferencia a otros dominios hospitalarios: al ser un fine-tuning de PhoBERT-base-v2, puede reentrenarse con un nuevo `label_map` y dataset manteniendo el pipeline de segmentación y calibración de umbral.
- Evaluación de calidad de transcripción en producción: monitorizando la confianza de salida del clasificador se puede detectar degradación del ASR (caída de confianza correlacionada con mayor WER).

## Benchmarks y rendimiento

Evaluación sobre held-out gold test (N = 265, 5 hablantes no vistos), precisión (accuracy) del clasificador:

| Entrada | Rule-Based (G14) | G19 PhoBERT (sin segmentar) | TF-IDF + LogReg | PhoBERT NLU v2 | Macro-F1 (19) |
|---|---|---|---|---|---|
| `gt_clean` (WER 0 %) | 93,58 % | 94,34 % | 96,98 % | **99,25 %** | **99,35 %** |
| `asr_clean_1m` (WER 1,87 %) | 93,21 % | 94,72 % | 96,60 % | **98,87 %** | **98,91 %** |
| `asr_babble_20dB_1m` (WER 2,28 %) | 92,83 % | 93,96 % | 96,23 % | **98,49 %** | **98,42 %** |
| `asr_babble_10dB_2m` (WER 11,05 %) | 85,66 % | 89,06 % | 92,83 % | **93,21 %** | **93,24 %** |
| `asr_babble_5dB_3m` (WER 86,85 %) | 34,34 % | 34,34 % | 35,47 % | **36,23 %** | **35,53 %** |

Validación cruzada 5-fold agrupada por hablante (18 hablantes no vistos, 1.201 clips):

| Fold | Clips val (hablantes) | Clean v2 ASR Acc / F1 | Babble 10 dB / 2 m Acc / F1 |
|---|---|---|---|
| Fold 1 | 240 (3) | 100,00 % / 100,00 % | 90,00 % / 89,71 % |
| Fold 2 | 231 (4) | 98,70 % / 99,08 % | 93,51 % / 91,48 % |
| Fold 3 | 230 (3) | 99,57 % / 99,70 % | 93,91 % / 95,36 % |
| Fold 4 | 254 (4) | 99,61 % / 99,86 % | 98,03 % / 98,50 % |
| Fold 5 | 246 (4) | 98,78 % / 98,26 % | 94,72 % / 93,99 % |
| Media ± desv. | 1.201 (18) | 99,33 % ± 0,51 % Acc (99,38 % F1) | 94,03 % ± 2,57 % Acc (93,81 % F1) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5–0,6 GB en fp32 (135M parámetros), en torno a 0,3 GB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para baja latencia en robot, una RTX 4090, RTX 3060 o incluso una Jetson Orin son suficientes. En servidor, A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con ≥ 2 GB de VRAM (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: `transformers` (PyTorch) es la vía documentada; también es viable exportar a ONNX Runtime o TorchScript para inferencia en el robot. No se publican pesos GGUF, por lo que llama.cpp/Ollama no están soportados de serie.
- Latencia y throughput: no se publican cifras. Con 256 tokens de contexto y 135M de parámetros, la latencia esperada en CPU es de decenas de milisegundos por muestra; en GPU, de pocos milisegundos. No disponible como dato oficial.
- Dependencia adicional: `underthesea` para segmentación de palabras en vietnamita antes de tokenizar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhoBERT-base-v2-hospital-nlu-vi | 135M | 256 | Clasificación de intenciones (20 clases, dominio hospitalario) | no disponible | Hugging Face |
| vinai/phobert-base-v2 | 135M | 256 | Encoder base vietnamita (preentrenamiento) | MIT (según model card del original) | Hugging Face |
| TF-IDF + LogReg (baseline del propio autor) | no aplica | no aplica | Clasificación de intenciones | no disponible | Baseline interno, no publicado como modelo |
| Reglas G14 / G19 PhoBERT (baselines del autor) | no aplica / 135M | no aplica / 256 | Clasificación de intenciones | no disponible | Baselines internos |

No se dispone de comparación con otros modelos públicos de NLU hospitalario en vietnamita en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo 20 intenciones hospitalarias; fuera de ese conjunto la salida es `unknown` o errónea.
- Degradación severa con ruido extremo: a WER 86,85 % (babble 5 dB / 3 m) la precisión cae al 36,23 %, prácticamente al nivel de los baselines. No es apto para entornos con SNR muy baja.
- Solo vietnamita: no soporta otros idiomas.
- Contexto de 256 tokens: insuficiente para diálogos largos; el ejemplo de uso trunca a 64 tokens.
- Licencia no disponible: no se puede confirmar el uso comercial; es un riesgo legal relevante para producción.
- Riesgo de alucinación de clase: al ser un clasificador, siempre devuelve una distribución sobre las 20 clases; el umbral de 0,35 mitiga pero no elimina las predicciones erróneas con alta confianza.
- Sesgos: el dataset de entrenamiento es pequeño (1.504 muestras) y proviene de una única institución y de plantillas sintéticas; puede no generalizar a otros hospitales, acentos o vocabulario clínico distinto.
- Dependencia de `underthesea`: la segmentación de palabras debe replicarse exactamente en producción; un fallo o cambio de versión puede alterar las predicciones.
- Sin benchmarks públicos independientes: todas las métricas provienen de la model card del autor y del propio conjunto de test; no hay validación externa.
- No es un modelo generativo: no debe usarse para responder preguntas ni para tareas de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TDV/PhoBERT-base-v2-hospital-nlu-vi
- Modelo base: https://huggingface.co/vinai/phobert-base-v2
- ASR asociado: https://huggingface.co/TDV/PhoASR-whisper-small-hospital-vi
- Dataset de entrenamiento: https://huggingface.co/datasets/notworLe/robo-helper-hospital-vi-asr
- Librería de segmentación: https://github.com/undertheseanlp/underthesea
- Librería Optuna (HPO): https://github.com/optuna/optuna
