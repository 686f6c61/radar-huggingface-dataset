# RomanSentsov-MIPT/infid_sort_v0_3

## Resumen

`infid_sort_v0_3` es una política de imitación basada en Action Chunking with Transformers (ACT), entrenada con la librería LeRobot para el robot humanoide Unitree G1 de 29 grados de libertad equipado con Inspire Waist y tres cámaras. El modelo predice chunks de acciones de 29 dimensiones a partir del estado propioceptivo y de tres vistas visuales (cabeza, muñeca derecha y muñeca izquierda), en lugar de predecir acciones paso a paso, lo que reduce el error de acumulación en tareas de manipulación.

Lo desarrolla el usuario RomanSentsov-MIPT y está pensado para una única tarea concreta: "Sort SKUs", es decir, la clasificación y ordenación de unidades de mantenimiento (SKU) mediante manipulación robótica. El entrenamiento se realizó sobre 46 episodios y 42 219 fotogramas grabados a 30 FPS en el dataset público `RomanSentsov-MIPT/infid_dataset_v0_5`.

Es relevante porque ejemplifica el flujo actual de políticas robóticas pequeñas y reproducibles: 51,7 millones de parámetros, formato safetensors, integración directa con `lerobot-rollout` y `lerobot-train`, y un coste de despliegue muy inferior al de modelos fundacionales de robótica como RT-2 o pi0. La model card no reporta resultados de evaluación en robot real ni métricas de éxito.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.715.741 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación por pasos, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (tamaño del repo: 0,2 GB) |

Datos adicionales de la ficha del Hub: librería `lerobot`, `pipeline_tag: robotics`, tipo de robot `Unitree_G1_29DoF_Inspire_Waist_3Cams`, entrada `observation.state` de forma `(29,)`, tres cámaras `cam_head`, `cam_right_wrist` y `cam_left_wrist` de forma `(3, 480, 640)` cada una, y salida `action` de forma `(29,)`.

## Arquitectura y entrenamiento

ACT se describe en el artículo arXiv 2304.13705 como un método de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de acciones individuales, condicionadas por observaciones visuales y propioceptivas. La arquitectura típica de ACT combina un backbone de visión por transformer con un transformer codificador-decodificador que produce el chunk de acciones; la model card no detalla la configuración concreta de capas, dimensiones de embedding ni tamaño de chunk utilizados en esta instancia, por lo que esos datos quedan como no disponibles.

El entrenamiento se llevó a cabo con LeRobot 0.7.1 sobre el dataset `RomanSentsov-MIPT/infid_dataset_v0_5`, compuesto por 46 episodios y 42 219 fotogramas a 30 FPS para la tarea "Sort SKUs". La configuración reportada es de 100 000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta uso de RLHF, DPO ni ningún proceso de refinamiento posterior; el entrenamiento es exclusivamente de imitación supervisada sobre datos de teleoperación.

## Capacidades

- Generación de chunks de acción de 29 grados de libertad a partir de estado propioceptivo de 29 dimensiones.
- Percepción multimodal con tres cámaras RGB a resolución 640x480: vista de cabeza y vistas de ambas muñecas.
- Ejecución de la tarea específica "Sort SKUs" aprendida por imitación de teleoperación.
- Integración directa con el ecosistema LeRobot mediante `lerobot-rollout` y `lerobot-train`.
- Reproducción determinista del entrenamiento (semilla 1000 documentada).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas ni capacidades multilingües; es una política robótica pura.

## Casos de uso

