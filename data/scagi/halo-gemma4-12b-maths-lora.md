# ScAGI/halo-gemma4-12b-maths-lora

## Resumen

`ScAGI/halo-gemma4-12b-maths-lora` es un adaptador LoRA (PEFT) publicado por el usuario ScAGI como entrada para la competición Halo, orientado a mejorar el razonamiento matemático de `google/gemma-4-12B-it` mediante ajuste fino supervisado sobre MetaMathQA. El adaptador se entrenó sobre 3000 ejemplos de MetaMathQA (semilla 42, respuestas de menos de 1800 caracteres y secuencias de hasta 1024 tokens) y se evaluó frente al modelo base en un subconjunto precomprometido de 250 preguntas del conjunto de test de GSM8K, con prompts idénticos, decodificación greedy y un presupuesto de generación de 768 tokens.

El resultado principal es negativo y el propio autor lo declara de forma explícita: el adaptador no mejora al modelo base, sino que degrada la precisión de 0,980 (245/250) a 0,884 (221/250). El interés de esta ficha es, por tanto, metodológico: documenta un caso de post-entrenamiento con LoRA sobre un modelo de 12B en el que el ajuste con datos sintéticos de MetaMathQA reduce el rendimiento en GSM8K, probablemente por sobreajuste al estilo de respuesta corto de MetaMathQA y pérdida de la capacidad de razonamiento extendido del modelo base. El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el transformer `google/gemma-4-12B-it` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; el entrenamiento usó secuencias de hasta 1024 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

