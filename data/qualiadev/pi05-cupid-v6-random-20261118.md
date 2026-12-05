# qualiadev/pi05-cupid-v6-random-20261118

## Resumen

pi05-cupid-v6-random-20261118 es un checkpoint de robótica de tipo vision-language-action (VLA) desarrollado por qualiadev, un fine-tune del modelo base pi05-openarm-restock-sequences. Está entrenado para una única tarea de manipulación bimanual en simulación: devolver un cartón desde un estante inferior a la caja de origen. El modelo sigue la arquitectura pi0.5, que combina un backbone de lenguaje Gemma 2B con un componente Gemma 300M para la generación de acciones, y opera en espacio articular con acciones delta sobre 16 canales (14 articulaciones más dos pinzas).

El checkpoint corresponde al paso 4999 de un estudio controlado de contaminación de datos en simulación (CUPID v6), y forma parte de la rama "random" del experimento. No está evaluado y su model card lo describe explícitamente como experimental. La relevancia es acotada: sirve como referencia reproducible para comparar el efecto de datos sintéticos contaminados en el entrenamiento de políticas VLA, no como modelo de producción.

El repositorio ocupa 118,2 GB e incluye pesos en JAX y en PyTorch (safetensors), además de estadísticas de normalización y el registro `checkpoint.json` del que se renderiza la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (Gemma 2B + Gemma 300M, bfloat16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 200 tokens maximos |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (PyTorch) y JAX (`params/`) |

## Arquitectura y entrenamiento

El modelo sigue el diseño pi0.5: un modelo de lenguaje Gemma 2B actúa como backbone de visión-lenguaje y un componente Gemma 300M genera las acciones mediante flow matching. La configuración de pérdidas es flow matching 1.0, subtask 0.0 y FAST 0.0, es decir, entrenamiento exclusivamente con el objetivo de flow matching. La entrada de estado es discreta (`discrete state input: true`) y la longitud máxima de tokens es 200.

El fine-tune parte de `qualiadev/pi05-openarm-restock-sequences@727526e4` y se entrena sobre el dataset `qualiadev/cupid-v6-random-train-20261118` (LeRobot v2.1) durante 5000 pasos, con guardado cada 1000 pasos. La representación es en espacio articular: el estado son posiciones absolutas de 16 canales y las acciones son un chunk de 35 pasos a 30 Hz (1,17 s), donde 14 dimensiones son deltas respecto al estado actual y las dos pinzas son objetivos absolutos. La máscara de delta es `1111111011111110` y la anchura de acción (16) se rellena a 32 dentro del modelo. El dataset contiene datos sintéticos con contaminación de fallos en waypoints de pinza; no hay validación en robot físico.

## Capacidades

- Generación de acciones de manipulación bimanual en espacio articular para el robot openarm.
- Control a 30 Hz con chunks de 35 acciones.
- Condicionamiento por prompt de lenguaje: el servidor acepta únicamente el prompt entrenado ("Return the carton from the lower shelf to the source tote.") y rechaza cualquier otro.
- Percepción multimodal con tres cámaras RGB (vista superior y dos muñecas).
- Ejecución de una tarea concreta de pick-and-place desde estante inferior a caja de origen.
- Sin soporte de tool calling, agentes multi-paso ni capacidades multilingües documentadas.

## Casos de uso

- Estudio de contaminación de datos: comparar esta rama "random" con otras ramas del experimento CUPID v6 para medir el impacto de datos sintéticos contaminados en el aprendizaje de políticas VLA.
- Reproducción de experimentos: servir el checkpoint con el servidor openpi y replicar los rollouts en las cuatro familias de condiciones retenidas.
- Baseline de referencia: usar este checkpoint como punto de comparación fijo (paso 4999, semilla única) en estudios posteriores de robustez.
- Validación de pipelines de simulación: probar la integración de un servidor pi05 con tres cámaras y 16 canales articulares antes de desplegar políticas en entornos reales.
- Docencia e investigación en VLA: ilustrar el flujo completo de fine-tune, conversión JAX→PyTorch y servicio de una política pi0.5 sobre un robot bimanual.
- Pruebas de infraestructura: verificar el manejo de checkpoints de gran tamaño (118,2 GB) y la conversión de pesos entre frameworks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Not evaluated" y el directorio `eval/` solo contiene resultados cuando el modelo ha sido evaluado.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo ocupa 118,2 GB e incluye pesos JAX y PyTorch duplicados, por lo que el conjunto de pesos efectivo es una fracción de ese tamaño.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de los backbones (Gemma 2B + 300M en bfloat16) se requiere una GPU con al menos 16-24 GB de VRAM para inferencia, aunque no está confirmado.
- GPU de consumo: probablemente viable en RTX 4090 y similares con suficiente VRAM, sin confirmación oficial.
- Despliegue: servidor openpi (`policies/openpi/start_policy_server.sh`) con checkpoint en PyTorch; requiere conversión previa si la revisión no incluye `pytorch/`.
- Latencia y throughput: control a 30 Hz y chunks de 35 acciones (1,17 s); no se publican cifras de latencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-cupid-v6-random-20261118 | Gemma 2B + 300M | 200 tokens | Manipulación bimanual openarm (simulación) | other | Hugging Face |
| pi05-openarm-restock-sequences (base) | Gemma 2B + 300M | 200 tokens | Manipulación openarm (reposición) | no disponible | Hugging Face |
| Otras ramas CUPID v6 | no disponible | no disponible | Misma tarea, condiciones distintas | no disponible | no disponible |

No se dispone de datos de benchmarks para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Checkpoint experimental: la model card advierte que la rama de datos por sí sola no es evidencia de recuperación.
- Entrenado con una única semilla; los resultados pueden no ser representativos.
- Contaminación sintética de fallos en waypoints de pinza en los datos de entrenamiento.
- Sin validación en robot físico: solo simulación.
- Sin evaluación publicada ("Not evaluated").
- Acepta un único prompt; el servidor rechaza cualquier otro.
- Normalización heredada del modelo padre; las estadísticas numéricas por rama pueden diferir.
- Licencia "other": es necesario revisar los términos concretos antes de cualquier uso comercial.
- Idiomas soportados no documentados.
- Contexto limitado a 200 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/pi05-cupid-v6-random-20261118
- Modelo base: https://huggingface.co/qualiadev/pi05-openarm-restock-sequences
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/cupid-v6-random-train-20261118
- Revisión del dataset: https://huggingface.co/datasets/qualiadev/cupid-v6-random-train-20261118/tree/6b33191e3f68376533c01d313b0bcdd118cbfdc4