- Clasificación de unidades SKU en laboratorio: el modelo predice el chunk de acciones de la rueda para recoger y depositar cada SKU en el contenedor correspondiente, usando las tres vistas para localizar el objeto y el estado de 29 dimensiones para coordinar el brazo.
- Banchmark interno de flujos de imitación en LeRobot: sirve como referencia reproducible para comparar configuraciones de ACT (tamaño de chunk, backbone visual, número de episodios) sobre el mismo dataset y robot.
- Investigación académica en teleoperación y políticas ACT: el conjunto de datos y la política publicados permiten analizar sensibilidad al número de episodios y al rate de datos (46 episodios, 30 FPS) en tareas de manipulación fina.
- Despliegue en humanoide Unitree G1 para demostraciones de manipulación: la forma de entrada y salida (29 dimensiones) y las tres cámaras encajan sin adaptación con la configuración del robot documentada.
- Generación de datos sintéticos de demostración: la política puede enrolarse en bucle para producir trayectorias adicionales y luego filtrar por éxito manual, ampliando el dataset de entrenamiento.
- Estudio de robustez frente a cambios de iluminación y oclusión: al depender de tres vistas, permite evaluar el impacto de oclusiones parciales en las cámaras de muñeca frente a la de cabeza.
- Base para fine-tuning en tareas adyacentes de ordenación: al ser un modelo pequeño (51,7 M parámetros) y con pesos en safetensors, el coste de reentrenamiento es bajo y factible en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, ni pruebas por tarea, ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Por tamaño de pesos (51,7 M parámetros, repo de 0,2 GB) el modelo cabe con holgura en cualquier GPU con más de 2 GB de VRAM, tanto en fp32 como en fp16.
- GPU recomendadas: no hay recomendaciones del autor. Razonablemente válido en RTX 3060/4060 y superiores, A100/H100 para entrenamiento o evaluación a gran escala; el entrenamiento documentado usó `--policy.device=cuda` con batch size 8.
- Cabe en GPU de consumo: sí, con las tres cámaras a 640x480 y el backbone visual incluido, en GPUs de 6-8 GB en adelante.
- Opciones de despliegue: `lerobot-rollout` (inferencia sobre robot real) y `lerobot-train` (reentrenamiento); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La tasa de captura del dataset es de 30 FPS, lo que da una referencia del régimen temporal esperado, pero la model card no ofrece medidas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `RomanSentsov-MIPT/infid_sort_v0_3` (ACT) | 51,7 M | State (29,) + 3 cámaras 640x480 | Sin resultados publicados | No disponible | Hugging Face (LeRobot) |
| ACT de referencia (Zhao et al., 2023) | no disponible | State + cámaras (según dataset) | Tasas de éxito reportadas en el paper original | Según repositorio de LeRobot | GitHub / Hugging Face |
| LeRobot `act` genérico | Variable según entrenamiento | Configurable | Depende del dataset | Apache-2.0 (LeRobot) | Hugging Face / GitHub |
| Políticas fundacionales de robótica (pi0, RT-2) | Órdenes de magnitud mayores | Imagen + texto + estado | Tasas de éxito publicadas en benchmarks propios | Según cada modelo | Hugging Face / repositorios propietarios |

Comparativa cualitativa: frente a las políticas fundacionales, esta ACT es tres o cuatro órdenes de magnitud menor y está especializada en una única tarea y robot; a cambio, se entrena y despliega en hardware de consumo. Frente a ACT genérico de LeRobot, esta instancia añade el condicionamiento específico para Unitree G1 de 29 DoF con tres cámaras y la tarea concreta "Sort SKUs". No se han encontrado otros modelos comparables con datos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Sin evaluación publicada: no existe ninguna medida de tasa de éxito en robot real; no hay evidencia de que la política funcione fuera de las condiciones de grabación.
- Especialización estrecha: entrenada solo para "Sort SKUs" con el robot `Unitree_G1_29DoF_Inspire_Waist_3Cams`; no generaliza a otras tareas, objetos ni morfologías.
- Dataset pequeño: 46 episodios y 42 219 fotogramas son una base limitada; probable sobreajuste a posiciones de objeto, iluminación y colocación de las cámaras del dataset original.
- Licencia no disponible: la model card indica "More Information Needed"; no se puede garantizar uso comercial sin contactar con el autor.
- Riesgo de alucinación en el sentido de acciones fuera de distribución: al ser una política génica, puede producir comandos incorrectos ante observaciones fuera del dominio de entrenamiento; se recomienda imponer límites de seguridad en el robot.
- Dependencia de calibración y montaje de cámaras: la inferencia exige nombres y colocaciones de cámara idénticos a los del entrenamiento (`cam_head`, `cam_right_wrist`, `cam_left_wrist`).
- Idiomas: no aplica; no es un modelo lingüístico y no procesa instrucciones en texto más allá de la etiqueta de tarea fija.
- Estado del repo: 0 descargas y licencia no definida en el momento de la consulta, lo que sugiere un artefacto de investigación no revisado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RomanSentsov-MIPT/infid_sort_v0_3
- Dataset de entrenamiento: https://huggingface.co/datasets/RomanSentsov-MIPT/infid_dataset_v0_5
- Visor del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=RomanSentsov-MIPT/infid_dataset_v0_5
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- CLI cheat-sheet: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