Hiperparámetros del adaptador: r=16, alpha=32, aplicado a todas las capas lineales; learning rate 1e-4 con schedule coseno, 2 épocas, batch efectivo 16, precisión bf16 y optimizador AdamW.

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-12B-it`, un modelo transformer de 12B parámetros de la familia Gemma 4 de Google en su variante instruction-tuned. El ajuste fino emplea LoRA con rango 16 y alpha 32 sobre todas las capas lineales, lo que supone un coste de entrenamiento muy reducido en comparación con un fine-tuning completo. La pérdida se calcula únicamente sobre la respuesta del asistente, usando la plantilla de chat nativa del modelo base.

Los datos de entrenamiento son 3000 ejemplos de MetaMathQA filtrados por longitud (respuestas de menos de 1800 caracteres, secuencias de hasta 1024 tokens). MetaMathQA se deriva exclusivamente de los splits de entrenamiento de GSM8K y MATH, por lo que las preguntas de test de GSM8K no se usaron en el entrenamiento, según indica el autor. El entrenamiento se ejecutó en Hugging Face Jobs con una A100 80GB (flavor `a100-large`) durante 1787,4 segundos. No se aplicó RLHF ni DPO; es un ajuste supervisado puro.

## Capacidades

- Generación de texto y razonamiento matemático heredados del modelo base `google/gemma-4-12B-it`.
- Resolución de problemas aritméticos de varios pasos al estilo GSM8K, con formato de respuesta "The answer is: X".
- El adaptador está especializado en el estilo de respuesta breve de MetaMathQA, lo que reduce la verbosidad de las soluciones.
- Capacidades de tool calling, agentes y multilingüismo: no documentadas en la model card; dependen íntegramente del modelo base.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido específicas del adaptador.

## Casos de uso

- **Evaluación metodológica de post-entrenamiento con LoRA**: este adaptador sirve como caso de estudio reproducible de cómo un ajuste con datos sintéticos de MetaMathQA puede degradar el rendimiento en GSM8K. Útil para investigadores que diseñan experimentos de fine-tuning y quieren evitar sobreajuste al estilo de respuesta.
- **Análisis de formato de respuesta en modelos matemáticos**: el adaptador produce soluciones más cortas y lineales que el modelo base, lo que permite estudiar el compromiso entre concisión y precisión en tareas aritméticas.
- **Punto de partida para experimentos de regularización**: dado que el autor publicó una v2 sobre MATH, este adaptador puede usarse como línea base negativa para comparar estrategias de mezcla de datos o de control de longitud de respuesta.
- **Reproducción de pipelines PEFT en Hugging Face Jobs**: el repositorio documenta la configuración completa (hiperparámetros, hardware, tiempo de entrenamiento), lo que lo convierte en una referencia práctica para montar entrenamientos LoRA de bajo coste sobre modelos de 12B.
- **Auditoría de benchmarks con subconjuntos precomprometidos**: el protocolo de evaluación (250 preguntas fijadas de antemano, decodificación greedy, presupuesto de 768 tokens, extracción tolerante de la respuesta final) es reutilizable para evaluaciones justas de adaptadores matemáticos.
- **Estudio de truncamiento en generación**: el modelo base truncó 3 de 250 generaciones frente a 0 del adaptador, lo que permite analizar cómo el ajuste cambia la distribución de longitudes de respuesta.

## Benchmarks y rendimiento

Evaluación en GSM8K test, primeras 250 preguntas (subconjunto precomprometido), prompts idénticos, decodificación greedy y presupuesto de 768 tokens. Puntuación por coincidencia exacta de la respuesta final con extracción tolerante (último "The answer is: X" si existe, si no el último número; normalización de comas, moneda y porcentajes).

| Modelo | Precisión | Correctas | Generaciones truncadas |
|---|---|---|---|
| `google/gemma-4-12B-it` (stock) | 0,980 | 245/250 | 3 |
| `google/gemma-4-12B-it` + este LoRA | 0,884 | 221/250 | 0 |

El adaptador empeora la precisión en 9,6 puntos porcentuales. No se han publicado resultados de benchmarks adicionales (MATH, HumanEval, MMLU) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base `google/gemma-4-12B-it`. En bf16, un modelo de 12B requiere aproximadamente 24 GB de VRAM solo para pesos, más overhead de contexto; en cuantización de 8 bits, alrededor de 12-14 GB; en 4 bits, alrededor de 7-9 GB. El adaptador LoRA añade un overhead mínimo (el repositorio ocupa 0,3 GB).
- GPU recomendadas: A100 80GB o H100 para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 con contexto moderado o cuantización de 8 bits; RTX 3090 (24 GB) en condiciones similares.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con cuantización de 8 o 4 bits, o en bf16 con contexto reducido.
- Opciones de despliegue: vLLM, TGI y llama.cpp (con conversión a GGUF del modelo base y fusión del adaptador), además de Ollama. El adaptador PEFT se carga con la librería `peft` sobre el modelo base o se fusiona con `merge_and_unload`.
- Latencia y throughput estimados: no disponibles. El entrenamiento se realizó en 1x A100 80GB en 1787,4 segundos para 3000 ejemplos y 2 épocas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (250) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `google/gemma-4-12B-it` (stock) | 12B | No disponible | 0,980 | No disponible en la ficha | Hugging Face |
| `ScAGI/halo-gemma4-12b-maths-lora` | 12B + LoRA r=16 | No disponible | 0,884 | Apache 2.0 | Hugging Face |
| `ScAGI/halo-gemma4-12b-maths-lora-v2` | 12B + LoRA | No disponible | No disponible (evaluado en MATH) | No disponible | Hugging Face |

La comparativa más directa es contra el propio modelo base, que supera al adaptador en el benchmark evaluado. La v2 del autor cambia de benchmark (MATH) y no ofrece resultados comparables en GSM8K. No se dispone de datos de otros modelos matemáticos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora al modelo base en GSM8K; de hecho, lo degrada de 0,980 a 0,884. No debe desplegarse en producción como mejora matemática sin una reevaluación propia.
- Riesgo de sobreajuste al estilo de respuesta breve de MetaMathQA, con posible pérdida de razonamiento extendido del modelo base.
- El entrenamiento usó secuencias de hasta 1024 tokens, lo que puede limitar el rendimiento en problemas que requieran cadenas de razonamiento más largas.
- Sesgos conocidos: no documentados en la model card; heredados del modelo base `google/gemma-4-12B-it`.
- Riesgo de alucinación: no evaluado específicamente; el adaptador produce respuestas más cortas, lo que puede reducir la visibilidad de errores intermedios.
- Idiomas soportados: no disponibles; el entrenamiento se realizó presumiblemente en inglés (MetaMathQA y GSM8K están en inglés).
- Restricciones de licencia: el adaptador declara Apache 2.0, pero el uso comercial depende de la licencia del modelo base `google/gemma-4-12B-it`, que no se detalla en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un experimento de competición, no de un artefacto validado para producción.
- La evaluación se limita a 250 preguntas de GSM8K; no hay resultados en MATH, HumanEval ni otros benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/halo-gemma4-12b-maths-lora
- Versión v2 del adaptador: https://huggingface.co/ScAGI/halo-gemma4-12b-maths-lora-v2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
