# TheArbite/xlmr-large-v2-hate-speech-sv

## Resumen

XLM-RoBERTa Large v2 (comparador de toxicidad para El Salvador) es un clasificador de texto de cuatro clases ajustado a partir de `FacebookAI/xlm-roberta-large` por el equipo TheArbite (Universidad de El Salvador, curso de Especialización en Machine Learning). Resuelve la detección de toxicidad en español salvadoreño, distinguiendo entre No Tóxico, Lenguaje Ofensivo, Discurso de Odio y Amenazas/Violencia. Es relevante porque aborda una variante dialectal del español poco cubierta por los clasificadores de toxicidad genéricos y publica un protocolo de evaluación con intervalos de confianza Bootstrap.

El modelo tiene 559.894.532 parámetros y se distribuye en formato safetensors (repo de 2,3 GB). Se entrenó con truncamiento a 128 tokens sobre 20.028 registros de entrenamiento y se evaluó sobre 1.975 registros de test, obteniendo un F1-macro de 0,6826 (IC 95 %: [0,6415, 0,7208]) y una accuracy de 0,8359. Está pensado como comparador experimental dentro de una línea de investigación, no como sistema de moderación en producción.

La model card advierte explícitamente de que no debe confundirse con el modelo oficial de la línea HatEval del mismo autor, entrenado con datos adicionales y posprocesamiento por costes, que reporta cifras distintas (F1-macro 0,7351 y FPR 0,1193). La licencia es MIT, sujeta a las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con cabeza de clasificación de secuencias |
| Parametros totales | 559.894.532 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en el tokenizador (`model_max_length`); `max_position_embeddings` 514; entrenamiento con truncamiento a 128 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | es (español salvadoreño, según la model card); metadatos de idioma no disponibles |
| Licencia | MIT, sujeta a las condiciones de `xlm-roberta-large` y a los términos de uso de los datos de investigación |
| Formato de pesos | safetensors (`model.safetensors`), config.json, tokenizador de transformers |

## Arquitectura y entrenamiento

Es un `XLMRobertaForSequenceClassification` estándar construido sobre el encoder XLM-RoBERTa large, con una cabeza lineal de cuatro salidas (`LABEL_0` a `LABEL_3`). El ajuste fino se realizó sobre `train.csv` (20.028 registros) con validación en `val_hilos.csv` (2.314 registros) y evaluación directa sobre `test_hilos.csv` (1.975 registros). Los hiperparámetros documentados son: learning rate 1,5e-5, weight decay 0,01, 3 épocas (3.756 pasos), batch size por dispositivo 4 con acumulación de gradiente 4 (efectivo 16), batch de evaluación 8, fp16 y gradient checkpointing activados. La selección del mejor checkpoint se hizo por `f1_macro` con `load_best_model_at_end=True`.

El entrenamiento usa pesos de clase calculados dinámicamente con `compute_class_weight('balanced', ...)` dentro de un `WeightedTrainer` con `CrossEntropyLoss` ponderada, aunque los valores numéricos exactos de esta corrida no quedaron impresos en el log. La semilla no se fijó explícitamente en `TrainingArguments` (solo `np.random.seed(42)` para los intervalos Bootstrap de evaluación), lo que limita la reproducibilidad exacta. La model card documenta integridad mediante commit verificado (`d143acb60d7cffe629357ab27d4e0e2e737791d7`) y hashes SHA-256 de `model.safetensors` y `config.json`. No se documentan fases de RLHF ni DPO; es un ajuste supervisado clásico.

## Capacidades

- Clasificación de texto multietiqueta cerrada en cuatro categorías: No Tóxico (0), Lenguaje Ofensivo (1), Discurso de Odio (2) y Amenazas/Violencia (3).
- Detección de toxicidad orientada a español salvadoreño, incluyendo jerga y variantes dialectales.
- Salida de logits por clase vía `pipeline("text-classification")` de transformers, con probabilidades interpretables.
- Procesamiento de secuencias de hasta 512 tokens en el tokenizador, aunque el modelo se entrenó con truncamiento a 128 tokens.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento (etiquetas think).
- No tiene capacidades de visión, audio ni generación de texto libre: es exclusivamente un clasificador.
- Capacidad multilingüe heredada del encoder XLM-RoBERTa, aunque el ajuste fino se realizó solo sobre datos en español salvadoreño y no se evalúa su transferencia a otros idiomas.

## Casos de uso

- Investigación académica sobre discurso de odio en redes sociales salvadoreñas: el modelo sirve como comparador reproducible dentro de la línea XLM-RoBERTa del proyecto de la Universidad de El Salvador, con métricas e intervalos de confianza documentados.
- Anotación asistida de corpus: preetiquetar grandes volúmenes de comentarios en español salvadoreño para que anotadores humanos revisen y corrijan, aprovechando su accuracy de 0,8359 sobre el conjunto de test.
- Triaje de moderación con revisión humana obligatoria: priorizar colas de revisión marcando mensajes como posibles amenazas o discurso de odio, dado el recall de 0,8254 en la clase de Amenazas/Violencia.
- Análisis de tendencias de toxicidad: clasificar lotes históricos de comentarios para medir la evolución temporal de las cuatro categorías en una comunidad o plataforma concreta.
- Filtrado previo en pipelines de investigación: descartar contenido claramente no tóxico (precisión 0,9566 en la clase 0) antes de análisis más costosos, reduciendo el volumen a revisar.
- Comparación de arquitecturas y estrategias de ajuste: usar el modelo como baseline frente a otros encoders (mDeBERTa, BETO) en experimentos controlados sobre el mismo split de datos.
- Estudio de sesgos dialectales: analizar cómo se comporta un encoder multilingüe grande frente a variantes del español poco representadas en los corpus de toxicidad habituales.

