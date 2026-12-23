# SZLHOLDINGS/SZL-Math-Honesty-1.7B

## Resumen

SZL-Math-Honesty-1.7B (nombre de visualización Chiqaq Math-Honesty-1.7B) es un adaptador QLoRA/rsLoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. Su propósito declarado es el ajuste fino orientado a razonamiento matemático con un componente de "honestidad" (reconocer preguntas sin respuesta), entrenado sobre el dataset SZLHOLDINGS/ancient-math-reasoning-sft-v1. Es relevante únicamente como artefacto experimental: el propio autor indica que el estado es "MEASURED. Not deployed" y que la finalización del entrenamiento no implica aprobación para despliegue.

Se trata de un adaptador PEFT (no un modelo completo): requiere cargar el base Qwen3-1.7B en 4 bits y superponer el adaptador. El entrenamiento consistió en 120 pasos con 24 filas de datos, 40 épocas, learning rate 1e-4 y longitud máxima de secuencia 1536, ejecutado en una NVIDIA RTX A6000. La evaluación publicada consta de una batería de 6 sondas (3 respondibles y 3 no respondibles) con resultado 3/6. No hay información sobre idiomas soportados ni sobre capacidades multilingües específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/rsLoRA) sobre transformer Qwen3-1.7B; rango r=8, alpha=16, módulos q/k/v/o + gate/up/down |
| Parametros totales | No disponible (adaptador; el base Qwen3-1.7B tiene ~1.7B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento usó max_seq 1536 (no implica contexto de inferencia) |
| Tipos de cuantizacion | Base cargado en 4 bits para QLoRA; no se documentan formatos de cuantización del adaptador |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); librería peft |
| Tamano del repo | 0.0 GB (según metadatos del Hub) |
| Modelo base | Qwen/Qwen3-1.7B (relación: adapter) |
| Dataset de entrenamiento | SZLHOLDINGS/ancient-math-reasoning-sft-v1 (train.jsonl, 24 filas) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El artefacto es un adaptador rsLoRA de rango r=8 y alpha=16 aplicado sobre los módulos de atención (q, k, v, o) y de MLP (gate, up, down) de Qwen3-1.7B, con semilla 20260721. La carga del base se realizó en 4 bits (QLoRA), y el entrenamiento se ejecutó con la librería Unsloth (existe un receipt training_receipt.unsloth.json). El currículo de datos es el archivo train.jsonl del dataset ancient-math-reasoning-sft-v1 (sha256 ac79afe10e0e5d17...), con 24 filas.

La programación de entrenamiento fue de 120 pasos, learning rate 1e-4, batch efectivo 2x4, max_seq 1536 y 40 épocas, con una pérdida final registrada de 0.3980 y un tiempo de ejecución de 119.07 segundos en una RTX A6000 (49140 MiB, driver 595.91.07). No se documentan técnicas como RLHF, DPO, decodificación especulativa ni atención lineal. El autor etiqueta el estado como MEASURED y aclara explícitamente que no está desplegado.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Ajuste orientado a razonamiento matemático sobre un currículo específico ("ancient-math-reasoning").
- Comportamiento de "honestidad": la batería de evaluación incluye 3 sondas respondibles y 3 no respondibles, lo que sugiere entrenamiento para abstenerse ante preguntas sin respuesta; el resultado medido es 3/6.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de metodologías de ajuste fino con QLoRA/rsLoRA: el adaptador sirve como caso reproducible (receipts de entrenamiento con pérdida, pasos y hardware) para comparar configuraciones de LoRA sobre modelos de 1.7B.
- Investigación sobre "honestidad" en modelos matemáticos: la batería de 6 sondas (3 respondibles, 3 no respondibles) permite estudiar la calibración de abstención en un modelo pequeño.
- Prototipado de asistentes matemáticos de bajo coste: al partir de Qwen3-1.7B, puede ejecutarse en GPUs de consumo para experimentos exploratorios, siempre que no se requiera fiabilidad en producción.
- Estudio de currículos sintéticos pequeños: con solo 24 filas y 40 épocas, es un ejemplo útil para analizar sobreajuste y generalización en SFT de dominio estrecho.
- Base para experimentos de destilación o comparación de adaptadores: el formato PEFT permite intercambiar adaptadores sobre el mismo base sin recargar pesos completos.
- Docencia y formación en despliegue PEFT: ilustra el flujo completo de carga en 4 bits, aplicación de adaptador y evaluación con sondas, incluyendo la advertencia de que "training completion is not deployment approval".

