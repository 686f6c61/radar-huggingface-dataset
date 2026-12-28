# schiang100/diffusion_tb_v1

## Resumen

`schiang100/diffusion_tb_v1` es una política de control visuomotor para robótica entrenada con LeRobot y basada en Diffusion Policy, el método publicado en arXiv:2303.04137 que modela el control como un proceso generativo de difusión. El autor es el usuario de Hugging Face `schiang100` y el modelo se distribuye en formato safetensors con licencia Apache 2.0.

El modelo resuelve el problema de generar trayectorias de acción multimodales y suaves a partir de observaciones visuales, un enfoque especialmente indicado para tareas de manipulación con contacto intenso, donde los métodos deterministas tienden a promediar modos de acción y producir comportamientos erráticos. El repositorio ocupa aproximadamente 1,1 GB y declara 266.802.560 parámetros en los metadatos del Hub.

Su relevancia es limitada pero concreta: es un checkpoint de política entrenado sobre el dataset `Bobble1118/tb_v1` y pensado para ejecutarse con el stack de LeRobot (por ejemplo, con un robot `so100_follower`). No es un modelo de lenguaje: no soporta generación de texto, código ni conversación, y la model card no documenta benchmarks, idiomas ni detalles de arquitectura más allá de la referencia a Diffusion Policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de difusión para control visuomotor (Diffusion Policy, arXiv:2303.04137); no se detalla el backbone visual ni el número de pasos de denoising |
| Parametros totales | 266.802.560 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

La model card indica que se trata de una implementación de Diffusion Policy, que trata el control visuomotor como un proceso generativo de difusión y produce trayectorias de acción multicapa (multi-step) y suaves. La información disponible no detalla el backbone de codificación visual, el horizonte de predicción de acciones, el número de pasos de difusión ni la composición exacta del dataset de entrenamiento.

El entrenamiento se realizó sobre el dataset `Bobble1118/tb_v1` y el modelo se publicó mediante LeRobot. La model card incluye un comando de ejemplo con `--policy.type=act`, que corresponde a la plantilla genérica de la documentación de LeRobot y no necesariamente a la arquitectura real de este checkpoint; conviene verificar el tipo de política antes de reentrenar. No se documenta el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias, algo esperable en una política de robótica.

## Capacidades

- Generación de trayectorias de acción para control robótico a partir de observaciones visuales (pipeline `robotics`).
- Control visuomotor para manipulación con contacto intenso, según la descripción de Diffusion Policy.
- Producción de acciones multimodales y suavizadas mediante muestreo por difusión.
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y evaluación (`lerobot-record`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión general ni tool calling.
- No se documentan capacidades multilingües, modo de razonamiento ni soporte de agentes.

## Casos de uso

- Manipulación robótica con contacto: el modelo genera secuencias de acción suaves y multimodales, lo que reduce el promediado de modos típico de políticas deterministas en tareas como empujar, insertar o ensamblar piezas.
- Evaluación en robot real con LeRobot: mediante `lerobot-record` con `--robot.type=so100_follower` y `--policy.path` apuntando al checkpoint, se pueden recoger episodios de evaluación sobre el robot físico.
- Recogida de datos comparativa: el flujo de la model card (prefijo `eval_` en el repo del dataset) permite generar datasets de evaluación para comparar esta política frente a otras en el mismo entorno.
- Punto de partida para reentrenamiento: el checkpoint sirve como referencia o inicialización al entrenar políticas de difusión sobre nuevos datasets propios con `lerobot-train`.
- Investigación en políticas generativas: útil para reproducir o comparar variantes de Diffusion Policy en laboratorio con hardware de bajo coste tipo SO-100.
- Prototipado de tareas de precisión en entornos controlados: la naturaleza multimodal del muestreo permite explorar distintas soluciones válidas ante la misma observación, útil en tareas con ambigüedad de agarre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 266,8 millones de parámetros y pesos en safetensors, una estimación en precisión de 32 bits rondaría 1 GB de pesos, más el coste del backbone visual y de los pasos de denoising, que no se detallan.
- GPU recomendadas: no disponible. LeRobot admite `--policy.device=cuda`, por lo que cualquier GPU NVIDIA con CUDA es candidata; no hay recomendaciones específicas publicadas.
- Compatibilidad con GPU de consumo: probable en GPUs de consumo con CUDA por el tamaño reducido del checkpoint, aunque no está confirmado en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible. La latencia vendrá condicionada por el número de pasos de difusión y el coste del codificador visual, datos no publicados.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| `schiang100/diffusion_tb_v1` | Diffusion Policy (LeRobot) | 266,8 M | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Políticas ACT en LeRobot | Imitación con transformer (ACT) | no disponible | no disponible | no disponible |
| Otras políticas de difusión en LeRobot | Diffusion Policy | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas para este checkpoint, por lo que no es posible establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos: no disponible. Al estar entrenado sobre un dataset concreto (`Bobble1118/tb_v1`), el comportamiento queda limitado a la distribución de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de generalización pobre fuera del entorno y de las condiciones de entrenamiento.
- Idiomas: no aplica; la model card no declara idiomas.
- Licencia: Apache 2.0, permisiva para uso comercial, sin restricciones adicionales documentadas.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día, lo que sugiere un checkpoint experimental sin validación externa. Las etiquetas `lerobot`, `diffusion` y `robotics` junto con el tamaño del repo (1,1 GB) no garantizan que los pesos correspondan a la arquitectura que se infiere del nombre.
- El ejemplo de entrenamiento de la model card usa `--policy.type=act`, incoherente con un modelo etiquetado como `diffusion`; conviene comprobar la configuración real del checkpoint antes de reentrenar.
- No se detallan el hardware del robot objetivo, la frecuencia de control ni el horizonte de predicción, datos críticos para un despliegue real.

## Enlaces

- Hugging Face: https://huggingface.co/schiang100/diffusion_tb_v1
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137 (arXiv:2303.04137)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset de entrenamiento: https://huggingface.co/datasets/Bobble1118/tb_v1
