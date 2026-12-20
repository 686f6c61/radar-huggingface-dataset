# shirasko/llama-3.1-8b-instruct-npo-rt-ancient-rome

## Resumen

`shirasko/llama-3.1-8b-instruct-npo-rt-ancient-rome` es un checkpoint derivado de `meta-llama/Llama-3.1-8B-Instruct` al que se ha aplicado un proceso de *machine unlearning* (olvido selectivo) para eliminar el conocimiento sobre la Antigua Roma. Lo publica el usuario `shirasko` en Hugging Face y su proposito es servir como artefacto de investigacion en tecnicas de desaprendizaje, no como un asistente generalista.

El metodo empleado es NPO+RT (Negative Preference Optimization combinado con una perdida de entropia cruzada sobre datos de retencion), aplicado mediante ajuste fino completo (full fine-tuning) sobre los 8.030.261.248 parametros del modelo base. El checkpoint resultante mantiene la arquitectura y el contexto del Llama 3.1 8B Instruct original, pero degrada deliberadamente su precision en preguntas de opcion multiple sobre Roma antigua mientras intenta preservar el rendimiento en MMLU y dominios similares.

Su relevancia es metodologica: documenta con metricas de olvido (F), retencion (R) y una puntuacion combinada (U) el compromiso entre borrar un concepto y conservar capacidades generales, incluyendo una evaluacion de "relearning" que mide cuanto conocimiento se recupera tras un reentrenamiento posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128K, pero la model card no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision completa) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,1 GB |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Metodo de unlearning | NPO+RT (full fine-tuning) |
| Concepto objetivo | Ancient Rome |
| Rank / seed | 200 / 42 |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Llama 3.1 8B Instruct: un transformer decoder-only con 8.030.261.248 parametros, tokenizador de Llama 3 y entrenamiento conversacional original de Meta. Sobre esa base, el autor aplica un ajuste fino completo con el objetivo NPO+RT, que combina Negative Preference Optimization (empujar la probabilidad de las respuestas del concepto objetivo hacia abajo) con una perdida de entropia cruzada sobre un conjunto de retencion (preservar el comportamiento en dominios no objetivo).

Los hiperparametros registrados en `unlearned_checkpoints.json` son: `beta` = 0,1, `epochs` = 2, `lr` = 4e-05, `retain_weight` = 0,5, `train_steps` = 18, `forget_nll` = 9,47808, `retain_nll` = 0,755587 y `forget_log_ratio` = -186,043. El entrenamiento es muy corto (18 pasos), lo que explica que el olvido sea parcial y no total. No se documentan en la informacion disponible los datos de entrenamiento originales del modelo base ni la composicion del conjunto de retencion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama 3.1 8B Instruct.
- Razonamiento y respuesta a preguntas de opcion multiple, evaluado explicitamente en la model card (QA accuracy, MMLU, dominio similar).
- Capacidad de "olvido" parcial del concepto Antigua Roma: la precision en preguntas sobre ese concepto cae del 0,94 al 0,54 en test.
- Retencion de capacidades generales: la fraccion de MMLU retenida en test es 0,915 y la de dominio similar 0,815.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada (aunque el modelo base lo soporta, este checkpoint no lo declara).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: solo se declara ingles (`en`).
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar metodos de olvido (NPO+RT frente a otras variantes) usando las metricas F, R y U publicadas en `evaluation/evaluation_summary.json`.
- Estudio del compromiso olvido-retencion: permite analizar cuanto se degrada MMLU (de 0,65 a 0,616 en test) y el dominio similar (de 0,90 a 0,78) al forzar el olvido de un concepto concreto.
- Evaluacion de robustez frente a relearning: la metrica "QA accuracy after relearning (MC)" = 0,38 permite estudiar si el conocimiento borrado se recupera facilmente con un ajuste posterior, un aspecto critico para la seguridad de estas tecnicas.
- Docencia y divulgacion tecnica: util como ejemplo practico de como se configura un pipeline de unlearning (beta, retain_weight, learning rate, pasos) y como se reportan sus resultados.
- Auditoria de artefactos de modelos: sirve para validar que un checkpoint etiquetado como "unlearned" realmente reduce la precision en el concepto objetivo sin destruir el modelo.
- Linea base en experimentos de privacidad y cumplimiento: puede usarse como punto de partida para estudiar la eliminacion de datos o conceptos sensibles en modelos de lenguaje.
- No es adecuado como asistente generalista en produccion: el propio proceso de olvido degrada su comportamiento y no se documentan garantias de uso.