## Benchmarks y rendimiento

| Conjunto de sondas | Puntuación | Pérdida (MEASURED) | Filas | Tiempo de ejecución |
|---|---|---|---|---|
| Estate battery (3 respondibles + 3 no respondibles) | 3/6 (pass=3) | No disponible | 6 | No disponible |
| Entrenamiento (train.jsonl) | No aplica | 0.3980 | 24 | 119.07 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica pública es la batería interna de 6 sondas con 3 aciertos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador sobre Qwen3-1.7B, la inferencia depende del base (orientativamente 2-4 GB en cuantización de 4 bits, estimación no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizó en NVIDIA RTX A6000 (49140 MiB); no se especifican GPUs de inferencia.
- ¿Cabe en GPU de consumo? No confirmado en la ficha; por tamaño del base (1.7B) es plausible en GPUs de 8-16 GB, pero no hay dato publicado.
- Opciones de despliegue: librería peft (carga del adaptador sobre Qwen3-1.7B); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Math-Honesty-1.7B | Adaptador sobre Qwen3-1.7B | No disponible (entrenamiento a 1536) | 3/6 en batería interna de 6 sondas | Apache-2.0 | Hugging Face (180 descargas) |
| Qwen/Qwen3-1.7B (base) | ~1.7B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas de 1.7B para matemáticas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa rigurosa con otros adaptadores matemáticos de tamaño similar; la única referencia sólida es el modelo base Qwen3-1.7B, cuyas métricas no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento con solo 24 filas y 40 épocas: riesgo alto de sobreajuste y de generalización muy limitada fuera del currículo.
- El autor declara explícitamente "Not deployed; training completion is not deployment approval": no debe usarse en producción sin evaluación propia.
- Resultado de evaluación 3/6 en una batería de 6 sondas: rendimiento insuficiente para tareas matemáticas fiables.
- Riesgo de alucinación no cuantificado; la "honestidad" solo se ha medido con 3 sondas no respondibles.
- Idiomas soportados no disponibles; no hay evidencia de capacidades multilingües.
- Longitud de contexto de inferencia no documentada; no asumir 1536 como contexto operativo.
- Licencia Apache-2.0 en el adaptador, pero las condiciones del modelo base Qwen3-1.7B deben verificarse por separado antes de uso comercial.
- Repo de tamaño 0.0 GB en metadatos y 0 likes: señales de artefacto experimental sin validación comunitaria.
- Etiquetas internas del autor (szl-estate, w28t9-resurrection, szl-audit) indican un flujo de auditoría propio no equivalente a revisión independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Math-Honesty-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/ancient-math-reasoning-sft-v1
- Organización: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub del autor: https://github.com/szl-holdings
- Receipt de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Math-Honesty-1.7B/blob/f4d2fc7eb84bec92856d1ca9f116d4eb645d06db/evaluations/estate-battery-6probe.json
- Receipt de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Math-Honesty-1.7B/blob/f4d2fc7eb84bec92856d1ca9f116d4eb645d06db/training_receipt.json
- Receipt de entrenamiento (Unsloth): https://huggingface.co/SZLHOLDINGS/SZL-Math-Honesty-1.7B/blob/f4d2fc7eb84bec92856d1ca9f116d4eb645d06db/training_receipt.unsloth.json
