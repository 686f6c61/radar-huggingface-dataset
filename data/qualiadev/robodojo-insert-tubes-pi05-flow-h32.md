# qualiadev/robodojo-insert-tubes-pi05-flow-h32

## Resumen

Robodojo-insert-tubes-pi05-flow-h32 es un fine-tune del modelo visión-lenguaje-acción pi0.5 (pi05), desarrollado por el usuario qualiadev, especializado en la tarea de inserción de tubos en un rack dentro del simulador RoboDojo. Se construye sobre `lerobot/pi05_base` y se entrena exclusivamente con 100 demostraciones expertas del conjunto `qualiadev/robodojo-insert-tubes`, generadas en Isaac Sim con un robot bimanual dual ARX X5. El objetivo declarado es servir como referencia (baseline) para comparar políticas de investigación en el entorno RoboDojo, no para despliegue real.

Técnicamente es un modelo pi05 con arquitectura compuesta por gemma_2b y gemma_300m en bfloat16, entrenado con pérdida de flow matching (peso 1.0) y sin pérdidas auxiliares de subtarea ni FAST. Trabaja en espacio de articulaciones (joint space) con acciones delta de 32 pasos y máscara de delta `11111101111110`, a una tasa de control de 25 Hz. El checkpoint final corresponde al paso 9999, tras 10 épocas sobre 32.139 frames.

Su relevancia es acotada: se trata de un artefacto de evaluación para investigación en robótica simulada, con licencia "other" y sin resultados de benchmark publicados. No está pensado para uso comercial ni para hardware físico, y su valor reside en reproducir un pipeline completo de fine-tuning de pi0.5 sobre un dataset LeRobot v2.1 concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | pi05 (gemma_2b + gemma_300m), bfloat16 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | 200 tokens máximo |
| Tipos de cuantización | no disponible (pesos en bfloat16; safetensors) |
| Idiomas soportados | no disponible (modelo de robótica, no de texto general) |
| Licencia | other |
| Formato de pesos | safetensors (PyTorch) y JAX (`params/`) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y aplica un fine-tune con pérdida de flow matching (peso 1.0), desactivando las pérdidas de subtarea y FAST (ambas a 0.0). La arquitectura combina un backbone gemma_2b con un componente gemma_300m, operando en bfloat16 y con una longitud máxima de 200 tokens. La entrada de estado es discreta (discrete state input: True) y las acciones se representan como un chunk de 32 pasos con 14 dimensiones reales (padded a 32 internamente), donde 12 dimensiones son deltas respecto al estado actual y las dos de gripper son objetivos absolutos.

El entrenamiento se realizó sobre el dataset `qualiadev/robodojo-insert-tubes` (LeRobot v2.1, commit `6a3caf80a13900442dc0380d567eb427159fa865`), con 100 episodios y 32.139 frames, durante 10.000 pasos con batch 32 (10 épocas). Los hiperparámetros parten de la receta de robot real `configs/ml-391-smallbox-subtask-h32-a100.yaml`. No se reporta uso de RLHF ni DPO; el entrenamiento es puramente de imitación supervisada con flow matching. La conversión de pesos JAX a PyTorch se realizó con el conversor de openpi.

## Capacidades

- Generación de acciones motoras en espacio de articulaciones para un robot bimanual dual ARX X5 (14 dimensiones: 6 articulaciones + gripper por brazo).
- Control a 25 Hz con chunks de 32 acciones (1,28 s de horizonte).
- Percepción multimodal con tres cámaras: cámara de contexto (cabeza) y dos cámaras de muñeca.
- Condicionamiento por prompt de lenguaje: solo acepta el prompt exacto "Insert the three tubes into the rack one by one."; el servidor rechaza cualquier otro.
- Ejecución de una única tarea: inserción secuencial de tres tubos en un rack.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües en el sentido de LLM general.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del pipeline robótico.

## Casos de uso

