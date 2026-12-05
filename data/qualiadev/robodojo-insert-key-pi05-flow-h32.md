# qualiadev/robodojo-insert-key-pi05-flow-h32

## Resumen

robodojo-insert-key-pi05-flow-h32 es un fine-tune del modelo vision-language-action pi0.5 (pi05) desarrollado por qualiadev sobre la base lerobot/pi05_base. Se trata de una política robótica especializada en una única tarea de manipulación bimanual: recoger una llave, pasarla de una mano a otra, insertarla en una cerradura y girarla (insert_key). El modelo opera en el simulador RoboDojo con un robot dual ARX X5 y tres cámaras (cabeza y dos muñecas), y está pensado exclusivamente como referencia de evaluación para políticas de investigación (q-research) en ese entorno.

La arquitectura subyacente es pi05, que combina un backbone lingüístico Gemma 2B con un componente Gemma 300M en bfloat16, entrenado con flow matching puro (peso 1.0, sin pérdidas auxiliares de subtarea ni FAST). El entrenamiento se realizó sobre 100 demostraciones expertas del dataset qualiadev/robodojo-insert-key (17.832 frames), durante 10.000 pasos con batch 32, lo que equivale a aproximadamente 17,9 épocas. El checkpoint final corresponde al paso 9999.

Su relevancia es acotada pero clara: sirve como punto de partida reproducible y comparable para investigar políticas VLA en tareas de inserción fina con control en espacio de articulaciones, dentro de un simulador estandarizado. No es un modelo de propósito general ni está destinado a despliegue en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (vision-language-action; Gemma 2B + Gemma 300M, bfloat16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max token length de entrenamiento: 200) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16 safetensors) |
| Idiomas soportados | no disponible (prompts en inglés en el dataset) |
| Licencia | other |
| Formato de pesos | safetensors (JAX en `params/`, PyTorch en `pytorch/`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de pi0.5, una arquitectura VLA que empareja un modelo de lenguaje Gemma 2B con un módulo Gemma 300M para la generación de acciones. La política se entrena con flow matching como única función de pérdida (peso 1.0; subtask y FAST a 0.0), lo que la convierte en una variante "flow-only". Las acciones se representan en espacio de articulaciones: un chunk de 32 pasos con 14 dimensiones (12 deltas respecto al estado actual más los dos valores absolutos de pinza), con una máscara de delta `11111101111110` y una frecuencia de control de 25 Hz (1,28 s por chunk). La entrada de estado es discreta y la longitud máxima de token es 200.

El entrenamiento partió de lerobot/pi05_base y se ejecutó sobre el dataset qualiadev/robodojo-insert-key (LeRobot v2.1, commit 0309c478), compuesto por 100 episodios expertos y 17.832 frames recogidos en Isaac Sim con el robot dual ARX X5. Se realizaron 10.000 pasos con batch 32 (unas 17,9 épocas), partiendo de la receta de robot real configs/ml-391-smallbox-subtask-h32-a100.yaml. No se aplicó RLHF ni DPO; el ajuste es puramente de imitación supervisada con flow matching. Los pesos se convirtieron de JAX a PyTorch mediante el conversor oficial de openpi.

## Capacidades

- Generación de acciones robóticas bimanuales en espacio de articulaciones para el robot dual ARX X5.
- Control de manipulación fina: agarre, transferencia entre manos, inserción y giro de una llave.
- Percepción multimodal con tres cámaras: cabeza (`base_0_rgb`), muñeca izquierda (`left_wrist_0_rgb`) y muñeca derecha (`right_wrist_0_rgb`).
- Condicionamiento por prompt de lenguaje: acepta únicamente el prompt exacto de entrenamiento ("Pick up the key, hand it over to the other hand, insert it into the keyhole, then turn it."); el servidor rechaza cualquier otro.
- Generación de chunks de acción de 32 pasos a 25 Hz.
- Razonamiento multi-paso implícito dentro de la tarea (secuencia pick → handover → insert → turn), sin descomposición explícita de subtareas (pérdida de subtask desactivada).
- No soporta tool calling, function calling ni capacidades de agente general; es una política cerrada de una sola tarea.

## Casos de uso

- Benchmark de políticas VLA en RoboDojo: sirve como línea base reproducible para comparar nuevas políticas de investigación en la tarea insert_key con el robot dual ARX X5 en Isaac Sim.
- Estudio de representaciones en espacio de articulaciones: permite analizar cómo afecta el uso de deltas de articulaciones frente a acciones absolutas en tareas de inserción fina.
- Evaluación de flow matching puro: al carecer de pérdidas de subtarea y FAST, es un punto de comparación limpio para medir el impacto de esas pérdidas auxiliares.
- Investigación en transferencia bimanual: el escenario de handover entre dos brazos es útil para estudiar coordinación entre efectores en simulación.
- Ablación de configuraciones de cámara: al fijar tres vistas (cabeza y dos muñecas), permite evaluar la contribución de cada cámara modificando el pipeline de entrada.
- Reproducción de experimentos: el checkpoint.json y la configuración de ejecución documentados facilitan replicar el entrenamiento y verificar resultados en el mismo simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Not evaluated" y no incluye métricas de éxito en la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 117,9 GB e incluye pesos JAX y PyTorch en bfloat16, por lo que el checkpoint completo excede con holgura la memoria de una GPU de consumo.
- GPU recomendadas: no especificadas por el autor; por el tamaño del backbone (Gemma 2B + 300M en bfloat16) se requiere una GPU de datacenter (A100, H100) para servir el checkpoint completo sin cuantizar.
- Cabe en GPU de consumo: no disponible; no se documenta ninguna cuantización ni despliegue en RTX 4090 u otras.
- Opciones de despliegue: servidor de políticas de openpi (`policies/openpi/start_policy_server.sh`), que lee la configuración desde `checkpoint.json`; requiere pesos PyTorch en `pytorch/` (o conversión previa desde JAX).
- Latencia y throughput: no disponibles; la frecuencia de control es de 25 Hz con chunks de 32 acciones (1,28 s), pero no se publican medidas de latencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robodojo-insert-key-pi05-flow-h32 | no disponible (Gemma 2B + 300M) | max token 200 | insert_key, dual ARX X5, simulacion | other | Hugging Face (0 descargas) |
| lerobot/pi05_base | no disponible (Gemma 2B + 300M) | no disponible | VLA base, proposito general | no disponible | Hugging Face |
| Otras políticas pi05 fine-tuned | no disponible | no disponible | tareas especificas | no disponible | no disponible |

La comparación con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia documentado es el modelo base lerobot/pi05_base, del que este checkpoint es un fine-tune.

## Limitaciones y advertencias

- Solo simulación: entrenado y pensado para RoboDojo/Isaac Sim; no ha sido entrenado ni probado en ningún robot real. El autor advierte explícitamente de no desplegarlo en hardware.
- Una única tarea: especializado exclusivamente en insert_key; no generaliza a otras tareas de manipulación.
- Dataset reducido: solo 100 demostraciones expertas, lo que limita la robustez y la variedad de condiciones cubiertas.
- Prompt cerrado: el servidor rechaza cualquier prompt distinto del de entrenamiento, lo que restringe la interacción a una única instrucción.
- Sin evaluación: no se han publicado métricas de éxito ni benchmarks, por lo que se desconoce su rendimiento real en la tarea.
- Licencia "other": no se detallan los términos; es necesario revisar las condiciones antes de cualquier uso, incluido el comercial.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser una política de imitación, puede reproducir sesgos de las demostraciones y fallar fuera de la distribución de entrenamiento.
- Idiomas: no se declaran idiomas soportados; el condicionamiento por lenguaje se limita al prompt en inglés del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robodojo-insert-key-pi05-flow-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/robodojo-insert-key/tree/0309c47832c19a1feaee5b8b882f3121dfdd5f71
