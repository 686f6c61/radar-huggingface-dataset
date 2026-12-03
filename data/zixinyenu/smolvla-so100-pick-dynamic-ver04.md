# zixinyenu/smolvla-so100-pick-dynamic-ver04

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de instrucciones en lenguaje natural e imágenes de cámara. Este repositorio concreto, `zixinyenu/smolvla-so100-pick-dynamic-ver04`, es un ajuste fino del checkpoint base `lerobot/smolvla_base` sobre un dataset propio de demostraciones de la tarea de recoger objetos con un brazo SO-100, un robot de bajo coste muy extendido en laboratorios y proyectos educativos.

El modelo resuelve el problema de traducir percepciones visuales y comandos textuales en secuencias de acciones motoras continuas, sin necesidad de planificadores explícitos ni de ingeniería de control específica por tarea. Su relevancia radica en que demuestra que políticas VLA de tamaño reducido (unos 450 millones de parámetros) pueden entrenarse y desplegarse en hardware de consumo, algo impensable con modelos VLA de escala industrial.

La arquitectura combina un codificador visual, un modelo de lenguaje compacto y un cabezal de acciones, todo empaquetado en el formato LeRobot y distribuido con licencia Apache 2.0. El repositorio ocupa 0,9 GB y se publicó a finales de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, integrada en el framework LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se puede cuantizar con herramientas estandar, pero no se documenta) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,9 GB |
| Modelo base | lerobot/smolvla_base |
| Dataset de ajuste | zixinyenu/so100-pick-dynamic-ver04 |
| Libreria | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA sigue el diseño presentado en el paper arXiv:2506.01844: un modelo VLA compacto que acopla un codificador visual con un modelo de lenguaje pequeño y un decodificador de acciones continuas. La política recibe observaciones multimodales (imágenes de las cámaras del robot y una instrucción textual) y emite comandos de articulaciones en forma de vector de acción, entrenándose mediante imitación supervisada sobre episodios de demostración.

Este checkpoint concreto parte de `lerobot/smolvla_base` y se ha ajustado con el dataset `zixinyenu/so100-pick-dynamic-ver04`, compuesto por demostraciones de la tarea de recogida de objetos con un brazo SO-100. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO; en el contexto de políticas robóticas de imitación, lo habitual es entrenamiento supervisado por comportamiento clonado. Tampoco se detallan innovaciones técnicas adicionales más allá de las propias del paper de SmolVLA.

## Capacidades

- Generación de acciones motoras continuas para brazos robóticos manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control de extremo a extremo: no requiere un planificador de trayectorias separado ni un modelo cinemático explícito.
- Ejecución de tareas de pick-and-place (recogida y colocación de objetos) sobre el robot SO-100.
- Ajuste fino sobre datasets propios mediante el pipeline de LeRobot (`lerobot-train`).
- Evaluación e inferencia con `lerobot-record`, grabando episodios de validación.
- Despliegue en hardware de consumo, según la model card del modelo base.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Recogida automatizada de objetos con SO-100: el modelo ejecuta la política de pick entrenada sobre el dataset `so100-pick-dynamic-ver04`, adecuado para prototipos de manipulación en laboratorio.
- Investigación en aprendizaje por imitación: sirve como punto de partida para comparar variantes de SmolVLA con distintos datasets o hiperparámetros, gracias a su tamaño reducido y su licencia permisiva.
- Docencia y formación en robótica: al desplegarse en hardware de consumo y con el stack LeRobot, permite montar prácticas de VLA sin infraestructura de GPU de datacenter.
- Benchmarking de políticas VLA: el checkpoint puede usarse como referencia base para medir tasas de éxito en tareas de pick-and-place frente a ajustes propios.
- Prototipado rápido de nuevas tareas: el flujo `lerobot-train` con `--policy.type` permite reentrenar sobre datasets nuevos y validar con `lerobot-record`.
- Integración en pipelines de investigación reproducibles: el formato safetensors y la integración con LeRobot facilitan versionar checkpoints y datasets junto con los scripts de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de acción ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros, una estimación razonable en FP16 ronda 1 GB de pesos, más memoria para el codificador visual y los buffers de inferencia.
- GPU recomendadas: la model card del modelo base indica despliegue en hardware de consumo; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, según la afirmación de la model card del modelo base sobre despliegue en hardware de consumo, aunque no se detallan modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-so100-pick-dynamic-ver04 | 450 M | No disponible | VLA compacto ajustado para SO-100 | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | No disponible en la informacion | No disponible | VLA compacto base de SmolVLA | Apache 2.0 | Hugging Face |
| Otras políticas LeRobot (ACT, Diffusion Policy) | No disponible | No disponible | Políticas de imitación sin componente de lenguaje | Varía | Hugging Face / repositorio LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado específicamente para la tarea de recogida con SO-100 y el dataset `so100-pick-dynamic-ver04`; su generalización a otras tareas, objetos o configuraciones de robot no está garantizada.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con demostraciones limitadas puede reproducir los sesgos de esos datos (posiciones, iluminación, objetos concretos).
- Riesgo de alucinación en el sentido de acciones erróneas o inseguras: las políticas de imitación pueden fallar fuera de la distribución de entrenamiento, con riesgo físico en el robot.
- No se documentan limitaciones de contexto o idioma; los idiomas soportados figuran como no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Para producción se recomienda validar la política en el robot real con episodios de evaluación (`lerobot-record` con prefijo `eval_`) antes de desplegarla.
- El repositorio tiene pocas descargas (110) y ningún like, lo que sugiere escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zixinyenu/smolvla-so100-pick-dynamic-ver04
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de ajuste: https://huggingface.co/datasets/zixinyenu/so100-pick-dynamic-ver04
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
