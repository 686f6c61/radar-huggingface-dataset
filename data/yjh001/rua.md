# yjh001/RUA

## Resumen

RUA es un ajuste fino de Qwen3.8-27B (27.356.728.560 parametros) desarrollado por el usuario yjh001, orientado a robótica manipulativa y publicado bajo licencia Apache 2.0. El modelo parte del checkpoint base Qwen/Qwen3.8-27B y se entrena mediante aprendizaje por refuerzo (PEAR, una variante de GRPO con filtrado por recompensa de grupo) sobre tareas del benchmark LIBERO-Goal, en concreto la tarea 7 ("turn on the stove"). El checkpoint publicado corresponde al paso 200 de entrenamiento del trial 38, exportado en formato Transformers.

El modelo resuelve la conversión de un VLM generalista en un agente robótico que recibe observaciones de imagen (vista frontal y muñeca derecha) y emite acciones de brazo y pinza en incrementos cartesianos. La relevancia radica en que demuestra que un modelo de 27B con ventana de contexto de 260.096 tokens puede ejecutar planificación multi-paso sobre entornos simulados, pasando de un 2,8 % de éxito en el conjunto completo de LIBERO-Goal a un 9,0 % tras el ajuste, y de un 26 % a un 76 % en la tarea objetivo.

El repositorio incluye además un segundo conjunto de pesos (M1, paso 100) con un experimento de agarre a dos vistas sobre A800 y H100, lo que convierte a RUA en una ficha con dos artefactos de entrenamiento documentados y trazabilidad de evaluación mediante CSV y registros de reproducción en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.8, pipeline image-text-to-text) |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 260.096 tokens (ventana del modelo segun la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

RUA es un ajuste fino de Qwen3.8-27B, un transformer multimodal que procesa pares imagen-texto y genera texto y acciones. El entrenamiento se realiza con PEAR, un procedimiento de RL con recompensa binaria de tarea, GRPO estándar, filtrado de grupos por recompensa, 8 trayectorias por grupo y tasa de aprendizaje 1e-6. La configuración de entrenamiento documentada para el experimento M1 usa FSDP8/SP8 con 4 GPUs de rollout, TP2 y 8 GPUs de simulación en A800 (y 7 GPUs × 2 en H100), con generación a "xhigh" y un presupuesto de 256.000 tokens para trayectorias completas y 64.000 para las evaluaciones de la tarea 7.

La innovación técnica principal es el uso del propio VLM como planificador y controlador de un robot simulado, con observaciones de dos vistas (frontal y muñeca derecha) y acciones expresadas como incrementos en XYZ en centímetros, incrementos de Euler en radianes y variación de apertura de pinza en centímetros. La model card documenta que el modelo base se congela en su MTP3 original y que el ajuste se aplica sobre el checkpoint `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0` de Qwen3.8-27B. El autor advierte que las mejoras observadas provienen de un conjunto de cambios simultáneos (pesos iniciales, doble vista, indicaciones axiales, presupuesto de generación y recompensa) y que la contribución individual de cada factor requiere experimentos de ablación que aún no se han publicado.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa imágenes junto con instrucciones textuales y produce respuestas y planes de acción.
- Control robótico de manipulación: emite acciones de brazo (XYZ, Euler) y pinza a partir de observaciones visuales, en el formato definido por el entorno LIBERO.
- Planificación multi-paso: el presupuesto de generación de hasta 256.000 tokens permite cadenas de razonamiento largas antes de emitir la acción.
- Evaluación en benchmark LIBERO-Goal: ejecuta las tareas del conjunto Goal con instrucciones en lenguaje natural.
- Ajuste por RL verificable: el pipeline PEAR permite reentrenar con recompensas binarias de éxito en tarea.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo general: no disponible; el uso documentado es específico de robótica simulada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en RL para robótica: punto de partida reproducible para experimentos de PEAR/GRPO sobre LIBERO-Goal, con pesos, CSV de evaluación y scripts de reproducción enlazados desde la model card.
- Planificación de manipulación en simulación: el modelo recibe dos vistas (frontal y muñeca) y genera secuencias de acciones cartesianas para tareas como encender un fogón, útil para estudiar la transferencia de VLM a control.
- Ablación de factores de entrenamiento: al estar documentados los cambios aplicados (doble vista, indicaciones axiales, presupuesto de generación, recompensa), sirve como base para diseñar experimentos de control que aíslen cada contribución.
- Evaluación comparativa de checkpoints: los pesos del paso 200 y el conjunto M1 del paso 100 permiten comparar curvas de aprendizaje y estabilidad del entrenamiento.
- Generación de trayectorias sintéticas: las trayectorias largas generadas por el modelo pueden reutilizarse como datos de entrenamiento o para análisis de fallos en entornos simulados.
- Prototipado de agentes visuales con contexto largo: la ventana de 260.096 tokens permite mantener historiales de observaciones y acciones extensos en tareas de horizonte largo.

## Benchmarks y rendimiento

| Evaluación | Base Qwen3.8-27B | RUA paso 200 |
|---|---:|---:|
| LIBERO-Goal completo, 500 episodios | 14/500 (2,8 %) | 45/500 (9,0 %) |
| Task 7 reservada, trials 40–49 × 5 repeticiones | 13/50 (26 %) | 38/50 (76 %) |
| Task 7 estado inicial de entrenamiento, trial 38 × 20 repeticiones | 5/20 (25 %) | 15/20 (75 %) |

| Actualización (M1, paso 100) | A800 · BASE | H100 · HOME |
|---|---:|---:|
| Línea base original | 3/20 (15 %) | 1/20 (5 %) |
| Paso 50 | 13/20 (65 %) | 6/20 (30 %) |
| Paso 80 | 17/20 (85 %) | 16/20 (80 %) |
| Paso 100 | 18/20 (90 %) | 16/20 (80 %) |

Cada celda de la tabla M1 corresponde a 20 trayectorias con semilla de entorno 10, semilla de muestreo 42, jitter de reposición articular de 2°, 12 acciones por episodio, vistas frontal y muñeca derecha, modo "xhigh" y presupuesto de 256.000 tokens. No se han publicado resultados en benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,36 B parámetros en BF16 se requieren aproximadamente 55 GB solo para pesos, más caché KV para 260.096 tokens de contexto; el repo ocupa 111,3 GB por incluir varios checkpoints.
- GPU recomendadas: A800 y H100 son las plataformas documentadas por el autor para entrenamiento y evaluación; para inferencia en BF16 se necesita al menos una GPU de 80 GB o varias en tensor paralelo (TP2 en la configuración del autor).
- Cabe en GPU de consumo: no en BF16; requeriría cuantización a 4 bits (no publicada en el repo) para intentar encajar en una RTX 4090 de 24 GB, con pérdida de calidad no evaluada.
- Opciones de despliegue: Transformers (formato nativo del checkpoint); vLLM, llama.cpp, Ollama y TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles; la evaluación usa 4 GPUs de inferencia en 2 réplicas TP2 con 4 GPUs de simulación en paralelo (1 instancia por GPU en A800, 2 en H100).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| RUA (yjh001) | 27,36 B | 260.096 | VLM + RL para LIBERO-Goal | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (base) | 27,36 B | 260.096 | VLM generalista | Apache 2.0 | Hugging Face |
| Modelos específicos de política robótica (OpenVLA, RT-2 y similares) | no disponible en la información | no disponible | VLA entrenados para control | no disponible | no disponible |

La comparación directa con políticas robóticas dedicadas no puede realizarse con los datos aportados; la referencia más fiable es el propio modelo base, frente al que RUA mejora de 2,8 % a 9,0 % en LIBERO-Goal completo y de 26 % a 76 % en la tarea objetivo.

## Limitaciones y advertencias

- El éxito absoluto es bajo: 9,0 % en el conjunto completo de LIBERO-Goal (45 de 500), por lo que el modelo no es apto para producción robótica real sin un entrenamiento adicional sustancial.
- El ajuste está especializado en la tarea 7 ("turn on the stove") del trial 38; la generalización a otras tareas del benchmark es limitada y se desconoce su comportamiento fuera de LIBERO.
- Las mejoras documentadas provienen de varios cambios aplicados a la vez; el autor reconoce que falta un análisis de ablación para atribuir cada ganancia a un factor concreto.
- Riesgo de alucinación y de planes inválidos: no se han publicado métricas de robustez ante observaciones fuera de distribución ni ante perturbaciones no vistas en entrenamiento.
- Idiomas soportados no documentados; la model card está redactada en chino e inglés y no se especifica cobertura multilingüe.
- Sesgos conocidos: no disponibles; no se ha publicado ninguna evaluación de sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.8-27B, que deben verificarse por separado.
- Requisitos de hardware elevados (≈55 GB en BF16) y ausencia de cuantizaciones publicadas, lo que dificulta el despliegue en infraestructura modesta.
- Modelo con muy poca tracción (32 descargas, 0 likes) y creado en noviembre de 2026; no hay validación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yjh001/RUA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Registro de reproducción del experimento LIBERO-Goal Task 7: https://github.com/JiahuiYang01/pear-agentic-robot/blob/main/docs/experiments/libero-goal-task7-trial38.md
- Repositorio de reproducción M1 (dos vistas): https://github.com/JiahuiYang01/pear-agentic-robot/tree/m1-qwen-base-two-view-20261207/repro/m1-two-view
- CSV de evaluación M1: https://huggingface.co/yjh001/RUA/blob/main/m1-a800-base-step100/evaluations.csv
