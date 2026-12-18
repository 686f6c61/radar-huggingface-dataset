# yjh001/RUA

## Resumen

RUA es un modelo multimodal de tipo image-text-to-text derivado de Qwen3.8-27B (27.356.728.560 parámetros), desarrollado por el usuario yjh001 y publicado bajo licencia Apache 2.0. Su propósito principal es el control robótico mediante razonamiento visual-lenguaje: recibe observaciones de cámara (vista frontal y muñeca derecha) junto con instrucciones en lenguaje natural y produce acciones discretas para un brazo robótico (incrementos XYZ en centímetros, incrementos Euler en radianes y apertura de pinza). El ajuste se realiza con aprendizaje por refuerzo de parámetros completos (PEAR) sobre entornos de simulación LIBERO y escenarios propios de manipulación.

El modelo es relevante porque demuestra que un LLM multimodal de 27B puede adaptarse con RL a tareas de manipulación robótica de precisión, mejorando el éxito de tareas concretas de forma sustancial: en LIBERO-Goal Task 7 pasa de 26% a 76% en trials留出, y en el escenario M1 de doble vista alcanza 90% en 20 trayectorias tras 100 pasos de actualización. Los pesos se distribuyen en formato Transformers (safetensors) con un tamaño de repositorio de 222,6 GB, lo que refleja la acumulación de múltiples checkpoints de experimentos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.8-27B; detalles internos no disponibles |
| Parámetros totales | 27.356.728.560 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 260.096 tokens de ventana del modelo (según configuración de entrenamiento M1); presupuesto de generación de hasta 256.000 tokens |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

