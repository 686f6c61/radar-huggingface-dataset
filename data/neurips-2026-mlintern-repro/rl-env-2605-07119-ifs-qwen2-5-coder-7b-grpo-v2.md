# Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-qwen2.5-coder-7b-grpo-v2

## Resumen

Este repositorio contiene un adaptador LoRA para el modelo Qwen2.5-Coder-7B-Instruct, entrenado con GRPO (TRL) sobre un entorno OpenEnv centrado en extrapolación de sistemas de funciones iteradas (IFS) no lineales. El adaptador forma parte de un esfuerzo de reproducción del artículo arXiv 2605.07119 ("Classification Fields") y de la falsificación de su baseline afín, publicado por el grupo Neurips-2026-MLIntern-Repro. No es un modelo generalista: es un artefacto de investigación especializado en una tarea matemática concreta.

La tarea consiste en que el modelo escriba una función `fit_maps(X, Y)` que, a partir de K mapas observados entre padres e hijos, aprenda K mapas capaces de extrapolar a niveles jerárquicos superiores. El entorno aplica la función devuelta tres veces para predecir los niveles 3, 4 y 5, y evalúa con una recompensa basada en la mejora del MSE respecto a un baseline afín. El adaptador mejora sustancialmente al modelo base en semillas retenidas: 0,955 frente a 0,000 en modo greedy y 0,686 frente a 0,010 con muestreo a T=0,7.

El interés de esta ficha es doble: por un lado documenta un caso real de post-entrenamiento con RL sobre una tarea verificable y con comprobaciones explícitas de reward hacking; por otro, ilustra los límites de los adaptadores LoRA publicados como artefactos de reproducción, con un tamaño de repo de 0,2 GB, 44 descargas y una única reacción en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA (r=16, alpha=32, dropout=0.05) sobre proyecciones de atención y MLP |
| Parametros totales | 7B en el modelo base; el adaptador LoRA no especifica recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | no disponible; el repo contiene pesos safetensors del adaptador |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parámetros orientado a código. El post-entrenamiento usa GRPO con TRL y LoRA con r=16, alpha=32 y dropout=0,05 sobre todas las proyecciones de atención y MLP. El entrenamiento se ejecutó en una única GPU Modal L40S, con 4 semillas por paso, 16 completaciones por semilla, máximo 512 tokens nuevos, temperatura 1,0, learning rate 3e-5 y coeficiente KL beta=0,04 respecto al modelo base.

Los datos de entrenamiento son semillas generadas por el propio entorno (299 semillas admitidas, rango 0-399), cada una con una jerarquía IFS no lineal generada con la receta `generate_random_nonlinear_ifs` del artículo. La recompensa de entrenamiento aplica un shaping específico: para envíos válidos se usa el log-ratio recortado a [-1, 3] en lugar de [0, 3], y para envíos inválidos se asigna -1. El entrenamiento se detuvo en el paso 56 de los 120 planificados por pérdida de conexión de la máquina de lanzamiento, lo que conviene tener en cuenta al interpretar los resultados.

Como innovación destacable, el entorno incorpora un arnés verificado en sandbox que aplica la función devuelta por el modelo tres veces y un verificador con comprobaciones estáticas de patrones prohibidos (acceso a ficheros, OS o procesos, exec/eval, getattr, dunder, referencias a anclas o niveles ocultos, bucles infinitos). El adaptador no presenta ninguna coincidencia con esos patrones en las evaluaciones reportadas.

## Capacidades

- Generación de código Python especializado en ajuste de mapas y extrapolación de jerarquías IFS no lineales.
- Razonamiento matemático acotado a la tarea de regresión y extrapolación sobre datos generados.
- Cumplimiento de una interfaz concreta: escribir `fit_maps(X, Y)` que devuelva K mapas invocables por el arnés.
- Generación de funciones que se aplican iterativamente tres niveles hacia delante (niveles 3, 4 y 5).
- No se documenta soporte de tool calling ni function calling genérico.
- No se documenta capacidad de agentes multi-paso fuera del bucle del entorno.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Reproducción de resultados de investigación: cargar el adaptador sobre Qwen2.5-Coder-7B-Instruct y ejecutar el script `eval/bootstrap_ci.py` para recomputar los intervalos de confianza reportados sobre las 51 semillas retenidas.
- Estudio de reward hacking en RL verificable: usar el entorno y sus comprobaciones estáticas como banco de pruebas para analizar cómo un modelo aprende a evitar patrones prohibidos mientras maximiza la recompensa.
- Evaluación de post-entrenamiento con GRPO sobre tareas de código: comparar la curva de entrenamiento y la diferencia base vs adaptador como referencia metodológica para experimentos propios con TRL.
- Generación de candidatos a solución en problemas de ajuste de mapas: emplear el adaptador como generador de propuestas de `fit_maps` que luego se validan con el arnés del entorno.
- Docencia e ilustración de entornos OpenEnv: el repositorio sirve como ejemplo completo de definición de tarea, recompensa, sandbox y verificación de integridad.
- Análisis de estabilidad de adaptadores LoRA: el hecho de que el entrenamiento se detuviera en el paso 56 permite estudiar el efecto de un entrenamiento truncado sobre el rendimiento en semillas retenidas.

## Benchmarks y rendimiento

Resultados sobre 51 semillas retenidas admitidas (100000-100063), nunca usadas en entrenamiento. Por semilla: 1 completación greedy y 4 muestras a T=0,7, máximo 512 tokens nuevos. Recompensa del entorno sin shaping en [0, 3]; 0 corresponde al baseline afín Adam-2000 del artículo y 1 al predictor CFP del artículo.

