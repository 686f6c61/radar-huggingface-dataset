# ZuhalSicim/tunnel-taught-lfm3-fair-designer

## Resumen

`tunnel-taught-lfm3-fair-designer` es un adaptador LoRA sobre el modelo base LiquidAI/LFM3-1.7B, desarrollado por ZuhalSicim. El modelo está especializado en el diseño generativo de carenados aerodinámicos (fairings) alrededor de cargas útiles circulares, y ha sido entrenado exclusivamente mediante retroalimentación de un túnel de viento computacional 2D basado en el método de lattice Boltzmann (LBM), implementado en el proyecto Tunnel-Taught. La particularidad metodológica es que el modelo nunca vio durante el entrenamiento la tarea exacta de evaluación (un único círculo en el origen a Reynolds 100), lo que lo convierte en un caso de estudio sobre generalización en diseño ingenieril.

El repositorio contiene dos adaptadores LoRA (rango 32, alpha 64) que deben aplicarse secuencialmente: un primer adaptador de ajuste supervisado (SFT) entrenado sobre las mejores formas encontradas por el optimizador CMA-ES en 64 tareas de entrenamiento, y un segundo adaptador de GRPO (Group Relative Policy Optimization) entrenado sobre el modelo con el adaptador SFT ya fusionado, usando el arrastre medido por el túnel como única recompensa. El modelo base es un transformer de 1.700 millones de parámetros de Liquid AI, y los adaptadores se distribuyen en formato safetensors con la librería PEFT.

La relevancia del modelo es doble: por un lado, demuestra que es posible enseñar diseño aerodinámico a un modelo de lenguaje pequeño mediante un simulador físico como única señal de supervisión; por otro, el diseño experimental (comparación con un "primer estudiante" que sí tuvo ventaja en la tarea de examen) permite cuantificar el valor de esa ventaja. El modelo está pensado para generar contornos de carenados en formato de texto que luego se evalúan en el túnel LBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, alpha 64, dropout 0) sobre todas las capas lineales del modelo base LiquidAI/LFM3-1.7B |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base tiene 1.700 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en float32; el modelo base en float16 durante el entrenamiento) |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (adaptadores PEFT); no se incluyen los pesos del modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre todas las capas lineales de LiquidAI/LFM3-1.7B en la revisión `f382538cba9c99c6706a608e91c567c7b530b751`. El entrenamiento se realizó en una única NVIDIA T4 de Colab (sin soporte bfloat16), con pesos en float16 y adaptadores en float32 bajo precisión mixta automática. El proceso consta de dos etapas: una etapa supervisada (SFT) de 22 minutos sobre las mejores formas encontradas por el optimizador CMA-ES en 64 tareas de entrenamiento, y una etapa de GRPO de 202 pasos y 7 horas y 16 minutos, donde la única recompensa es el arrastre medido por el túnel de viento LBM 2D. La etapa GRPO se entrena sobre el modelo con el adaptador SFT fusionado, por lo que solo funciona apilada sobre él.

La innovación técnica principal es el uso de un simulador físico (túnel de viento LBM 2D) como fuente de recompensa para el aprendizaje por refuerzo, sin datos humanos ni preferencias anotadas. El conjunto de entrenamiento consta de 64 tareas, todas con dos o tres cargas útiles circulares, y ninguna contiene la configuración del examen (un único círculo en el origen a Reynolds 100). El entrenamiento se realizó con 16 lecciones por paso en la etapa supervisada y 64 respuestas (8 prompts, 8 respuestas cada una) en GRPO, con 2 lecciones y 4 respuestas por pasada para ajustarse a los 15 GB de VRAM de la T4, recomputando activaciones. El código de entrenamiento se encuentra en `kaggle/school_2.py`, `school/train_designer.py` y `school/rebuild_designer.py` del repositorio Tunnel-Taught.

## Capacidades

- Generación de texto especializada en la descripción de contornos de carenados aerodinámicos alrededor de una o varias cargas útiles circulares.
- Razonamiento de diseño ingenieril guiado por objetivos de minimización de arrastre.
- Generación de formas en un formato textual que el túnel LBM puede interpretar y evaluar.
- Capacidad de generalización a configuraciones de carga útil no vistas durante el entrenamiento (dos o tres círculos en distintas posiciones).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se ha documentado modo de pensamiento (thinking mode), visión ni audio.

## Casos de uso

