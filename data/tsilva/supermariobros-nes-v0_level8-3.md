# tsilva/SuperMarioBros-Nes-v0_Level8-3

## Resumen

SuperMarioBros-Nes-v0_Level8-3 es una politica de aprendizaje por refuerzo entrenada desde cero por el autor tsilva (repositorio GradLab) para superar el nivel 8-3 de Super Mario Bros. de NES. No es un modelo de lenguaje: es una red neuronal de control de acciones para un entorno de videojuego, publicada en formato de repositorio pequeno (0,1 GB) y etiquetada con pipeline `reinforcement-learning`.

El entrenamiento combina PPO con self-imitation learning (SIL), usando fotogramas agrupados (pooled frames) y retardos iniciales muestreados uniformemente entre 0 y 30 fotogramas del emulador. El checkpoint seleccionado completa 240 de 310 episodios de una panel de evaluacion (77,4 % ± 3,0 pp) y acumula 25 165 824 transiciones de entrenamiento.

Su relevancia es acotada: se trata de un artefacto reproducible de investigacion en RL con libreria propia (gradlab), no de un modelo general con idiomas, contexto o cuantizacion. La informacion disponible es escasa y no incluye datos de arquitectura, licencia ni rendimiento comparable con otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no procede (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle de GradLab) |
| Libreria | gradlab |
| Tarea | reinforcement-learning (Super Mario Bros. NES, nivel 8-3) |
| Algoritmo | PPO + self-imitation learning |
| Transiciones de entrenamiento | 25 165 824 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura de la red: solo indica que es una policy entrenada desde cero con PPO y self-imitation learning. El entrenamiento usaria fotogramas agrupados (pooled frames) como observacion y un muestreo uniforme de retardos iniciales entre 0 y 30 fotogramas del emulador, lo que se traduce en una mayor robustness frente a condiciones iniciales distintas.

La seleccion de checkpoint se hizo maximizando el numero de victorias en un panel de evaluacion con politica congelada y estocastica: diez episodios por cada retardo inicial entre 0 y 30 fotogramas. En caso de empate se eligio el paso de entrenamiento mas temprano. La model card advierte explicitamente de que no se uso un holdout independiente, por lo que las cifras citadas miden rendimiento de seleccion y no generalizacion a un conjunto no visto.

## Capacidades

- Control de un agente (Mario) en el entorno Super Mario Bros. NES, nivel 8-3.
- Aprendizaje por refuerzo con PPO y self-imitation learning.
- Politica estocastica evaluada por episodio con retardos iniciales variables.
- Completa el nivel con 240/310 episodios en el panel de evaluacion (77,4 % ± 3,0 pp).
- Rendimiento consistente con retardo inicial cero: 10/10 episodios completados.
- Eficiencia de trayectoria: 709,5 ± 1,0 pasos por episodio completado.
- No hay soporte de texto, codigo, vision general, tool calling ni razonamiento multi-paso: el dominio es unicamente el juego.

## Casos de uso

- Investigacion en RL para plataformas 2D: la policy sirve como baseline reproducible (semilla 4401, run `gradlab-549706dcae8d1e8add636b8cb3f98d54`) para comparar algoritmos PPO y PPO + SIL en un nivel dificil.
- Evaluacion de robustez a condiciones iniciales: permite medir tasas de exito frente a retardos de 0 a 30 fotogramas, algo util para estudiar sensibilidad al entorno.
- Replicacion de experimentos: el bundle incluye receta (`recipe.yaml`), manifiesto (`model.json`) y replay (`replay.mp4`), lo que facilita reejecutar el entrenamiento con GradLab.
- Demostracion de IA para videojuegos en docencia: se puede reproducir una partida del nivel 8-3 con un unico comando (`gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level8-3'`) sobre una ROM legal.
- Estudio de self-imitation learning: comparar la curva de rendimiento con y sin SIL usando los archivos de entrenamiento disponibles.
- Desarrollo y validacion de infraestructura GradLab: el modelo actua como caso de prueba end-to-end de un pipeline de RL con emulador NES.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Victorias en el panel de evaluacion | 240/310 (77,4 % ± 3,0 pp) |
| Victorias con retardo inicial cero | 10/10 |
| Pasos por victoria | 709,5 ± 1,0 |
| Transiciones de entrenamiento | 25 165 824 |

Nota: el panel de evaluacion se construyo con diez episodios por retardo inicial y politica congelada estocastica; los ± corresponden a la desviacion tipica muestral entre diez semillas de acciones. No se uso holdout independiente.

"No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible."

## Requisitos de hardware

- Modelo de 0,1 GB en repositorio; no se especifican requisitos de VRAM, pero por tamano del bundle cabe en cualquier GPU consumer e, incluso, en CPU.
- Para ejecutar la policy es necesario el emulador NES y una ROM de Super Mario Bros. obtenida legalmente, ademas de la libreria GradLab.
- Despliegue recomendado: `gradlab play` con la URI de Hugging Face; no se indican integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a una policy de RL).
- Latencia y throughput por episodio: no disponibles explicitamente; el dato indirecto es 709,5 pasos por victoria.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables (otras policies de GradLab u otros agentes de Super Mario Bros.) con parametros, contexto o rendimiento verificables en la informacion disponible.

## Limitaciones y advertencias

- Licencia no especificada: no hay autorizacion explicita de uso comercial y la ROM de NES no viene incluida.
- Evaluacion sin holdout: la tasa de 77,4 % proviene del mismo panel usado para seleccionar checkpoint, por lo que puede estar sobreestimada.
- Dominio extremadamente estrecho: solo el nivel 8-3 de Super Mario Bros. NES; no generaliza a otros niveles, juegos ni tareas.
- Arquitectura no documentada: no se puede reproducir la red sin consultar el repositorio GradLab.
- Politica estocastica: el rendimiento varia entre semillas de acciones; no hay garantia de completar el nivel en cada ejecucion.
- Dependencia de un toolchain concreto (GradLab, commit `3db4f5bf2e3e4505bc0cbc030971361429acfabd`), lo que puede dificultar la portabilidad a otros frameworks de RL.
- Riesgo de sobreajuste a los retardos iniciales muestreados (0-30 fotogramas) si se ejecuta fuera de ese rango.

## Enlaces

- Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level8-3
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Codigo de runtime de entrenamiento (commit fijado): https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd
- Archivo privado verificado del run: https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/7372a144fdb7ae398f54548cebd4d5fd4b5af816/gradlab-549706dcae8d1e8add636b8cb3f98d54.tar.zst
- Coleccion de policies de Mario: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