RUA parte de Qwen3.8-27B en precisión BF16 (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`) y se ajusta mediante PEAR (aprendizaje por refuerzo con parámetros completos) usando GRPO con recompensa binaria de tarea, filtrado de grupos por recompensa, 8 trayectorias por grupo y tasa de aprendizaje 1e-6. El entrenamiento se ejecuta con FSDP8/SP8, 4 GPU de rollout con TP2 y entre 7 y 8 GPU de simulación, con decodificación especulativa MTP3 congelada sobre el modelo base.

La configuración de observación incluye dos vistas (frontal y muñeca derecha), coordenadas absolutas del punto de agarre en el marco BASE (en centímetros) y acciones expresadas como incrementos XYZ, incrementos Euler y variación de apertura de pinza. El modo de razonamiento se fija en "xhigh" con presupuestos de generación de 256.000 tokens para la evaluación completa y 64.000 para tareas concretas. Se han publicado checkpoints de distintos pasos de entrenamiento (paso 50, 100, 200 y 250) correspondientes a experimentos con variantes de entorno y de prompt.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de pares imagen-texto.
- Control robótico de manipulación: genera acciones de brazo (XYZ, Euler, pinza) a partir de observaciones visuales.
- Razonamiento de múltiples pasos con presupuestos de generación muy amplios (hasta 256.000 tokens).
- Aprendizaje por refuerzo aplicado a tareas de manipulación en simulación (LIBERO-Goal, escenarios M1).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo de razonamiento "xhigh" documentado en las evaluaciones.

## Casos de uso

- Manipulación robótica en simulación LIBERO-Goal: el modelo resuelve tareas como encender una estufa (Task 7) con una tasa de éxito del 76% en trials留出 tras 200 pasos de RL, lo que lo hace adecuado para investigación en aprendizaje por refuerzo aplicado a robótica.
- Control de brazo con doble vista en escenarios M1: con observaciones frontal y de muñeca y acciones en incrementos XYZ/Euler, alcanza 90% de éxito en 20 trayectorias tras 100 pasos, útil para prototipos de agarre y manipulación de bloques.
- Evaluación de generalización OOD: el checkpoint H100 paso 250 obtiene 6/20 en semillas OOD (1001–1020), lo que permite medir la robustez del ajuste por RL frente a condiciones no vistas.
- Investigación en entrenamiento RL de modelos multimodales: el repositorio incluye configuraciones de FSDP, TP y decodificación especulativa MTP3 que sirven como referencia reproducible para ajustar LLMs de 27B en tareas de control.
- Generación de políticas robóticas basadas en lenguaje: el modelo acepta instrucciones en lenguaje natural y las traduce en secuencias de acciones, aplicable a pipelines de planificación jerárquica donde un LLM de alto nivel delega en un controlador de bajo nivel.
- Análisis de fallos y depuración de agentes: los registros de evaluación por paso (CSV, videos y reproducibilidad en GitHub) permiten estudiar modos de fallo como solicitudes de traslación fuera de límites o rechazos de planificación de pose.

## Benchmarks y rendimiento

| Evaluación | Base | Step 200 / checkpoint |
|---|---:|---:|
| LIBERO-Goal全套, 500 episodios | 14/500 (2,8%) | 45/500 (9,0%) |
| LIBERO-Goal Task 7留出, trials 40–49 × 5 | 13/50 (26%) | 38/50 (76%) |
| LIBERO-Goal Task 7 estado inicial de entrenamiento, trial 38 × 20 | 5/20 (25%) | 15/20 (75%) |
| M1 doble vista A800·BASE, paso 100 (20 trayectorias) | 3/20 (15%) | 18/20 (90%) |
| M1 doble vista H100·HOME, paso 100 (20 trayectorias) | 1/20 (5%) | 16/20 (80%) |
| M1 H100·BASE paso 250, seed12 fijo | no disponible | 20/20 |
| M1 H100·BASE paso 250, OOD seeds 1001–1020 | no disponible | 6/20 |
| M1 Fast-RUA paso 50, 14 estados × 8 muestras | no disponible | 93/112 (83,0%) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos (27,36B parámetros × 2 bytes), más KV cache y overhead; no cabe en GPU de consumo.
- GPU recomendadas: A800 y H100, según las configuraciones de entrenamiento y evaluación publicadas (FSDP8/SP8, TP2 en 4 GPU de inferencia).
- GPU de consumo: no cabe en RTX 4090 ni similares en BF16; requeriría cuantización no documentada.
- Opciones de despliegue: Transformers (formato safetensors); vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles. El entrenamiento usa decodificación especulativa MTP3 congelada y presupuestos de generación de 256.000 tokens, lo que implica costes de inferencia elevados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUA (yjh001) | 27,36B | 260.096 tokens (config. M1) | Multimodal + RL robótico | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (base) | 27B | no disponible | LLM multimodal general | no disponible | Hugging Face |
| Alternativas robóticas de 27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; el modelo genera acciones numéricas y puede producir solicitudes de traslación fuera de límites (documentado en el historial de experimentos).
- Limitaciones de contexto: la ventana de 260.096 tokens y los presupuestos de generación de hasta 256.000 tokens implican un coste computacional muy alto por episodio.
- Idioma: no se especifican idiomas soportados; la model card está en chino e inglés.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia que debe verificarse.
- Caveats para producción: los resultados publicados corresponden a entornos de simulación (LIBERO, M1) con condiciones controladas; la generalización OOD es limitada (6/20 en semillas OOD). La reproducibilidad depende de scripts y configuraciones externas en GitHub. El repositorio de 222,6 GB acumula múltiples checkpoints, no un único artefacto de producción.

## Enlaces

- Hugging Face: https://huggingface.co/yjh001/RUA
- Pesos BF16 y descarga M1 Fast-RUA: https://huggingface.co/yjh001/RUA/tree/main/m1-fast-rua-focus50
- Repositorio GitHub (resultados, código, datos y vídeos): https://github.com/JiahuiYang01/pear-agentic-robot/tree/ac6f1754ec70311e47252c4150816ed09d75b74e/repro/m1-fast-rua-focus50
- Registro de reproducción LIBERO-Goal Task 7: https://github.com/JiahuiYang01/pear-agentic-robot/blob/main/docs/experiments/libero-goal-task7-trial38.md
- Reproducción M1 doble vista: https://github.com/JiahuiYang01/pear-agentic-robot/tree/m1-qwen-base-two-view-20261207/repro/m1-two-view
- Reproducción M1 H100 paso 250: https://github.com/JiahuiYang01/pear-agentic-robot/tree/m1-step250-repro-20261211/repro/m1-h100-step250
- CSV de evaluaciones M1: https://huggingface.co/yjh001/RUA/blob/main/m1-a800-base-step100/evaluations.csv
