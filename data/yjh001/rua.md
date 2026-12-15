# yjh001/RUA

## Resumen

RUA es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario yjh001, obtenido mediante ajuste fino completo (full fine-tuning) con refuerzo por preferencias y exploración agregada (PEAR) sobre el modelo base Qwen/Qwen3.8-27B. El modelo está especializado en tareas de robótica: planificación y control de un brazo robótico en el entorno de simulación LIBERO-Goal, en concreto la tarea 7 ("turn on the stove"). El repositorio contiene varios checkpoints exportados de distintas fases de entrenamiento (Step 200 de LIBERO-Goal, y dos variantes M1 de agarre con doble vista).

El modelo mantiene la arquitectura y el tamaño del Qwen3.8-27B original (27.356.728.560 parámetros según los metadatos del Hub) y se distribuye en formato Transformers con pesos safetensors. Su relevancia radica en que demuestra que un modelo de lenguaje multimodal de gran tamaño puede mejorarse sustancialmente mediante RL agéntico en entornos simulados: en LIBERO-Goal Task 7, la tasa de éxito pasa del 26 % al 76 % en trials reservados, y en la tarea M1 de agarre con doble vista se alcanza un 90 % de éxito en el conjunto BASE frente al 15 % de la línea base.

La licencia es Apache 2.0. El modelo está pensado para investigadores en robótica y aprendizaje por refuerzo que necesiten reproducir experimentos de PEAR o utilizar los checkpoints como punto de partida en pipelines de evaluación robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, etiqueta `qwen3_5`), basada en Qwen/Qwen3.8-27B |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 260.096 tokens (ventana del modelo en configuración de generación); presupuestos de generación de 256.000 y 64.000 tokens según tarea |
| Tipos de cuantizacion | No disponible (los checkpoints se publican en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0` en el checkpoint M1) y se somete a ajuste fino completo con PEAR (reinforcement learning con exploración y preferencias agregadas), usando una recompensa binaria de tarea, GRPO estándar, filtrado de grupos por recompensa, grupos de 8 trayectorias y tasa de aprendizaje 1e-6. La generación emplea el modo `xhigh` con etiquetas think y decodificación especulativa MTP3 sobre el modelo base congelado.

El entrenamiento se realizó con FSDP8/SP8, 4 GPU de rollout con TP2 y GPUs de simulación (8×1 en el caso A800·BASE y 7×2 en H100·HOME). Las observaciones son de doble vista (vista frontal y muñeca derecha), con coordenadas absolutas en BASE (en cm) o relativas a la posición nominal de reinicio, y las acciones son incrementos en XYZ (cm), incrementos en Euler XYZ (radianes) y ancho de pinza (cm). En la rama M1 se ajustaron conjuntamente los pesos iniciales, las indicaciones de doble vista y eje, el presupuesto de generación y la recompensa de tarea; el autor advierte que la contribución de cada factor requiere experimentos de control univariante.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Planificación de acciones robóticas en entornos simulados (LIBERO-Goal), con salida de comandos de movimiento y control de pinza.
- Razonamiento multi-paso y uso de modo de pensamiento extendido (`xhigh`) con etiquetas think.
- Soporte de tool calling / function calling: no disponible explícitamente en la documentación; el modelo se usa como agente en el bucle de control robótico.
- Capacidades multilingües: no disponibles.
- Capacidades de visión: sí, entrada image-text-to-text con doble vista (frontal y muñeca).
- Capacidades de audio: no disponibles.
- Soporte de agentes: sí, entrenado para operar como agente en un entorno de simulación con observaciones y acciones paso a paso.

## Casos de uso

- Investigación en RL agéntico robótico: el checkpoint Step 200 sirve como `MODEL` en los scripts de evaluación PEAR para reproducir los resultados de LIBERO-Goal Task 7.
- Control de brazo robótico en simulación: el modelo genera incrementos de posición, orientación y pinza a partir de observaciones de doble vista, adecuado para entornos LIBERO con acciones de 12 pasos.
- Estudio de generalización OOD: la variante M1 H100 BASE Step 250 permite evaluar generalización fuera de distribución (seed 1001–1020) con métricas de éxito separadas.
- Punto de partida para fine-tuning en nuevas tareas: al mantener la arquitectura Qwen3.8-27B, puede reentrenarse con PEAR o GRPO en otras tareas de manipulación.
- Evaluación comparativa de métodos de RL: los CSV de evaluación incluidos permiten contrastar configuraciones (A800·BASE frente a H100·HOME) y curvas de éxito por paso de actualización.
- Generación de trayectorias de demostración: el modelo puede producir secuencias de acciones de alta tasa de éxito (90 % en BASE) para inicializar políticas o datasets de imitación.
- Análisis de fallos y ablaciones: los registros de experimentos del repositorio GitHub documentan problemas de desajuste de turnos, rechazo de planificación de pose y estados iniciales difíciles, útiles para depurar pipelines propios.

## Benchmarks y rendimiento

| Evaluación | Base | Step 200 |
|---|---:|---:|
| Goal completo, 500 episodios | 14/500 (2,8 %) | 45/500 (9,0 %) |
| Task 7 reservado, trials 40–49 × 5 | 13/50 (26 %) | 38/50 (76 %) |
| Task 7 estado inicial de entrenamiento, trial 38 × 20 | 5/20 (25 %) | 15/20 (75 %) |

Evaluación M1 de doble vista (20 trayectorias por celda, seed 10, seed de muestreo 42, jitter de reinicio articular de 2°, 12 acciones, vistas frontal y muñeca derecha, `xhigh`, presupuesto de 256.000 tokens):

| Paso | A800 · BASE | H100 · HOME |
|---|---:|---:|
| Base original | 3/20 (15 %) | 1/20 (5 %) |
| 10 | 2/20 (10 %) | 3/20 (15 %) |
| 20 | 4/20 (20 %) | 2/20 (10 %) |
| 30 | 3/20 (15 %) | 5/20 (25 %) |
| 40 | 7/20 (35 %) | 6/20 (30 %) |
| 50 | 13/20 (65 %) | 6/20 (30 %) |
| 60 | 9/20 (45 %) | 15/20 (75 %) |
| 70 | 12/20 (60 %) | 14/20 (70 %) |
| 80 | 17/20 (85 %) | 16/20 (80 %) |
| 90 | 15/20 (75 %) | 16/20 (80 %) |
| 100 | 18/20 (90 %) | 16/20 (80 %) |

Variante M1 H100 BASE Step 250: 20/20 con seed fijo 12 y 6/20 en OOD (seeds 1001–1020).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 27.356.728.560 parámetros en BF16 se requieren aproximadamente 55 GB solo para pesos, más memoria para KV cache y activaciones.
- GPU recomendadas: A800 y H100 (usadas en el entrenamiento y la evaluación del autor, con TP2 para inferencia); también válidas A100 de 80 GB.
- Cabe en GPU de consumo: no disponible; por tamaño, no entra en GPUs de consumo de 24 GB sin cuantización, y no se publican pesos cuantizados.
- Opciones de despliegue: Transformers (formato nativo del repo); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación usa presupuestos de 256.000 y 64.000 tokens de respuesta con modo `xhigh` y decodificación especulativa MTP3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUA (yjh001) | 27,36 B | 260.096 | Robótica, RL con PEAR sobre Qwen3.8-27B | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | 27 B (familia) | No disponible | Modelo base multimodal general | No disponible en la información | Hugging Face |
| Otros modelos robóticos de la familia LIBERO | No disponible | No disponible | Políticas específicas de manipulación | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos frente a modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en tareas concretas de simulación (LIBERO-Goal Task 7 y agarre M1); su rendimiento fuera de esos entornos no está establecido.
- Las métricas de éxito son bajas en la evaluación completa de Goal (9,0 % en Step 200), por lo que no es apto como política general sin entrenamiento adicional.
- El autor advierte que las mejoras de M1 combinan varios cambios simultáneos y que su contribución individual no está aislada mediante control univariante.
- Los resultados dependen de configuración de evaluación muy específica (seeds, jitter, presupuesto de tokens, modo `xhigh`); variaciones en estas condiciones pueden alterar el rendimiento.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación en la planificación de acciones: el propio autor menciona solicitudes de traslación fuera de límites y rechazos de planificación de pose en experimentos previos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales no reflejadas en esta ficha.
- El tamaño del repositorio (166,9 GB) y de los pesos dificulta el despliegue en entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/yjh001/RUA
- Repositorio GitHub (PEAR agentic robot): https://github.com/JiahuiYang01/pear-agentic-robot
- Registro de experimentos LIBERO-Goal Task 7: https://github.com/JiahuiYang01/pear-agentic-robot/blob/main/docs/experiments/libero-goal-task7-trial38.md
- Reproducción M1 doble vista: https://github.com/JiahuiYang01/pear-agentic-robot/tree/m1-qwen-base-two-view-20261207/repro/m1-two-view
- Reproducción M1 H100 Step 250: https://github.com/JiahuiYang01/pear-agentic-robot/tree/m1-step250-repro-20261211/repro/m1-h100-step250
