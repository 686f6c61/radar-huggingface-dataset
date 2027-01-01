# wesleymiao/ppo-mlp-LunarLander-v2

## Resumen

`wesleymiao/ppo-mlp-LunarLander-v2` es un agente de aprendizaje por refuerzo profundo entrenado con PPO (Proximal Policy Optimization) sobre el entorno LunarLander de Gymnasium, publicado en Hugging Face por el usuario wesleymiao. No es un modelo de lenguaje ni una red generativa: es una politica neuronal pequena (`MlpPolicy` con dos capas ocultas de 256 neuronas) que mapea las 8 observaciones del estado del entorno a 4 acciones discretas de control de un modulo de aterrizaje lunar simulado.

El interes practico del repositorio es doble. Por un lado, sirve como referencia funcional de un agente PPO que alcanza una recompensa media de 278,93 (+/- 15,58) en 30 episodios deterministas, por encima del umbral de 200 que define el entorno como resuelto. Por otro, su inclusión en el `model-index` con el nombre del dataset `LunarLander-v2` (aunque fue entrenado en `LunarLander-v3`) permite que aparezca en el Hugging Face Deep RL Leaderboard.

Se trata de un artefacto de investigacion y docencia con licencia no publicada, sin pesos en formatos de inferencia estandar como safetensors o GGUF, y sin documentacion sobre sesgos, idiomas o despliegue en produccion. Su valor es didactico y comparativo, no operativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (MlpPolicy de Stable-Baselines3), dos capas ocultas de 256 neuronas, con normalizacion de observaciones mediante VecNormalize |
| Parametros totales | no disponible (no se ha publicado el conteo; un MLP de esta forma con 8 entradas y 4 salidas tiene del orden de decenas de miles de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo secuencial; el estado del entorno es un vector de observacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoint propio de Stable-Baselines3 (`wesley_lunarlander_efficiency.zip`) junto con estadisticas de normalizacion (`wesley_lunarlander_efficiency.pkl`) |

## Arquitectura y entrenamiento

El modelo es una politica PPO con red MLP de dos capas de 256 unidades entrenada con la implementacion de PPO de `stable-baselines3`. El entorno es `LunarLander-v3`, con el que se aplica normalizacion de observaciones mediante `VecNormalize`, cuya media y desviacion se almacenan en el archivo `.pkl` junto al checkpoint `.zip`. No hay informacion en la model card sobre numero de pasos de entrenamiento, semillas, hiperparametros de PPO (clip, coefiente de entropia, GAE lambda), tasa de aprendizaje ni presupuesto de computo.

La model card indica explicitamente que el dataset del `model-index` se declara como `LunarLander-v2` para compatibilidad con el Hugging Face Deep RL Leaderboard, aunque el entrenamiento y la evaluacion se realizaron sobre `LunarLander-v3`. Esta divergencia entre el entorno entrenado y el declarado en los metadatos es el principal caveat tecnico de la ficha. Tampoco se documenta ningun uso de RLHF, DPO ni innovaciones arquitectonicas adicionales.

## Capacidades

- Control de politicas en entornos de aprendizaje por refuerzo discretos: mapea un vector de 8 observaciones a 4 acciones (no encender motor, motor principal, motor lateral izquierdo, motor lateral derecho).
- Estrategia de aterrizaje: el agente aprende a orientar el modulo, frenar la caida y tocar el suelo suavemente entre las dos banderas.
- Normalizacion de observaciones integrada en el artefacto: el checkpoint incluye las estadisticas de `VecNormalize`, lo que permite reproducir el entorno de evaluacion.
- No soporta tool calling, function calling, razonamiento multi-paso encadenado, agentes LLM ni generacion de texto.
- No soporta idiomas, vision, audio ni modos de pensamiento.
- Compatibilidad con el ecosistema de Hugging Face Deep RL Leaderboard mediante el campo `model-index`.
- Cargable en Python con `stable-baselines3` siempre que se reinstancie el entorno `LunarLander-v3` y se carguen las estadisticas de normalizacion.

## Casos de uso

- Reproduccion de referencia en entornos de investigacion: sirve como linea base PPO publica para comparar algoritmos (SAC, DQN, TD3) sobre LunarLander-v3 usando la misma semantica de evaluacion de 30 episodios deterministas.
- Docencia de aprendizaje por refuerzo: el checkpoint permitira a un estudiante cargar el ZIP con `PPO.load()` y observar el comportamiento de una politica entrenada sin invertir horas de computo en el entrenamiento.
- Integracion en el Hugging Face Deep RL Leaderboard: el campo `model-index` lo hace directamente citable como resultado PPO en la tarea `LunarLander-v2` del leaderboard.
- Pruebas unitarias de pipelines de RL: su tamano minimo (repositorio de 0,0 GB) permite incluirlo en pruebas de integracion de librerias de RL sin dependencias pesadas.
- Verificacion de wrappers y normalizacion: sirve para validar que una implementacion de `VecNormalize` y `Monitor` reproduce la recompensa media declarada de 278,93 +/- 15,58.
- Experimentos de cuantizacion de politicas pequenas: aunque no se publican cuantizaciones, el modelo es pequeno un candidato para estudiar la perdida de rendimiento en politicas MLP tras cuantizar a INT8 o INT4.
- Evaluacion de robustez ante cambios de entorno: al estar entrenado en LunarLander-v3 pero declarado como v2, permite estudiar la transferencia entre versiones del mismo simulador.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados por Hugging Face):

