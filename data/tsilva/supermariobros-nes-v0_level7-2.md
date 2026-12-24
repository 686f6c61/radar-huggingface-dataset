# tsilva/SuperMarioBros-Nes-v0_Level7-2

## Resumen

SuperMarioBros-Nes-v0_Level7-2 es una política de aprendizaje por refuerzo entrenada desde cero para superar el nivel 7-2 de Super Mario Bros. de NES. La publica el autor tsilva dentro del proyecto GradLab, una librería propia de entrenamiento y evaluación de agentes, y se distribuye como paquete de checkpoint (no como un modelo de lenguaje). El problema que resuelve es concreto: producir un agente capaz de completar un nivel especialmente complejo del juego clásico bajo condiciones variables de arranque.

El entrenamiento combina PPO (Proximal Policy Optimization) con self-imitation learning (SIL), utiliza fotogramas agrupados (pooled frames) como observación y muestrea retardos iniciales uniformes entre 0 y 30 fotogramas del emulador. Tras 12.406.784 transiciones de entrenamiento, el checkpoint seleccionado logra 308/310 clears (99,4 % ± 1,4 pp) en el panel de evaluación y 10/10 clears con retardo inicial cero, con una media de 832,0 ± 3,3 pasos de política por clear.

Su relevancia es acotada pero clara: es un ejemplo reproducible y trazable de entrenamiento RL desde cero con evaluación estocástica congelada, con receta, semilla y manifiesto incluidos en el bundle. No es un modelo de propósito general: no genera texto, no procesa lenguaje natural y su pipeline declarado es `reinforcement-learning`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (agente PPO con self-imitation learning) sobre observaciones de fotogramas agrupados del emulador; arquitectura de red no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; la política opera sobre fotogramas y retardos iniciales de 0 a 30 fotogramas del emulador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Paquete de checkpoint: `model.zip` (política), `model.json` (manifiesto), `recipe.yaml` (receta ejecutada) y `replay.mp4` (previsualización) |

## Arquitectura y entrenamiento

La política se entrena con PPO combinado con self-imitation learning, un esquema que reutiliza trayectorias propias de alta recompensa para reforzar las acciones tomadas en estados exitosos. La observación se construye con fotogramas agrupados (pooled frames) del emulador y el entorno añade retardos iniciales muestreados de forma uniforme entre 0 y 30 fotogramas brutos del emulador, de modo que el agente debe ser robusto a distintos instantes de arranque del nivel. La model card no detalla el número de capas, el tamaño de las capas convolucionales ni la función de valor.

El entrenamiento acumula 12.406.784 transiciones. La evaluación final congela la política en modo estocástico y ejecuta diez episodios por cada retardo inicial entre 0 y 30 fotogramas; el checkpoint se selecciona sobre ese mismo panel, por lo que las métricas publicadas reflejan rendimiento de selección y no de un conjunto de validación independiente. La procedencia está documentada: semilla de entrenamiento 4401, run `gradlab-3b6d3373207833dc34510fcea872e646` y checkpoint `checkpoint-12406784-80f2c91a723c9983`.

## Capacidades

- Control de un agente en Super Mario Bros. de NES, concretamente en el nivel 7-2.
- Completar el nivel con retardos iniciales variables entre 0 y 30 fotogramas del emulador.
- Política estocástica evaluable con distintas semillas de acción (se reportan desviaciones típicas de 1,4 pp en clears y 3,3 en pasos por clear).
- Ejecución reproducible mediante la CLI de GradLab: `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level7-2'`.
- Previsualización del comportamiento incluida en el bundle (`replay.mp4`).
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, capacidades conversacionales ni soporte multilingüe.

## Casos de uso

- Reproducción de experimentos de RL: el bundle incluye `recipe.yaml`, semilla y manifiesto, lo que permite repetir el entrenamiento y verificar la selección del checkpoint en un entorno propio.
- Investigación en self-imitation learning: sirve como caso base para comparar PPO puro frente a PPO + SIL en un dominio con recompensa densa y horizonte largo.
- Estudio de robustez a condiciones iniciales: el diseño de retardos iniciales uniformes de 0 a 30 fotogramas permite analizar cómo degrada el rendimiento un agente cuando cambia el instante de arranque.
- Benchmarking de librerías de RL: el paquete es un artefacto cerrado y trazable que puede usarse para validar implementaciones de RL en NES dentro de GradLab u otras herramientas compatibles con checkpoints en `model.zip`.
- Docencia y demostraciones: `gradlab play` con un checkpoint de nivel 7-2 ofrece un ejemplo ejecutable de política entrenada desde cero, útil en cursos de aprendizaje por refuerzo.
- Análisis de vídeo de política: el `replay.mp4` incluido permite inspeccionar decisiones y detectar puntos de fallo sin necesidad de reinstalar el entorno.
- Verificación de integridad de artefactos: el enlace al archivo privado de la run permite auditar la correspondencia entre transiciones, receta y checkpoint final.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint seleccionado:

