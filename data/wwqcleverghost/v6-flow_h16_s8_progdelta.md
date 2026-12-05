# wwqcleverghost/v6-flow_h16_s8_progdelta

## Resumen

v6-flow_h16_s8_progdelta es una política de robótica visuomotora entrenada con LeRobot y basada en Diffusion Policy, un enfoque que trata el control visuomotor como un proceso generativo de difusión. El modelo lo publica el usuario wwqcleverghost en Hugging Face y está pensado para generar trayectorias de acción suaves y multimodales en tareas de manipulación con contacto intenso, como el traspaso de objetos entre manos (handover). Es relevante porque ejemplifica el uso de modelos generativos como controladores de robots reales dentro del ecosistema LeRobot, con un checkpoint de 271 millones de parámetros y pesos en safetensors listos para inferencia.

El nombre del checkpoint sugiere una variante de flujo (flow) con horizonte de predicción de 16 pasos (h16) y 8 pasos de acción ejecutables (s8), junto con una señal de progreso (progdelta) que probablemente condiciona la política en el avance de la tarea. No obstante, la model card no documenta explícitamente estos hiperparámetros, por lo que deben tratarse como inferencia a partir del identificador y no como dato confirmado.

La información pública es escasa: 15 descargas, ningún "like", creación el 12 de noviembre de 2026 y entrenamiento declarado el 8 de noviembre de 2026 con 140.000 pasos. No se publican resultados de benchmarks, idiomas soportados ni detalles del dataset más allá de su identificador. Esta ficha recoge lo disponible y marca explícitamente como "no disponible" todo lo que la model card omite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor), implementado en LeRobot |
| Parametros totales | 271.206.835 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje; horizonte de acción sugerido por el nombre: h16/s8) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF ni cuantizadas documentadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,1 GB |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | wwqcleverghost/v6-handover-curated-cumprog (según tags; la model card indica que el dataset es local y no está en HF) |
| Pasos de entrenamiento | 140.000 |
| Fecha de entrenamiento | 2026-11-08 (git 5c82a505, "stage progress feedback") |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de Diffusion Policy (paper arXiv:2303.04137), que formula el control visuomotor como un proceso de difusión generativo: en lugar de predecir directamente una acción, la política aprende a denoizar trayectorias de acción completas condicionadas en observaciones (imágenes y estado del robot). Esto produce trayectorias multimodales y suaves, adecuadas para tareas de manipulación con contacto rico en las que una regresión directa tiende a promediar modos de acción incompatibles.

El entrenamiento se realizó con LeRobot durante 140.000 pasos, con la versión git 5c82a505 que introduce "stage progress feedback". El nombre del checkpoint (flow_h16_s8_progdelta) sugiere un horizonte de predicción de 16 pasos con 8 acciones ejecutadas por inferencia y una señal de progreso acumulado (cumprog) que condiciona la política, coherente con el identificador del dataset v6-handover-curated-cumprog. La model card no detalla la composición del dataset, el número de episodios, la resolución de las cámaras ni si hubo aumento de datos o regularización específica. No se documenta el uso de RLHF ni de ajuste por preferencias, algo por otra parte ajeno a este tipo de política.

## Capacidades

- Generación de trayectorias de acción para robots manipuladores a partir de observaciones visuales y de estado.
- Control visuomotor para tareas de manipulación con contacto intenso, como el traspaso de objetos entre manos (handover).
- Producción de acciones multimodales gracias al proceso de difusión, evitando el colapso a una media unimodal.
- Condicionamiento por señal de progreso de la tarea (según el identificador progdelta/cumprog), presumiblemente para modular la política según el avance del episodio.
- Integración con el ecosistema LeRobot: entrenamiento, grabación de episodios y evaluación mediante `lerobot-train` y `lerobot-record`.
- Soporte de despliegue en robots tipo SO-100 follower, según el ejemplo de evaluación de la model card.
- No dispone de capacidades de lenguaje, tool calling, agentes de texto, visión semántica general ni razonamiento simbólico.

## Casos de uso

- Traspaso de objetos entre brazos robóticos: la política está entrenada específicamente sobre un dataset de handover, por lo que puede ejecutar la secuencia de aproximación, agarre y cesión de un objeto entre dos efectores con trayectorias suaves generadas por difusión.
- Manipulación con contacto en entornos de laboratorio: útil para tareas donde el robot debe mantener contacto físico con objetos deformables o rígidos, un escenario donde Diffusion Policy supera a políticas de regresión directa.
- Investigación en aprendizaje por imitación: sirve como checkpoint de referencia para comparar variantes de Diffusion Policy con horizonte 16 y ejecución 8 dentro de LeRobot.
- Evaluación reproducible en robots de bajo coste: el ejemplo de la model card con SO-100 follower permite validar la política en hardware asequible con `lerobot-record` y 10 episodios de evaluación.
- Reentrenamiento con datos propios: al estar en formato LeRobot y licencia Apache 2.0, puede usarse como inicialización o como base para ajustar la política a nuevas tareas de manipulación.
- Prototipado de pipelines de control visuomotor: integrable en flujos de entrenamiento y evaluación automatizados de LeRobot para experimentar con condicionamiento por progreso de tarea.
- Docencia y demostraciones de robótica generativa: el tamaño moderado del checkpoint (1,1 GB) facilita su uso en talleres y prácticas de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 271 millones de parámetros en safetensors, los pesos ocupan aproximadamente 0,54 GB en fp16 y 1,08 GB en fp32, a lo que hay que sumar el estado del optimizador solo durante entrenamiento y las activaciones de inferencia.
- GPU recomendadas: no especificadas en la model card; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería poder ejecutar la inferencia, aunque el rendimiento real depende de la resolución de las cámaras y del número de pasos de denoización.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamaño del checkpoint; no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La latencia vendrá dominada por el número de pasos de difusión y por el coste de codificación visual, no por el tamaño del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v6-flow_h16_s8_progdelta | 271.206.835 | h16/s8 según identificador (no confirmado) | Handover con Diffusion Policy | apache-2.0 | Hugging Face, 15 descargas |
| Diffusion Policy original (Chi et al., 2023) | no disponible | configurable | Manipulación visuomotora general | no disponible | Paper y código de referencia |
| Políticas ACT de LeRobot | no disponible | no disponible | Imitación visuomotora | no disponible | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta hiperparámetros, composición del dataset, resolución de entrada ni métricas de éxito, lo que dificulta evaluar su calidad real.
- Especialización estrecha: entrenada sobre un dataset de handover, es probable que no generalice a otras tareas de manipulación sin reentrenamiento.
- Sesgos conocidos: no documentados; en robótica, los sesgos provienen de la distribución del dataset (posiciones, iluminación, objetos), que no se describe.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de trayectorias erráticas o inseguras fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: no es un modelo de lenguaje; no procesa texto ni responde a instrucciones verbales.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero el dataset de entrenamiento es local y no se distribuye, lo que limita la reproducibilidad.
- Caveat para producción: sin benchmarks ni validación externa, no debería desplegarse en entornos reales sin una evaluación exhaustiva en el robot objetivo y con medidas de seguridad física.
- El identificador sugiere condicionamiento por progreso (progdelta), pero su funcionamiento no está explicado; un uso incorrecto de esa señal podría degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wwqcleverghost/v6-flow_h16_s8_progdelta
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset referenciado (según tags): https://huggingface.co/datasets/wwqcleverghost/v6-handover-curated-cumprog
