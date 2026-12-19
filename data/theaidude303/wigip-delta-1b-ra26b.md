# TheAIdude303/wigip-delta-1b-ra26b

## Resumen

Wigip Delta-1B (RA-26b) es un modelo de lenguaje de 1.024.117.248 parámetros desarrollado por Krushna Dere (Wigip Research) que implementa una arquitectura híbrida con un 75 % de capas libres de atención: 18 bloques Conv-GRU combinados con 6 bloques RoPE-GQA. El modelo se entrenó desde inicialización aleatoria sin copiar pesos del profesor mediante una técnica propietaria denominada Representational Assimilation (RA), un método de transferencia entre arquitecturas sin retropropagación global, seguido de un pulido ligero de las juntas (seam-weld polish).

Su relevancia es fundamentalmente metodológica: demuestra que es posible entrenar un modelo híbrido de 1B con un pico de VRAM de 7.946,2 MB (3,59 veces menos que un baseline E2E emparejado) y sin retropropagación global, alcanzando una perplejidad de 100,72 en el conjunto de test reservado de FineWeb-Edu tras 20,97 millones de tokens. No obstante, se trata de un checkpoint de investigación temprano, sin ajuste por instrucciones ni capacidades conversacionales, orientado a validar la eficiencia de escalado y de VRAM del método RA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas = 6 etapas x [3 HybridRecurrentBlock (Conv1d + GRU + SwiGLU) + 1 HybridGQABlock (RoPE + GQA + SwiGLU)] |
| Parametros totales | 1.024.117.248 (788,4M cuerpo + 235,7M embeddings factorizados no atados 151.936 <-> 768 <-> 1.536) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo distribuye safetensors en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,1 GB) |

## Arquitectura y entrenamiento

El modelo combina bloques recurrentes híbridos (convolución 1D + GRU + SwiGLU) con bloques de atención RoPE-GQA, organizados en 6 etapas de 4 capas cada una (3 recurrentes + 1 de atención). Los embeddings están factorizados y no atados, con vocabulario de 151.936 tokens y dimensión intermedia 768/1.536. El entrenamiento se realizó sobre 20,97 millones de tokens de FineWeb-Edu: 10,49 millones en la fase pura de Representational Assimilation con cero retropropagación global y 10,49 millones adicionales en la fase de pulido seam-weld.

El profesor utilizado durante el entrenamiento fue WeiboAI/VibeThinker-1.5B, del que se extrajeron 5 taps intermedios sin copiar ningún peso (verificado con max_abs_diff = 0,00e+00 tras recargar desde disco). La alineación representacional por etapa alcanzó valores de R² de [0,634, 0,568, 0,506, 0,475, 0,514] frente a [-0,014, -0,013, -0,014, -0,016, -0,019] del control con objetivos barajados. El checkpoint pre-pulido con 0-Global-BP (PPL 155,93, 10,49M tokens) también está archivado en el repositorio.

## Capacidades

- Generación de texto en inglés fluido y alineado con el dominio de FineWeb-Edu.
- Modelado de lenguaje autoregresivo con predicción de siguiente token (25,76 % de precisión en test reservado).
- Capacidad de razonamiento o matemáticas avanzadas: no disponible (el checkpoint no está ajustado por instrucciones).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre eficiencia de entrenamiento: el modelo sirve como referencia reproducible para validar métodos de transferencia entre arquitecturas sin retropropagación global, comparando su PPL de 100,72 con el baseline E2E de 248,96 en el mismo presupuesto de tokens.
- Experimentos de arquitecturas híbridas atención-recurrencia: permite estudiar el comportamiento de bloques Conv-GRU frente a bloques RoPE-GQA en un modelo de 1B con proporción 75/25, útil para diseñar modelos de contexto largo con menor coste de atención.
- Validación de técnicas de bajo consumo de VRAM: el pico de 7.946,2 MB en la fase RA (frente a 28.510,6 MB del baseline E2E) lo convierte en un banco de pruebas para entrenamiento en GPUs de gama media.
- Generación de texto de dominio educativo: puede emplearse para completar fragmentos de prosa técnica en inglés dentro del dominio FineWeb-Edu, aunque sin garantías factuales.
- Estudio de destilación sin copia de pesos: el checkpoint permite analizar hasta qué punto la asimilación representacional por etapas transmite conocimiento sin transferir tensores del profesor.
- Reproducción académica de métodos de alineación representacional: los valores R² por etapa publicados permiten replicar y comparar la métrica de asimilación en otros pares profesor-estudiante.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test reservado de FineWeb-Edu (V = 151.936):