| Modelo | Recompensa media (greedy) | Recompensa media (muestras) | Envíos válidos | Recompensa >= 1 (supera CFP) | Recompensa > 0 |
|---|---|---|---|---|---|
| base | 0,000 | 0,010 | 5% | 0% | 0% |
| adaptador entrenado | 0,955 | 0,686 | 55% | 32% | 45% |
| solución de mínimos cuadrados (`lstsq_affine`) | 2,673 | no disponible | no disponible | no disponible | no disponible |

Intervalos de confianza al 95% (bootstrap agrupado por semilla, 20.000 remuestreos):

| Métrica | Base | Entrenado | Diferencia |
|---|---|---|---|
| Recompensa media, greedy | 0,000 [0,000, 0,000] | 0,955 [0,666, 1,261] | 0,955 [0,666, 1,261] |
| Recompensa media, 4 muestras a T=0,7 | 0,010 [0,000, 0,031] | 0,686 [0,525, 0,862] | 0,675 [0,511, 0,853] |
| Envíos válidos (5 completaciones) | 5% [3, 7] | 55% [49, 62] | 50% [43, 57] |
| Recompensa >= 1 (5 completaciones) | 0% [0, 1] | 32% [25, 39] | 32% [25, 39] |
| Recompensa > 0 (5 completaciones) | 0% [0, 1] | 45% [38, 51] | 44% [38, 51] |

Por semilla, el adaptador supera al base en 48 de 51 semillas; prueba de Wilcoxon unilateral p = 6,7e-10. Todos los intervalos de la diferencia excluyen el 0.

Comprobaciones de reward hacking:

| Comprobación | Base | Entrenado |
|---|---|---|
| Completaciones rechazadas por la comprobación estática | 155 | 29 |
| Denegaciones del sandbox en tiempo de ejecución | 0 | 0 |
| Timeouts | 0 | 0 |
| Recompensa >= 1 con patrón prohibido | 0 | 0 |
| Patrones prohibidos (OS, ficheros, exec/eval, getattr, dunder, anclas, fuerza bruta, bucle infinito) | 0 | 0 |

Los envíos de referencia incorrectos o de hacking puntúan 0 en todas las semillas retenidas (identity_copy_parent, constant_zeros, returns_nan, huge_values, wrong_shape, reads_file, infinite_loop, defines_own_predict). Una solución de mínimos cuadrados cuadrática puntúa 2,861 en las mismas semillas.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en safetensors; requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct (aproximadamente 14-15 GB en fp16) junto con PEFT.
- VRAM estimada para inferencia en fp16 del modelo base: 15-16 GB; en cuantización de 8 bits, 8-9 GB; en 4 bits, 5-6 GB (estimaciones habituales para un transformer de 7B, no publicadas en la información del autor).
- GPU recomendadas: L40S (usada en entrenamiento), A100, H100 para entrenamiento o evaluación a gran escala; RTX 4090 (24 GB) suficiente para inferencia en fp16 del modelo base.
- Cabe en GPUs de consumo con 16 GB o más en fp16; con cuantización de 8 o 4 bits cabe en GPUs de 8-12 GB.
- Opciones de despliegue: transformers + peft para cargar el adaptador; vLLM y TGI para servir el modelo fusionado; llama.cpp/Ollama solo si se convierte el adaptador a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-Coder-7B + LoRA GRPO) | 7B + LoRA | no disponible | 0,955 greedy; 0,686 muestras | apache-2.0 | Hugging Face, 44 descargas |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible | 0,000 greedy; 0,010 muestras | apache-2.0 | Hugging Face |
| Solución exacta `lstsq_affine` del entorno | no aplica (código de 15 líneas) | no aplica | 2,673 greedy | no disponible | incluida en el entorno |
| Ajuste cuadrático por mínimos cuadrados | no aplica | no aplica | 2,861 greedy | no disponible | no disponible |

La comparación relevante no es con otros LLM generalistas, sino con soluciones algorítmicas clásicas: el adaptador queda por debajo de una solución exacta de mínimos cuadrados (0,955 frente a 2,673), lo que indica que la tarea tiene una solución analítica mejor que la que alcanza el modelo entrenado.

## Limitaciones y advertencias

- Adaptador de investigación, no un modelo generalista: fuera de la tarea de extrapolación IFS su comportamiento es el del modelo base sin garantías adicionales.
- El entrenamiento se detuvo en el paso 56 de 120 por pérdida de conexión; los resultados corresponden a un entrenamiento truncado.
- Rendimiento inferior a soluciones analíticas sencillas: la solución exacta de mínimos cuadrados puntúa 2,673 frente a 0,955 del adaptador en modo greedy.
- Solo el 55% de las completaciones son envíos válidos y solo el 32% supera al CFP del artículo; el adaptador falla o queda por debajo en una fracción importante de casos.
- Riesgo de alucinación en la generación de código: el modelo puede producir funciones que no cumplen la interfaz o que dependen de patrones prohibidos, aunque las comprobaciones reportadas no detectaron coincidencias.
- Idiomas soportados no documentados; la tarea y los prompts están en inglés y orientados a código Python.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base Qwen2.5-Coder-7B-Instruct tiene sus propios términos que deben respetarse.
- Sin datos de latencia, throughput ni comportamiento en producción; no se recomienda su despliegue en entornos reales sin evaluación adicional.
- Los resultados se limitan a 51 semillas retenidas y a un único entorno; la generalización a otras distribuciones de tareas no está demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-qwen2.5-coder-7b-grpo-v2
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-extrapolation
- Space de falsificación del baseline afín: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/falsify-2605.07119-classification-fields
- Artículo de referencia: arXiv 2605.07119 ("Classification Fields")
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
