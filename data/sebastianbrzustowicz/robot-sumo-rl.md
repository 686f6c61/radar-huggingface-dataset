# sebastianbrzustowicz/robot-sumo-rl

## Resumen

Robot Sumo RL es un paquete de políticas de aprendizaje por refuerzo entrenadas para controlar un robot en un entorno simulado de sumo. Lo desarrolla Sebastian Brzustowicz y se publica en Hugging Face como `sebastianbrzustowicz/robot-sumo-rl`. El repositorio incluye tres checkpoints independientes en PyTorch (SAC, PPO y A2C) que reciben un vector de 11 observaciones y devuelven dos acciones continuas normalizadas en el rango [-1, 1]: velocidad de avance y tasa de giro.

El problema que resuelve es el control continuo de un agente en un entorno competitivo de dos robots, entrenado mediante self-play y recompensas con forma (shaped rewards). Es relevante como ejemplo reproducible de un pipeline completo de RL para robótica sim2sim: observaciones normalizadas, acciones continuas acotadas, selección de checkpoints mediante torneo y artefactos en SafeTensors con metadatos de configuración.

No es un modelo de lenguaje: no tiene parámetros de lenguaje, ni contexto textual, ni capacidades multilingües. Su "tamaño" es el de redes neuronales pequeñas de política y crítico, y el repositorio ocupa 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de política y crítico en PyTorch para control continuo (SAC, PPO, A2C) |
| Parametros totales | No disponible en la información proporcionada (los recuentos están en `config.json`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de 11 observaciones por paso) |
| Tipos de cuantizacion | No disponible (pesos en SafeTensors sin cuantización documentada) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | MIT para los pesos; el código del repositorio y el entrenamiento usan Robot-Sumo-RL Source-Available License (No AI Use) |
| Formato de pesos | SafeTensors (`weights/sac.safetensors`, `weights/ppo.safetensors`, `weights/a2c.safetensors`) |

## Arquitectura y entrenamiento

Cada checkpoint es una política de control continuo entrenada con un algoritmo distinto: SAC (Soft Actor-Critic), PPO (Proximal Policy Optimization) y A2C (Advantage Actor-Critic). La entrada es un vector de 11 características definido por el simulador `sumo_env.py`: velocidad lineal forward y lateral normalizadas por la velocidad máxima, velocidad angular normalizada por la tasa máxima de giro, heading global en seno y coseno, distancia al oponente normalizada por el diámetro de la arena, rumbo al oponente en seno y coseno, distancia del centro del robot al borde del ring normalizada por el radio, y rumbo al centro de la arena en seno y coseno. La salida son dos objetivos normalizados en [-1, 1]: avance y giro.

El entrenamiento se realizó con self-play y recompensas con forma en el proyecto fuente Robot-Sumo-RL. Los tres checkpoints publicados son los que obtuvieron la mejor puntuación de partido en su grupo dentro de un torneo de selección de 7.200 combates simulados con nueve candidatos. Cada uno de los 36 pares jugó 100 orientaciones iniciales dos veces, intercambiando lados; cada checkpoint disputó 1.600 combates contra ocho oponentes. Se otorga victoria cuando el oponente cruza el borde del ring y se cuenta empate si el combate sigue en marcha a los 1.000 pasos. La puntuación es el porcentaje de puntos disponibles (1 por victoria, 0,5 por empate). Las semillas de NumPy 42000–42099 controlan la orientación inicial y las de PyTorch 71000–71099 controlan el muestreo. Los ficheros SafeTensors conservan todos los tensores del checkpoint, incluidos los pesos del crítico.

## Capacidades

- Control continuo de un robot en un entorno de sumo simulado con dos acciones (avance y giro) normalizadas en [-1, 1].
- Inferencia por lotes: `Policy` acepta un vector de forma `(11,)` o un lote `(N, 11)`.
- Tres políticas alternativas seleccionables por algoritmo (SAC, PPO, A2C) para controlar un robot o enfrentar dos políticas entre sí.
- SAC y PPO devuelven la media "squashed"; A2C muestrea una gaussiana y recorta la acción, con opción `sample_a2c=False` para usar la media.
- Ejecución en CPU con Python 3.10+ y PyTorch; no requiere GPU.
- No soporta tool calling, agentes multi-paso, razonamiento textual, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje por refuerzo: comparar SAC, PPO y A2C bajo el mismo entorno y protocolo de evaluación, usando los checkpoints como línea base reproducible.
- Sim2sim de robótica: validar políticas de control continuo en un simulador ligero antes de portarlas a un simulador físico o a un robot real de dos ruedas.
- Benchmark de selección de políticas: reproducir el torneo de 7.200 combates con las semillas documentadas para estudiar variabilidad y robustez frente a orientaciones iniciales.
- Self-play y entrenamiento adversarial: cargar dos políticas del repositorio y enfrentarlas para generar datos de oponentes o evaluar estrategias.
- Docencia y formación: ejemplo completo y pequeño de un pipeline de RL (observaciones normalizadas, acciones acotadas, checkpoints en SafeTensors, métricas de torneo) ejecutable en CPU.
- Prototipado de controladores reactivos: usar la política SAC (77,34 % de puntuación en el torneo) como controlador base para tareas de persecución y empuje en arena circular.
- Evaluación de robustez: medir cómo cambia el rendimiento al variar física, posiciones iniciales o muestreo de acciones, tal como advierte la model card.

