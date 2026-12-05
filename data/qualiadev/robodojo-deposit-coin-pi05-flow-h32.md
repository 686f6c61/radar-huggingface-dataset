# qualiadev/robodojo-deposit-coin-pi05-flow-h32

## Resumen

`qualiadev/robodojo-deposit-coin-pi05-flow-h32` es un ajuste fino del modelo visión-lenguaje-acción pi0.5 (`lerobot/pi05_base`) especializado en una única tarea de manipulación robótica: recoger una moneda de un soporte e insertarla en una hucha. Lo desarrolla el usuario `qualiadev` como banco de pruebas para políticas de investigación dentro del simulador RoboDojo, sobre un robot bimanual ARX X5 con tres cámaras (cabeza y dos muñecas) y control en espacio de articulaciones.

El modelo parte de la arquitectura pi05 de Physical Intelligence, que combina un backbone Gemma 2B con un experto de acción Gemma 300M y se entrena con flow matching. En este caso solo se activa la pérdida de flow matching (subtask y FAST a 0.0), y las acciones se representan como deltas de 12 dimensiones respecto al estado actual más las dos pinzas en valor absoluto, en chunks de 32 pasos a 25 Hz.

Es relevante como referencia reproducible de ajuste fino VLA en simulación: incluye pesos en JAX y PyTorch (safetensors), estadísticas de normalización, el registro legible por máquina `checkpoint.json` y un servidor de política listo para evaluar. No obstante, es un artefacto de evaluación, no un modelo de producción: no se ha evaluado y el autor prohíbe explícitamente su despliegue en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (vision-language-action): Gemma 2B + experto de acción Gemma 300M, bfloat16 |
| Parametros totales | no disponible (composición 2B + 300M según model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 200 tokens máximos de entrada |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; safetensors y JAX) |
| Idiomas soportados | no disponible (prompts de instrucción en inglés) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors (PyTorch) y params JAX; repo de 118 GB |
| Cámaras de entrada | 3: `base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb` |
| Estado | 14 dimensiones (6 articulaciones + pinza por brazo) |
| Acciones | chunk de 32 pasos, 14 dimensiones (12 deltas + 2 pinzas absolutas), máscara de delta `11111101111110` |
| Frecuencia de control | 25 Hz (chunk de 1,28 s) |
| Pérdidas | flow matching 1.0, subtask 0.0, FAST 0.0 |
| Entrada de estado | discreta (discrete state input: True) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura pi05 de `lerobot/pi05_base`: un transformer que combina un modelo de lenguaje Gemma 2B como backbone visión-lenguaje con un experto de acción Gemma 300M que genera secuencias de acciones mediante flow matching. Las tres cámaras se mapean a los slots del modelo (`base_0_rgb` desde `observation.images.context`, `left_wrist_0_rgb` desde `wrist_left` y `right_wrist_0_rgb` desde `wrist_right`) sin recorte adicional. El estado se introduce de forma discreta y las acciones se emiten como chunk de 32 pasos, con 12 dimensiones relativas al estado consultado y las dos pinzas en valor absoluto; el servidor reconstruye los objetivos absolutos sumando el estado a cada delta.

El ajuste fino se realizó sobre el dataset `qualiadev/robodojo-deposit-coin` (LeRobot v2.1, revisión `a62fd7cd0afbf3e69e58a80eccd663e0bb37635d`), con 100 episodios expertos y 18.366 fotogramas generados en Isaac Sim. El entrenamiento corrió 10.000 pasos con batch 32 (unas 17,4 épocas) partiendo de la receta de robot real `configs/ml-391-smallbox-subtask-h32-a100.yaml`, y el checkpoint final es el paso 9999. La única pérdida activa es flow matching; no se emplearon RLHF, DPO ni pérdidas auxiliares de subtarea o FAST. La conversión JAX→PyTorch se hizo con el conversor de openpi y se conservan ambos formatos.

## Capacidades

- Generación de acciones de manipulación bimanual en espacio de articulaciones a partir de observaciones visuales y una instrucción en lenguaje natural.
- Control de un robot dual ARX X5 con 14 grados de libertad (6 articulaciones más pinza por brazo).
- Condicionamiento por prompt: acepta exactamente un prompt de entrenamiento ("Pick up the coin from the holder and insert it precisely into the coin bank."); el servidor rechaza cualquier otro.
- Percepción multimodal con tres cámaras simultáneas (cabeza y dos muñecas).
- Predicción de chunks de 32 acciones a 25 Hz para ejecución en bucle cerrado.
- Integración con el simulador RoboDojo mediante un servidor de política que anuncia automáticamente cámaras, recortes, fps y prompts desde `checkpoint.json`.
- No dispone de tool calling, razonamiento multi-paso genérico, capacidades de audio ni modo de pensamiento; su alcance es estrictamente la política de acción.