| Metrica | Valor |
|---|---|
| Clears en el panel de evaluación | 308/310 (99,4 % ± 1,4 pp) |
| Clears con retardo inicial cero | 10/10 |
| Pasos de política por clear | 832,0 ± 3,3 |
| Transiciones de entrenamiento | 12.406.784 |

Metodología declarada: evaluación con política estocástica congelada, diez episodios por cada retardo inicial de 0 a 30 fotogramas brutos, diez semillas de acción; las desviaciones típicas son muestrales entre semillas y los tiempos de clear se promedian dentro de cada semilla con clear. No se empleó conjunto de holdout independiente. No se publican comparativas numéricas con otras políticas sobre este nivel.

## Requisitos de hardware

- VRAM estimada: no disponible (tamaño de parámetros no publicado; el repo completo ocupa 0,1 GB, lo que sugiere un artefacto pequeño, pero no se desglosa el tamaño de `model.zip`).
- GPU recomendadas: no disponibles. Al tratarse de una política de RL para NES, la inferencia es una pasada de red por fotograma y no requiere acelerador dedicado; la ejecución puede hacerse en CPU.
- GPU de consumo: no disponible como recomendación oficial; cabe esperar que cualquier GPU de consumo o la propia CPU sean suficientes, pero es una inferencia no confirmada por el autor.
- Opciones de despliegue: GradLab (CLI `gradlab play`), requiere una ROM de Super Mario Bros. NES obtenida legalmente. No se declaran formatos de servicio como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de checkpoint.
- Latencia y throughput: no disponibles. Solo se informa de 832,0 ± 3,3 pasos de política por clear, que es una medida de longitud de episodio, no de velocidad real.

## Comparativa con modelos similares

| Modelo | Tipo | Nivel / tarea | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level7-2 | Política RL (PPO + SIL) | Super Mario Bros. NES, nivel 7-2 | 308/310 clears (99,4 %) en panel de selección | no disponible | Hugging Face + colección de políticas de Mario del autor |
| Resto de políticas de la colección `policies-supermariobros-nes-v0` | Políticas RL del mismo autor | Otros niveles de Super Mario Bros. NES | no disponible | no disponible | Hugging Face |
| Otras políticas de RL para NES de terceros | Políticas RL | Juegos NES | no disponible | no disponible | no disponible |

La información disponible no incluye métricas de modelos comparables de terceros, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no especificada: no hay declaración de licencia en la model card ni en los metadatos, por lo que no puede asumirse uso comercial permitido. Cualquier uso en producción requiere contactar con el autor.
- Sesgo de selección: el checkpoint se eligió sobre el mismo panel de evaluación que se reporta (retardos de 0 a 30 fotogramas, 10 episodios por retardo); no hay holdout independiente, de modo que el 99,4 % sobreestima el rendimiento esperado en condiciones no vistas.
- Alcance mínimo: la política está especializada en un único nivel de un único juego. No transfiere a otros niveles, otras versiones del juego ni a otros dominios.
- Requisito legal externo: el uso necesita una ROM de Super Mario Bros. de NES obtenida legalmente; la política no incluye el juego ni el emulador.
- Dependencia de GradLab: la ejecución declarada depende de la librería GradLab y de su versión de runtime (referenciada a un commit concreto); la compatibilidad con otras herramientas no está documentada.
- Riesgo de sobreajuste a la dinámica del emulador: la métrica se mide en fotogramas brutos del emulador; variaciones de emulador, tasa de refresco o versión de la ROM pueden alterar el comportamiento y no han sido evaluadas.
- Documentación incompleta: no se publican arquitectura de red, número de parámetros, hiperparámetros de PPO/SIL, composición de la recompensa ni detalles del preprocesado de fotogramas agrupados.
- Licencias de terceros no verificadas: no hay información sobre la licencia del código de GradLab utilizado para entrenar, que debe revisarse por separado antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level7-2
- Coleccion de politicas de Mario del autor: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Codigo del runtime de entrenamiento (commit referenciado): https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd
- Archivo de la run de entrenamiento: https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/50cb287dd800c21085fb84410add8f33ba9e793c/gradlab-3b6d3373207833dc34510fcea872e646.tar.zst
