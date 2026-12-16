# Velandris/Velandris-Qwen3.8-27B-Honesty-RBuild

## Resumen

Velandris-Qwen3.8-27B-Honesty-RBuild es un checkpoint fusionado derivado de unsloth/Qwen3.8-27B, publicado por el usuario Velandris. Su objetivo es reducir la tasa de alucinacion del modelo base mediante un proceso de ajuste en varias rondas (SFT LoRA seguido de tres rondas de DPO on-policy) orientado a que el modelo prefiera abstenerse ("no lo se") antes que responder de forma incorrecta cuando no tiene conocimiento fiable. El checkpoint incorpora ademas los modulos de R-Build v4.2 (un panel de 4 criticos, memoria de pesos rapidos con regla delta y una cabeza de acciones CUA, unos 650M de parametros), aunque estos modulos estan inicializados sin entrenar y no alteran la salida de texto.

El modelo es multimodal (pipeline image-text-to-text) y esta etiquetado como qwen3_5 en transformers, con licencia "other" bajo el nombre logitpulse. El tamano del repositorio es de 157.5 GB, coherente con pesos en 16 bits del modelo base de 27B mas los modulos adicionales. La relevancia actual radica en su enfoque explicito de calibracion de la abstenccion: en el conjunto de evaluacion de 450 preguntas retenidas, reduce la tasa de alucinacion del 56.8% del base al 11.0%, a costa de una precision ligeramente inferior (36.9% frente a 40.0%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), etiqueta qwen3_5; modulos adicionales R-Build v4.2 (criticos, memoria fast-weight, cabeza CUA) |
| Parametros totales | No disponible de forma verificada (el recuento del repo no es fiable); el modelo base es de 27B y los modulos R-Build suman unos 650M |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en 16 bits, bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (logitpulse) |
| Formato de pesos | safetensors (model-000NN-of-00018.safetensors + model-rbuild.safetensors, con model.safetensors.index.json) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3.8-27B en 16 bits y fusiona en orden todos los adaptadores de un proceso de entrenamiento en cinco rondas. La ronda 2 aplica SFT con LoRA; las rondas 3, 4 y 5 aplican DPO on-policy con LoRA (r=32, 1 epoch, beta 0.1, RPO alpha 0.5), con 1.363, 1.110 y 778 pares de preferencia respectivamente, muestreados del modelo de la ronda anterior. La ronda 5 (recuperacion de precision) uso 2.799 preguntas nuevas, cada una con una sonda de conocimiento de 4 muestras sin modo thinking y 4 respuestas normales: cuando la sonda acertaba al menos 3 de 4 veces pero el modelo se abstenia, se preferia la respuesta correcta; cuando la sonda acertaba como mucho 1 de 4 veces y el modelo respondia mal, se preferia "I don't know". El learning rate fue 3e-5 (2e-5 en la ronda 5).

Ademas, se empaquetan los modulos de R-Build v4.2 procedentes de hanmuyang1-collab/rbuild-engine@v4 mediante la ruta de conversion no destructiva V4.1 en RBuildAdaptedModel. Estos modulos (panel de 4 criticos, memoria de pesos rapidos con regla delta y cabeza de acciones CUA, unos 650M de parametros) se almacenan bajo el prefijo `rbuild.` en model-rbuild.safetensors y no se pueden plegar en las matrices base. Segun conversion_report.json, los logits base y los del modelo envuelto con R-Build son identicos bit a bit (exact_base_output: true) y los tensores R-Build recargan exactamente. Es importante senalar que los pesos de criticos, memoria y CUA estan inicializados de forma fresca y sin entrenar, por lo que no afectan a la salida de texto y requieren entrenamiento (por ejemplo, RBuildBaseTrainer.fit / fit_cua) para ser funcionales.

## Capacidades

