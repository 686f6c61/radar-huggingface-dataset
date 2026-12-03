# nibagon/rc-smolvla-base

## Resumen

rc-smolvla-base es un modelo de visión-lenguaje-acción (VLA) para robótica, publicado por el usuario nibagon en Hugging Face. Se trata de una re-subida sin cambios del checkpoint `lerobot/smolvla_base`, empaquetado para una comprobación de pipeline offline bajo el nombre "Reality Check". El modelo original SmolVLA lo desarrolla el equipo de LeRobot de Hugging Face y se describe en el artículo arXiv 2506.01844.

El modelo resuelve el problema de control robótico de extremo a extremo: recibe imágenes de varias vistas de cámara, el estado propioceptivo del robot y, opcionalmente, una instrucción en lenguaje natural, y produce acciones continuas. Su objetivo es ofrecer capacidades de VLA de gran modelo con un coste de entrenamiento e inferencia mucho menor, de forma que pueda afinarse en una sola GPU y desplegarse en hardware de consumo.

La arquitectura parte del backbone de visión-lenguaje SmolVLM2-500M-Video-Instruct (aproximadamente 450 millones de parámetros en el checkpoint safetensors) y añade una cabeza de política de acciones continuas entrenada con flow matching. El modelo está pensado como base para afinar en casos de uso concretos, no como política lista para producción. Su licencia es Apache-2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) sobre backbone SmolVLM2-500M-Video-Instruct con cabeza de política de acciones continuas |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor recomienda bfloat16 para entrenamiento) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es un VLA construido sobre el backbone SmolVLM2-500M-Video-Instruct. Recibe como entradas imágenes de múltiples vistas, el estado propioceptivo del robot y, de forma opcional, una instrucción en lenguaje natural. La salida es un vector de acciones continuas. El objetivo de entrenamiento es flow matching, una formulación generativa que modela la distribución de acciones mediante un campo de flujo, en lugar de regresión directa o tokenización discreta de acciones.

El checkpoint es una re-subida sin modificar de `lerobot/smolvla_base`, por lo que no se aportan datos nuevos de entrenamiento ni de composición del dataset. La model card no detalla el número de tokens, la composición del corpus ni si hubo etapas de RLHF o DPO; estos datos no están disponibles en la información proporcionada. El empaquetado incluye el backbone VLM en el subdirectorio `smolvlm2/` y un `config.json` que apunta `vlm_model_name` a `/weights/smolvlm2`, pensado para cargarse desde un montaje `/weights` en un pipeline offline.

## Capacidades

- Generación de acciones continuas para control robótico a partir de observaciones visuales multivista y estado propioceptivo.
- Comprensión de instrucciones en lenguaje natural (en inglés) para condicionar la política.
- Procesamiento de vídeo e imágenes como entrada a través del backbone SmolVLM2.
- Afinamiento supervisado por imitación sobre datasets en formato LeRobot.
- Integración con el ecosistema LeRobot: `SmolVLAPolicy`, `make_pre_post_processors`, `lerobot-train` y `lerobot-record`.
- Soporte de entrenamiento con precisión bfloat16, gradient checkpointing y chunking de acciones (`chunk_size`, `n_action_steps`, `max_action_tokens`).
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo de razonamiento explícito.

## Casos de uso

- Afinamiento para manipulación con brazo SO-100/SO-101: el modelo sirve como punto de partida para entrenar una política de agarre y colocación sobre un dataset propio grabado con `lerobot-record`, usando el backbone VLM ya preentrenado para reducir el coste de entrenamiento.
- Investigación en imitación con flow matching: permite reproducir y comparar el objetivo de flow matching frente a otras cabezas de política dentro del mismo framework LeRobot.
- Evaluación offline de pipelines de robot learning: este checkpoint está empaquetado específicamente para comprobar que un pipeline de evaluación carga los pesos desde un montaje local `/weights`, útil en entornos sin red.
- Prototipado rápido en una sola GPU: al tener unos 450 millones de parámetros, permite iterar sobre datasets pequeños de demostraciones con un único acelerador.
- Control condicionado por instrucción: en tareas donde el operador especifica el objetivo en lenguaje natural, la política puede condicionarse con la instrucción para cambiar el comportamiento sin reentrenar desde cero.
- Docencia y formación en VLA: sirve como ejemplo compacto y funcional de cómo se combina un VLM con una cabeza de acciones en LeRobot, con código de inferencia y entrenamiento incluido.
- Benchmark de referencia: al ser una copia sin cambios del checkpoint oficial, puede usarse como línea base para comparar afinamientos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 millones de parámetros, en bfloat16 los pesos ocupan aproximadamente 0,9 GB; sumando activaciones y el backbone de vídeo, un presupuesto de 2-4 GB de VRAM es razonable para inferencia por lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia; para entrenamiento, el autor indica que es entrenable en una sola GPU y recomienda `--policy.device=cuda` con bfloat16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque el dato exacto de VRAM no está publicado.
- Opciones de despliegue: el camino documentado es LeRobot (`pip install "lerobot[smolvla]"`) con `SmolVLAPolicy.from_pretrained` y `lerobot-record` para inferencia en robot real. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| rc-smolvla-base | 450 M | no disponible | VLA robótica | Apache-2.0 | Re-subida de smolvla_base para pipeline offline |
| lerobot/smolvla_base | no disponible | no disponible | VLA robótica | Apache-2.0 | Checkpoint original; rc-smolvla-base es copia sin cambios |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct | ~500 M | no disponible | VLM vídeo-imagen-texto | Apache-2.0 | Backbone del modelo; no produce acciones |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base para afinar, no una política lista para producción; el autor lo declara explícitamente como punto de partida.
- Solo soporta inglés como idioma declarado; no hay evidencia de capacidades multilingües.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al ser un VLA la salida son acciones continuas y los fallos se manifiestan como comportamientos físicos incorrectos, con riesgo de daño al robot o al entorno.
- El checkpoint es una re-subida sin cambios de `lerobot/smolvla_base`; no aporta mejoras ni correcciones respecto al original.
- El `config.json` apunta a una ruta absoluta `/weights/smolvlm2`, por lo que la carga puede fallar fuera del entorno previsto si no se ajusta la configuración.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del backbone SmolVLM2-500M-Video-Instruct (también Apache-2.0 según la model card) y de los datasets usados en el afinamiento.
- No hay datos publicados de benchmarks, latencia ni throughput, lo que dificulta estimar su rendimiento real antes de desplegarlo.
- El número de descargas (43) y de likes (0) es muy bajo, por lo que no hay validación comunitaria significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nibagon/rc-smolvla-base
- Checkpoint original: https://huggingface.co/lerobot/smolvla_base
- Backbone VLM: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Artículo SmolVLA: https://arxiv.org/abs/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de instalación de LeRobot: https://huggingface.co/docs/lerobot/installation
- Script de grabación y evaluación: https://github.com/huggingface/lerobot/blob/main/src/leobot/scripts/lerobot_record.py
