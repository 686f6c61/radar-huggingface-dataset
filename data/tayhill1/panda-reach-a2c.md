# Tayhill1/panda-reach-a2c

## Resumen

Panda-reach-a2c es un agente de aprendizaje por refuerzo entrenado con el algoritmo Advantage Actor-Critic (A2C) sobre el entorno PandaReachDense-v3 de la libreria panda-gym, que simula un brazo robotico Franka Panda de 7 grados de libertad realizando una tarea de alcance de un objetivo en el espacio 3D. El modelo lo publica el usuario Tayhill1 como ejercicio local del curso de Deep RL de Hugging Face, no como un artefacto pensado para produccion.

El repositorio contiene unicamente los pesos del actor-critic en formato de stable-baselines3 junto con los ficheros de reproduccion (replay.py, metrics.json, trajectory.json y un video de la simulacion). El checkpoint seleccionado corresponde al paso 622.592 de entrenamiento, escogido por validacion. No hay informacion sobre arquitectura de red, numero de parametros ni volumen de entrenamiento mas alla de lo que se deduce del propio algoritmo A2C.

Su relevancia es fundamentalmente didactica: sirve como referencia reproducible de un pipeline completo de RL (entrenamiento, validacion, evaluacion determinista sobre semillas fijas y comparacion contra una politica aleatoria) en un entorno de control continuo de robotica. No es un modelo de lenguaje ni un modelo fundacional, por lo que muchas de las secciones habituales de esta ficha no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Advantage Actor-Critic (A2C) sobre red neuronal, implementado en stable-baselines3; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de control continuo, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de control robotico) |
| Licencia | no disponible |
| Formato de pesos | pesos de stable-baselines3 (fichero .zip de la libreria); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El agente emplea A2C, un metodo actor-critic on-policy con ventaja estimada, sobre el entorno PandaReachDense-v3. La politica es determinista en evaluacion y se selecciono el checkpoint del paso 622.592 mediante validacion. El autor indica que metrics.json contiene la configuracion completa de entrenamiento y la curva de aprendizaje, pero esa configuracion no se detalla en la model card.

La evaluacion se realizo sobre 100 episodios retenidos con semilla inicial 44000, congelando las estadisticas de normalizacion y reportando el retorno bruto. El autor advierte que se debe conservar el estado de normalizacion asociado al checkpoint. El entorno se ejecuta con Python 3.12, NumPy, Gymnasium 0.29.1, panda-gym 3.0.7, pybullet 3.2.7 y stable-baselines3 2.9.2. No se documentan innovaciones tecnicas adicionales.

## Capacidades

- Control continuo de un brazo robotico Franka Panda de 7 grados de libertad para alcanzar un objetivo en el espacio 3D (tarea Reach).
- Generacion de acciones deterministas a partir del estado del entorno simulado.
- Reproduccion exacta de episodios mediante replay.py y de la trayectoria almacenada en trajectory.json.
- Evaluacion comparativa contra una politica aleatoria sobre las mismas semillas.
- No soporta tool calling, agentes multi-paso ni razonamiento simbolico.
- No tiene capacidades multilingues ni de generacion de texto, vision o audio.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo funcional de un pipeline A2C completo en stable-baselines3, con validacion, evaluacion determinista y reproduccion, para cursos y talleres.
- Verificacion de reproducibilidad: replay.py y trajectory.json permiten comprobar que un entorno y unas dependencias concretas producen exactamente los mismos retornos, util para auditar pipelines de RL.
- Punto de partida para experimentos de control robotico: se puede reentrenar o afinar sobre PandaReachDense-v3 para estudiar variantes de A2C, recompensas densas o normalizacion de observaciones.
- Comparacion de algoritmos: el retorno medio de -0,2135 frente a -10,0425 de acciones aleatorias ofrece una linea base para contrastar PPO, SAC o TD3 en el mismo entorno.
- Pruebas de integracion de simuladores: valida la compatibilidad entre versiones de Gymnasium, panda-gym, pybullet y stable-baselines3 en un caso concreto.
- Material de referencia para evaluacion con semillas fijas: el protocolo de 100 episodios con semilla 44000 es reutilizable como plantilla de evaluacion estadistica de politicas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card:

| Metrica | Valor |
|---|---|
| Tarea | Reinforcement Learning |
| Entorno | PandaReachDense-v3 |
| Retorno medio (politica determinista) | -0,21350162 +/- 0,11553065 |
| Episodios de evaluacion | 100 (semilla inicial 44000) |
| Diferencia respecto a referencia | -0,3290 |
| Retorno medio de acciones aleatorias | -10,0425 |
| Retorno del replay (semilla 90000) | -0,228 |

El autor indica que estas cifras describen una unica politica entrenada en el entorno especificado y no miden la variacion entre ejecuciones de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es un agente de RL de pequeno tamano, pero no se publica el numero de parametros.
- GPU recomendadas: no disponible; la inferencia de un agente A2C de este tipo suele ejecutarse en CPU sin problema, aunque no hay datos oficiales.
- Compatibilidad con GPU de consumo: probable en cualquier GPU moderna o incluso en CPU, dado el caracter ligero de stable-baselines3, pero no confirmado por el autor.
- Opciones de despliegue: stable-baselines3 2.9.2 con Gymnasium 0.29.1, panda-gym 3.0.7 y pybullet 3.2.7; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Retorno medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Panda-reach-a2c (Tayhill1) | PandaReachDense-v3 | A2C | -0,2135 +/- 0,1155 | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos publicados en el mismo entorno o con el mismo algoritmo que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Entrenado exclusivamente para PandaReachDense-v3 en simulacion; no transferible directamente a robotica real sin trabajo adicional.
- El autor califica el artefacto como ejercicio local del curso y senala que no se ha emitido una puntuacion oficial para esta instantanea.
- El retorno medio es negativo (-0,2135), lo que indica que la politica no resuelve la tarea de forma optima, solo mejor que una politica aleatoria.
- La evaluacion cubre una unica politica y no mide la varianza entre ejecuciones de entrenamiento.
- Depende de versiones concretas de librerias; cambios en Gymnasium, panda-gym, pybullet o stable-baselines3 pueden alterar la simulacion y romper la reproduccion exacta.
- Es imprescindible conservar el estado de normalizacion asociado al checkpoint; sin el, los resultados no son validos.
- Licencia no especificada, por lo que el uso comercial queda sin autorizacion explicita.
- Solo se deben cargar archivos locales de confianza, segun advierte el propio autor.
- No aplica ninguna consideracion sobre sesgos sociales, alucinacion o idioma por tratarse de un agente de control.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tayhill1/panda-reach-a2c
- Curso de Deep RL de Hugging Face: https://huggingface.co/learn/deep-rl-course/unit0/introduction
- Codigo de entrenamiento (reach.py): https://huggingface.co/Tayhill1/panda-reach-a2c/blob/main/reach.py
- Metricas y configuracion (metrics.json): https://huggingface.co/Tayhill1/panda-reach-a2c/blob/main/metrics.json
- Trayectoria (trajectory.json): https://huggingface.co/Tayhill1/panda-reach-a2c/blob/main/trajectory.json
- Replay (replay.mp4): https://huggingface.co/Tayhill1/panda-reach-a2c/blob/main/replay.mp4
