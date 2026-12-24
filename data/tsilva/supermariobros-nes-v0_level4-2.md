# tsilva/SuperMarioBros-Nes-v0_Level4-2

## Resumen
`tsilva/SuperMarioBros-Nes-v0_Level4-2` es una politica de aprendizaje por refuerzo entrenada desde cero para completar el nivel 4-2 de Super Mario Bros. en NES. El autor, tsilva, la distribuye a traves de GradLab, una libreria propia para experimentos de RL, emulando entornos retro mediante un emulador y controlando las acciones del juego con una red neuronal entrenada con PPO y aprendizaje por auto-imitacion (SIL).

No se trata de un modelo de lenguaje ni de una red neuronal generativa de gran tamano: es un agente de control cuyo objetivo es predecir acciones en cada fotograma del emulador. Aunque publicada en noviembre de 2026 y actualizada en diciembre de 2026, la ficha esta orientada a desarrolladores e investigadores que quieran evaluarla como caso de estudio de entrenamiento de RL con GradLab y examinar el rendimiento de una politica entrenada con 16,7 millones de transiciones. La informacion disponible no proporciona capacidades de texto, vision general ni lenguajes naturales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica de RL entrenada con PPO + SIL sobre frames emulados (arquitectura concreta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo `model.zip` de GradLab) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (Python pickle de GradLab) junto con `model.json`, `recipe.yaml` y `replay.mp4` |

## Arquitectura y entrenamiento
El autor describe una politica entrenada desde cero en el nivel 4-2 de Super Mario Bros. (NES) usando PPO combinado con aprendizaje por auto-imitacion (SIL). La entrada son frames del emulador acumulados (pooled frames), y el entrenamiento se realizo con demoras iniciales muestreadas uniformemente entre 0 y 30 frames del emulador, de modo que la politica debe ser robusta ante distintos puntos de partida.

La ejecucion tuvo semilla 4401, identificador de run `gradlab-c422c52c4a751887840c75dddbe57d03` y checkpoint `checkpoint-16777216-0dc836ece4efd9dc`. El entrenamiento consumio 16.777.216 transiciones. La seleccion del checkpoint se hizo con una evaluacion congelada de la politica estocastica sobre 10 episodios para cada valor de demora inicial entre 0 y 30 frames, eligiendo el checkpoint con mas niveles completados y desempatando por el paso de entrenamiento mas temprano. No se uso un conjunto de validacion independiente.

## Capacidades
- Control de acciones en Super Mario Bros. NES nivel 4-2 desde fotogramas del emulador.
- Robustez frente a demoras iniciales entre 0 y 30 frames del emulador (10/10 completados con demora cero).
- Toma de decisiones en bucle por paso (hasta ~860 pasos por nivel completado).
- Evaluacion reproducible mediante GradLab (`gradlab play`).
- Generacion de video de reproduccion (`replay.mp4`) incluida en el paquete.
- No dispone de capacidades de texto, codigo, razonamiento simbolico, vision general, tool calling ni agentes multi-paso fuera del control del emulador.

## Casos de uso
- Investigacion en RL por refuerzo: reproducir un experimento PPO+SIL con semilla y receta documentadas para estudiar la estabilidad del entrenamiento y el efecto de las demoras iniciales aleatorias.
- Comparacion de checkpoints: usar la panel de evaluacion (10 episodios × 31 demoras iniciales) como protocolo para medir politicas delegadas con el mismo esquema de seleccion.
- Desarrollo de pipelines de RL en GradLab: el par `recipe.yaml` + `model.json` sirve como plantilla para entrenar politicas en otros niveles o entornos compatibles con la libreria.
- Demostraciones y material didactico: incluir el `replay.mp4` y la ejecucion `gradlab play` en talleres sobre aprendizaje por refuerzo en videojuegos retro.
- Benchmark de videojuegos NES: usar su tasa de completado del 97,4 % en 4-2 como linea base para comparar con otros agentes PPO/SIL.
- Analisis de robustez ante pertur baciones temporales: evaluar la politica frente a retrasos iniciales para estudiar la sensibilidad de agentes entrenados a tareas continuas.
- Auditoria de reproducibilidad: usar el archivo privado del run (semilla, run ID y checkpoint) para validar de forma independiente los resultados reportados.

