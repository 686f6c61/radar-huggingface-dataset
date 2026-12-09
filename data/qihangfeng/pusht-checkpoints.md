# QihangFeng/pusht-checkpoints

## Resumen

`QihangFeng/pusht-checkpoints` es un repositorio de checkpoints asociado a un proyecto de investigacion sobre control robotico de tipo pushing (empuje) en el entorno PushT. No se trata de un modelo de lenguaje, sino de un conjunto de pesos y estados de entrenamiento para politicas de control: una Diffusion Policy preentrenada de LeRobot, una version afinada de la misma y un modelo Visual SAC entrenado desde cero con Stable-Baselines3. El autor es QihangFeng y el repositorio se publica bajo licencia Apache-2.0.

El contenido principal es un modelo de difusion para generacion de acciones motoras (Diffusion Policy) que parte del checkpoint `lerobot/diffusion_pusht` en la revision `84a7c23`, junto con un bloque convolucional final afinado durante 600 actualizaciones. Tambien se incluye un agente Visual SAC entrenado durante 100.000 pasos de simulador. El objetivo del proyecto es comparar y evaluar estrategias de recuperacion (recovery) ante fallos en tareas de empuje robotico.

El repositorio es relevante para investigadores en robotica y aprendizaje por refuerzo que quieran reproducir los experimentos de comparacion entre Diffusion Policy y SAC visual en PushT. No contiene un modelo de lenguaje ni capacidades de generacion de texto, por lo que las secciones habituales de una ficha de LLM se adaptan a su naturaleza como artefacto de aprendizaje automatico para control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo de difusion para acciones) y Visual SAC (Stable-Baselines3) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`), PyTorch (`final-tail.pt`, `resume.pt`), ZIP de Stable-Baselines3 (`movements-100000.zip`) |

## Arquitectura y entrenamiento

El repositorio contiene dos familias de modelos. La primera es una Diffusion Policy basada en el checkpoint de LeRobot `diffusion_pusht`, que genera trayectorias de acciones mediante un proceso de difusion condicionado por observaciones visuales del entorno PushT. Sobre este modelo se aplico un afinamiento de recuperacion que modifica unicamente el bloque convolucional final durante 600 actualizaciones; la evaluacion carga el modelo original y sustituye dicho bloque por `final-tail.pt`. Tambien existe una variante de experimento de endpoint-padding con su propio `final-tail.pt` y `resume.pt`.

La segunda familia es un agente Visual SAC entrenado desde cero con Stable-Baselines3 durante 100.000 movimientos de simulador, almacenado como `visual-sac/movements-100000.zip`. El entrenamiento se realizo en el simulador Gym-PushT. No se dispone de informacion sobre el numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO, ya que no aplica a este tipo de modelo. La innovacion destacable es la comparacion entre una politica de difusion preentrenada y afinada frente a un agente de RL clasico (SAC) entrenado desde cero en la misma tarea.

## Capacidades

- Generacion de acciones motoras para tareas de empuje robotico en el entorno PushT.
- Control visual a partir de observaciones del simulador (Diffusion Policy y Visual SAC).
- Afinamiento selectivo del bloque convolucional final para recuperacion ante fallos.
- Entrenamiento y evaluacion reproducible mediante comandos `python -m pusht evaluate` y `python -m pusht sac evaluate`.
- Comparacion entre politicas de difusion y aprendizaje por refuerzo clasico.
- No soporta generacion de texto, tool calling, agentes conversacionales ni capacidades multilingues.

## Casos de uso

- Investigacion en robotica de manipulacion: usar la Diffusion Policy preentrenada como linea base para experimentos de empuje en PushT, cargando `model.safetensors` y `config.json` directamente.
- Estudio de recuperacion ante fallos: evaluar como el bloque final afinado (`final-tail.pt`) mejora la robustez de la politica tras 600 actualizaciones, sustituyendo el bloque original en la evaluacion.
- Comparativa de algoritmos: contrastar el rendimiento de Diffusion Policy frente a Visual SAC entrenado durante 100.000 pasos para decidir que enfoque usar en un pipeline de control.
- Reproduccion de experimentos: reanudar entrenamientos desde `resume.pt` para continuar pilotos locales de afinamiento o de endpoint-padding.
- Docencia y formacion: utilizar el repositorio como ejemplo practico de integracion entre LeRobot, Stable-Baselines3 y Gym-PushT en un curso de aprendizaje por refuerzo.
- Desarrollo de agentes de control en simulacion: emplear el agente Visual SAC como punto de partida para tareas de empuje con observaciones visuales antes de transferir a un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 1,1 GB, lo que sugiere que la inferencia cabe en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: probablemente si, dado el tamano del repositorio, pero no confirmado.
- Opciones de despliegue: evaluacion mediante los comandos del paquete `pusht` (`python -m pusht evaluate`, `python -m pusht sac evaluate`); carga de pesos con LeRobot y Stable-Baselines3.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QihangFeng/pusht-checkpoints | Diffusion Policy + Visual SAC | no disponible | no aplica | Apache-2.0 | Hugging Face |
| lerobot/diffusion_pusht | Diffusion Policy | no disponible | no aplica | Apache-2.0 | Hugging Face |
| Stable-Baselines3 SAC | RL clasico | no disponible | no aplica | MIT | GitHub |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento conversacional.
- Especifico del entorno PushT y del simulador Gym-PushT; no es directamente transferible a otras tareas sin reentrenamiento.
- El afinamiento solo modifica el bloque convolucional final; el resto de la politica permanece congelada, lo que limita el alcance de la mejora.
- Los pesos afinados deben redistribuirse con la licencia Apache-2.0 y las notas del proyecto original, identificandolos como bloque final modificado.
- No se dispone de datos de benchmarks, sesgos ni evaluacion en robot real.
- Riesgo de sobreajuste al simulador y de comportamiento impredecible fuera de la distribucion de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/QihangFeng/pusht-checkpoints
- LeRobot Diffusion Policy (revision 84a7c23): https://huggingface.co/lerobot/diffusion_pusht/commit/84a7c23178445c6bbf7e1a884ff497017910f653
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Informe de fine-tuning de recuperacion: https://github.com/QihangFeng/efficient-robotic-pushing-with-diffusion-policy/blob/ec30762cc476bac7f9d5c97dc0a71e573c8ce37b/reports/recovery-pilot.md
- Comparativa Visual SAC: https://github.com/QihangFeng/efficient-robotic-pushing-with-diffusion-policy/blob/main/reports/visual-sac-comparison.md
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Gym-PushT: https://github.com/huggingface/gym-pusht