- Benchmark de políticas de investigación en RoboDojo: sirve como baseline reproducible para comparar nuevas políticas q-research en la tarea insert_tubes, gracias a su checkpoint fijo (paso 9999) y configuración documentada.
- Reproducción de pipelines de fine-tuning de pi0.5: el repositorio incluye `checkpoint.json`, `params/` (JAX) y `pytorch/` con `config.json`, lo que permite replicar el flujo de conversión JAX→PyTorch con openpi.
- Validación de integración de servidores de política: el script `start_policy_server.sh` y el anuncio automático de hechos de entrenamiento (nombres de estado, cámaras, crops, fps, prompts) permiten probar bridges de comunicación sin configuración adicional.
- Estudio de representación en espacio de articulaciones con acciones delta: la máscara `11111101111110` y el esquema de deltas respecto al estado permiten investigar estabilidad de control en manipuladores bimanuales simulados.
- Evaluación de robustez ante condicionamiento por prompt único: útil para analizar cómo se comporta un VLA cuando el espacio de instrucciones está restringido a una sola frase.
- Docencia y experimentación en robótica simulada: al ser un modelo de simulación con limitaciones explícitas, es adecuado para prácticas de fine-tuning y evaluación en Isaac Sim sin riesgo de daño físico.
- Análisis de coste y despliegue de modelos pi05: el tamaño del repo (118 GB) y la disponibilidad de pesos en dos formatos permiten estudiar requisitos de almacenamiento y serving en hosts de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "Evaluation: Not evaluated" y el directorio `eval/` solo contiene resultados "when evaluated", sin datos actuales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño real de los pesos pi05 (gemma_2b + gemma_300m) y del formato (bfloat16 o cuantizado).
- GPU recomendadas: no disponible; por el tamaño del backbone (gemma_2b) se intuye necesidad de GPU con al menos 16-24 GB en bfloat16, pero no se confirma en la documentación.
- ¿Cabe en GPU de consumo? no disponible; no se especifica en la model card.
- Opciones de despliegue: servidor de política de openpi (`policies/openpi/start_policy_server.sh`) con pesos PyTorch; pesos JAX en `params/` para el flujo original.
- Latencia y throughput: no disponibles; solo se conoce la tasa de control de 25 Hz y el chunk de 32 acciones (1,28 s), que son parámetros del entorno, no medidas de rendimiento del modelo.
- Almacenamiento: el repo ocupa 118 GB, lo que condiciona el host de evaluación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones completas de modelos comparables (por ejemplo, otros fine-tunes de pi05 o políticas VLA para RoboDojo), por lo que no es posible establecer una comparación rigurosa con parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Solo simulación: entrenado y pensado para el simulador RoboDojo (Isaac Sim); no ha sido entrenado ni probado en ningún robot real. No desplegar en hardware.
- Tarea única: únicamente realiza la inserción de tres tubos en un rack; no generaliza a otras tareas.
- Dataset reducido: 100 demostraciones expertas, lo que limita la diversidad y robustez.
- Prompt restringido: el servidor rechaza cualquier prompt distinto de "Insert the three tubes into the rack one by one.".
- Sin evaluación publicada: no hay benchmarks ni métricas de éxito reportadas; el rendimiento real es desconocido.
- Licencia "other": no se especifican términos de uso comercial; debe consultarse al autor antes de cualquier uso productivo.
- Idiomas: no se documenta soporte multilingüe; el condicionamiento es por una frase fija en inglés.
- Riesgo de alucinación motora: como todo modelo de imitación, puede generar acciones fuera de distribución ante estados no vistos, sin mecanismo de seguridad explícito.
- Tamaño del repo (118 GB) y doble formato (JAX y PyTorch): requiere planificación de almacenamiento y conversión si se usa una revisión sin `pytorch/`.
- Sesgos: no documentados; al entrenarse en un único entorno simulado, hereda los sesgos físicos y visuales de Isaac Sim y del setup dual ARX X5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robodojo-insert-tubes-pi05-flow-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/qualiadev/robodojo-insert-tubes/tree/6a3caf80a13900442dc0380d567eb427159fa865
- Librería openpi: no se proporciona URL directa en la información disponible.
- Paper, blog o demo: no disponibles en la información proporcionada.
