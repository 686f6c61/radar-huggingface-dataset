# team-sobits/sobit_light_sim-pnp_tomato_trash_mix_hdr-scripted-800ep-smolvla_expert_600k-steps30k-decay30k

## Resumen
`team-sobits/sobit_light_sim-pnp_tomato_trash_mix_hdr-scripted-800ep-smolvla_expert_600k-steps30k-decay30k` es una política de robótica del tipo vision-language-action (VLA) obtenida mediante fine-tuning de `lerobot/smolvla_base`. La desarrolla el usuario `team-sobits` dentro del ecosistema LeRobot de Hugging Face y está entrenada para una única tarea de manipulación móvil: «Throw the tomato can into the trash bin» (lanzar una lata de tomate a la papelera).

SmolVLA es un modelo compacto que combina un backbone de visión-lenguaje con un experto de acciones, pensado para ejecutarse en hardware de consumo. Este checkpoint concreto tiene unos 450 millones de parámetros en pesos completos (4,8 GB en el repositorio) y se ha entrenado durante 30.000 pasos sobre 800 episodios y 304.865 fotogramas a 10 FPS de un dataset de simulación.

Su relevancia es acotada: no es un modelo de propósito general, sino un ejemplo reproducible de flujo completo de imitación en LeRobot (dataset, entrenamiento, rollout) que sirve como referencia para quien quiera entrenar políticas VLA pequeñas para tareas específicas de robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, backbone VLM más experto de acciones) |
| Parametros totales | 450.046.176 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de control por pasos; sin ventana de contexto textual publicada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento
SmolVLA es una política vision-language-action que consume observaciones multimodales (estado del robot e imágenes de cámara) y produce un vector de acciones. En este checkpoint las entradas son `observation.state` con forma `(11,)`, `observation.images.head_camera` de `(3, 480, 640)` y `observation.images.hand_camera` de `(3, 480, 848)`; la salida es `action` con forma `(11,)`. El tipo de robot declarado es `mobile_manipulator`. La arquitectura interna detallada (dimensiones del backbone, número de capas, mecanismo de atención) no está publicada en la información disponible.

El entrenamiento parte de `lerobot/smolvla_base` y se realiza por imitación supervisada sobre el dataset `team-sobits/sobit_light_sim-pnp_tomato_trash_mix_hdr-scripted-800ep`: 800 episodios, 304.865 fotogramas a 10 FPS, generados con una política scripted en simulación. La configuración registrada es de 30.000 pasos, batch size 20, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.6.1. El nombre del checkpoint sugiere un experto de 600k pasos con decaimiento a 30k, aunque ese detalle no se documenta en la model card. No se menciona RLHF, DPO ni otras fases de alineación.

## Capacidades
- Control robótico de manipulación móvil: genera acciones de 11 dimensiones a partir de estado propioceptivo y dos cámaras.
- Política de imitación específica para una tarea: «Throw the tomato can into the trash bin».
- Fusión visión-lenguaje-acción heredada de SmolVLA, con condicionamiento por instrucción de tarea (`--task`).
- Ejecución en bucle cerrado mediante `lerobot-rollout` con estrategia `base`.
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas, tool calling ni agentes multi-paso.
- Capacidades multilingües: no disponible (la tarea está definida en inglés y no hay evaluación lingüística).

## Casos de uso
- Reproducción de la tarea de referencia en simulación: ejecutar el rollout con `lerobot-rollout` sobre un `mobile_manipulator` y las cámaras `head_camera` y `hand_camera` para validar el pipeline completo de LeRobot.
- Punto de partida para fine-tuning en tareas propias: usar este checkpoint o `lerobot/smolvla_base` como inicialización y reentrenar con un dataset propio de episodios teleoperados, aprovechando que la configuración de entrenamiento está documentada (30k pasos, batch 20, AdamW, lr 1e-4).
- Banco de pruebas de hardware de consumo: al tratarse de una política VLA compacta (450M parámetros), sirve para medir latencia y throughput de inferencia en GPUs de gama media antes de escalar a modelos mayores.
- Evaluación de robustez de políticas de imitación: comparar el rendimiento con posiciones de objeto, iluminación o distractores distintos a los de entrenamiento, tal como sugiere la propia plantilla de evaluación de la model card.
- Integración en pipelines de datos de robótica: generar trayectorias de referencia o datos sintéticos adicionales a partir de la política entrenada para ampliar datasets de imitación.
- Docencia y formación en aprendizaje por imitación: ejemplo mínimo y completo de un flujo LeRobot (dataset en el Hub, entrenamiento, rollout) con artefactos públicos y licencia permisiva.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 450M parámetros en pesos completos (4,8 GB de repositorio), la inferencia en fp32 rondaría los 2-3 GB de pesos, aunque no se publica la cifra oficial.
- GPU recomendadas: no disponible. SmolVLA se describe como desplegable en hardware de consumo, pero no se listan modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no hay confirmación en la documentación.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) y el resto de la CLI de LeRobot; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (smolvla fine-tuned) | 450.046.176 | no disponible | Lanzar lata de tomate a la papelera | apache-2.0 | Hub, 15 descargas |
| `lerobot/smolvla_base` | no disponible en la informacion | no disponible | Base VLA generalista para fine-tuning | no disponible en la informacion | Hub |
| Otros VLA de gran tamano (p. ej. familias tipo RT-2/OpenVLA) | no disponible en la informacion | no disponible | Manipulación generalista | no disponible en la informacion | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base `lerobot/smolvla_base` del que deriva.

## Limitaciones y advertencias
- Política de una sola tarea: solo está entrenada para «Throw the tomato can into the trash bin»; fuera de ese dominio no hay garantía de comportamiento.
- Entrenada en simulación (dataset `sim-...-scripted-800ep`): el salto a robot real (sim-to-real) no está validado y no hay resultados de evaluación publicados.
- Sin métricas de éxito: la model card declara que no se han aportado resultados de evaluación, por lo que no se conoce su tasa de acierto.
- Dependencia estricta de la configuración de observaciones: las claves `head_camera` y `hand_camera`, sus resoluciones (480x640 y 480x848) y el vector de estado de 11 dimensiones deben coincidir exactamente.
- Sesgos: no disponible; no se documentan sesgos conocidos, pero al ser un modelo entrenado con datos scripted en simulación hereda las limitaciones de ese generador.
- Riesgo de alucinación: no aplica en el sentido textual, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Licencia apache-2.0: permite uso comercial con atribución; conviene revisar también las condiciones del modelo base y del dataset.
- Caveat de producción: el repositorio tiene solo 15 descargas y 0 likes, sin evaluación publicada; no debe considerarse listo para producción sin validación propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/team-sobits/sobit_light_sim-pnp_tomato_trash_mix_hdr-scripted-800ep-smolvla_expert_600k-steps30k-decay30k
- Dataset de entrenamiento: https://huggingface.co/datasets/team-sobits/sobit_light_sim-pnp_tomato_trash_mix_hdr-scripted-800ep
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_light_sim-pnp_tomato_trash_mix_hdr-scripted-800ep
