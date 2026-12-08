# shash42/effectpred-qwen4-35b-a3b-step600

## Resumen

EffectPred Qwen4 35B A3B (step 600) es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario shash42, orientado a la generacion de pronosticos calibrados en prosa ("calibrated-prose forecasting"). El modelo se ha entrenado con aprendizaje por refuerzo sobre el split mixto "Decision Assistants" (noticias, Reddit y ciencia) y este repositorio contiene unicamente el export de inferencia en BF16 correspondiente al paso 600 del entrenamiento.

Se trata de un checkpoint de investigacion, no de un modelo listo para produccion. El autor advierte explicitamente de que las puntuaciones calibradas obtenidas en su suite de evaluacion no garantizan fiabilidad en dominios nuevos ni sirven como base unica para decisiones de alto riesgo. El flujo de entrenamiento y evaluacion es exclusivamente de texto, pese a que las etiquetas del repositorio incluyen image-text-to-text.

La relevancia de esta ficha es doble: por un lado documenta un caso de ajuste por RL sobre una arquitectura MoE de Qwen4; por otro, ilustra las precauciones tecnicas necesarias para desplegar estos checkpoints (runtime compatible con Qwen4, decodificacion especulativa MTP desactivada, ausencia del modulo draft). El modelo base es un MoE de aproximadamente 35B parametros con unos 3B activos, aunque el safetensors del export declara 55.964.637.075 parametros totales, probablemente por incluir tablas de embeddings congeladas y otros componentes no activos en cada token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (qwen4_moe), derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 55.964.637.075 (segun safetensors del export) |
| Parametros activos | aproximadamente 3B (por el sufijo A3B del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el export publicado es BF16; no se documentan otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (export de inferencia en BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B en la revision `849378c8db0d4537b7c6731738147378729d8920`. La arquitectura es un MoE (mixture of experts) de la familia Qwen4, con tablas de embeddings n-gram congeladas que el export conserva tal cual. El autor indica que el modulo MTP (multi-token prediction) draft no se incluye en el export, por lo que el runtime debe soportar Qwen4 y operar con la decodificacion especulativa MTP desactivada.

El entrenamiento se realizo mediante aprendizaje por refuerzo sobre el split mixto "Decision Assistants", compuesto por datos de noticias, Reddit y ciencia. No se especifica en la model card el numero de tokens, la composicion exacta del dataset ni los detalles del algoritmo de RL (por ejemplo, si se uso PPO, GRPO u otra variante). El stack de evaluacion citado es vLLM 0.34 junto con Prime RL en el commit `1be8730915e644cfa868754b03a299deaa76c0d5`. El repositorio no contiene estado del optimizador, datos de entrenamiento ni registros de rollouts, solo los pesos de inferencia del paso 600.

## Capacidades

- Generacion de texto y pronosticos en prosa calibrada sobre eventos y tendencias, el objetivo declarado del ajuste.
- Razonamiento sobre noticias, discusiones de Reddit y contenido cientifico, segun el split de entrenamiento.
- Aprendizaje por refuerzo aplicado a la calibracion de probabilidades expresadas en lenguaje natural (el autor habla de "calibrated scores").
- Etiquetas del repositorio que sugieren soporte de image-text-to-text, aunque el autor afirma que el flujo de entrenamiento y evaluacion es solo texto; la capacidad multimodal real no esta confirmada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se documentan idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Analisis de riesgo en noticias: el modelo puede generar pronosticos en prosa sobre la evolucion de un evento noticioso, expresando probabilidades calibradas; es adecuado porque el ajuste por RL se realizo precisamente sobre datos de noticias del split Decision Assistants.
- Investigacion sobre calibracion en LLM: sirve como checkpoint de referencia para estudiar como el RL afecta a la calibracion de probabilidades expresadas en texto, comparando el paso 600 con el modelo base.
- Prototipado de asistentes de decision: en entornos de laboratorio, puede emplearse para generar borradores de pronosticos que un humano revise antes de cualquier uso real, dado el aviso del autor sobre decisiones de alto riesgo.
- Analisis de sentimiento y prediccion de tendencias en foros: el entrenamiento incluye datos de Reddit, por lo que puede emplearse para resumir y pronosticar la evolucion de discusiones comunitarias.
- Apoyo a revision de literatura cientifica: con datos cientificos en el split, puede generar hipotesis o pronosticos sobre resultados experimentales, siempre con validacion humana.
- Evaluacion de pipelines de inferencia Qwen4: util como caso de prueba para verificar que un runtime (por ejemplo, vLLM 0.34) carga correctamente un export sin modulo MTP y con embeddings congelados.
- Generacion de texto general: al heredar el modelo base, puede usarse para tareas de generacion de texto, aunque no es su proposito principal ni esta evaluado para ello.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una suite de evaluacion propia con "calibrated scores", pero no proporciona cifras, por lo que no se pueden presentar comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el export pesa 111,9 GB en el repositorio, por lo que se necesita al menos ese orden de magnitud de memoria, lo que exige multiples GPU o nodos.
- Cuantizacion: no se publican variantes GGUF ni AWQ/GPTQ; habria que generarlas a partir del BF16, con el riesgo de degradar la calibracion.
- GPU recomendadas: para BF16, conjuntos de A100 80 GB o H100 80 GB en configuracion multi-GPU; no cabe en una RTX 4090 (24 GB) sin cuantizacion agresiva no documentada.
- Opciones de despliegue: vLLM 0.34 es el runtime citado por el autor; debe soportar Qwen4 y desactivar la decodificacion especulativa MTP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| EffectPred Qwen4 35B A3B (step 600) | 55.964.637.075 en el export; ~3B activos | no disponible | apache-2.0 | Checkpoint de investigacion con RL para pronosticos calibrados |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | no disponible en esta ficha | Modelo base sin el ajuste de RL; referencia directa |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Checkpoint de investigacion: el propio autor advierte de que las puntuaciones calibradas en su suite no establecen fiabilidad en dominios nuevos ni sirven como base unica para decisiones de alto riesgo.
- Riesgo de alucinacion: como todo modelo generativo, puede producir pronosticos plausibles pero incorrectos; la calibracion medida en un split concreto no se transfiere necesariamente a otros contextos.
- Sesgos: no documentados por el autor; el entrenamiento con noticias y Reddit puede incorporar sesgos de esas fuentes.
- Idiomas: no se documentan; el uso en castellano no esta validado.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Despliegue: requiere un runtime compatible con Qwen4 y la decodificacion especulativa MTP desactivada; el export no incluye el modulo draft, y usar uno incompatible puede producir errores o resultados degradados.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias y desaconseja el uso como base unica de decisiones de alto riesgo.
- Capacidad multimodal: las etiquetas del repositorio incluyen image-text-to-text, pero el autor afirma que el flujo es solo texto; no debe asumirse soporte de vision sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shash42/effectpred-qwen4-35b-a3b-step600
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- vLLM: https://github.com/vllm-project/vllm
- Prime RL (commit citado): https://github.com/PrimeIntellect-ai/prime-rl/commit/1be8730915e644cfa868754b03a299deaa76c0d5
