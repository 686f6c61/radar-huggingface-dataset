# Panda512/rokae_smolvla_source_x_6epoch

## Resumen

rokae_smolvla_source_x_6epoch es un checkpoint de política robótica (vision-language-action, VLA) derivado de SmolVLA, publicado por el usuario Panda512 en Hugging Face. No se trata de un modelo de lenguaje generalista, sino de un ajuste fino orientado al control de un brazo robótico dual Rokae, entrenado sobre el paquete de datos `source_x` con 1.300 segmentos cross-source y 10 tareas de flujo que incluyen variantes de disposición de objetos (pan y taza intercambiados).

El checkpoint corresponde a la época 6 de entrenamiento (aproximadamente el paso 37.260), con una pérdida de flow matching de `fm_mse ≈ 0.0125`. Se distribuye como delta de 664 MiB en BF16 para el backbone y FP32 para proyecciones y el codificador de condicionamiento, y está pensado para cargarse junto con el bundle de inferencia `rokae_smolvla_1208`.

Su relevancia es acotada pero concreta: demuestra un flujo de trabajo de ajuste fino de SmolVLA sobre hardware Rokae con condicionamiento estructurado por slots de habilidad y enmascarado de cámaras, útil para investigadores en manipulación robótica que quieran reproducir o extender el pipeline. No es un modelo para uso general ni para despliegue en producción fuera de ese contexto robótico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (VLM SmolVLM2-500M-Video-Instruct + vision encoder + action expert) |
| Parametros totales | no disponible (346,3 M parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en BF16 backbone + FP32 proyecciones/codificador) |
| Idiomas soportados | no disponible (condicionamiento por frases de tarea, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | checkpoint delta `delta_v1` (`.pt`), 664 MiB |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base` (revision `c83c3163b8ca9b7e67c509fffd9121e66cb96205`) y utiliza como tokenizer y configuración de VLM `HuggingFaceTB/SmolVLM2-500M-Video-Instruct`. La política combina un VLM con un vision encoder y un action expert, todos descongelados durante el entrenamiento (346,3 M parámetros entrenables). El condicionamiento se realiza mediante 54 slots estructurados de habilidad (`arm/shared/skill/pos/obj`) que se proyectan en 5 tokens de prefijo, junto con una frase de tarea a nivel de flujo.

El entrenamiento se llevó a cabo sobre el paquete `source_x`, con 1.300 segmentos cross-source y 10 tareas de flujo, incluyendo una variante con pan y taza intercambiados. Se aplicó enmascarado de cámaras: para habilidades públicas (`approach`, `transport`) con `public_all_p = 0.8` (en inferencia se enmascaran las 3 cámaras), y para habilidades privadas un anidamiento de `0.15 / 0.05`. Además, se aisló el brazo inactivo poniendo a cero sus 15 dimensiones de estado y calculando la pérdida solo sobre las 15 dimensiones del brazo ejecutor. El batch efectivo fue de 32 (`16x2`) con `chunk_size = 40`, y el checkpoint corresponde a la época 6 (paso ~37.260, `fm_mse ≈ 0.0125`).

## Capacidades

- Control de un brazo robótico dual Rokae mediante políticas VLA entrenadas con flow matching.
- Ejecución de habilidades estructuradas como `approach` y `transport`, con slots de condicionamiento por brazo, posición, objeto y habilidad.
- Condicionamiento por frase de tarea a nivel de flujo para seleccionar entre las 10 tareas de flujo del paquete `source_x`.
- Aislamiento de brazo único: el brazo inactivo se neutraliza y la pérdida se calcula solo sobre el brazo ejecutor.
- Robustez parcial a oclusión de cámaras gracias al enmascarado de cámaras durante el entrenamiento (hasta las 3 cámaras enmascaradas en inferencia para habilidades públicas).
- Integración con el ecosistema LeRobot para carga y ejecución de políticas.
- No se documentan capacidades de generación de texto generalista, código, matemáticas, tool calling ni agentes multi-paso.

## Casos de uso

- Manipulación robótica de laboratorio: el checkpoint permite reproducir experimentos de agarre y transporte con un brazo Rokae dual, cargándolo con `ROKAE_CKPT` y ejecutando `run.py x2 --7 ins transport` para la tarea de transporte.
- Investigación en VLA: sirve como punto de partida para estudiar el efecto del condicionamiento por slots de habilidad y del enmascarado de cámaras en el rendimiento de SmolVLA sobre hardware Rokae.
- Evaluación de robustez a oclusión: al enmascarar las 3 cámaras en habilidades públicas, permite medir cuánto depende la política de la información visual frente al estado propioceptivo y la frase de tarea.
- Ajuste fino incremental: al ser un delta de 664 MiB sobre `smolvla_base`, facilita experimentos de continuación de entrenamiento sin redistribuir el modelo completo.
- Docencia y demos de robótica: el bundle de inferencia `rokae_smolvla_1208` con `selfcheck.py` y `run.py` permite validar la política en un entorno controlado con comandos concretos.
- Benchmarking interno de políticas VLA: la pérdida `fm_mse ≈ 0.0125` en la época 6 sirve como referencia para comparar variantes de entrenamiento sobre el mismo paquete `source_x`.
- Pruebas de selección de brazo: el aislamiento de brazo único permite evaluar políticas que solo actúan con un brazo mientras el otro permanece inactivo, útil en tareas de ensamblaje con un solo efector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la pérdida de entrenamiento `fm_mse ≈ 0.0125` en la época 6 (paso ~37.260), que no es comparable con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint delta ocupa 664 MiB, pero requiere cargar el modelo base `lerobot/smolvla_base` y el VLM `SmolVLM2-500M-Video-Instruct`, por lo que el consumo total será mayor.
- GPU recomendadas: no disponible. Por el tamaño del VLM subyacente (500M) es plausible que quepa en GPUs de consumo, pero no se documenta.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: ecosistema LeRobot mediante `selfcheck.py` y `run.py` del bundle `rokae_smolvla_1208`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rokae_smolvla_source_x_6epoch | 346,3 M entrenables | no disponible | VLA robótica (Rokae dual) | no disponible | Hugging Face (0 descargas) |
| lerobot/smolvla_base | no disponible | no disponible | VLA robótica base | no disponible | Hugging Face (modelo base) |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct | ~500 M | no disponible | VLM generalista | no disponible | Hugging Face (solo VLM, no política) |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente específico: entrenado para un brazo Rokae dual y el paquete `source_x`; no es transferible directamente a otro hardware o conjunto de tareas sin reentrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; el modelo base y el VLM subyacente tienen sus propias condiciones que deben verificarse por separado.
- Sin métricas de evaluación publicadas: solo se reporta la pérdida de entrenamiento, insuficiente para estimar el éxito en tareas reales.
- Dependencia del bundle de inferencia `rokae_smolvla_1208`: el checkpoint no es autónomo y requiere scripts y configuración externos.
- Riesgo de sobreajuste al layout de entrenamiento: las 10 tareas de flujo incluyen una variante con pan y taza intercambiados, pero no se documenta generalización a disposiciones no vistas.
- Enmascarado de cámaras en inferencia para habilidades públicas: puede degradar el rendimiento si el entorno real difiere del supuesto de entrenamiento.
- Idiomas no especificados: las frases de tarea del condicionamiento podrían estar solo en el idioma del dataset, sin soporte multilingüe confirmado.
- Sin datos de sesgos, alucinación o robustez fuera del dominio robótico; no aplica el marco habitual de modelos de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Panda512/rokae_smolvla_source_x_6epoch
- Modelo base de política: https://huggingface.co/lerobot/smolvla_base
- VLM tokenizer/config: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
