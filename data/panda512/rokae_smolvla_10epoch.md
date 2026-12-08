# Panda512/rokae_smolvla_10epoch

## Resumen

`rokae_smolvla_10epoch` es un checkpoint de ajuste fino (fine-tuning) de la política robótica SmolVLA, publicado por el usuario Panda512 en Hugging Face. Se trata de un delta de pesos de 664 MiB (backbone en BF16 y proyecciones/codificador de condición en FP32) que representa la época 10 (final) del entrenamiento de un modelo SmolVLA adaptado a un entorno de doble brazo Rokae. El modelo base es `lerobot/smolvla_base`, y el componente de visión-lenguaje es `HuggingFaceTB/SmolVLM2-500M-Video-Instruct`.

El problema que resuelve es la generación de acciones motoras (políticas de imitación) para un robot de doble brazo en tareas de manipulación estructuradas, mediante flow matching condicionado por instrucciones de tarea y por "slots" de habilidad de 54 dimensiones. Es relevante para la comunidad de robótica de código abierto porque demuestra un flujo de trabajo completo de ajuste fino sobre SmolVLA con enmascaramiento de cámaras, aislamiento de brazo inactivo y condicionamiento estructurado, todo ello sobre un modelo compacto (346,3 M parámetros entrenables) que puede ejecutarse en hardware modesto.

El checkpoint se distribuye como delta sobre el bundle de inferencia `rokae_smolvla_1208` y está pensado para reproducir el comportamiento entrenado en el paquete de datos `source_s` (1.000 segmentos, 153.394 fotogramas, 8 tareas de flujo). No se dispone de información sobre licencia, idiomas ni benchmarks públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (VLM SmolVLM2-500M + Vision + Action Expert, flow matching) |
| Parametros totales | no disponible (346,3 M entrenables en el ajuste) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (delta en BF16 para backbone, FP32 para proyecciones y codificador de condición) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch (`.pt`), delta `delta_v1` de 664 MiB |
| Tamano del repo | 0,7 GB |
| Modelo base | `lerobot/smolvla_base` (revision `c83c3163b8ca9b7e67c509fffd9121e66cb96205`) |
| VLM de referencia | `HuggingFaceTB/SmolVLM2-500M-Video-Instruct` |
| Biblioteca | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA: un backbone de visión-lenguaje (SmolVLM2-500M-Video-Instruct) que procesa observaciones visuales y la instrucción de tarea, combinado con un "Action Expert" que genera secuencias de acciones mediante flow matching. El condicionamiento es doble: por un lado, 54 dimensiones de "slots" de habilidad estructurados (arm/shared/skill/pos/obj) que se proyectan a 5 tokens de prefijo; por otro, una frase de tarea a nivel de flujo. El tamaño de chunk de acción es 40.

El entrenamiento se realizó sobre el paquete `source_s` (1.000 segmentos, 153.394 fotogramas, 8 tareas de flujo), con el VLM, la visión y el Action Expert descongelados (346,3 M parámetros entrenables), batch efectivo de 32 (16x2) y LR coseno de 1e-4 a 2,5e-6. Se aplicó enmascaramiento de cámaras: para habilidades públicas (`approach`, `transport`) con `public_all_p = 0.8` (en inferencia se enmascaran las 3 cámaras), y para habilidades privadas con anidamiento `0.15 / 0.05`. Además, se aplicó aislamiento de brazo único: el estado del brazo inactivo (15 dims) se pone a cero y la pérdida se calcula solo sobre las 15 dimensiones del brazo ejecutor. La época final (10) alcanzó `fm_mse ≈ 0.007–0.008` en el paso 47.940.

## Capacidades

- Generación de políticas de acción robótica para un robot de doble brazo Rokae, condicionadas por instrucción de tarea y slots de habilidad.
- Ejecución de 8 tareas de flujo entrenadas (manipulación estructurada con habilidades públicas y privadas).
- Enmascaramiento de cámaras en inferencia para habilidades públicas (las 3 cámaras enmascaradas), lo que permite robustez ante ausencia de visión.
- Aislamiento de brazo único: el modelo puede operar con un solo brazo mientras el otro permanece inactivo (estado a cero).
- Condicionamiento estructurado mediante 54 dimensiones de skill slots y frase de tarea.
- No se dispone de información sobre tool calling, agentes, capacidades multilingües ni modo thinking; el modelo es específicamente de robótica, no de texto general.