## Benchmarks y rendimiento

| Metrica | Checkpoint seleccionado |
|---|---:|
| Niveles completados en el panel de evaluacion | 302/310 (97,4 % ± 3,0 pp) |
| Niveles completados con demora inicial cero | 10/10 |
| Pasos de politica por nivel completado | 859,9 ± 9,9 |
| Transiciones de entrenamiento | 16.777.216 |

Los valores ± corresponden a la desviacion tipica muestral entre diez semillas de accion y los tiempos se promedian solo sobre semillas que completaron el nivel. La evaluacion era una politica estocastica congelada en diez episodios por cada demora inicial entre 0 y 30 frames. El autor advierte que estas cifras miden el rendimiento de seleccion del checkpoint y no una evaluacion en un conjunto holdout independiente.

## Requisitos de hardware
- El paquete ocupa 0,1 GB y la inferencia de una politica de control en un emulador NES es muy ligera; el autor no publica datos de VRAM ni de latencia, por lo que la estimacion concreta no esta disponible.
- No se documentan GPU recomendadas ni modelos soportados; al ser una politica de RL por pasos, puede ejecutarse previsiblemente en CPU, aunque esto no esta confirmado en la documentacion del autor.
- No se dispone de datos sobre despliegue con vLLM, llama.cpp, Ollama o TGI; el unico metodo documentado es `gradlab play` mediante la libreria GradLab.
- No se han publicado cifras de throughput ni de latencia del agente.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `tsilva/SuperMarioBros-Nes-v0_Level4-2` | PPO + SIL en Mario Bros NES nivel 4-2 | no disponible | no aplica | 302/310 completados (97,4 %) | no disponible |
| `tsilva/SuperMarioBros-Nes-v0_Level1-1` (misma coleccion) | PPO + SIL en Super Mario Bros NES | no disponible | no aplica | no disponible | no disponible |
| Otros agentes PPO para NES (fuera de la coleccion) | RL clasico sobre emulador | no disponible | no aplica | no disponible | no disponible |

La coleccion `tsilva/policies-supermariobros-nes-v0` incluye otras politicas del mismo autor, pero la informacion proporcionada no detalla sus resultados, portanto la comparacion cuantitativa con modelos externos no esta disponible.

## Limitaciones y advertencias
- Sesgos: no hay analisis de sesgos documentado; el agente esta disenado exclusivamente para el nivel 4-2 y no generaliza a otros niveles sin entrenamiento adicional.
- Alucinacion y errores: no aplica como modelo de lenguaje, pero el agente falla en aproximadamente 2,6 % de los episodios del panel de evaluacion (8 de 310 no completados).
- Evaluacion: las cifras provienen de seleccion de checkpoint sobre el mismo panel y no de un conjunto holdout independiente; el autor lo advierte explicitamente, por lo que el rendimiento real puede ser inferior.
- Requisitos legales: la ejecucion requiere una ROM de Super Mario Bros. NES obtenida legalmente; el modelo no distribuye la ROM.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial o redistribucion no esta autorizado de forma expresa y conviene consultar al autor antes de reutilizarlo.
- Reproducibilidad: el run enlazado es un archivo privado; la verificacion independiente depende del acceso concedido.
- Formato: los pesos estan en `model.zip` (pickle de GradLab) y no en safetensors ni GGUF, por lo que no son compatibles directamente con frameworks de inferencia LLM.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level4-2
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Codigo de entrenamiento (runtime): https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd
- Coleccion de politicas Mario: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
- Archivo del run (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/b3fa2f5d1c6705846b2e0b76cdc2b8a168333ddd/gradlab-c422c52c4a751887840c75dddbe57d03.tar.zst
