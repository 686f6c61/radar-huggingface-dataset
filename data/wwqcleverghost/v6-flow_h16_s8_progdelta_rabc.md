# wwqcleverghost/v6-flow_h16_s8_progdelta_rabc

## Resumen

`v6-flow_h16_s8_progdelta_rabc` es una política de control visuomotor para robótica entrenada con LeRobot y publicada en Hugging Face por el usuario wwqcleverghost. Se trata de un modelo de difusión para imitación (Diffusion Policy), una familia que trata el control motor como un proceso generativo: en lugar de predecir una única acción, genera trayectorias de acción multimodales y suaves, lo que mejora el rendimiento en tareas de manipulación con contacto rico. El repositorio pesa 1,1 GB y contiene 271.206.835 parámetros en formato safetensors.

El modelo está entrenado sobre el dataset `wwqcleverghost/v6-handover-curated-cumprog`, orientado a tareas de handover (transferencia de objetos entre robots o entre humano y robot), según se deduce del nombre del dataset. La nomenclatura del identificador sugiere una variante con horizonte de predicción 16 (`h16`), stride 8 (`s8`), señal de progreso acumulada (`progdelta`) y algún esquema de regularización o atención denotado como `rabc`.

Es relevante para desarrolladores e investigadores en robótica de imitación que quieran reproducir o adaptar políticas de difusión sobre hardware asequible (el ejemplo de la model card usa un SO-100 follower). No obstante, la información publicada es muy escasa: no hay benchmarks, no hay detalle de arquitectura más allá de la referencia al paper de Diffusion Policy, y el dataset de entrenamiento no está disponible en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para control visuomotor), implementada en LeRobot |
| Parametros totales | 271.206.835 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; opera sobre observaciones y horizonte de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura sigue el paradigma de Diffusion Policy descrito en el paper arXiv:2303.04137: un proceso de difusión que modela la distribución de secuencias de acciones condicionada a observaciones visuales y propioceptivas. El identificador del modelo incluye `h16_s8`, que apunta a un horizonte de predicción de 16 pasos con stride 8, y `progdelta`, que sugiere el uso de una señal de progreso acumulado como entrada adicional o como objetivo auxiliar. El sufijo `rabc` no está documentado en la model card.

El entrenamiento se realizó el 2026-11-08 con la versión de git 5c82a505 (etiquetada como "stage progress feedback"), durante 140.000 pasos. El dataset de entrenamiento es local y no está publicado en Hugging Face, aunque el campo `datasets` referencia `wwqcleverghost/v6-handover-curated-cumprog`. No se especifica el número de tokens ni la composición del dataset, ni si hubo fases de RLHF o ajuste posterior. La model card menciona un comando de entrenamiento con `--policy.type=act`, lo que parece un residuo de plantilla y no refleja necesariamente la arquitectura real del checkpoint publicado.

## Capacidades

- Generación de trayectorias de acción multimodales y suaves para control robótico, adecuadas para manipulación con contacto.
- Imitación visuomotora a partir de demostraciones (behavior cloning vía difusión).
- Control de robots tipo SO-100 follower (según el ejemplo de evaluación de la model card).
- Tareas de handover y manipulación, según el dataset de entrenamiento referenciado.
- Inferencia y evaluación mediante `lerobot-record` con `--policy.path`.
- No dispone de capacidades de lenguaje, visión general, tool calling ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Manipulación con contacto en entornos de laboratorio: la naturaleza generativa de la difusión produce trayectorias suaves que evitan los saltos bruscos típicos de políticas deterministas, lo que resulta adecuado para tareas de inserción o ensamblaje.
- Handover de objetos entre efectores: el modelo está entrenado sobre un dataset específico de handover, por lo que puede emplearse para reproducir transferencias de objeto en configuraciones bimanuales o humano-robot.
- Investigación en imitación robótica: sirve como checkpoint de referencia para comparar variantes de Diffusion Policy (horizonte, stride, señal de progreso) en experimentos controlados.
- Despliegue en hardware de bajo coste: el ejemplo de la model card apunta a un SO-100 follower, un brazo asequible, lo que facilita prototipos en laboratorios con presupuesto limitado.
- Evaluación reproducible con LeRobot: permite lanzar `lerobot-record` con `--policy.path` para generar episodios de evaluación y medir tasas de éxito.
- Base para fine-tuning sobre nuevos datasets de manipulación: al estar en formato safetensors y licencia Apache 2.0, puede adaptarse a tareas propias partiendo de los pesos publicados.
- Docencia y formación: útil para ilustrar el pipeline completo de LeRobot (entrenamiento, checkpoints, evaluación) con un modelo real y ligero (1,1 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 271 M de parámetros en fp32 los pesos ocupan aproximadamente 1,1 GB, por lo que la inferencia en fp32 requiere del orden de 2-4 GB de VRAM contando activaciones y buffers de difusión (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 8 GB de VRAM debería ser suficiente, incluidas RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPU consumer modernas con 8 GB o más, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v6-flow_h16_s8_progdelta_rabc | 271.206.835 | no aplica | no disponible | apache-2.0 | Hugging Face (9 descargas) |
| Diffusion Policy (paper original) | no disponible | no aplica | reportado en paper, no comparable directamente | no disponible | código en repositorio de los autores |
| Políticas ACT de LeRobot | no disponible | no aplica | no disponible | según checkpoint | Hub de Hugging Face |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta arquitectura detallada, hiperparámetros de difusión, composición del dataset ni resultados de evaluación.
- El dataset de entrenamiento es local y no está publicado, lo que impide reproducir el entrenamiento.
- El comando de entrenamiento de la model card usa `--policy.type=act`, lo que puede inducir a error sobre la arquitectura real del checkpoint.
- Riesgo de sobreajuste al entorno y robot específicos del dataset; la generalización a otras configuraciones no está validada.
- Sin benchmarks publicados, no es posible estimar la tasa de éxito en tareas downstream.
- Al ser un modelo de robótica, no ofrece capacidades de lenguaje, razonamiento simbólico ni tool calling; no debe evaluarse con métricas de LLM.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset subyacente limita las garantías sobre los datos de entrenamiento.
- Solo 9 descargas y 0 likes en el momento de la consulta: ecosistema de validación prácticamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/wwqcleverghost/v6-flow_h16_s8_progdelta_rabc
- Dataset referenciado: https://huggingface.co/datasets/wwqcleverghost/v6-handover-curated-cumprog
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
