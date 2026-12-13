# platon2001/basil-mlx

## Resumen

Basil-1B es un modelo de difusión para generación de texto desarrollado por Rhine AI Lab en la Universidad de Basilea. A diferencia de los transformers autorregresivos convencionales, emplea un proceso de difusión (probablemente de tipo masked diffusion o discreto) para generar secuencias de tokens, lo que permite decodificación no secuencial y potencialmente paralela. El repositorio `platon2001/basil-mlx` no contiene los pesos del modelo, sino un port independiente de inferencia optimizado para Apple Silicon mediante MLX y Metal, con un runner alternativo en PyTorch que soporta MPS y CPU.

El port lo firma platon2001 y se apoya en el código upstream de Rhine AI Lab (commit `e3a743a`), al que aplica un parche de compatibilidad para Apple. Incluye dos motores MLX: uno eager (baseline) y uno "fast" que combina bloques de transformer compilados, estado latente residente en GPU y un kernel Metal para reducción de vocabulario. Según los benchmarks del autor, el motor fast alcanza 110,73 tokens/s en un M3 Ultra con 30 peticiones en caliente, frente a 102,35 tokens/s del eager.

La relevancia del artefacto es doble: por un lado, demuestra que es viable ejecutar un modelo de difusión de 1B parámetros de forma local en hardware Apple con latencias sub-segundo; por otro, expone un caso práctico de portabilidad de un stack de inferencia de investigación a un backend distinto (MLX) manteniendo fidelidad de respuestas. El checkpoint base (`Rhine-AI/basil-1b`) pesa aproximadamente 2 GB y se descarga aparte del repositorio de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para texto (no autorregresivo); detalles internos no disponibles |
| Parametros totales | 1B (según nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint base se distribuye sin cuantizar, ~2 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (remite a los términos de los proyectos upstream) |
| Formato de pesos | checkpoint MLX/PyTorch del repo `Rhine-AI/basil-1b`; formato exacto no disponible |

## Arquitectura y entrenamiento

El modelo base Basil-1B emplea un esquema de difusión para generación de texto, lo que implica un proceso iterativo de denoising sobre representaciones discretas o latentes en lugar de la decodificación token a token de un transformer causal. El port MLX implementa dos modos de ejecución: un motor eager que ejecuta los bloques de transformer de forma directa, y un motor fast que compila los bloques, mantiene el estado latente en la GPU y usa un kernel Metal específico para la reducción sobre el vocabulario. Además, existe un checkpoint TSD (`Rhine-AI/basil-1b-tsd`) que se activa con `--checkpoint tsd --mode prefix_eb`, lo que sugiere una variante con decodificación por prefijo o *early binding*.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. El runner de referencia en PyTorch ejecuta 32 pasos de difusión (`basil_mac.py`), dato que apunta a un schedule de denoising de 32 iteraciones en la configuración por defecto. El proyecto upstream es de Rhine AI Lab (Universidad de Basilea) y el código de inferencia se fija al commit `e3a743a21e294576e3daacb8799cbf51a4f2185c`.

## Capacidades

- Generación de texto mediante difusión, con respuestas numéricas y de razonamiento básico verificadas en los benchmarks del autor (por ejemplo, `\boxed{4}` para "2 + 2").
- Modo "thinking" opcional (`--think`) que separa razonamiento y respuesta final; en el sweep del autor mejora la precisión de 16/30 a 24/30 en 30 peticiones con tope de 768 tokens.
- Extracción de respuesta final estructurada (`final_answer`) cuando se activa el modo thinking.
- Ejecución local en Apple Silicon con MLX y Metal; fallback a MPS y CPU vía PyTorch.
- Modo `--stdin` para procesar múltiples prompts independientes manteniendo el modelo cargado, con salida JSON por línea (`text`, `tokens`, `finish_reason`, `request_s`, `load_s`).
- Soporte de checkpoint alternativo TSD con modo `prefix_eb`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Evaluación local de modelos de difusión para texto en Mac: el port permite a investigadores probar Basil-1B en un M3/M4 sin depender de CUDA, comparando motores eager y fast con el mismo checkpoint y semilla.
- Prototipado de asistentes numéricos y de razonamiento corto: con `--engine fast` y `--max-new-tokens 128` se obtienen respuestas en torno a 0,75 s de latencia mediana, adecuado para demos interactivas.
- Benchmarking de portabilidad MLX vs PyTorch: los scripts `APPLE_BENCHMARKS.md` y `benchmarks/fast_mlx.jsonl` permiten reproducir la comparación pareada de throughput y latencia entre backends.
- Servicio por lotes de prompts independientes: el modo `--stdin` con salida JSON por línea encaja en pipelines que necesitan procesar muchas preguntas cortas sin recargar pesos en cada llamada.
- Experimentación con decodificación por difusión: el checkpoint TSD y el modo `prefix_eb` permiten estudiar variantes de generación no autorregresiva frente al schedule estándar de 32 pasos.
- Evaluación de calidad en tareas estándar: los scripts `QUALITY.md` permiten lanzar GSM8K, MATH-500, HumanEval y MBPP sobre el modelo para obtener métricas propias antes de adoptarlo.
- Integración en flujos de razonamiento con presupuesto de tokens: el modo `--think` con topes de 768 tokens sirve para comparar coste/calidad en tareas que requieren cadena de razonamiento.

## Benchmarks y rendimiento

Datos publicados por el autor del port, medidos en un Apple M3 Ultra con Python 3.12.13, MLX 0.32.5 y PyTorch 2.10.0. La comparación pareada usa 15 prompts numéricos cortos, dos semillas y tope de 128 tokens; los tiempos en caliente excluyen la carga del modelo.

| Motor MLX | Throughput | Latencia mediana | Correctas | Tope alcanzado |
|---|---:|---:|---:|---:|
| Eager | 102,35 tokens/s | 0,808 s | 12/30 | 8/30 |
| Fast | 110,73 tokens/s | 0,751 s | 12/30 | 8/30 |

Sweep de razonamiento con el mismo tope de 768 tokens:

| Modo | Correctas | Tiempo medio por petición |
|---|---:|---:|
| Generación directa | 16/30 | 0,84 s |
| Thinking | 24/30 | 1,31 s |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K, MATH-500 ni MBPP; el repositorio remite a `QUALITY.md` para ejecutar esas evaluaciones, pero no se incluyen cifras.

## Requisitos de hardware

- VRAM/unified memory estimada: el checkpoint base ronda los 2 GB, por lo que la inferencia cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon de gama media o alta.
- GPU recomendadas: Apple M3 Ultra es la plataforma de referencia de los benchmarks; M1/M2/M3/M4 en adelante deberían funcionar con MLX, aunque sin cifras publicadas.
- Cabe en GPU consumer: sí, en cualquier Mac Apple Silicon; no se documenta soporte para GPUs NVIDIA o AMD.
- Opciones de despliegue: MLX (motor fast y eager) como vía principal; PyTorch con MPS o CPU como referencia (`basil_mac.py`, 32 pasos de difusión).
- Latencia y throughput: 110,73 tokens/s y 0,751 s de latencia mediana en M3 Ultra con el motor fast; 102,35 tokens/s y 0,808 s con eager.
- Requisitos de entorno: Git, Python ARM64 nativo 3.12, `requirements-apple.txt`, `PYTHONPATH=.:src` y ejecución previa de `setup_basil.py`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de Basil-1B frente a otros modelos de difusión para texto (por ejemplo, variantes de diffusion LM de tamaño similar) en la información proporcionada. La comparación se limita a los dos motores del propio port:

| Criterio | MLX fast | MLX eager | PyTorch MPS/CPU |
|---|---|---|---|
| Throughput (M3 Ultra) | 110,73 tokens/s | 102,35 tokens/s | no disponible |
| Latencia mediana | 0,751 s | 0,808 s | no disponible |
| Correctas (30 peticiones) | 12/30 | 12/30 | no disponible |
| Pasos de difusión | compilado, estado en GPU | directo | 32 pasos de referencia |
| Plataforma | Apple Silicon | Apple Silicon | Apple Silicon y CPU |

## Limitaciones y advertencias

- El repositorio es un port de inferencia, no los pesos originales; la licencia del modelo base y del código upstream no se especifica en la información disponible, por lo que el uso comercial requiere consultar los términos de Rhine AI Lab.
- Solo se documenta ejecución en Apple Silicon; no hay soporte publicado para CUDA, ROCm ni GPUs de otros fabricantes.
- La precisión observada en los benchmarks del autor es baja en términos absolutos (12/30 en el test numérico corto, 24/30 con thinking), lo que sugiere riesgo de error en tareas de razonamiento fuera de distribución.
- Un `finish_reason` de tipo `length` indica que la salida se truncó por el tope de tokens y puede estar incompleta; con `--think` el razonamiento y la respuesta comparten presupuesto, y un tope de 64 tokens produce respuestas vacías.
- No hay información sobre sesgos, composición del dataset ni idiomas soportados, lo que impide evaluar riesgos de alucinación o cobertura multilingüe.
- El modelo base se descarga aparte (~2 GB) y el checkpoint TSD es una descarga adicional; la primera ejecución incluye carga de pesos y compilación de kernels, con latencia mayor.
- Los benchmarks son de escala reducida (30 peticiones, 15 prompts) y el propio autor advierte que son un punto de partida, no una validación para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/platon2001/basil-mlx
- Código y issues en GitHub: https://github.com/sebahrens/basil-mlx
- Benchmarks en Apple: https://github.com/sebahrens/basil-mlx/blob/main/APPLE_BENCHMARKS.md
- Sweep de razonamiento: https://github.com/sebahrens/basil-mlx/blob/main/SWEEP.md
- Benchmarks pareados (JSONL): https://github.com/sebahrens/basil-mlx/blob/main/benchmarks/fast_mlx.jsonl
- Generación por lotes de candidatos: https://github.com/sebahrens/basil-mlx/blob/main/quality_batch.md
- Evaluaciones GSM8K, MATH-500, HumanEval y MBPP: https://github.com/sebahrens/basil-mlx/blob/main/QUALITY.md
- Checkpoint base: https://huggingface.co/Rhine-AI/basil-1b
- Checkpoint TSD: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Código upstream de Rhine AI Lab (commit fijado): https://github.com/Rhine-AI-Lab/basil/tree/e3a743a21e294576e3daacb8799cbf51a4f2185c
- Repositorio upstream de Rhine AI Lab: https://github.com/Rhine-AI-Lab/basil
- Parche de compatibilidad Apple: https://github.com/sebahrens/basil-mlx/blob/main/apple.patch