## Casos de uso

- Evaluación de referencia en RoboDojo: sirve como línea base para comparar políticas de investigación en la tarea deposit_coin con el robot dual ARX X5, usando el servidor de política incluido y el checkpoint del paso 9999.
- Reproducción de experimentos de ajuste fino VLA: el repo incluye `checkpoint.json`, configuración de entrenamiento, estadísticas de normalización y pesos en dos formatos, lo que permite replicar el pipeline con openpi.
- Estudio de representaciones de acción en espacio de articulaciones: útil para analizar cómo se comportan los deltas relativos frente a objetivos absolutos en tareas de inserción fina.
- Investigación en manipulación bimanual simulada: el modelo coordina dos brazos con pinzas independientes, lo que permite estudiar sincronización y precisión en inserción de objetos.
- Pruebas de infraestructura de despliegue openpi: el servidor lee toda la configuración del checkpoint, por lo que es un caso práctico para validar pipelines de servicio de políticas sin configuración manual de puente.
- Docencia y divulgación sobre VLA: al ser una tarea única y acotada, resulta un ejemplo didáctico de cómo se estructura un ajuste fino de pi05 con flow matching y control a 25 Hz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "Not evaluated" y el directorio `eval/` solo contiene resultados cuando se han evaluado, lo que no es el caso.

## Requisitos de hardware

- El repo ocupa 118 GB, pero el checkpoint en bfloat16 corresponde a la composición 2B + 300M parámetros; no se detalla el tamaño exacto de los pesos en la información disponible.
- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del backbone (unos 2,3B parámetros en bf16) se sitúa en el rango de varias decenas de GB, aunque el dato no está confirmado.
- GPU recomendadas: no especificadas; por el formato bfloat16 y la naturaleza del servidor openpi, se requiere una GPU con soporte bf16 (A100, H100 o equivalentes). No se confirma compatibilidad con RTX 4090.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: servidor de política de openpi (`start_policy_server.sh`) con pesos PyTorch en `pytorch/`; también se conservan pesos JAX en `params/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la frecuencia de control es de 25 Hz con chunks de 32 acciones (1,28 s por chunk).

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas comparables en la información proporcionada. Como referencias de la misma familia se pueden citar:

| Modelo | Base | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robodojo-deposit-coin-pi05-flow-h32 | pi05 (Gemma 2B + 300M) | deposit_coin, dual ARX X5 | 200 tokens | other | Hugging Face |
| lerobot/pi05_base | pi05 | política VLA general | no disponible | no disponible | Hugging Face |
| Otras políticas RoboDojo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información disponible modelos comparables con parámetros, contexto y rendimiento verificables para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo simulación: entrenado y pensado para Isaac Sim y RoboDojo; el autor indica explícitamente que no se entrene ni pruebe en robot real y que no se despliegue en hardware.
- Tarea única: únicamente resuelve deposit_coin con el robot dual ARX X5 y las tres cámaras especificadas.
- Dataset reducido: 100 demostraciones expertas y 18.366 fotogramas, lo que limita la generalización.
- Sin evaluación: no hay resultados de benchmarks ni métricas de éxito publicadas; el rendimiento real en la tarea es desconocido.
- Prompt restringido: el servidor rechaza cualquier instrucción distinta de la de entrenamiento, por lo que no admite variaciones de lenguaje.
- Licencia "other": no se detallan los términos comerciales; es necesario consultar las condiciones del autor y del modelo base `lerobot/pi05_base` antes de cualquier uso.
- Riesgo de sobreajuste al simulador: las políticas entrenadas en simulación pueden no transferir a entornos reales por diferencias de dinámica, iluminación y calibración.
- Idiomas: no se documenta soporte multilingüe; los prompts están en inglés.
- Alucinación: al ser una política de acción, el riesgo se manifiesta como acciones inconsistentes o inseguras, no como texto inventado; sin evaluación no puede cuantificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robodojo-deposit-coin-pi05-flow-h32
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/robodojo-deposit-coin/tree/a62fd7cd0afbf3e69e58a80eccd663e0bb37635d
- Modelo base: https://huggingface.co/lerobot/pi05_base
