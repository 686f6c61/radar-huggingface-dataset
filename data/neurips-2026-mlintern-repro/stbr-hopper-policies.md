# Neurips-2026-MLIntern-Repro/stbr-hopper-policies

## Resumen

`stbr-hopper-policies` es un repositorio de checkpoints de politicas de aprendizaje por refuerzo offline (offline RL), no un modelo de lenguaje. Lo publica el equipo Neurips-2026-MLIntern-Repro como artefacto de reproduccion del articulo "Variational Consequence-Driven Offline Reinforcement Learning" (StBR), concretamente de la Tabla 5 del apendice C.3, que compara StBR frente a SPOT sobre el entorno D4RL `hopper-medium-v2` entrenando con subconjuntos aleatorios a nivel de trayectoria (25 % y 10 %) y 5 semillas.

El repositorio contiene los checkpoints finales tras 1 millon de pasos de gradiente de ambos algoritmos, junto con ficheros de procedencia (`args.json`) que registran los argumentos exactos de linea de comandos empleados. Su relevancia es metodologica: sirve para verificar de forma independiente la reproducibilidad de los resultados del articulo y documenta un veredicto de falsacion del protocolo principal de evaluacion final, ademas de exponer los fallos de divergencia del kill switch de SPOT.

No se trata de un transformer ni de un modelo generativo de proposito general: son redes MLP actor-critico (TD3 de 2 ensembles) con un modulo de ajuste gaussiano de creencia de estado (VIB) en el caso de StBR. El tamano del repositorio es de 0,4 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-critico TD3 (MLP determinista) con modulo VIB en StBR; TD3 con VAE en entrenamiento para SPOT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de control continuo, `hopper-medium-v2`, state_dim=11, action_dim=3) |
| Tipos de cuantizacion | no disponible (checkpoints `.pth` de PyTorch, sin versiones cuantizadas) |
| Idiomas soportados | en (etiqueta de idioma del repo; el artefacto no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch), 8 ficheros por checkpoint StBR y 6 por checkpoint SPOT |
| Entorno | Python 3.8.5, gym 0.18.3, mujoco-py 2.1.2.14 (MuJoCo 2.1.0), d4rl @ 4aff6f8, torch 2.4.1+cu121 |
| Pasos de entrenamiento | 1 000 000 de pasos de gradiente, batch 256 |
| Hardware de entrenamiento | Modal (Tesla T4) |

## Arquitectura y entrenamiento

StBR combina un actor-critico TD3 con un critico de 2 ensembles y un modulo de creencia de estado (`vib`) que se entrena junto al resto de la red; el checkpoint guarda `actor`, `actor_target`, `actor_optimizer`, `critic`, `critic_target`, `critic_optimizer`, `vib` y `vib_optimizer`, con sufijo de paso `*_s1000000.pth`. SPOT emplea un actor MLP determinista y un VAE que solo se necesita durante el entrenamiento (en evaluacion no se hace forward del VAE); su checkpoint guarda 6 ficheros. Ambos se entrenaron sobre subconjuntos aleatorios a nivel de trayectoria del dataset D4RL `hopper-medium-v2` (25 % y 10 %), 5 semillas por configuracion, con las configuraciones y valores por defecto de los autores.

Los entrenamientos se ejecutaron con torch 2.4.1+cu121 bajo el entorno derivado de StBR, una desviacion declarada respecto al stack original de SPOT (torch 1.10 + cudatoolkit 10, incompatible con GPUs actuales), manteniendo los hiperparametros sin cambios. La normalizacion de estados se hace con la media y desviacion tipica del subconjunto, recalculada por `main.py` a partir de `d4rl.qlearning_dataset(env)`, por lo que para reproducir hay que reconstruir el mismo subconjunto (recetas en el dataset `hopper-medium-v2-subsets`). Se aplico el kill switch de divergencia de los autores en SPOT (`if Q.mean().item() > 1e4: exit(0)`).

## Capacidades

- Control continuo de un robot hopper (11 dimensiones de estado, 3 de accion, accion maxima 1.0) en el entorno MuJoCo `hopper-medium-v2`.
- Aprendizaje por refuerzo offline a partir de subconjuntos reducidos de trayectorias (25 % y 10 % del dataset).
- Politica determinista en evaluacion (actor MLP); el VAE de SPOT no interviene en inferencia.
- Reproduccion y verificacion de resultados cientificos: checkpoints con procedencia exacta mediante `args.json`.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode) ni de generacion de texto.

## Casos de uso

- Verificacion de reproducibilidad: cargar los checkpoints y reevaluar en `hopper-medium-v2` para contrastar las puntuaciones normalizadas reportadas (por ejemplo, StBR 25 % semilla 3 con 97,6 final frente a 101,2 en el mejor momento del entrenamiento).
- Analisis de estabilidad de algoritmos offline RL: comparar la curva final frente al mejor valor durante el entrenamiento para detectar degradacion post-pico en cada semilla.
- Estudio de divergencia en SPOT: inspeccionar los artefactos tempranos de las semillas que activaron el kill switch (f0.1 semillas 1-4 y f0.25 semilla 2) y contrastarlos con las dos ejecuciones completas de la ablacion con VAE oficial.
- Ablacion de VAE: usar los checkpoints etiquetados `spot_ablation_officialvae` para aislar el efecto del VAE entrenado con el dataset completo frente al VAE del subconjunto.
- Docencia e investigacion en offline RL: servir de base para practicas sobre TD3, criticos de 2 ensembles y modulos de creencia de estado en entornos MuJoCo.
- Punto de partida para fine-tuning o evaluacion comparativa: reutilizar los pesos como inicializacion en experimentos con otros subconjuntos o fracciones del dataset D4RL.
- Auditoria de artefactos cientificos: revisar los `args.json` para reconstruir exactamente la configuracion resuelta de cada ejecucion.

