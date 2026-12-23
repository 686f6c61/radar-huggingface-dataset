# SZLHOLDINGS/SZL-Doctrine-Abstain-1.7B

## Resumen

SZL-Doctrine-Abstain-1.7B (nombre de visualización Hark'aq Doctrine-Abstain-1.7B) es un adaptador LoRA/QLoRA publicado por SZL Holdings sobre el modelo base Qwen/Qwen3-1.7B. El adaptador se ha entrenado con el conjunto de datos SZLHOLDINGS/abstention-doctrine-sft-v1 y está orientado a una doctrina de abstención: el modelo debe contener las respuestas cuando no dispone de información fiable, en lugar de improvisar. Se distribuye como artefacto PEFT (no como pesos completos) y se carga sobre el modelo base mediante la librería `peft`.

La relevancia práctica del proyecto reside en su enfoque de "receipts-first": cada afirmación de la model card va acompañada de ficheros de recibo con métricas de entrenamiento y de evaluación (estado MEASURED, 6/6 en una batería de seis sondas), lo que permite auditar el proceso. El entrenamiento emplea rsLoRA de rango 8 sobre las proyecciones q/k/v/o y gate/up/down del transformer, con 120 pasos, learning rate 1e-4, batch efectivo 2x4 y longitud máxima de secuencia de 1536 tokens, ejecutado en una NVIDIA RTX A6000 en 160 segundos.

El alcance es deliberadamente acotado: se trata de un adaptador experimental de investigación, no de un modelo listo para producción (el propio recibo indica `deploy=NO`). Su interés para desarrolladores e investigadores está en servir como ejemplo reproducible de ajuste fino ligero para comportamiento de abstención y calibración de incertidumbre en modelos de 1,7 mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador PEFT rsLoRA |
| Parametros totales | 1,7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (max_seq de entrenamiento: 1536 tokens) |
| Tipos de cuantizacion | Entrenamiento con carga 4-bit del modelo base (QLoRA); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros. La configuración del adaptador es rsLoRA con rango r=8 y alpha=16, aplicada a las proyecciones q/k/v/o y a las capas gate/up/down (las proyecciones de las MLP), con semilla 20260721. El modelo base se carga en 4 bits durante el entrenamiento (QLoRA), lo que reduce el consumo de memoria del proceso de ajuste.

Los datos de entrenamiento provienen del conjunto SZLHOLDINGS/abstention-doctrine-sft-v1 (fichero train.jsonl, sha256 6ee698e6e3b379fe...), con 95 filas según el recibo de entrenamiento. El calendario fue de 120 pasos, learning rate 1e-4, batch 2x4 (efectivo 8), 10 épocas y longitud máxima de secuencia de 1536 tokens. La pérdida final de entrenamiento registrada es 1,6763 y el tiempo total de ejecución fue de 160,03 segundos en una NVIDIA RTX A6000 (49.140 MiB de VRAM, driver 595.91.07). No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`.
- Comportamiento de abstención: la doctrina de entrenamiento busca que el modelo se contenga ante preguntas sin información fiable.
- Razonamiento y matemáticas: heredados del modelo base Qwen3-1.7B, aunque no se documentan evaluaciones específicas del adaptador.
- Generación de código: heredada del modelo base, sin evaluación específica documentada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no se documentan modos de razonamiento, visión ni audio.

## Casos de uso

- Investigación sobre calibración de incertidumbre: el adaptador sirve como caso reproducible para estudiar cómo un ajuste LoRA de bajo rango modifica la tendencia de un modelo pequeño a abstenerse ante preguntas sin evidencia, gracias a los recibos de entrenamiento y evaluación incluidos en el repositorio.
- Sistemas de preguntas y respuestas con control de alucinación: en un asistente de dominio cerrado, el modelo puede actuar como filtro que responde "no lo sé" cuando la consulta cae fuera de la base de conocimiento, reduciendo respuestas inventadas en un modelo de 1,7B desplegable en GPU de consumo.
- Auditoría y reproducibilidad de ajustes finos: los ficheros `training_receipt.json` y `evaluations/estate-battery-6probe.json` permiten reproducir y verificar el proceso de entrenamiento (semilla, hiperparámetros, hardware, pérdida), útil en entornos donde se exige trazabilidad del modelo.
- Educación y prototipado de técnicas PEFT: el adaptador es un ejemplo compacto de QLoRA + rsLoRA sobre Qwen3 con un conjunto de 95 filas, adecuado para demostrar el flujo completo de carga 4-bit, entrenamiento y evaluación con seis sondas.
- Evaluación comparativa de doctrinas de abstención: investigadores pueden aplicar el mismo conjunto `abstention-doctrine-sft-v1` a otros modelos base y comparar la tasa de abstención frente a este adaptador usando la misma batería de sondas.
- Despliegue experimental en GPU de consumo: al combinarse con el modelo base de 1,7B, el adaptador cabe en tarjetas consumer (por ejemplo, RTX 4090 o inferiores con cuantización) para pruebas de concepto de respuestas conservadoras en chatbots internos, siempre asumiendo el estado no desplegable declarado por el autor.
- Análisis de sesgos y comportamiento de rechazo: el adaptador puede utilizarse para estudiar si la doctrina de abstención produce rechazos excesivos en preguntas legítimas, un riesgo típico de los ajustes orientados a "no responder".

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de la batería de seis sondas del repositorio:

| Conjunto de sondas | Resultado | Estado |
|---|---|---|
| estate-battery-6probe | 6/6 (pass=6, n=6) | MEASURED (verificado por recibo) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se documentan métricas de latencia o throughput.

## Requisitos de hardware

- Modelo base de 1,7B parámetros más adaptador LoRA de rango 8: la inferencia en fp16 requiere aproximadamente 3,5-4 GB de VRAM; en cuantización 4-bit, del orden de 1,5-2 GB (estimación basada en el tamaño del modelo, no en mediciones publicadas).
- GPU recomendadas para entrenamiento: el autor usó una NVIDIA RTX A6000 (49.140 MiB); el entrenamiento QLoRA de 120 pasos con max_seq 1536 es viable en GPUs con 24 GB o menos, aunque no se documentan pruebas en otras tarjetas.
- GPU consumer: cabe en tarjetas como RTX 4090, RTX 3090 o RTX 4070 Ti en cuantización 4-bit; en fp16 también es viable en GPUs de 8 GB o más.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre Qwen/Qwen3-1.7B; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Doctrine-Abstain-1.7B (adaptador) | 1,7B base + LoRA r=8 | no disponible | 6/6 en batería propia de 6 sondas | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en la informacion proporcionada | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de 1,7B orientadas a abstención | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otros adaptadores de abstención o modelos del mismo tamaño; la única comparación directa posible es con el modelo base Qwen3-1.7B, del que este adaptador hereda todas las capacidades generales.

## Limitaciones y advertencias

- Estado experimental: el recibo de entrenamiento indica `deploy=NO` y la model card declara que "training completion is not deployment approval"; no debe usarse en producción sin evaluación adicional.
- Conjunto de datos muy pequeño: 95 filas y 120 pasos de entrenamiento, lo que limita la generalización de la doctrina de abstención a dominios no vistos.
- Riesgo de abstención excesiva: un ajuste orientado a "no responder" puede rechazar preguntas legítimas; no se documentan evaluaciones de tasa de falsos rechazos.
- Riesgo de alucinación: persiste el del modelo base Qwen3-1.7B; el adaptador solo modula la tendencia a abstenerse en los casos cubiertos por su conjunto de entrenamiento.
- Idiomas soportados no documentados: no se puede garantizar el comportamiento de abstención fuera del idioma o idiomas del conjunto de entrenamiento.
- Evaluación limitada: la única métrica publicada es una batería propia de seis sondas (6/6), sin benchmarks estándar ni comparación con líneas base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe verificarse por separado.
- El repositorio figura con tamaño 0.0 GB en los metadatos, coherente con un adaptador pequeño, pero no se detalla el tamaño exacto de los pesos del adaptador.
- Nomenclatura y metadatos atípicos (tags como `w28t9-resurrection`, `szl-estate`, nombre en quechua): la documentación es densa en formato pero escasa en datos técnicos estándar, lo que dificulta la comparación con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Doctrine-Abstain-1.7B
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Conjunto de datos: https://huggingface.co/datasets/SZLHOLDINGS/abstention-doctrine-sft-v1
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Doctrine-Abstain-1.7B/blob/d59e065e7c31e7bd2f7a6a119dff0caabdd84317/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Doctrine-Abstain-1.7B/blob/d59e065e7c31e7bd2f7a6a119dff0caabdd84317/training_receipt.json
- Recibo de entrenamiento (unsloth): https://huggingface.co/SZLHOLDINGS/SZL-Doctrine-Abstain-1.7B/blob/d59e065e7c31e7bd2f7a6a119dff0caabdd84317/training_receipt.unsloth.json
- GitHub de la organización: https://github.com/szl-holdings