- Diseño preliminar de carenados en ingeniería aerodinámica: el modelo genera contornos de fairings alrededor de cargas útiles circulares que pueden evaluarse rápidamente en un túnel LBM 2D para filtrar candidatos antes de simulaciones CFD de mayor fidelidad. Es adecuado porque ha sido entrenado exclusivamente con la señal de arrastre del túnel, lo que alinea su salida con el objetivo de minimización de resistencia.
- Optimización de formas en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1.700 millones de parámetros, puede ejecutarse en una GPU de consumo (T4, RTX 4090) y servir como generador de propuestas en bucles de optimización evolutiva o CMA-ES, reduciendo el número de evaluaciones costosas del simulador.
- Investigación en aprendizaje por refuerzo con recompensas físicas: el modelo sirve como caso de estudio reproducible de entrenamiento GRPO donde la recompensa proviene de un simulador (lattice Boltzmann) en lugar de preferencias humanas, útil para investigar la alineación entre modelos de lenguaje y objetivos físicos.
- Generación de datos sintéticos para entrenamiento de modelos de diseño: las formas generadas y evaluadas por el túnel pueden usarse para aumentar conjuntos de datos de pares forma-arrastre en estudios de surrogate modeling.
- Docencia y divulgación en diseño generativo: el par de adaptadores (SFT y GRPO) y la comparación con el "primer estudiante" permiten ilustrar el impacto de la ventaja en la tarea de evaluación y el valor del aprendizaje por refuerzo sobre el ajuste supervisado.
- Evaluación comparativa de métodos de entrenamiento: el repositorio documenta métricas detalladas (porcentaje de respuestas interpretables, respuestas que se ejecutan, arrastre medio eliminado) que permiten comparar SFT frente a GRPO en una tarea de diseño concreta.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y se refieren a la tarea de examen (un círculo en el origen, Reynolds 100, arrastre de la carga desnuda: 1.509). Cada etapa se evaluó diez veces en una Colab T4 con el juez oficial (judge 2).

| Etapa | Intentos puntuados | Mejor | Mediana | Peor | Arrastre eliminado (mediana) |
|---|---|---|---|---|---|
| Supervisada | 10 de 10 | 1.108 | 1.118 | 1.163 | 26 % |
| Reforzada | 10 de 10 | 1.108 | 1.118 | 1.123 | 26 % |
| Primer estudiante, supervisado (con ventaja) | 10 de 10 | 1.109 | 1.117 | 1.129 | 26 % |
| Primer estudiante, reforzado (con ventaja) | 10 de 10 | 1.102 | 1.103 | 1.110 | 27 % |

En tareas de entrenamiento retenidas (ocho tareas nunca vistas, ocho respuestas cada una, juez de práctica):

| Etapa | Respuestas interpretables como contorno | Respuestas que se ejecutan | Cuota media de arrastre eliminado | Mejor respuesta de una tarea (mediana) |
|---|---|---|---|---|
| Tal cual | 25 % | 5 % | -672 % | -50 % |
| Supervisada | 98 % | 81 % | 7,6 % | 13,0 % |
| Reforzada | 98 % | 92 % | 10,2 % | 13,8 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó en una T4 de 15 GB con el modelo base en float16 y los adaptadores en float32, lo que sugiere que la inferencia cabe holgadamente en GPUs de 16 GB.
- GPU recomendadas: NVIDIA T4 (usada en el entrenamiento), RTX 4090, A100, H100. Cualquier GPU con al menos 16 GB de VRAM debería ser suficiente para el modelo base en float16 más los adaptadores.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en RTX 3090, RTX 4080 y GPUs con 16 GB o más.
- Opciones de despliegue: PEFT (carga de adaptadores sobre el modelo base), transformers con los adaptadores apilados (SFT y luego GRPO), y potencialmente llama.cpp u Ollama si se fusionan los adaptadores y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tunnel-taught-lfm3-fair-designer | 1.700 M (base) + LoRA | No disponible | Carenados aerodinámicos con recompensa LBM | LFM Open License v1.0 | Hugging Face (adaptadores) |
| tunnel-taught-lfm3-designer | 1.700 M (base) + LoRA | No disponible | Carenados aerodinámicos (con ventaja en la tarea de examen) | LFM Open License v1.0 | Hugging Face (adaptadores) |
| LiquidAI/LFM3-1.7B | 1.700 M | No disponible | Modelo de lenguaje general | LFM Open License v1.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables especializados en diseño aerodinámico con recompensa de simulador en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés y para una tarea muy concreta (contornos de carenados alrededor de cargas circulares); su uso fuera de ese dominio producirá resultados no fiables.
- Riesgo de alucinación: aunque el 98 % de las respuestas se interpretan como contornos, solo el 92 % se ejecutan correctamente en el túnel (etapa reforzada), y en tareas retenidas la cuota media de arrastre eliminado es del 10,2 %, con casos de formas que aumentan el arrastre.
- La ventaja en la tarea de examen es limitada: en la etapa reforzada, el modelo sin ventaja solo supera al primer estudiante en 3 de 100 pares de intentos, con una mediana 0,015 superior.
- El adaptador GRPO solo funciona apilado sobre el adaptador SFT; no es un modelo autónomo.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE incluido.
- El modelo base no se incluye en el repositorio; es necesario descargarlo por separado desde LiquidAI/LFM3-1.7B.
- El túnel de viento es 2D y basado en lattice Boltzmann, por lo que las formas generadas no capturan efectos tridimensionales ni regímenes turbulentos complejos.
- El entrenamiento se realizó en una sola T4 con precisión float16, lo que puede introducir limitaciones numéricas en la generación de formas.

## Enlaces

- Hugging Face: https://huggingface.co/ZuhalSicim/tunnel-taught-lfm3-fair-designer
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Primer estudiante (con ventaja): https://huggingface.co/ZuhalSicim/tunnel-taught-lfm3-designer
- Repositorio Tunnel-Taught: https://github.com/zuhalsicim/tunnel-taught