## Benchmarks y rendimiento

Puntuaciones D4RL normalizadas (0-100), formato final / mejor durante el entrenamiento, en los checkpoints publicados:

| Grupo de checkpoint | s0 | s1 | s2 | s3 | s4 |
|---|---|---|---|---|---|
| StBR 25 % | 60,7 / 100,8 | 16,7 / 101,8 | 76,9 / 102,0 | 97,6 / 101,2 | 93,8 / 101,4 |
| StBR 10 % | 86,4 / 101,0 | 92,3 / 100,4 | 53,1 / 99,8 | 100,2 / 101,2 | 100,4 / 101,2 |
| SPOT 25 % (VAE de subconjunto) | 89,2 / 100,4 | 67,0 / 85,5 | no disponible (proceso terminado dos veces) | 83,1 / 101,1 | 97,1 / 101,3 |
| SPOT 10 % (VAE de subconjunto) | 79,1 / 96,1 | no disponible | no disponible | no disponible | no disponible |
| SPOT ablacion (VAE oficial) | no disponible | no disponible | 25 %: 71,4 / 100,5 | 10 %: 78,2 / 101,3 | no disponible |

Bajo el protocolo principal de evaluacion final, la afirmacion de la Tabla 5 del articulo queda falsada; las mejores puntuaciones de StBR reproducen casi exactamente los numeros del articulo. El analisis completo y la regla pre-registrada estan en `RESULTS.md` del dataset asociado.

## Requisitos de hardware

- Entrenamiento original en Tesla T4 (Modal); inferencia viable en CPU o en cualquier GPU con CUDA compatible con torch 2.4.1+cu121.
- VRAM estimada para inferencia: no disponible; por el tamano del repo (0,4 GB para 17 conjuntos de checkpoints) cada politica individual es de pocos MB y cabe holgadamente en GPUs de consumo.
- GPUs recomendadas: cualquiera con soporte CUDA (RTX 4090, A100, H100) para reevaluacion a gran escala; T4 suficiente para una sola politica.
- Cabe en GPU de consumo: si, incluidas gamas medias, dado el reducido tamano de las MLP.
- Opciones de despliegue: scripts del repo `DarrenJum/StBR` (commit c47ebe2) y `thuml/SPOT` (commit 4be91cc), con `gym` 0.18.3, `mujoco-py` 2.1.2.14 y `d4rl` fijado; `Dockerfile` y `setup_env.sh` en el dataset asociado. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del renderizado de MuJoCo y del bucle de evaluacion.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Fracciones | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| stbr-hopper-policies (StBR) | TD3 + VIB | hopper-medium-v2 | 25 %, 10 % | 5 | MIT | Hugging Face |
| stbr-hopper-policies (SPOT) | TD3 + VAE | hopper-medium-v2 | 25 %, 10 % | parcial (ver avisos) | MIT | Hugging Face |
| Repo original `DarrenJum/StBR` | TD3 + VIB | D4RL varios | dataset completo | no disponible | no disponible en la informacion | GitHub |
| Repo original `thuml/SPOT` | TD3 + VAE | D4RL varios | dataset completo | no disponible | no disponible en la informacion | GitHub |

## Limitaciones y advertencias

- Son artefactos de investigacion para reproduccion y verificacion, entrenados sobre subconjuntos de trayectorias de D4RL `hopper-medium-v2`; no son politicas de proposito general.
- Faltan 16 de 17 conjuntos de checkpoints: `spot/fraction_0.25/seed_3` se perdio por una precaucion del contenedor y las escrituras del reintento no llegaron al volumen.
- Las semillas 1-4 de SPOT f0.1 y la semilla 2 de f0.25 activaron el kill switch de divergencia de los autores; sus checkpoints son artefactos tempranos y estan excluidos. Solo sobreviven dos ejecuciones completas de la ablacion con VAE oficial, etiquetadas como tales.
- Desviacion declarada de entorno: torch 2.4.1+cu121 en lugar del stack original de SPOT; hiperparametros sin cambios.
- La normalizacion de estados depende del subconjunto; cargar los pesos sin reconstruir el mismo subconjunto o sin pasar media y desviacion tipica propias produce resultados incorrectos.
- Dependencia de versiones antiguas (`gym` 0.18.3, `mujoco-py` 2.1.2.14, MuJoCo 2.1.0) que complica el despliegue en entornos modernos.
- El veredicto de falsacion de la Tabla 5 aplica al protocolo de evaluacion final; las mejores puntuaciones durante el entrenamiento si reproducen los numeros del articulo, lo que exige interpretar con cuidado cualquier comparacion.
- Licencia MIT permite uso comercial, pero el valor practico fuera de investigacion es nulo al tratarse de una politica especifica de un entorno simulado.

## Enlaces

- Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/stbr-hopper-policies
- Dataset con resultados y recetas: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/hopper-medium-v2-subsets
- Resultados completos (`RESULTS.md`): https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/hopper-medium-v2-subsets/blob/main/RESULTS.md
- Repo StBR: https://github.com/DarrenJum/StBR
- Repo SPOT: https://github.com/thuml/SPOT
- Articulo: arXiv:2610.38238
- Autor en Hugging Face: https://huggingface.co/ggigelmo1
- Autor en GitHub: https://github.com/ggigelmo