| Tarea | Dataset declarado | Metrica | Valor | Episodios |
|---|---|---|---|---|
| Reinforcement learning | LunarLander-v2 (entrenado en LunarLander-v3) | mean_reward | 278,93 +/- 15,58 | 30 deterministas |
| Reinforcement learning | LunarLander-v2 | Cota inferior del leaderboard (mean - std) | 263,36 | 30 deterministas |
| Reinforcement learning | LunarLander-v2 | Tasa de resuelto (>= 200) | 100,0% | 30 deterministas |
| Reinforcement learning | LunarLander-v2 | Longitud media de episodio | 210,57 +/- 32,54 pasos | 30 deterministas |

No se han publicado otros resultados de benchmarks en la informacion disponible. La metrica `verified` es `false` en el `model-index`.

## Requisitos de hardware

- VRAM estimada: practicamente despreciable. Una politica MLP de dos capas de 256 neuronas en float32 ocupa decenas de kilobytes; no se publica estimacion oficial.
- GPU recomendadas: no se requiere GPU; el modelo se ejecuta en CPU en milisegundos por paso. Cualquier GPU consumer moderna (GTX 1060, RTX 3060, RTX 4090) es sobredimensionada para este caso.
- Cabe en cualquier GPU consumer y en CPU sin aceleracion. El cuello de botella no sera el modelo sino el entorno Gymnasium.
- Opciones de despliegue: unicamente la libreria `stable-baselines3` (carga con `PPO.load()`); no hay exportacion a safetensors, GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI, puesto que no es un modelo de lenguaje.
- Latencia y throughput: no se publican datos oficiales. La latencia por inferencia de la politica es del orden de microsegundos en CPU; el tiempo total de un episodio de ~210 pasos incluye el coste del entorno y no se documenta numericamente.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesleymiao/ppo-mlp-LunarLander-v2 | PPO | LunarLander-v3 (declarado v2) | 278,93 +/- 15,58 | no disponible | Hugging Face, checkpoint SB3 |
| Potenciales agentes PPO de la Deep RL Leaderboard | PPO | LunarLander-v2 | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| Algoritmos alternativos (SAC, DQN, TD3) sobre LunarLander | no disponible | LunarLander-v2/v3 | no disponible en la informacion proporcionada | no disponible | no disponible |

No se dispone de tablas comparativas oficiales en la informacion proporcionada, por lo que no se ofrecen cifras de terceros. Cualquier comparacion cuantitativa con otros agentes de la leaderboard debe obtenerse de la propia leaderboard de Hugging Face.

## Limitaciones y advertencias

- Desajuste de metadatos: el modelo se entrena y evalua en LunarLander-v3, pero el `model-index` declara LunarLander-v2. Cualquier comparacion contra baselines de v2 puede no ser justa.
- Metrica no verificada: el resultado `mean_reward = 278,93 +/- 15,58` tiene `verified: false` en el `model-index`; Hungging Face no lo ha replicado.
- Licencia no declarada: la ausencia de licencia impide determinar si el uso comercial esta permitido; hay que asumir precaucion hasta que el autor la publique.
- Sin conteo de parametros, sin informacion de semillas, sin hiperparametros detallados y sin presupuesto computacional: la reproducibilidad es parcial.
- Sin sesgos de idioma ni de datos textuales por ser un agente de RL, pero si hereda las limitaciones del simulador: cualquier cambio en la fisica de LunarLander o en la definicion de recompensas invalidara el agente.
- No es un modelo generativo: no puede responder preguntas, generar texto ni integrarse en aplicaciones de chat o RAG.
- No se ha auditado el comportamiento en entornos diferentes al de entrenamiento; la generalizacion fuera del dominio LunarLander es nula por diseno.
- Riesgo de dependencia de `VecNormalize`: si se carga el checkpoint sin el archivo `.pkl` de estadisticas, el rendimiento caera drasticamente.

## Enlaces

- Hugging Face: https://huggingface.co/wesleymiao/ppo-mlp-LunarLander-v2
- Deep RL Leaderboard de Hugging Face: no disponible en la informacion proporcionada (el modelo apunta a la leaderboard mediante el `model-index`).
- Repositorio de Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Entorno LunarLander (Gymnasium): https://gymnasium.farama.org/environments/box2d/lunar_lander/
- Paper de PPO (Schulman et al.): no se enlaza en la model card; referencia habitual https://arxiv.org/abs/1707.06347
- Demo publica: no disponible
