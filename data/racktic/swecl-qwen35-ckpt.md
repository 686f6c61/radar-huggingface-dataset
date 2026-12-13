# Racktic/swecl-qwen35-ckpt

## Resumen

swecl-qwen35-ckpt es una colección de checkpoints de aprendizaje por refuerzo (RL) sobre el modelo base Qwen3.5-4B, publicada por el usuario Racktic. El entrenamiento aplica una metodología denominada ACT/WRITE co-evolving memory RL sobre datos de episodios del benchmark SWE-Bench-CL (configuración 6p6), utilizando el framework miles con GRPO y sin cpu-offload. No se trata de un modelo nuevo entrenado desde cero, sino de pesos derivados del checkpoint oficial Qwen/Qwen3.5-4B.

El repositorio contiene dos ramas experimentales: una de control (actonly-6p6) en la que solo se entrena la política ACT mientras la componente WRITE permanece congelada, y otra de co-entrenamiento (write-delta-6p6) en la que ambas componentes evolucionan conjuntamente con una recompensa definida como la ganancia incremental entre iteraciones. Los checkpoints se exportan en iteraciones seleccionadas (7, 15, ..., 79 en el brazo de control; hasta 71 en el de co-entrenamiento).

La relevancia de esta publicación es fundamentalmente experimental: documenta un intento de aplicar RL con memoria co-evolutiva a tareas de ingeniería de software continuada (SWE-Bench-CL). El tamaño del repositorio (cerca de 10 TB) refleja que se almacenan múltiples checkpoints intermedios de un modelo de aproximadamente 4 000 millones de parámetros, no un único artefacto de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con componentes Mamba y atención lineal (heredada de Qwen3.5-4B); incluye torre visual y tensores mtp |
| Parametros totales | aproximadamente 4 000 millones (modelo base Qwen3.5-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible; los pesos se publican en bf16/fp32 según el contrato del checkpoint base |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model-graft.safetensors, exportado desde Megatron torch_dist con conversión de language-tower) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer híbrido que combina capas de atención con capas de tipo Mamba y atención lineal, e incluye una torre visual (model.visual.*) y tensores de multi-token prediction (mtp.*). En esta publicación esos componentes visuales y mtp no se entrenaron: los 312 tensores correspondientes se injertan literalmente desde el checkpoint base en model-graft.safetensors. Los tensores de la familia Mamba en fp32 (A_log, normas de linear_attn, 48 claves) se reescalan de bf16 a fp32 para respetar el contrato de tipos del modelo base, manteniéndose numéricamente idénticos a los valores entrenados.

El entrenamiento se realizó con el framework miles aplicando GRPO sobre datos de episodios de SWE-Bench-CL en la configuración 6p6. La innovación metodológica es el esquema ACT/WRITE co-evolving memory RL: una componente ACT (política de acción) y una componente WRITE (escritura de memoria) que pueden entrenarse por separado (brazo de control con WRITE congelado) o conjuntamente, con una recompensa para WRITE definida como R(M_k) = gain[k+1] − gain[k], es decir, la mejora marginal de rendimiento atribuible a la memoria escrita. Cada exportación superó una validación de cuatro puertas: paridad completa de claves, formas y tipos frente al base; verificación de diferencias en la torre de lenguaje; comprobación de identidad byte a byte de los tensores visuales; y una prueba de carga y generación en sglang.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-4B.
- Capacidad de visión preservada por injerto de la torre visual original (no reentrenada).
- Multi-token prediction mediante los tensores mtp heredados del base.
- Memoria episódica co-evolutiva orientada a tareas de ingeniería de software continuada (SWE-Bench-CL).
- Soporte de tool calling: no confirmado en la información disponible.
- Soporte de agentes multi-paso: el entrenamiento está orientado a episodios de resolución de issues, lo que sugiere uso agéntico, aunque no se detalla en la model card.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en RL para agentes de software: los checkpoints permiten reproducir y analizar la curva de aprendizaje del esquema ACT/WRITE sobre SWE-Bench-CL, comparando el brazo de control con el de co-entrenamiento.
- Estudio de memoria episódica en agentes: la recompensa basada en ganancia incremental permite medir si la memoria escrita aporta mejora real en tareas sucesivas de resolución de issues.
- Evaluación de metodologías GRPO en dominios de código: sirve como referencia para experimentos con el framework miles y configuraciones sin cpu-offload.
- Análisis de estabilidad de entrenamiento: la secuencia de checkpoints en iteraciones 7, 15, ..., 79 permite trazar la evolución de métricas y detectar degradación o colapso.
- Base para ajuste fino posterior: al conservar la arquitectura y los tensores visuales del modelo original, puede servir como punto de partida para experimentos que requieran visión y código.
- Reproducción de pipelines de exportación Megatron a safetensors: el repositorio documenta el proceso de conversión y las cuatro validaciones aplicadas, útil como referencia técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; para un modelo de aproximadamente 4 000 millones de parámetros en bf16 se requieren del orden de 8-10 GB, pero esta cifra no está confirmada por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del modelo base sugiere que podría caber en GPUs de consumo con cuantización, pero no se aportan datos.
- Opciones de despliegue: la model card menciona una prueba de carga y generación con sglang; se indica cargar como el modelo base con trust_remote_code=True.
- Latencia y throughput: no disponible.
- Nota: el repositorio ocupa aproximadamente 9 996 GB debido a la acumulación de checkpoints intermedios, lo que exige almacenamiento masivo para su descarga completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| swecl-qwen35-ckpt | ~4 000 M | no disponible | no disponible | Hugging Face (Racktic) |
| Qwen3.5-4B (base) | ~4 000 M | no disponible | no disponible | Hugging Face (Qwen) |
| Alternativas de ~4B para código | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con modelos similares.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial permitido; debe verificarse con el autor y con la licencia del modelo base Qwen3.5-4B.
- Idiomas soportados no documentados.
- Modelo experimental de investigación: los checkpoints son intermedios de un proceso de RL, no una versión final optimizada para producción.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta publicación.
- Sesgos no documentados.
- La torre visual y los tensores mtp no fueron entrenados; su comportamiento en tareas multimodales no está validado más allá de la comprobación de identidad byte a byte.
- El tamaño del repositorio (cerca de 10 TB) hace inviable su descarga completa en entornos convencionales; conviene descargar solo las carpetas de interés.
- La model card no reporta métricas de calidad ni comparaciones con el modelo base, por lo que no es posible cuantificar la mejora obtenida.

## Enlaces

- Hugging Face: https://huggingface.co/Racktic/swecl-qwen35-ckpt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Framework miles: no disponible en la información proporcionada
- Benchmark SWE-Bench-CL: no disponible en la información proporcionada