## Casos de uso

- Manipulación de doble brazo en laboratorio: el modelo genera trayectorias de acción para tareas de aproximación y transporte, usando el condicionamiento por slots para seleccionar brazo, objeto y posición. Es adecuado por su entrenamiento específico en el paquete `source_s`.
- Automatización de picking y placing: con la habilidad `approach` y `transport` entrenadas y el enmascaramiento de cámaras, el modelo puede operar en entornos donde la visión no está disponible o es ruidosa.
- Investigación en imitación robótica: sirve como checkpoint de referencia para reproducir el entrenamiento SmolVLA con flow matching y comparar variantes de condicionamiento estructurado.
- Despliegue en hardware de gama media: al ser un delta de 664 MiB sobre SmolVLA-base (346,3 M parámetros entrenables), puede ejecutarse en GPUs de consumo para experimentación en laboratorio.
- Tareas de un solo brazo con brazo inactivo: el aislamiento de brazo permite usarlo en configuraciones donde solo un brazo está operativo, con el otro en estado cero.
- Evaluación de robustez ante oclusión: el enmascaramiento de cámaras en inferencia permite probar políticas en escenarios de visión degradada.
- Reproducción de experimentos: el checkpoint final (época 10) permite reproducir los resultados del entrenamiento con el bundle `rokae_smolvla_1208` mediante `selfcheck.py` y `run.py`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es la pérdida de flow matching en entrenamiento: `fm_mse ≈ 0.007–0.008` en el paso 47.940 (época 10).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el delta es de 664 MiB y el modelo base SmolVLA (VLM de 500M + Action Expert) requiere típicamente entre 2 y 4 GB en BF16/FP16, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible. Por el tamaño del modelo (346,3 M parámetros entrenables), es plausible en GPUs de consumo como RTX 3060/4060/4090, pero no se confirma.
- ¿Cabe en consumer GPU? Probablemente sí, dado el tamaño del modelo base, pero no se dispone de confirmación oficial.
- Opciones de despliegue: biblioteca `lerobot` con el bundle de inferencia `rokae_smolvla_1208` (`selfcheck.py`, `run.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `rokae_smolvla_10epoch` | 346,3 M entrenables (delta sobre SmolVLA) | no disponible | no disponible | Hugging Face (repo 0,7 GB) | Checkpoint de robótica Rokae dual-arm |
| `lerobot/smolvla_base` | ~500M VLM + Action Expert | no disponible | no disponible | Hugging Face | Modelo base de SmolVLA |
| `HuggingFaceTB/SmolVLM2-500M-Video-Instruct` | ~500M | no disponible | no disponible | Hugging Face | VLM de referencia usado como backbone |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo está entrenado en un dataset específico (`source_s`) y puede no generalizar fuera de ese dominio.
- Riesgo de alucinación: en robótica, el equivalente es la generación de acciones no válidas o inseguras fuera de la distribución de entrenamiento; no hay evaluación pública de robustez.
- Limitaciones de contexto o idioma: no se dispone de información sobre longitud de contexto ni idiomas; el condicionamiento es por frase de tarea y slots, no por diálogo libre.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar el uso comercial. Es un riesgo importante para producción.
- Caveat de producción: el checkpoint es un delta (`delta_v1`) que requiere el bundle de inferencia `rokae_smolvla_1208` y el modelo base `lerobot/smolvla_base` en la revisión indicada; no es autónomo.
- El modelo está especializado en un robot Rokae de doble brazo; no es transferible directamente a otras morfologías sin reentrenamiento.
- El enmascaramiento de cámaras en inferencia para habilidades públicas implica que el modelo opera sin visión en esos casos, lo que puede limitar la precisión.
- No hay información sobre cuantizaciones, por lo que el despliegue en hardware limitado requiere validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Panda512/rokae_smolvla_10epoch
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- VLM de referencia: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Biblioteca LeRobot: https://github.com/huggingface/lerobot
- Bundle de inferencia `rokae_smolvla_1208`: no disponible como enlace público en la información proporcionada.
