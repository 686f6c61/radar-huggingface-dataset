# tsilva/SuperMarioBros-Nes-v0_Level7-3

## Resumen

SuperMarioBros-Nes-v0_Level7-3 es una política de aprendizaje por refuerzo entrenada desde cero para superar el nivel 7-3 de Super Mario Bros. de NES. La desarrolla el autor tsilva dentro del marco GradLab, una librería propia de entrenamiento RL, y se publica como bundle reproducible en Hugging Face (repo de 0,1 GB, creado el 20 de noviembre de 2026). No es un modelo de lenguaje: es un agente que mapea observaciones del emulador (fotogramas agrupados) a acciones del mando, y su relevancia radica en que ofrece un artefacto completo y verificable (pesos `model.zip`, manifiesto, receta ejecutada y vídeo de previsualización) de un resultado concreto y medido.

El entrenamiento combina PPO (Proximal Policy Optimization) con self-imitation learning (SIL), con fotogramas agrupados (*pooled frames*) y retardos iniciales muestreados uniformemente entre 0 y 30 fotogramas del emulador. Según la model card, el checkpoint seleccionado limpia el nivel en 289 de 310 episodios de evaluación (93,2 % ± 3,6 pp) tras 14.356.480 transiciones de entrenamiento. Es un caso de estudio de RL reproducible más que una herramienta de propósito general: requiere un ROM de Super Mario Bros. NES obtenido legalmente y la instalación de GradLab.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para aprendizaje por refuerzo (detalles de capas no disponibles); entrenada con PPO + self-imitation learning |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (agente RL; observaciones basadas en fotogramas agrupados del emulador) |
| Tipos de cuantización | No disponible (pesos en `model.zip` del runtime GradLab) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `model.zip` (pesos de política), `model.json` (manifiesto), `recipe.yaml` (receta), `replay.mp4` (previsualización) |

## Arquitectura y entrenamiento

La política se entrena desde cero con PPO, el algoritmo de optimización de política habitual en RL profundo, reforzado con self-imitation learning: el agente reutiliza sus propias trayectorias de éxito para acelerar el aprendizaje en un entorno con recompensa dispersa como es un nivel de plataformas. La entrada se construye con *pooled frames* (fotogramas del emulador agrupados antes de alimentar la red), y durante el entrenamiento los retardos iniciales se muestrean de forma uniforme entre 0 y 30 fotogramas del emulador, de modo que la política aprende a reaccionar desde distintos instantes del arranque del nivel.

El entrenamiento consumió 14.356.480 transiciones (semilla 4401; run `gradlab-4ca87522919e0b0ddfc52e41d20a81ae`; checkpoint `checkpoint-14356480-6dd3d4c579e8734c`). La evaluación descrita es de política estocástica congelada, con diez episodios por cada retardo inicial entre 0 y 30 fotogramas y diez semillas de acción; el checkpoint se seleccionó sobre ese mismo panel, sin conjunto de validación independiente, según advierte el autor. No se detallan la composición de la red (número de capas, canales, tamaño de la representación) ni hiperparámetros del entrenamiento en la model card.

## Capacidades

- Control de un agente en Super Mario Bros. NES, nivel 7-3, a partir de fotogramas del emulador.
- Tolerancia a retardos iniciales de arranque: entrenado con retardos uniformes de 0 a 30 fotogramas del emulador.
- Política estocástica: la evaluación usa muestreo de acciones con semillas concretas.
- No dispone de tool calling, razonamiento multi-paso en lenguaje natural, capacidades multilingües, visión general ni audio: no es un modelo de lenguaje ni multimodal.
- Reejecución y reproducción: el bundle incluye manifiesto, receta y vídeo de previsualización (`replay.mp4`) para verificar el comportamiento.
- Reproducibilidad mediante semilla y run identificados en la model card.

## Casos de uso

