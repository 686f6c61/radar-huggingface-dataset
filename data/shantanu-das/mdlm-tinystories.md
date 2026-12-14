# shantanu-das/mdlm-tinystories

## Resumen

`shantanu-das/mdlm-tinystories` es un modelo de lenguaje de difusión enmascarada (masked diffusion) entrenado sobre el dataset TinyStories, publicado por el desarrollador independiente Shantanu Das. No es un modelo destinado a producción, sino un experimento reproducible que implementa desde cero en PyTorch el método MDLM propuesto por Sahoo et al. (2024) y lo compara, con idéntico transformer, tokenizer, datos y presupuesto de cómputo, contra un modelo autorregresivo de estilo GPT. El repositorio incluye ambos checkpoints, el cuaderno con todo el pipeline y los resultados de evaluación.

El modelo tiene aproximadamente 31M de parámetros sin contar embeddings, 10 capas, dimensión 512 y 8 cabezas de atención, con una longitud de contexto de 256 tokens y un tokenizer BPE de 8192 tokens. Ambos modelos vieron 590M tokens de TinyStoriesV2 y se entrenaron en paralelo sobre dos T4 gratuitas de Kaggle en unas 3 horas.

Su relevancia es metodológica y educativa: ofrece una comparación controlada entre decodificación autorregresiva y difusión para texto a pequeña escala, y demuestra una capacidad que el modelo GPT no tiene, como es el relleno de texto en el medio de una secuencia. Los pesos se distribuyen en fp16 como checkpoints EMA junto a la configuración del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para difusión enmascarada (MDLM, Sahoo et al. 2024), 10 capas, ancho 512, 8 cabezas |
| Parametros totales | ~31M (sin contar embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.pt`, fp16, pesos EMA) |

## Arquitectura y entrenamiento

La arquitectura es un transformer estándar de 10 capas, dimensión 512 y 8 cabezas de atención, reutilizado sin cambios entre el modelo de difusión y el autorregresivo de control. La diferencia está en el objetivo de entrenamiento: el modelo de difusión aplica un proceso de enmascaramiento progresivo sobre los tokens y aprende a reconstruir los tokens enmascarados, siguiendo la formulación MDLM, en lugar de predecir el siguiente token. El vocabulario lo define un tokenizer BPE propio de 8192 tokens.

El entrenamiento usó 590M tokens de TinyStoriesV2 con contexto de 256 tokens, una sola pasada por modelo y sin indicios de RLHF ni DPO en la información disponible. Los dos modelos se entrenaron simultáneamente, uno por GPU, en dos T4 de Kaggle durante unas 3 horas. Se guardaron pesos EMA en fp16 junto con la configuración, y el repositorio incluye los registros de pérdida de entrenamiento (`mdlm_log.json`, `ar_log.json`) y las métricas de evaluación (`results.json`).

## Capacidades

- Generación de texto en inglés a partir de un inicio de historia, con calidad limitada por el tamaño del modelo y el dominio de TinyStories.
- Relleno de texto en el medio (*infilling*): permite dar un inicio y un final y generar el contenido intermedio, algo que el modelo autorregresivo de control no puede hacer.
- Generación con distinto número de pasos de difusión (64 y 256 evaluados), lo que permite intercambiar calidad por latencia.
- Decodificación no secuencial: el número de pasos de muestreo es configurable e independiente de la longitud de la secuencia.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe no disponible: el modelo solo se entrenó y declara inglés.

## Casos de uso

- Docencia y divulgación sobre modelos de difusión para texto: el cuaderno `mdlm.ipynb` permite reproducir el entrenamiento completo y comparar directamente con un GPT del mismo tamaño, lo que lo hace útil en cursos y talleres.
- Investigación comparativa de paradigmas de generación: sirve como línea base controlada para medir diferencias entre difusión y autorregresión con idéntico transformer, tokenizer y presupuesto de tokens.
- Relleno de texto en el medio: edición de historias cortas donde se conoce el inicio y el final y se quiere generar el tramo intermedio, una tarea para la que el modelo autorregresivo equivalente no está diseñado.
- Experimentación con presupuestos de latencia: al poder reducir el número de pasos de difusión, permite estudiar el compromiso entre calidad y coste computacional en un entorno pequeño.
- Prototipado de demos interactivas: el repositorio incluye una demo Gradio que se ejecuta en CPU descargando los pesos, útil para demostraciones sin GPU.
- Estudio de tokenizers pequeños: el tokenizer BPE de 8192 tokens y el dataset TinyStories facilitan analizar el efecto del vocabulario en modelos de menos de 50M de parámetros.
- Generación de cuentos infantiles sintéticos a pequeña escala con fines de aumento de datos o pruebas de pipeline, asumiendo la baja calidad frente a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (perplejidad de validación, perplejidad GPT-2 Large de las muestras y entropía de unigramas):

| Modelo | Perplejidad de validación | Perplejidad GPT-2 Large de muestras | Entropía de unigramas |
|---|---|---|---|
| Historias reales | no disponible | 7.6 | 4.11 |
| Modelo estilo GPT | 3.25 | 10.6 | 4.14 |
| Difusión, 64 pasos | como máximo 5.77 | 34.6 | 4.24 |
| Difusión, 256 pasos | no disponible | 30.2 | 4.20 |

El autor señala que la perplejidad de validación del modelo de difusión es solo una cota superior, por lo que la brecha real podría ser menor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para un modelo de ~31M de parámetros, aunque la cifra exacta no está publicada.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entrenó en T4 y la demo está pensada para ejecutarse en CPU.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para la demo.
- Opciones de despliegue: carga directa con PyTorch usando la clase `Transformer` del cuaderno y demo Gradio incluida; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; el coste de inferencia escala con el número de pasos de difusión configurado (64 o 256 en la evaluación).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mdlm-tinystories (difusión) | ~31M | 256 | Difusión enmascarada (MDLM) | no disponible | Hugging Face |
| ar_ema.pt (control autorregresivo del mismo repo) | ~31M | 256 | GPT autorregresivo | no disponible | Incluido en el mismo repositorio |
| MDLM original (Sahoo et al., 2024) | no disponible en la información | no disponible | Difusión enmascarada | no disponible | No disponible en la información |

La comparación más directa es con el modelo autorregresivo incluido en el propio repositorio, que obtiene mejor perplejidad de validación (3.25 frente a una cota superior de 5.77) y muestras de mayor calidad según la perplejidad GPT-2 Large. El modelo de difusión, en cambio, aporta infilling y flexibilidad en el número de pasos. No se dispone de datos para comparar con otras implementaciones de MDLM.

## Limitaciones y advertencias

- Modelo experimental de ~31M de parámetros entrenado en un corpus sintético y sencillo (TinyStories); no es adecuado para producción ni para tareas generales.
- Calidad inferior al modelo autorregresivo de control en generación libre, según los propios resultados del autor.
- Ventana de contexto muy corta (256 tokens), insuficiente para documentos o conversaciones multi-turno.
- Solo inglés; no hay evidencia de capacidades multilingües.
- Riesgo alto de alucinación y de incoherencia en dominios distintos de las historias infantiles.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Entrenamiento de una sola pasada por modelo y sobre un único dataset, por lo que los números no deben extrapolarse.
- No se documentan sesgos específicos, pero el corpus TinyStories condiciona el registro y el vocabulario del modelo.
- Los checkpoints se cargan con código propio del cuaderno; no hay integración con librerías estándar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shantanu-das/mdlm-tinystories
- Código y write-up: https://github.com/Shantanu-Das/masked-diffusion-vs-autoregressive
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper MDLM (Sahoo et al., 2024): no disponible en la información proporcionada
