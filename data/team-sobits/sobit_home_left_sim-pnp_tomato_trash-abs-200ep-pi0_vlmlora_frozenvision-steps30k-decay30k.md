# team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi0_vlmlora_frozenvision-steps30k-decay30k

## Resumen

Este repositorio contiene una política robótica de tipo Vision-Language-Action (VLA) obtenida mediante ajuste fino supervisado del modelo base `lerobot/pi0_base`, la implementación en LeRobot del modelo π₀ de Physical Intelligence. El ajuste se ha realizado sobre el conjunto de datos `sobit_home_left_sim-pnp_tomato_trash-abs-200ep`, compuesto por 200 episodios de demostración (48.141 fotogramas a 10 FPS) de una tarea concreta de manipulación: introducir una lata de tomate en una papelera. El modelo resultante es, por tanto, una política especializada de imitación para un robot de tipo manipulador móvil, no un modelo de lenguaje de propósito general.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de ajuste fino de π₀ con la técnica de LoRA aplicada a las capas de visión-loz, con la visión congelada (de ahí el sufijo `vlmlora_frozenvision`), y con un decaimiento del learning rate programado a 30.000 pasos (`decay30k`). Por otro, sirve como ejemplo reproducible de un pipeline completo de aprendizaje por imitación en LeRobot 0.6.1, desde la captura de datos hasta el despliegue con `lerobot-rollout`.