- Investigación en RL reproducible: reproducir el run `gradlab-4ca87522919e0b0ddfc52e41d20a81ae` con la receta `recipe.yaml` y comparar checkpoints en un entorno de referencia de plataformas con recompensa dispersa.
- Estudio de self-imitation learning: usado como línea base para comparar PPO puro frente a PPO + SIL en el mismo nivel y con el mismo presupuesto de transiciones (14,36 M).
- Evaluación robusta a retardos de arranque: medir el impacto de retardos iniciales de 0 a 30 fotogramas en la tasa de limpieza del nivel (289/310 en el panel de selección) en un entorno de benchmark de control.
- Punto de partida para *fine-tuning* de políticas en un nivel concreto: cargar el bundle y continuar el entrenamiento con perturbaciones del entorno o cambios de recompensa, aprovechando una política ya competente en 7-3.
- Demostraciones y material docente: usar `replay.mp4` y la ejecución con `gradlab play` en talleres o clases de aprendizaje por refuerzo para mostrar un pipeline completo de entrenamiento, selección y despliegue de política.
- Validación de la infraestructura GradLab: el bundle permite comprobar el flujo de carga de políticas remotas (`hf://...`) y de verificación de manifiestos en un caso real y pequeño (0,1 GB).

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes (panel de selección de checkpoint, política estocástica congelada, diez episodios por retardo inicial de 0 a 30 fotogramas, diez semillas de acción; medición sobre el mismo panel usado para seleccionar, sin holdout independiente):

| Métrica | Resultado del checkpoint seleccionado |
|---|---|
| Episodios limpios en el panel de evaluación | 289/310 (93,2 % ± 3,6 pp) |
| Episodios limpios con retardo inicial 0 | 9/10 |
| Pasos de política por episodio limpio | 676,4 ± 9,1 |
| Transiciones de entrenamiento | 14.356.480 |

No se han publicado comparaciones con otros modelos RL o benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio (0,1 GB) acota el orden de magnitud de los artefactos.
- GPU recomendadas: no especificadas; el entorno prescrito es `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level7-3'`, con instalación previa de GradLab.
- Ejecución en GPU de consumo: no confirmada; no hay requisitos de hardware declarados en la model card.
- Opciones de despliegue: GradLab (método oficial documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles; el único dato de coste es 676,4 ± 9,1 pasos de política por episodio limpio.
- Requisito adicional: el usuario debe aportar un ROM de Super Mario Bros. NES obtenido legalmente.

## Comparativa con modelos similares

No se han incluido otros modelos RL de Super Mario Bros. NES ni políticas comparables en la información proporcionada, por lo que la comparativa cuantitativa está no disponible. La colección `policies-supermariobros-nes-v0` del autor incluye otras políticas de la misma familia que podrían servir de referencia, pero no se dispone de sus métricas en este contexto.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level7-3 | No disponible | No aplica (RL) | 289/310 episodios limpios en el panel | No disponible | Hugging Face, librería GradLab |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgo de selección: el checkpoint se eligió sobre el mismo panel de evaluación que se reporta; el autor indica explícitamente que no hubo holdout independiente, así que 93,2 % puede ser optimista.
- Falsa sensación de generalidad: la política está entrenada y evaluada solo en el nivel 7-3 con retardos de 0 a 30 fotogramas; no hay evidencia de transferencia a otros niveles, otros retardos o modificaciones del entorno.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución libre; hay que contactar con el autor o revisar el repositorio antes de cualquier despliegue.
- Dependencia de terceros y del ROM: la ejecución requiere GradLab y un ROM de NES obtenido legalmente; sin ambos el artefacto no es directamente ejecutable.
- Formato interno no inspeccionado: los pesos viajan como `model.zip` dentro del runtime GradLab, sin documentación pública de arquitectura ni parámetros; es un dato relevante si se pretende integrar la política fuera de ese ecosistema.
- Riesgo de sobreajuste a las semillas de acción evaluadas: las cifras se dan con desviación estándar sobre diez semillas (93,2 % ± 3,6 pp), lo que refleja variabilidad no trivial entre partidas.
- Reproducibilidad acotada: aunque se provide semilla, run y receta, la falta de detalles de arquitectura y de hardware de entrenamiento dificulta reproducir el resultado bit a bit.

## Enlaces

- [Repositorio en Hugging Face: tsilva/SuperMarioBros-Nes-v0_Level7-3](https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level7-3)
- [GradLab (repositorio y documentación)](https://github.com/tsilva/gradlab)
- [Código del runtime de entrenamiento (commit fijado)](https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd)
- [Archivo privado verificado del run de entrenamiento](https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/bddc8f2e6372accc51535bddeaf28e805e39729c/gradlab-4ca87522919e0b0ddfc52e41d20a81ae.tar.zst)
- [Colección de políticas de Super Mario Bros. NES del autor](https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb)