| Brazo / Etapa | Tokens vistos | Backprop global | VRAM pico | PPL test (menor mejor) | Precisión siguiente token |
|---|---|---|---|---|---|
| Baseline híbrido E2E emparejado (1.024B) | 10,49M | E2E completa | 28.510,6 MB | 248,96 | 18,83 % |
| Control RA-26 con objetivo barajado | 2,10M | 0-Global-BP | 7.946,2 MB | 1.315,55 | 8,08 % |
| RA-26 híbrido RA (pre-pulido) | 10,49M | 0-Global-BP | 7.946,2 MB (3,59x menos) | 155,93 | 21,34 % |
| RA-26b pulido seam-weld (esta release) | 20,97M | +10,49M pulido | 18.392,2 MB | 100,72 | 25,76 % |

Alineación representacional por etapa (R² en 5 etapas): RA real [0,634, 0,568, 0,506, 0,475, 0,514] frente a control barajado [-0,014, -0,013, -0,014, -0,016, -0,019].

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos de 1.024M parámetros en bfloat16 (≈2 GB) y embeddings factorizados, se estima que cabe en GPUs consumer de 8 GB o superiores.
- GPU recomendadas: no disponible; el código de ejemplo usa CUDA o CPU y dtype bfloat16.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y superiores, aunque no hay mediciones publicadas.
- Opciones de despliegue: carga mediante el módulo propietario `modeling_wigip.py` descargado del Hub con `huggingface_hub`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura híbrida Conv-GRU + GQA no es estándar en esos runtimes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wigip Delta-1B (RA-26b) | 1.024M | No disponible | PPL 100,72 en FineWeb-Edu test | Apache 2.0 | Hugging Face |
| Qwen2.5-3B | 3B | No disponible en la información | No disponible en la información | No disponible en la información | Hugging Face |
| WeiboAI/VibeThinker-1.5B (profesor) | 1,5B | No disponible en la información | PPL 1.000,41 en prosa FineWeb-Edu (fuera de dominio) | No disponible en la información | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos híbridos de 1B de forma rigurosa.

## Limitaciones y advertencias

- Checkpoint de investigación temprano: entrenado con solo 20,97 millones de tokens; no es fiable a nivel factual, no está ajustado por instrucciones y no es apto para chat.
- El profesor (VibeThinker-1.5B) está especializado en matemáticas y código con RL, por lo que su PPL en prosa FineWeb-Edu (1.000,41) está fuera de dominio; el modelo no supera a su profesor en esa tarea.
- La comparación E2E se realizó a 10,49M tokens; el modelo pulido (20,97M tokens) no tiene un baseline E2E equivalente con el mismo presupuesto.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenar solo sobre FineWeb-Edu en inglés, es previsible un sesgo hacia prosa educativa en inglés.
- Riesgo de alucinación alto por el bajo número de tokens de entrenamiento y la ausencia de ajuste por instrucciones.
- Limitaciones de idioma: solo inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de investigación del modelo desaconseja su uso en producción.
- La arquitectura propietaria requiere cargar `modeling_wigip.py` del repositorio, lo que complica la integración con runtimes de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/TheAIdude303/wigip-delta-1b-ra26b
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Modelo profesor: https://huggingface.co/WeiboAI/VibeThinker-1.5B
- Checkpoint pre-pulido archivado: `checkpoints/ra26_0gbp_pre_polish/model.safetensors` (dentro del repositorio)
- Gráfico de trayectoria de pulido: `ra26b_report.png` (dentro del repositorio)