El modelo tiene un tamaño de repositorio de 1,9 GB, se distribuye bajo licencia Apache 2.0 y está etiquetado con el pipeline `robotics`. No se dispone de información sobre idiomas soportados ni de resultados de evaluación publicados. El número de descargas (1) y de likes (0) indica que se trata de un artefacto de investigación reciente y de nicho, no de un modelo ampliamente validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀ (transformer multimodal con experto de acción), ajustada con LoRA en capas de visión-lenguaje y visión congelada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se especifica si es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural, idioma no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi0_base`, la implementación en LeRobot de π₀, un modelo fundacional de robótica de tipo VLA que combina un codificador visual, un modelo de lenguaje y un cabezal de acciones que genera comandos de control de 20 dimensiones. La política consume dos flujos de imagen (`head_camera` a 480×640 y `hand_left_camera` a 400×640) junto con el estado del robot (vector de 20 dimensiones) y produce un vector de acción también de 20 dimensiones. El ajuste fino se ha realizado con LoRA sobre las capas de visión-lenguaje mientras se congela el codificador visual, una estrategia que reduce el coste de entrenamiento y preserva las representaciones visuales preentrenadas.

El entrenamiento se ejecutó durante 30.000 pasos con un tamaño de lote de 20, optimizador AdamW, learning rate de 2,5e-05, semilla 1000 y un decaimiento del learning rate programado a 30.000 pasos, usando LeRobot 0.6.1. El conjunto de datos contiene 200 episodios y 48.141 fotogramas a 10 FPS de una única tarea ("Throw the tomato can into the trash bin") en un entorno simulado (el prefijo `sim` del dataset sugiere simulación, aunque la model card no lo confirma explícitamente). No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO; se trata de aprendizaje por imitación supervisado, no de ajuste por refuerzo.

## Capacidades

- Control robótico de manipulación móvil: genera acciones de 20 dimensiones para un manipulador móvil a partir de observaciones visuales y de estado.
- Comprensión de instrucciones en lenguaje natural: la tarea se especifica mediante texto ("Throw the tomato can into the trash bin") en el momento de la inferencia.
- Percepción visual multi-cámara: integra simultáneamente una cámara de cabeza y una cámara de mano izquierda.
- Ejecución de políticas de imitación entrenadas sobre demostraciones: reproduce la secuencia de acciones aprendida para la tarea concreta.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes ni capacidades multilingües explícitas.
- No se documentan modos especiales como thinking mode, visión general o audio.

## Casos de uso

- Automatización de tareas de recogida y eliminación de residuos en entornos domésticos simulados: la política está entrenada específicamente para depositar una lata de tomate en una papelera, por lo que puede emplearse como referencia para evaluar pipelines de manipulación en simulación antes de transferir a un robot real.
- Banco de pruebas para ajuste fino de π₀ con LoRA: el repositorio sirve como ejemplo reproducible de cómo adaptar `pi0_base` a una tarea concreta con visión congelada y un presupuesto de 30.000 pasos, útil para equipos que quieran replicar la receta con sus propios datos.
- Evaluación de estrategias de congelación de visión: al comparar este modelo con variantes que no congelan el codificador visual, se puede medir el impacto de esa decisión en la tasa de éxito de la tarea.
- Docencia y formación en aprendizaje por imitación: el flujo completo (dataset de 200 episodios, entrenamiento con LeRobot, despliegue con `lerobot-rollout`) constituye un caso de estudio cerrado y de bajo coste computacional.
- Integración en pipelines de investigación en robótica: el modelo puede cargarse con la librería LeRobot y ejecutarse sobre un robot `mobile_manipulator` con las cámaras configuradas, lo que permite incorporarlo a experimentos de comparación de políticas.
- Validación de infraestructura de despliegue: al ser un artefacto pequeño (1,9 GB) y con licencia permisiva, es adecuado para probar cadenas de inferencia robótica en entornos de laboratorio antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y deja una plantilla vacía para que el autor los rellene (tarea, ensayos, éxitos y tasa de éxito).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (1,9 GB) sugiere que los pesos en safetensors ocupan ese orden de magnitud, pero no se especifica la huella en memoria durante la inferencia.
- GPU recomendadas: no disponible. Al tratarse de una política VLA con dos flujos de imagen, se requiere una GPU con suficiente memoria para el modelo base π₀ y los tensores de visión; no se documentan modelos concretos.
- ¿Cabe en GPU de consumo? no disponible. No se confirma ni se descarta que quepa en tarjetas como RTX 4090 o similares.
- Opciones de despliegue: LeRobot, mediante el comando `lerobot-rollout` con `--policy.path` apuntando al repositorio y `--robot.type=mobile_manipulator`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política robótica de este tipo.
- Latencia y throughput estimados: no disponible. El dataset se capturó a 10 FPS, pero no se indica la frecuencia de control en inferencia ni el tiempo por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (π₀ ajustado, LoRA visión congelada) | no disponible | no disponible | Sin evaluación publicada | Apache 2.0 | Hugging Face (LeRobot) |
| `lerobot/pi0_base` | no disponible | no disponible | Modelo base generalista, sin evaluación específica en esta ficha | no disponible en la información | Hugging Face (LeRobot) |
| Otras variantes de π₀ en LeRobot | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas concretas. La comparación más directa es con el modelo base `lerobot/pi0_base`, del que este repositorio es un ajuste fino especializado en una única tarea.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea ("Throw the tomato can into the trash bin") y no se espera que generalice a otras tareas sin nuevo ajuste fino.
- Sin evaluación publicada: no hay tasa de éxito ni número de ensayos, por lo que no se puede afirmar que el modelo funcione de forma fiable en el robot real.
- Posible brecha simulación-realidad: el prefijo `sim` del dataset sugiere que los datos provienen de simulación; el rendimiento en un robot físico puede degradarse por diferencias de iluminación, calibración y dinámica.
- Dependencia de la configuración de cámaras: el modelo espera exactamente las claves `observation.images.head_camera` y `observation.images.hand_left_camera` con las resoluciones indicadas; cualquier cambio en la disposición o calibración de las cámaras invalida la política.
- Riesgo de alucinación y sesgos: no se documentan sesgos conocidos ni análisis de alucinación; al ser un modelo de control, el fallo se manifiesta como acciones incorrectas o inseguras, no como texto inventado.
- Limitaciones de idioma: no se especifica qué idiomas acepta en las instrucciones de texto; la única tarea documentada está en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `lerobot/pi0_base` puede tener condiciones propias que conviene verificar antes de un despliegue comercial.
- Advertencia de producción: no se recomienda su uso en entornos reales sin una evaluación exhaustiva previa, dada la ausencia de métricas de éxito y de análisis de seguridad.

## Enlaces

- Repositorio del modelo: https://huggingface.co/team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi0_vlmlora_frozenvision-steps30k-decay30k
- Dataset de entrenamiento: https://huggingface.co/datasets/team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Blog de π₀ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi0
- Guía de LeRobot para π₀: https://huggingface.co/docs/lerobot/main/en/pi0
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
