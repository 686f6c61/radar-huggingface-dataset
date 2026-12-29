# shash42/effectpred-qwen4-35b-a3b-step600

## Resumen
effectpred-qwen4-35b-a3b-step600 es un ajuste fino de Qwen/Qwen4-35B-A3B orientado a forecasting calibrado (prediccion probabilistica de eventos) y asistencia a la decision. Lo publica el usuario shash42 y procede del paso 600 de un entrenamiento con aprendizaje por refuerzo descrito en el paper "Decision Assistants" (Goel et al., 2026).

El modelo hereda la arquitectura Qwen4 MoE del modelo base, con 55.964.637.075 parametros totales en BF16 (los parametros activos del MoE no se detallan en la informacion disponible, aunque el sufijo A3B del modelo base sugiere del orden de 3.000 millones activos). Se ha entrenado sobre un dataset propio de noticias, Reddit y ciencia, lo que apunta a un uso en escenarios de prediccion con incertidumbre cuantificada y en flujos de soporte a decisiones en lugar de generacion generica de texto.

El checkpoint es relevante porque combina un modelo MoE grande con entrenamiento por RL especificamente disenado para calibracion, un caso pragmatico para sistemas que necesitan probabilidades fiables en lugar de respuestas deterministas, y se distribuye con licencia Apache 2.0, lo que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer con mezcla de expertos, segun tag qwen4_moe) |
| Parametros totales | 55.964.637.075 (aprox. 56 B) |
| Parametros activos | no disponible (el modelo base se denomina A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo publicado en BF16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la metadata del Hub no lista idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE de la familia Qwen4, y se ha ajustado con un pipeline de aprendizaje por refuerzo (tag reinforcement-learning) centrado en forecasting calibrado. El checkpoint publicado corresponde al paso 600 de RL, segun la model card, e incluye los embeddings n-grama congelados del modelo original, mientras que omite el modulo borrador opcional de multi-token prediction (MTP).

El entrenamiento se realizo sobre el dataset shash42/decision-assistants, compuesto por datos de News, Reddit y Science. La model card indica que la evaluacion se llevo a cabo solo con texto y usando vLLM 0.34. No se dispone de informacion sobre numero total de tokens, composicion detallada del dataset ni tecnicas de preferencia (DPO, RLHF clasico, RL verificable) mas alla de la etiqueta reinforcement-learning y la referencia al paper Decision Assistants (arXiv:2612.37771).

## Capacidades
- Generacion de texto en el pipeline text-generation.
- Forecasting calibrado: prediccion probabilistica de eventos, con foco en noticias, redes sociales (Reddit) y literatura cientifica segun el dataset de entrenamiento.
- Asistencia a la decision en escenarios con incertidumbre, derivada del entrenamiento con RL del paper de referencia.
- Soporte de entrada image-text-to-text en las etiquetas del Hub, aunque la evaluacion reportada es solo de texto.
- Razonamiento multi-turno compatible con endpoints de Hugging Face (endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Capacidades de agente o razonamiento multi-paso: no disponible en la documentacion.

## Casos de uso
- Prediccion de eventos en noticias: dado un texto periodistico, obtener probabilidades calibradas de que ocurra un evento relacionado; el modelo se ha entrenado sobre el split News del dataset.
- Analisis de senales en redes sociales: procesar hilos de Reddit y generar estimaciones probabilisticas sobre tendencias o resultados, usando el split Reddit del entrenamiento.
- Soporte a revision de literatura cientifica: dado un resumen o un fragmento de paper, estimar la probabilidad de replicacion o de direccionalidad de un hallazgo, aprovechando el split Science.
- Sistemas de decision asistida: integrar el modelo como componente probabilistica en pipelines internos (por ejemplo, priorizacion de alertas) donde la calibracion importa mas que la generacion creativa.
- Investigacion academica sobre calibracion: usar el checkpoint como baseline reproducible del paso 600 de RL del paper Decision Assistants para comparar metodos de aprendizaje por refuerzo en tareas de forecasting.
- Prototipos de analisis multimodal: aunque la evaluacion publicada es solo texto, el tag image-text-to-text permite explorar entrada combinada imagen+texto en entornos experimentales, con validacion previa obligada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Pesos en BF16: repo de 111,9 GB, por lo que la inferencia en BF16 requiere al menos dos GPU de 80 GB (H100 o A100) en configuracion tensor-parallel.
- Cuantizacion no publicada oficialmente: no se ofrecen variantes GGUF, AWQ ni GPTQ en el repo; cualquier cuantizacion tendria que generarse a partir del BF16.
- GPU recomendadas: H100 o A100 80 GB para BF16; en consumer GPU (RTX 4090 24 GB) solo seria viable con cuantizacion agresiva no oficial y sin garantia de calibracion.
- Despliegue: la model card recomienda vLLM 0.34 con MTP desactivado; el checkpoint es compatible con transformers y con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| effectpred-qwen4-35b-a3b-step600 | 55,96 B totales (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | ~56 B totales (MoE) | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |
| Otros modelos especializados en forecasting calibrado | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos de dominio: el entrenamiento se concentra en News, Reddit y Science, por lo que el rendimiento en otros dominios (legal, medico, financiero) no esta validado.
- Riesgo de alucinacion: como todo LM generativo, puede producing textos plausibles sin base empirica; la calibracion declarada se refiere a la probabilidad asignada, no a la veracidad de las premisas.
- Idioma: la metadata del Hub no declara idiomas, por lo que el soporte multilingue no esta garantizado ni documentado.
- Restricciones tecnicas: requiere un runtime Qwen4 compatible con MTP desactivado; el modulo MTP se ha omitido del checkpoint y no debe esperarse decoding especulativo.
- Cuantizaciones: no hay variantes cuantizadas oficiales publicadas; usar cuantizaciones generadas por terceros puede degradar la calibracion.
- Licencia Apache 2.0: favorece uso comercial, pero conviene revisar las condiciones del modelo base Qwen4 y del dataset decision-assistants para atribucion correcta.
- Estado experimental: es un checkpoint intermedio (paso 600 de RL) con 3 likes y 143 descargas, sin evaluacion extensiva publicada.

## Enlaces
- Hugging Face: https://huggingface.co/shash42/effectpred-qwen4-35b-a3b-step600
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base referenciada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Dataset: https://huggingface.co/datasets/shash42/decision-assistants
- Paper: https://arxiv.org/abs/2612.37771
