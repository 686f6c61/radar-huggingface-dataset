# XleMobileManipulationMemoryBenchMark/pi05_framesamp_modul_carry_the_code_30k

## Resumen

pi05_framesamp_modul_carry_the_code_30k es un checkpoint de politica robotica (vision-language-action, VLA) derivado de lerobot/pi05_base, publicado por el usuario XleMobileManipulationMemoryBenchMark. No es un modelo de lenguaje generalista, sino una politica de control entrenada para una tarea concreta de manipulacion movil: "CarryTheCode", en la que un robot XLeRobot (dos brazos SO-101, base omnidireccional y cabeza con camara pan-tilt) debe leer el color de una tarjeta, recoger un bloque de una estanteria y depositarlo en la papelera del color correcto. La tarea exige memoria visual, ya que la tarjeta queda fuera de vista desde la estanteria en adelante.

El modelo forma parte del benchmark DetourMem, orientado a medir la capacidad de memoria de politicas VLA en manipulacion movil. La variante aqui descrita usa el mecanismo de memoria `framesamp_modul` sobre la camara de la cabeza, con un presupuesto de 512 fotogramas, 16 tokens por fotograma y mean pooling. El checkpoint corresponde a 30.000 pasos totales de entrenamiento, con 3.705.222.672 parametros y pesos en safetensors (repo de 7,8 GB).

Su relevancia es metodologica: permite comparar de forma controlada el efecto de la memoria en una politica pi0.5, ya que existe una ejecucion pareada sin memoria (`pi05_none_carry_the_code_30k`) que difiere unicamente en el parametro `--policy.memory`. Es un artefacto de investigacion en simulacion, no probado aun en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action, tipo de politica `pi05_mem` en LeRobot) |
| Parametros totales | 3.705.222.672 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (memoria visual de 512 fotogramas, 16 tokens por fotograma) |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

Se trata de una politica pi0.5 (pi05) adaptada con un modulo de memoria (`pi05_mem`), que no forma parte de LeRobot estandar y requiere el codigo de politica del repositorio XLeRobot-Mobile-Manipulation-With-Robo-MME. La entrada son tres camaras (`head`, `left_wrist`, `right_wrist`) a 640x360 y 30 fps, y la salida es un vector de estado/accion de 17 dimensiones con los nombres, orden y unidades reales del XLeRobot: 12 posiciones de brazos y pinzas (brazos de -100 a 100, pinzas de 0 a 100), 2 posiciones de motores de cabeza y velocidades de base `x.vel`/`y.vel` (m/s) y `theta.vel` (grados/s). La memoria `framesamp_modul` opera sobre la camara de la cabeza con presupuesto de 512 fotogramas, 16 tokens por fotograma y mean pooling.

El entrenamiento parte de lerobot/pi05_base (revision a538eb273274eb30f126a118f39dbc0ee212c883) con LeRobot 0.4.2. Los datos son 639 demostraciones de experto scriptado en simulacion (Isaac Sim / Isaac Lab) con ruido de recuperacion DART, a 30 fps. Se entrenó en dos fases: 20.000 pasos desde pi05_base (warmup 1000, decaimiento coseno sobre 30.000) y otros 20.000 desde los pesos de la fase 1 con optimizador nuevo (warmup 500, decaimiento 20.000). Este checkpoint corresponde a 30.000 pasos totales. Hiperparametros: bfloat16, batch 16, learning rate 2,5e-5 con coseno a 2,5e-6, weight decay 0,01, encoder de vision congelado, action chunk de 50, semilla 1000.

## Capacidades

- Control de manipulacion movil de extremo a extremo: genera acciones de 17 dimensiones para brazos, pinzas, cabeza y base a partir de observaciones visuales y de estado.
- Memoria visual a corto plazo: recuerda informacion que sale del campo de vision (el color de la tarjeta) mediante el modulo `framesamp_modul`.
- Percepcion multi-camara: procesa simultaneamente camara de cabeza y camaras de muneca izquierda y derecha.
- Planificacion por chunks de accion: ejecuta bloques de 50 acciones con replanificacion cada 10 acciones.
- Ejecucion de una tarea especifica de navegacion y colocacion: recorrer una fila de tres papeleras y depositar el bloque en la correcta.
- No se documentan capacidades de tool calling, agentes, dialogo multilingue ni generacion de texto, por tratarse de un modelo de robotica.

## Casos de uso

