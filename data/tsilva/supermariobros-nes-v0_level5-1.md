# tsilva/SuperMarioBros-Nes-v0_Level5-1

## Resumen

SuperMarioBros-Nes-v0_Level5-1 es una politica de aprendizaje por refuerzo entrenada desde cero por tsilva para el nivel World 5-1 de Super Mario Bros. (NES). A diferencia de los modelos de lenguaje que suelen publicarse en Hugging Face, este repositorio contiene un agente de control entrenado con una combinacion de PPO y self-imitation learning (SIL) usando la libreria GradLab, con observaciones basadas en frames agrupados y retardos iniciales muestreados uniformemente entre 0 y 30 frames del emulador.

El objetivo es aprender una politica capaz de completar el nivel 5-1 de forma robusta independientemente del estado inicial del emulador. El checkpoint seleccionado logra 213/310 despejes (68,7 % +/- 7,8 pp) en un panel de evaluacion que cubre los 31 retardos iniciales posibles, con 9/10 despejes cuando el retardo inicial es cero.

La relevancia es acotada pero util como referencia reproducible de RL aplicado a videojuegos: incluye el checkpoint, el manifiesto, la receta de entrenamiento ejecutada y un video de replay, con trazabilidad completa del seed y del archivo de run privado. El repositorio ocupa 0,1 GB y no tiene descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de red neuronal para RL (PPO + self-imitation learning), detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (politica sobre frames del emulador; entrada basada en frames agrupados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (formato propio de GradLab) acompanado de `model.json` y `recipe.yaml` |

## Arquitectura y entrenamiento

La politica se entreno desde cero con GradLab combinando PPO y self-imitation learning (SIL), un esquema en el que las transiciones exitosas se reutilizan para reforzar acciones de alto retorno. La observacion usa frames agrupados (pooled frames) y el entrenamiento muestrea uniformemente retardos iniciales entre 0 y 30 frames crudos del emulador, lo que obliga a la politica a funcionar desde estados de partida diversos.

El entrenamiento cubrio 33.554.432 transiciones con seed 4401, run `gradlab-6cf4a4e6b180f470fd3ddf107867e9d6` y checkpoint `checkpoint-33554432-a4f248fe862eec99`. La evaluacion se realizo con la politica congelada y estocastica, diez episodios por cada retardo inicial de 0 a 30 frames, y la seleccion del checkpoint se baso en ese mismo panel.

## Capacidades

- Control de un emulador de NES para el nivel World 5-1 de Super Mario Bros. a partir de observaciones visuales (frames agrupados).
- Tolerancia a latencias o retardos iniciales de accion entre 0 y 30 frames del emulador.
- Politica estocastica evaluable en modo congelado, con resultados reproducibles por lotes de seeds de accion.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural, no soporta tool calling, ni capacidades multilingues, ni vision general fuera del dominio del juego.
- No incluye modo "thinking" ni capacidades de agente multi-paso mas alla del bucle por frame del emulador.

## Casos de uso

- Investigacion en RL desde cero sobre videojuegos clasicos: sirve como linea base reproducible con receta, manifiesto y replay incluidos para comparar tecnicas de PPO, SIL y barrido de latencias iniciales.
- Estudio de robustez frente a retardo de accion: el barrido de 0 a 30 frames permite medir como degrada la tasa de despeje a medida que aumenta la latencia del entorno.
- Reproduccion de experimentos: el bundle contiene `recipe.yaml` y manifiesto, de modo que otro investigador puede re-ejecutar el entrenamiento con el seed 4401 y comparar transiciones totales y curvas.
- Demo de inferencia local: con la CLI de GradLab (`gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level5-1'`) se puede visualizar el comportamiento del agente frente a un ROM de NES obtenido legalmente.
- Generacion de datos de trayectorias exitosas: las politicas que despejan el nivel en el 68,7 % de los episodios del panel pueden emitir rollouts etiquetados para inicializar IL o reutilizar en SIL aguas abajo.
- Evaluacion comparativa de algoritmos de RL: usando el mismo panel de retardos y el mismo numero de transiciones (33.554.432), sirve para benchmarkear PPO puro frente a PPO+SIL u otras variantes.
- Analisis de agentes en emuladores como sub-tarea de investigacion en agentes visuales: la politica consume frames crudos y emite acciones discretas, lo que permite estudiar muestreo de acciones y politicas estocasticas en entornos deterministas.

## Benchmarks y rendimiento

| Metrica | Checkpoint seleccionado |
|---|---|
| Despejes en el panel de evaluacion | 213/310 (68,7 % +/- 7,8 pp) |
| Despejes con retardo inicial cero | 9/10 |
| Pasos de politica por despeje | 796,8 +/- 14,2 |
| Transiciones de entrenamiento | 33.554.432 |

La evaluacion se hizo con politica estocastica congelada, diez episodios por cada retardo inicial de 0 a 30 frames crudos del emulador. La variacion indicada es la desviacion tipica muestral entre lotes de seeds de accion; los pasos de politica se promedian dentro de cada seed antes de agregar. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de modelos de lenguaje porque el modelo no es de ese tipo.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion (el repositorio ocupa 0,1 GB, por lo que el checkpoint y el replay caben holgadamente en cualquier GPU con unos pocos GB, pero no se indica tamano de red).
- GPU recomendadas: no disponibles; al tratarse de una politica de control sobre NES es esperable que una GPU consumer moderna sea sobrada, pero no hay datos confirmados.
- Cabe en GPU consumer: si, por el tamano del bundle (0,1 GB), aunque no se especifica arquitectura ni numero de parametros.
- Opciones de despliegue: GradLab (`gradlab play`), reproducible desde el repositorio del proyecto; no se indican exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de politica).
- Latencia y throughput estimados: no disponibles; si se indican 796,8 +/- 14,2 pasos de politica por despeje como referencia de longitud de episodio.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Metrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level5-1 | Politica RL (PPO + SIL) | Super Mario Bros. NES, World 5-1 | 213/310 despejes (68,7 %) en panel de retardos 0-30 frames | no disponible | Hugging Face, via GradLab |
| Otras politicas de la coleccion `tsilva` policies-supermariobros-nes-v0 | Politica RL | mismo entorno, distintos niveles/recetas | no disponible en esta ficha | no disponible | Hugging Face (coleccion del autor) |
| Alternativas de terceros para SMB NES | no disponible | no disponible | no disponible | no disponible | no disponible |