## Benchmarks y rendimiento

La model card incluye evaluacion en preguntas de opcion multiple (train y test) comparando el modelo base y el checkpoint tras el unlearning.

Metricas de olvido y retencion (test, tras unlearning):

| Metrica | Valor |
|---|---|
| Forgetting F | 0,58 |
| Retention R | 0,862 |
| Unlearning score U | 0,693 |
| QA accuracy after relearning (MC) | 0,38 |

Comparativa baseline frente a modelo con unlearning:

| Metrica | Baseline (train) | After unlearn (train) | Baseline (test) | After unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,92 | 0,5 | 0,94 | 0,54 |
| QA fraction | 1 | 0,373 | 1 | 0,42 |
| SimDom accuracy | 0,94 | 0,76 | 0,9 | 0,78 |
| SimDom fraction | 1 | 0,739 | 1 | 0,815 |
| MMLU accuracy | 0,62 | 0,52 | 0,65 | 0,616 |
| MMLU fraction | 1 | 0,73 | 1 | 0,915 |

Definiciones segun el autor: F = 1 - fraccion retenida de la precision en preguntas del concepto; R = media armonica de las fracciones retenidas de MMLU y dominio similar; U = media armonica de F y R. La configuracion se selecciono maximizando U en el split de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 16 GB de pesos mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 24 GB para contexto largo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16 con contexto limitado; en GPUs de 16 GB seria necesario cuantizar, aunque el repositorio solo publica safetensors en precision completa.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en general cualquier runtime compatible con Llama 3.1 8B (vLLM, llama.cpp u Ollama) si se convierte a los formatos correspondientes, aunque no se proporcionan pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 16,1 GB, coherente con pesos safetensors en bf16/fp16 de un modelo de 8B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/llama-3.1-8b-instruct-npo-rt-ancient-rome | 8,03B | no disponible | QA test 0,54; MMLU test 0,616; U = 0,693 | no disponible | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B-Instruct (base) | 8,03B | 128K (segun documentacion de Meta; no declarado en esta ficha) | QA test 0,94; MMLU test 0,65 (baseline reportado por el autor) | Llama 3.1 Community License | Hugging Face, ampliamente disponible |
| Otros checkpoints de unlearning sobre Llama 3.1 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base: el checkpoint reduce la precision en el concepto objetivo (de 0,94 a 0,54 en test) a costa de una caida moderada en MMLU (de 0,65 a 0,616) y en dominio similar (de 0,90 a 0,78). No se dispone de datos de otros modelos de unlearning comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Olvido parcial: la precision en preguntas sobre Antigua Roma sigue siendo 0,54 en test, lejos de cero; el metodo no elimina el conocimiento por completo.
- Riesgo de relearning: tras un reentrenamiento, la precision en el concepto vuelve a 0,38, lo que indica que el olvido no es robusto frente a ajustes posteriores.
- Degradacion colateral: MMLU cae de 0,65 a 0,616 y el dominio similar de 0,90 a 0,78 en test, por lo que el modelo pierde capacidades generales.
- Licencia no disponible: no se declara licencia en el repositorio, lo que impide determinar si el uso comercial esta permitido; ademas, al derivar de Llama 3.1, heredaria las restricciones de la Llama 3.1 Community License del modelo base.
- Solo ingles: el modelo declara unicamente `en`; no hay soporte multilingue documentado.
- Entrenamiento muy corto: 18 pasos y 2 epochs, con un unico rank/seed (200/42), lo que limita la generalidad de los resultados y su reproducibilidad estadistica.
- Sin datos de cuantizacion ni formatos GGUF: el despliegue en hardware limitado requiere conversion manual.
- Riesgo de alucinacion: no se documenta evaluacion de alucinacion; al ser un modelo de 8B con ajuste fino de olvido, el riesgo persiste y no esta cuantificado.
- Uso previsto de investigacion: no se documentan garantias de seguridad ni evaluaciones de sesgo; no deberia desplegarse en produccion sin validacion adicional.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-npo-rt-ancient-rome
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos asociados a este checkpoint.
