# samadhitalagala/gpt2-reuters-A-baseline

## Resumen

gpt2-reuters-A-baseline es un modelo de lenguaje causal de estilo GPT-2 entrenado desde inicialización aleatoria (sin pesos preentrenados) por el usuario samadhitalagala sobre el conjunto de datos de artículos de Reuters (título y cuerpo). Se trata de un trabajo académico correspondiente a la asignatura CS4681, Assignment 02, y no de un modelo destinado a producción. Con 45,67 millones de parámetros, 6 capas, 8 cabezas de atención y una dimensión de embedding de 512, es un modelo deliberadamente pequeño orientado a demostrar el pipeline completo de entrenamiento.

El modelo emplea un tokenizador específico del dominio (`ingeniumacademy/gpt2-reuters-tokenizer`) y una longitud de contexto de únicamente 256 tokens, lo que lo limita a fragmentos cortos de texto. Los resultados reportados por el autor son una pérdida de validación de 4,210 (perplejidad 67,4) y una pérdida de test de 4,006 (perplejidad 54,9) tras 5 épocas de entrenamiento.

Su relevancia es fundamentalmente didáctica y de referencia: sirve como línea base (baseline) reproducible para comparar experimentos posteriores sobre el mismo corpus. No dispone de licencia declarada, no soporta más idioma que el inglés y no se han publicado benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only estilo GPT-2 |
| Parametros totales | 45.670.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 canónica: 6 capas de transformer decoder-only con 8 cabezas de atención y dimensión de embedding de 512. Se entrenó desde inicialización aleatoria, sin inicialización con pesos preentrenados, sobre el dataset `ingeniumacademy/reuters_articles`, que contiene títulos y cuerpos de artículos de Reuters. El tokenizador utilizado es `ingeniumacademy/gpt2-reuters-tokenizer`, adaptado al dominio periodístico.

El entrenamiento se realizó durante 5 épocas con una tasa de aprendizaje de 0,0005, programación coseno con un 5 % de warmup, tamaño de lote de 32 y una duración total de 18,4 minutos. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna técnica de alineación. Tampoco se detalla el número total de tokens de entrenamiento ni la composición exacta del dataset. El log completo de entrenamiento está disponible en el archivo `results.json` del repositorio.

## Capacidades

- Generación de texto causal en inglés, limitada a continuaciones de hasta 256 tokens de contexto.
- Modelado de lenguaje sobre texto periodístico de Reuters (títulos y cuerpos de artículos).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés; no se reporta soporte de otros idiomas.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- No se reportan capacidades especiales adicionales.

## Casos de uso

- Línea base para experimentos académicos: sirve como referencia reproducible para comparar arquitecturas, tokenizadores o estrategias de entrenamiento sobre el mismo corpus de Reuters, gracias a que el autor publica el log de entrenamiento y las métricas de validación y test.
- Generación de titulares sintéticos: el modelo puede producir continuaciones de texto con estilo periodístico aprendido del corpus, útil para aumentar datos de entrenamiento en tareas de clasificación o resumen.
- Estudio de tokenizadores de dominio: al emplear un tokenizador específico para artículos de Reuters, permite analizar el impacto del vocabulario en la perplejidad y en la calidad de la generación.
- Docencia y demostración de pipelines: su pequeño tamaño (45,67 M de parámetros) y su entrenamiento en 18,4 minutos lo hacen adecuado para ilustrar el ciclo completo de entrenamiento de un LM desde cero en cursos o talleres.
- Pruebas de infraestructura de inferencia: útil para validar despliegues ligeros con librerías de transformers antes de escalar a modelos mayores.
- Experimentos de análisis de sesgos y estilos en texto periodístico: permite estudiar qué patrones lingüísticos y estilísticos aprende un modelo pequeño a partir de un corpus de noticias concreto.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son las métricas de pérdida y perplejidad del propio autor:

| Metrica | Valor |
|---|---|
| Pérdida de validación | 4,210 |
| Perplejidad de validación | 67,4 |
| Pérdida de test | 4,006 |
| Perplejidad de test | 54,9 |
| Épocas | 5 |
| Tiempo de entrenamiento | 18,4 min |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32), aproximadamente 180 MB en fp16 y menos de 100 MB en cuantización de 8 bits, dado el tamaño de 45,67 M de parámetros.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutar el modelo sin problemas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch) de forma nativa; no se han publicado pesos en GGUF, por lo que llama.cpp u Ollama requerirían conversión previa. vLLM y TGI son compatibles en teoría pero sobredimensionados para este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la latencia por token debería ser muy baja en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt2-reuters-A-baseline | 45,67 M | 256 | no disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 | Apache 2.0 | Hugging Face |
| GPT-2 medium (OpenAI) | 355 M | 1024 | MIT | Hugging Face |

La comparación con GPT-2 small, DistilGPT-2 y GPT-2 medium es la más directa por arquitectura y orden de magnitud. gpt2-reuters-A-baseline es sustancialmente menor en parámetros y contexto que todos ellos, y no se dispone de benchmarks comparables publicados para establecer una comparación de rendimiento objetiva. Su ventaja diferencial es el entrenamiento específico sobre el corpus de Reuters y la reproducibilidad del experimento.

## Limitaciones y advertencias

- Modelo entrenado desde cero con solo 45,67 M de parámetros: la calidad de generación será muy inferior a la de modelos preentrenados de mayor tamaño.
- Ventana de contexto muy corta (256 tokens), insuficiente para tareas que requieran contexto extenso.
- Entrenado exclusivamente en inglés y sobre un corpus periodístico de Reuters; el dominio y el registro están muy acotados.
- Riesgo elevado de alucinación y de generar texto incoherente o factualmente incorrecto, especialmente fuera del dominio de noticias.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; se recomienda contactar con el autor antes de cualquier uso en producción.
- No se han publicado evaluaciones de sesgos ni de seguridad; el corpus de noticias puede contener sesgos que el modelo reproduzca.
- El modelo no está alineado (sin RLHF/DPO documentado), por lo que puede generar contenido inapropiado.
- Es un artefacto académico sin mantenimiento declarado ni garantías de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samadhitalagala/gpt2-reuters-A-baseline
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
- Dataset: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Log de entrenamiento: archivo `results.json` en el repositorio del modelo