## Benchmarks y rendimiento

Resultados del torneo de selección publicado en la model card (7.200 combates, nueve candidatos, cada checkpoint con 1.600 combates contra ocho oponentes):

| Algoritmo | Checkpoint | Victorias | Empates | Derrotas | Puntuación |
|---|---|---:|---:|---:|---:|
| SAC | v23 | 1090 | 295 | 215 | 77,34 % |
| PPO | v43 | 958 | 366 | 276 | 71,31 % |
| A2C | v426 | 220 | 242 | 1138 | 21,31 % |

La puntuación es el porcentaje de puntos disponibles (1 por victoria, 0,5 por empate) y es un benchmark distinto del ranking Elo histórico. Los resultados aplican al conjunto de candidatos y a la configuración de simulación descritos; el rendimiento puede cambiar con otros oponentes, física, posiciones iniciales o muestreo de acciones. Las políticas solo se han evaluado en simulación. Los totales por checkpoint están en `metrics.json` y los resultados por pares en `matches.json`.

## Requisitos de hardware

- VRAM: no aplica; las políticas son redes pequeñas y la inferencia se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna es suficiente para inferencia; el entrenamiento original no se distribuye en este repositorio.
- Cabe en GPU consumer: sí, aunque no es necesario; el coste de cómputo es mínimo.
- Opciones de despliegue: script `predict.py` incluido, con `Policy("sac"|"ppo"|"a2c")`; también carga directa de los SafeTensors con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La ejecución de referencia del torneo usó Python 3.12, PyTorch 2.14.1 en CPU, NumPy 2.5.4 y Pygame 2.6.1, con 8 workers para el benchmark.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos o repositorios en la información disponible. La única comparación interna es entre los tres algoritmos del propio repositorio:

| Modelo | Algoritmo | Entrada | Salida | Puntuación en torneo | Licencia |
|---|---|---|---|---|---|
| robot-sumo-rl (SAC v23) | SAC | 11 observaciones | 2 acciones en [-1, 1] | 77,34 % | MIT (pesos) |
| robot-sumo-rl (PPO v43) | PPO | 11 observaciones | 2 acciones en [-1, 1] | 71,31 % | MIT (pesos) |
| robot-sumo-rl (A2C v426) | A2C | 11 observaciones | 2 acciones en [-1, 1] | 21,31 % | MIT (pesos) |

## Limitaciones y advertencias

- Solo se ha evaluado en simulación; no hay validación en robot físico ni en otro simulador.
- El rendimiento depende del conjunto de candidatos del torneo y de la configuración de física y posiciones iniciales; puede degradarse fuera de ese entorno.
- Las diferencias en coma flotante pueden afectar a trayectorias largas, según advierte la model card.
- El checkpoint A2C tiene un rendimiento muy inferior (21,31 %) y muestrea acciones de forma estocástica por defecto, lo que introduce variabilidad.
- Licencia dividida: los pesos son MIT, pero los scripts del repositorio y el código de entrenamiento original usan Robot-Sumo-RL Source-Available License (No AI Use), con restricciones para uso en IA. Revisar antes de uso comercial o de reentrenamiento.
- No es un modelo de lenguaje: no tiene capacidades textuales, multilingües ni de razonamiento; no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Los recuentos de parámetros no están en la información proporcionada; están en `config.json` del repositorio.
- No se documentan sesgos ni riesgos de alucinación en el sentido habitual de modelos generativos; el riesgo principal es de generalización fuera del entorno simulado.

## Enlaces

- Hugging Face: https://huggingface.co/sebastianbrzustowicz/robot-sumo-rl
- Proyecto fuente (GitHub): https://github.com/sebastianbrzustowicz/Robot-Sumo-RL
- Simulador (`sumo_env.py`, revisión fijada): https://github.com/sebastianbrzustowicz/Robot-Sumo-RL/blob/b0b6012c878eb32d798418b78f73599134efe844/src/env/sumo_env.py
- Árbol del proyecto en la revisión fijada: https://github.com/sebastianbrzustowicz/Robot-Sumo-RL/tree/b0b6012c878eb32d798418b78f73599134efe844
- Pesos SAC: https://huggingface.co/sebastianbrzustowicz/robot-sumo-rl/blob/main/weights/sac.safetensors
- Pesos PPO: https://huggingface.co/sebastianbrzustowicz/robot-sumo-rl/blob/main/weights/ppo.safetensors
- Pesos A2C: https://huggingface.co/sebastianbrzustowicz/robot-sumo-rl/blob/main/weights/a2c.safetensors
- Configuración: https://huggingface.co/sebastianbrzustowicz/robot-sumo-rl/blob/main/config.json
- Métricas por checkpoint: https://huggingface.co/sebastianbrzustowicz/robot-sumo-rl/blob/main/metrics.json
- Resultados por pares: https://huggingface.co/sebastianbrzustowicz/robot-sumo-rl/blob/main/matches.json
- Licencia de pesos: https://huggingface.co/sebastianbrzustowicz/robot-sumo-rl/blob/main/weights/LICENSE
- Licencia de código: https://huggingface.co/sebastianbrzustowicz/robot-sumo-rl/blob/main/LICENSE-CODE