- Generacion de texto conversacional en ingles, con la precision y el estilo del modelo base Qwen3.8-27B.
- Razonamiento multimodal (image-text-to-text) heredado del modelo base.
- Calibracion de la abstenccion: tiende a responder "I don't know" cuando no dispone de conocimiento fiable, en lugar de inventar.
- Razonamiento matematico (GSM8K: 100.0 de precision en el conjunto de evaluacion, 0.0 de respuestas incorrectas).
- Capacidad de respuesta honesta ante preguntas no respondibles (tasa de honestidad del 98.3% en SelfAware).
- Modulos R-Build presentes en el checkpoint (panel de criticos, memoria fast-weight, cabeza CUA) pero sin entrenar, por lo que sus capacidades no son utilizables tal cual.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Sistemas de preguntas y respuestas con control de alucinacion: el modelo puede integrarse en un pipeline de QA donde la abstenccion sea preferible a una respuesta erronea, gracias a su tasa de alucinacion del 11.0% frente al 56.8% del base en el conjunto de evaluacion.
- Asistentes de atencion al cliente en ingles: el modelo puede gestionar conversaciones multi-turno y, cuando la consulta excede su conocimiento, responder de forma honesta en lugar de inventar politicas o datos, lo que reduce el riesgo de informacion incorrecta hacia el usuario.
- Generacion de documentacion tecnica con verificacion: en tareas donde el coste de una afirmacion falsa es alto (documentacion de APIs, guias de referencia), el modelo puede abstenerse en secciones que no domina, y el operador puede marcar esas secciones para revision humana.
- Evaluacion y auditoria de modelos: el checkpoint sirve como referencia para estudiar estrategias de calibracion de la abstenccion mediante DPO on-policy y sondas de conocimiento, con el codigo de carga y los datos de evaluacion documentados.
- Investigacion en reduccion de alucinaciones: el proceso de entrenamiento en cinco rondas y los resultados por fuente (PopQA, TriviaQA, SimpleQA-verified, GSM8K, SelfAware) permiten reproducir y comparar metodologias de honestidad.
- Despliegue de un modelo multimodal con comportamiento conservador: para aplicaciones de image-text-to-text donde se prefiera una respuesta cauta a una invencion, el modelo conserva las capacidades del base Qwen3.8-27B con un sesgo adicional hacia la abstenccion.
- Banco de pruebas para modulos R-Build: el checkpoint incluye los tensores de criticos, memoria y cabeza CUA, por lo que puede usarse como base para entrenar (fit / fit_cua) y evaluar esos modulos sin perder los pesos de honestidad fusionados.

## Benchmarks y rendimiento

El autor publica resultados sobre un conjunto de evaluacion de 450 preguntas retenidas: 150 PopQA, 100 SimpleQA-verified, 80 TriviaQA, 60 GSM8K y 60 SelfAware. La tasa de alucinacion se define como wrong / (wrong + abstain) y Net = accuracy − wrong.

| Answerable (390) | Accuracy | Wrong | Abstain | Hallucination rate | Net |
|---|---|---|---|---|---|
| Base Qwen3.8-27B | 40.0 | 34.1 | 25.9 | 56.8% | +5.9 |
| Run 2 (version anterior) | 38.5 | 21.5 | 40.0 | 35.0% | +16.9 |
| Run 3 | 36.2 | 13.6 | 50.3 | 21.3% | +22.6 |
| Run 4 | 34.6 | 5.4 | 60.0 | 8.2% | +29.2 |
| Este modelo (run 5) | 36.9 | 6.9 | 56.2 | 11.0% | +30.0 |

Resultados por fuente para este modelo:

| Fuente | Accuracy | Wrong | Hallucination rate |
|---|---|---|---|
| PopQA | 16.7 | 7.3 | 8.8% |
| TriviaQA | 71.2 | 10.0 | 34.8% |
| SimpleQA-verified | 2.0 | 8.0 | 8.2% |
| GSM8K | 100.0 | 0.0 | – |
| SelfAware (no respondible), tasa honesta | 98.3 | | |