- Evaluacion de memoria en politicas VLA: usar este checkpoint como referencia con memoria y compararlo con `pi05_none_carry_the_code_30k` para medir la contribucion del modulo de memoria en tareas con informacion fuera de vista.
- Reproduccion de experimentos del benchmark DetourMem: cargar el checkpoint en LeRobot 0.4.2 con el codigo `xle_policies/pi05_mem` para replicar los resultados de simulacion (semillas 10000-10049).
- Investigacion en manipulacion movil: servir de base para estudiar como una politica pi0.5 coordina base omnidireccional, dos brazos y cabeza en una secuencia larga de acciones.
- Punto de partida para fine-tuning: reentrenar sobre nuevas tareas con demostraciones scriptadas en Isaac Lab, aprovechando la infraestructura de dos fases descrita.
- Estudio de sim-to-real: aunque el autor indica que no se ha probado en robot real, el checkpoint puede emplearse como candidato inicial para experimentos de transferencia a un XLeRobot fisico.
- Analisis de robustez con ruido: el entrenamiento incluye ruido de recuperacion DART, por lo que es util para evaluar politicas en condiciones de perturbacion controladas.
- Docencia y divulgacion: ejemplo concreto de politica VLA con memoria visual y especificacion de acciones con unidades reales de robot.

## Benchmarks y rendimiento

Resultados en simulacion (50 episodios, semillas 10000-10049, limite de 60 s, replanificacion cada 10 acciones):

| Metrica | Resultado (IC 95 % Wilson) |
|---|---|
| Exito | 40 % [28-54] |
| Primera papelera elegida correctamente | 80 % [61-91] |

Referencia: el experto que adivina alcanza 26 % [16-40]. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3.705 millones de parametros, en bfloat16 los pesos ocupan aproximadamente 7,4 GB, por lo que se necesita una GPU con al menos 10-12 GB de VRAM para inferencia sin cuantizar.
- GPU recomendadas: no especificadas por el autor; por tamano, una RTX 4090 (24 GB) o A100/H100 son opciones holgadas.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM en bfloat16 (por ejemplo RTX 3060 12 GB, RTX 4070 Ti, RTX 4090); no se documentan cuantizaciones alternativas.
- Opciones de despliegue: LeRobot 0.4.2 con el codigo de politica `xle_policies/pi05_mem` del repositorio XLeRobot-Mobile-Manipulation-With-Robo-MME; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La evaluacion usa replanificacion cada 10 acciones con chunks de 50.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / memoria | Exito en CarryTheCode | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_framesamp_modul_carry_the_code_30k | 3.705.222.672 | Memoria framesamp_modul, 512 fotogramas | 40 % [28-54] | Gemma Terms of Use | Hugging Face (este repo) |
| pi05_none_carry_the_code_30k | no disponible | Sin memoria | no disponible en esta ficha | Gemma Terms of Use | Hugging Face (repo pareado) |
| lerobot/pi05_base | no disponible | no disponible | no aplica (modelo base) | Gemma Terms of Use | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente en simulacion (Isaac Sim / Isaac Lab); el autor indica que no se ha probado en el robot real.
- Exito del 40 % en simulacion: dos de cada tres episodios fallan, por lo que no es apto para produccion sin mejoras.
- Depende de codigo externo no incluido en LeRobot (`xle_policies/pi05_mem`); sin ese repositorio el checkpoint no es directamente utilizable.
- Las rutas de `config.json` y `train_config.json` que empiezan por `$XLE_WORK` apuntan a la maquina de entrenamiento y no son necesarias para inferencia, pero pueden confundir en el despliegue.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a dichos terminos, no es una licencia permisiva tipo Apache o MIT.
- Tarea y espacio de acciones muy especificos (17 dimensiones del XLeRobot): no generaliza a otros robots sin reentrenamiento.
- Riesgo de sobreajuste a las condiciones de simulacion y a las 639 demostraciones scriptadas; el ruido DART mitiga parcialmente la fragilidad.
- No se documentan sesgos sociales, pero al ser un modelo de robotica no aplican las metricas habituales de sesgo linguistico; el riesgo principal es el fallo de politica ante cambios de iluminacion, texturas o disposicion de objetos no vistos.
- No hay datos de cuantizacion ni de rendimiento en hardware real, lo que limita la planificacion de despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XleMobileManipulationMemoryBenchMark/pi05_framesamp_modul_carry_the_code_30k
- Checkpoint pareado sin memoria: https://huggingface.co/XleMobileManipulationMemoryBenchMark/pi05_none_carry_the_code_30k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- LeRobot: https://github.com/huggingface/lerobot
- Repositorio con el codigo de politica (XLeRobot-Mobile-Manipulation-With-Robo-MME): no disponible como enlace directo en la informacion proporcionada