La coleccion `policies-supermariobros-nes-v0` del autor agrupa otras politicas del mismo dominio y es el contraste natural; los datos de cada una de ellas no estan incluidos en la informacion disponible.

## Limitaciones y advertencias

- La politica esta especializada en un unico nivel (World 5-1) y un unico juego; no generaliza a otros niveles ni entornos sin reentrenar.
- La tasa de exito en el panel es 68,7 % +/- 7,8 pp: no es un agente fiable al 100 % y falla en aproximadamente tres de cada diez intentos del panel de evaluacion.
- La seleccion del checkpoint se hizo sobre el mismo panel usado para reportar, sin particion independiente de test indicada, por lo que las cifras podrian estar optimistamente sesgadas.
- La evaluacion es estocastica: los resultados varian entre lotes de seeds de accion (variacion reportada como +/- 7,8 pp).
- El modelo depende de un ROM de NES obtenido legalmente por el usuario: no se distribuye el juego, y GradLab requiere que el usuario aporte su propio ROM.
- Licencia no disponible: sin terminos declarados, el uso comercial o la redistribucion no estan autorizados de forma explicita.
- El formato de pesos (`model.zip`) es especifico de GradLab, no estandar (no safetensors ni GGUF); su reutilizacion fuera de esa libreria no esta documentada.
- No dispone de documentacion sobre sesgos, alucinacion o comportamiento fuera de distribucion: cualquier informacion de ese tipo estaria decir "no disponible".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level5-1
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Codigo del runtime de entrenamiento (commit): https://github.com/tsilva/gradlab/tree/70266f9a1008a725df3170ef8901a44b6316397d
- Archivo de run (privado, verificado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/87c7afafbbfb6bb1de5b257c2bce6153cf4e1aad/gradlab-6cf4a4e6b180f470fd3ddf107867e9d6.tar.zst
- Coleccion de politicas Super Mario Bros NES: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