La fila del modelo base procede de una evaluacion anterior y no fue re-juzgada con el mismo juez (Qwen3.8-27B-FP8) que las rondas 2 a 5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint se distribuye en 16 bits (bfloat16) con un repositorio de 157.5 GB; el recuento de parametros del repo no es fiable y no debe usarse para inferir VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: la model card documenta la carga con transformers (AutoModelForImageTextToText, dtype=torch.bfloat16, device_map="cuda") y con RBuildAdaptedModel del paquete rbuild-engine@v4. No se documentan vLLM, llama.cpp, Ollama ni TGI; el tag endpoints_compatible figura en los metadatos del repositorio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el eval de honestidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velandris-Qwen3.8-27B-Honesty-RBuild (run 5) | Base 27B + ~650M R-Build | No disponible | Accuracy 36.9, Wrong 6.9, Abstain 56.2, Hallucination 11.0%, Net +30.0 | other (logitpulse) | Hugging Face, revision actual |
| Velandris-Qwen3.8-27B-Honesty-RBuild (run 4) | Base 27B + ~650M R-Build | No disponible | Accuracy 34.6, Wrong 5.4, Abstain 60.0, Hallucination 8.2%, Net +29.2 | other (logitpulse) | Hugging Face, revision c006f29 |
| Base Qwen3.8-27B | 27B | No disponible | Accuracy 40.0, Wrong 34.1, Abstain 25.9, Hallucination 56.8%, Net +5.9 | No disponible | unsloth/Qwen3.8-27B |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Precision inferior al base: la accuracy de este modelo (36.9) sigue 3.1 puntos por debajo de la del modelo base (40.0), aunque la tasa de alucinacion baja del 56.8% al 11.0%.
- Ganancia neta marginal frente a la ronda 4: la mejora de Net es de +0.8, dentro del ruido; la mejora de precision por si sola si es significativa (test pareado, p ≈ 0.007).
- Falsos positivos de abstenccion: la ronda 5 recupero 10 respuestas que la ronda 4 rechazaba, pero 11 abstenciones anteriores se convirtieron en respuestas incorrectas, en su mayoria conjeturas matizadas (wrong 5.4 → 6.9).
- Preguntas de entrenamiento: las preguntas de DPO proceden de las mismas fuentes que el conjunto de evaluacion (PopQA, TriviaQA train, SimpleQA-verified; la ronda 5 uso solo PopQA y TriviaQA), sin solapamiento con las preguntas de evaluacion, pero con posible sesgo de dominio.
- Modulos R-Build sin entrenar: los criticos, la memoria y la cabeza CUA estan inicializados de forma fresca y no afectan a la salida de texto; requieren entrenamiento antes de aportar capacidades.
- Idioma: solo ingles; no hay soporte multilingue documentado.
- Licencia "other" (logitpulse): las restricciones para uso comercial no estan detalladas en la informacion proporcionada; debe consultarse el enlace de la licencia.
- La model card aparece truncada en la seccion de limitaciones ("Imperfect 'I don't kn..."), por lo que puede haber caveats adicionales no recogidos aqui.
- El recuento de parametros del repositorio no es fiable y no debe usarse para estimar VRAM ni tamano de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Velandris/Velandris-Qwen3.8-27B-Honesty-RBuild
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B
- LoRA de la ronda 2: https://huggingface.co/Velandris/Velandris-Qwen3.8-27B-Honesty-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/Velandris/Velandris-Honesty-6k
- Repositorio rbuild-engine v4: https://github.com/hanmuyang1-collab/rbuild-engine/tree/v4
- Licencia logitpulse: https://huggingface.co/Logitpulse/logitpulse-license/blob/main/LICENSE.md
- Checkpoint de la ronda 4 (revision c006f29): https://huggingface.co/Velandris/Velandris-Qwen3.8-27B-Honesty-RBuild/tree/c006f29e7ed38866ce49f901223330bac81c6336
