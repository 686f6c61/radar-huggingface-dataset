# zk0bot/study001-specialist-cable-clip

## Resumen

study001-specialist-cable-clip es un checkpoint de ajuste fino completo (full fine-tune) del modelo base SmolVLA de LeRobot, desarrollado por el usuario zk0bot como artefacto de investigación dentro de un estudio interno (study001). No es un modelo de lenguaje general, sino una política visomotora (vision-language-action) especializada en una única tarea robótica de manipulación: cable_clip, perteneciente al conjunto de evaluación ArmnetBench. Se entrenó durante 3.000 pasos sobre 50 demostraciones teleoperadas.

El modelo parte de lerobot/smolvla_base y hereda su arquitectura SmolVLA, un modelo de acción compacto que combina un codificador visual, un modelo de lenguaje pequeño y un decodificador de acciones. Con 450.046.176 parámetros (aproximadamente 450 M) y un peso de 906.712.552 bytes en safetensors, está pensado para ejecutarse en hardware de borde o en estaciones de trabajo con GPU de gama media.

Su relevancia es acotada y experimental: el propio autor advierte en la model card que se trata de una copia de seguridad de checkpoint y no del modelo zk0 publicado (que reside en ivelin/zk0-smolvla-fl). Funciona como referencia de techo de rendimiento (reference ceiling) para una sola tarea, útil para comparar estrategias de ajuste fino frente al modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, basada en lerobot/smolvla_base) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de acción robótica, no de texto general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 906.712.552 bytes) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de SmolVLA, la política visomotora compacta de LeRobot que procesa observaciones visuales junto con instrucciones en lenguaje natural y emite comandos de acción motora. No se dispone de detalles adicionales sobre la composición interna (número de capas, dimensión oculta, mecanismo de atención) más allá de lo que aporta el modelo base lerobot/smolvla_base.

El entrenamiento consistió en 3.000 pasos de ajuste fino sobre 50 demostraciones de la tarea cable_clip de ArmnetBench, ejecutado en una DGX Spark. Se trata de un especialista de una sola tarea, sin indicios de RLHF ni DPO en la información disponible. El checkpoint corresponde al paso 003000 (directorio 003000/pretrained_model) y se respaldó el 2026-11-22 con el hash sha256 39c1c2b0e979220f91a70092896ad8369e552c68b4d8d82fcd03699853938033.

## Capacidades

- Ejecución de una única tarea de manipulación robótica: cable_clip (colocación de clips de cable), definida en ArmnetBench.
- Control visomotor a partir de observaciones de cámara e instrucciones en lenguaje natural, heredado de la arquitectura SmolVLA.
- Ajuste fino completo sobre el modelo base, lo que maximiza la adaptación a la tarea concreta a costa de perder generalidad.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, generación de texto general, matemáticas ni visión descriptiva.
- Capacidades multilingües: no disponibles; el modelo no es un modelo de lenguaje de propósito general.

## Casos de uso

- Referencia de techo para experimentos de ajuste fino: sirve para medir cuánto mejora un especialista de tarea única (3.000 pasos, 50 demos) frente a variantes generalistas o con menos datos, dentro del estudio study001.
- Reproducción de experimentos de robótica: permite replicar la tarea cable_clip en ArmnetBench y comparar resultados con otros checkpoints del mismo estudio.
- Evaluación de pipelines de entrenamiento en LeRobot: al ser un artefacto de checkpoint, se usa para validar el flujo de entrenamiento, guardado y carga de políticas SmolVLA.
- Pruebas de despliegue en hardware de borde: con 450 M de parámetros y ~0,9 GB en safetensors, es viable para validar inferencia en GPUs de consumo y en plataformas embebidas.
- Docencia y formación: ejemplo concreto de ajuste fino de una política visomotora sobre un dataset pequeño y una tarea acotada.
- Auditoría de checkpoints y respaldo: el repositorio documenta hash y tamaño, lo que lo convierte en un caso de referencia para prácticas de versionado de checkpoints en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la tarea cable_clip de ArmnetBench y 50 demos de entrenamiento, pero no incluye métricas de éxito, recompensa ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en fp32 (0,9 GB de pesos) y menos de 1 GB en fp16/bf16; no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en una DGX Spark (NVIDIA GB10), según la model card.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamaño reducido.
- Opciones de despliegue: LeRobot (librería nativa del modelo); no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| study001-specialist-cable-clip | 450 M | no disponible | cable_clip (especialista) | apache-2.0 | Hugging Face (zk0bot) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | política generalista VLA | no disponible en la informacion | Hugging Face (LeRobot) |
| ivelin/zk0-smolvla-fl | no disponible en la informacion | no disponible | modelo zk0 publicado | no disponible en la informacion | Hugging Face (ivelin) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es el modelo publicado: el autor indica explícitamente que es un artefacto de estudio y copia de seguridad de checkpoint; el modelo zk0 distribuido está en ivelin/zk0-smolvla-fl.
- Especialista de una sola tarea: no generaliza a otras tareas de manipulación ni a dominios distintos de cable_clip.
- Entrenado con solo 50 demostraciones y 3.000 pasos, lo que limita la robustez ante variaciones de entorno, iluminación u objetos.
- Sin datos publicados de sesgos, alucinación o comportamiento fuera de distribución; al ser una política robótica, el riesgo principal es la ejecución de acciones incorrectas en el mundo físico.
- Licencia apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para producción.
- No hay información sobre idiomas, contexto ni cuantizaciones soportadas; no debe tratarse como modelo de lenguaje.
- El repositorio tiene 51 descargas y 0 likes, sin validación comunitaria ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/zk0bot/study001-specialist-cable-clip
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Modelo zk0 publicado: https://huggingface.co/ivelin/zk0-smolvla-fl