## Benchmarks y rendimiento

Evaluación registrada en el script sobre `test_hilos.csv` (n = 1.975):

| Metrica | Valor |
|---|---|
| Accuracy | 0,8359 |
| F1-Macro | 0,6826 (IC 95 % Bootstrap, 1.000 iteraciones: [0,6415, 0,7208]) |

Desglose por clase:

| Clase | Precision | Recall | F1-Score | Soporte |
|---|---|---|---|---|
| 0 (No Tóxico) | 0,9566 | 0,8271 | 0,8872 | 1.307 |
| 1 (Lenguaje Ofensivo) | 0,7105 | 0,8833 | 0,7875 | 514 |
| 2 (Discurso de Odio) | 0,2727 | 0,4286 | 0,3333 | 28 |
| 3 (Amenazas/Violencia) | 0,6420 | 0,8254 | 0,7222 | 126 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. La model card menciona, a título comparativo, que el modelo oficial de la línea HatEval del mismo autor reporta F1-macro 0,7351 y FPR 0,1193 bajo contrato común de verificación, pero no se ofrecen resultados de ese modelo en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2 GB para los pesos (560 M de parámetros) más overhead de activaciones y tokenizador; en la práctica, alrededor de 2-3 GB con batch pequeño.
- VRAM estimada en fp32: aproximadamente 2,3 GB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o L4 para throughput alto en lote; RTX 4090, RTX 3090, RTX 3060 (12 GB) y superiores para desarrollo.
- Cabe holgadamente en GPU de consumo: GTX 1660 (6 GB), RTX 3050 (8 GB), RTX 4060 (8 GB) y similares.
- Opciones de despliegue: transformers (`pipeline("text-classification")`), Text Generation Inference (TGI) para clasificación, vLLM con soporte de clasificación, ONNX Runtime y TorchScript para optimización. llama.cpp y Ollama no son opciones nativas para este formato, aunque existen conversiones GGUF de encoders para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un encoder de 560 M con secuencias de 128 tokens, en una RTX 4090 se espera un throughput del orden de miles de secuencias por segundo con batching, pero no se ha medido en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1-macro en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheArbite/xlmr-large-v2-hate-speech-sv | 559,9 M | 512 (entrenado a 128) | 0,6826 | MIT | Hugging Face |
| TheArbite/xlmr-large-hateval-hate-speech-sv | no disponible en la información | no disponible | 0,7351 (verificación oficial HatEval) | no disponible | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 | no disponible | Apache 2.0 | Hugging Face |
| mDeBERTa-v3-base | ~86 M (base) | 512 | no disponible | MIT | Hugging Face |

La comparación con BETO y mDeBERTa es estructural (tamaño, contexto, licencia); no se dispone de resultados de esos modelos sobre el mismo `test_hilos.csv`, por lo que no se puede afirmar superioridad o inferioridad en esta tarea. El modelo oficial de la línea HatEval del mismo autor obtiene un F1-macro superior (0,7351 frente a 0,6826), pero se entrenó con datos adicionales y posprocesamiento por costes, por lo que no es una comparación limpia de arquitectura.

## Limitaciones y advertencias

- Rendimiento muy bajo en la clase Discurso de Odio (F1 0,3333, precisión 0,2727) por el escaso soporte en test (28 ejemplos); no es fiable para detectar esa categoría de forma autónoma.
- Sensibilidad al truncamiento: el modelo se entrenó con `max_length=128`, por lo que textos más largos pierden información aunque el tokenizador admita 512 tokens.
- Ambigüedad de jerga e ironía documentada por el autor; el español salvadoreño presenta variación léxica que puede degradar el rendimiento fuera del dominio de entrenamiento.
- Trazabilidad parcial: los valores numéricos de los pesos de clase y la semilla por defecto del `Trainer` no quedaron registrados, lo que dificulta la reproducción exacta del ajuste.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación; el autor excluye explícitamente el uso para moderación o sanción automática, vigilancia o perfilado de personas y uso como prueba legal.
- Licencia MIT sujeta a las condiciones del modelo base `xlm-roberta-large` y a los términos de uso de los datos de investigación; los textos de origen no se distribuyen con los pesos.
- El modelo no debe confundirse con el modelo oficial de HatEval del mismo autor; las cifras no son intercambiables.
- No se documentan evaluaciones de sesgo por género, origen o ideología; cualquier despliegue en producción requeriría auditoría adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheArbite/xlmr-large-v2-hate-speech-sv
- Modelo oficial de la línea HatEval del mismo autor: https://huggingface.co/TheArbite/xlmr-large-hateval-hate-speech-sv
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Paper de XLM-RoBERTa: https://arxiv.org/abs/1911.02116
- Repositorio de transformers: https://github.com/huggingface/transformers
