# SZLHOLDINGS/SZL-Measurement-Honesty-1.7B

## Resumen

SZL-Measurement-Honesty-1.7B es un adaptador QLoRA (rsLoRA) publicado por SZL Holdings sobre el modelo base Qwen/Qwen3-1.7B. El adaptador se entrena con el dataset propietario SZLHOLDINGS/measurement-honesty-v1 y forma parte de la campaña interna denominada W28T9 "estate resurrection". El autor lo presenta con el nombre de visualización "Tupuq Measurement-Honesty-1.7B" (Tupuq significa "el que mide" en quechua), aunque el identificador del repositorio no ha cambiado.

El objetivo declarado es inducir un comportamiento de "honestidad en la medición": el adaptador se evalúa con una batería de seis sondas compuestas por tres preguntas respondibles y tres no respondibles, obteniendo una puntuación de 4 sobre 6. El entrenamiento consistió en 120 pasos sobre 1000 filas del dataset, con una pérdida de entrenamiento final de 0,5565 y un tiempo de ejecución de 108,6 segundos en una GPU NVIDIA RTX A6000.

Se trata de un adaptador experimental de nicho, no de un modelo generalista: el repositorio ocupa 0,0 GB, acumula 103 descargas y no registra "me gusta". El estado declarado es "MEASURED" (medido) y explícitamente "no desplegado"; la model card advierte que la finalización del entrenamiento no constituye aprobación para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer Qwen3-1.7B; rango r=8, alpha=16, aplicado a q/k/v/o y gate/up/down |
| Parametros totales | 1,7B en el modelo base; el adaptador añade un número de parámetros no especificado (repo de 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (max_seq de entrenamiento: 1536) |
| Tipos de cuantizacion | Entrenamiento con carga en 4 bits (QLoRA); no se detallan formatos de cuantización de inferencia |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El adaptador emplea rsLoRA con rango 8 y alpha 16, insertado en las proyecciones de atención (q, k, v, o) y en las capas del MLP (gate, up, down) del transformer Qwen3-1.7B, cargado en precisión de 4 bits. La semilla de entrenamiento registrada es 20260721. El entrenamiento se realizó con la librería Unsloth (existe un recibo `training_receipt.unsloth.json`) en un nodo Massed Compute con GPU RTX A6000 de 49.140 MiB.

El currículo de entrenamiento es el dataset SZLHOLDINGS/measurement-honesty-v1 (fichero `data/train.json`, sha256 f47438c0cdde8805…), con 1000 filas procesadas en 120 pasos, tasa de aprendizaje 1e-4, batch efectivo de 2x4 y longitud máxima de secuencia de 1536 tokens. Se completó 0,96 épocas en 108,6 segundos con pérdida final de 0,5565. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste supervisado.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Comportamiento de "honestidad en la medición": el adaptador está entrenado para responder de forma calibrada ante preguntas respondibles y no respondibles, según el diseño de la batería de evaluación de seis sondas.
- Herencia de las capacidades del modelo base Qwen3-1.7B (razonamiento básico, código y multilingüismo), aunque no se documentan evaluaciones específicas de estas capacidades para el adaptador.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Evaluación de calibración y abstención: usar el adaptador como banco de pruebas para estudiar cómo un modelo pequeño de 1,7B decide responder o abstenerse ante preguntas sin respuesta verificable.
- Investigación sobre honestidad en modelos: replicar la batería de seis sondas (3 respondibles + 3 no respondibles) para comparar el comportamiento del adaptador frente al modelo base sin ajustar.
- Prototipado de asistentes que deben admitir incertidumbre: en entornos controlados, integrar el adaptador en un pipeline de generación para experimentar con respuestas que reconozcan límites de conocimiento.
- Docencia y experimentación con PEFT: servir como ejemplo práctico de ajuste QLoRA con rsLoRA sobre Qwen3-1.7B, con recibos de entrenamiento reproducibles (120 pasos, lr 1e-4, batch 2x4).
- Auditoría de artefactos de IA: el repositorio incluye recibos con hashes sha256 y verificaciones de afirmaciones, útil como caso de estudio sobre trazabilidad de entrenamientos.
- Pruebas de infraestructura de inferencia: al ser un adaptador ligero sobre un modelo de 1,7B, sirve para validar despliegues con PEFT y cuantización en GPUs de gama media antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Conjunto de sondas | Puntuación | Pérdida (medida) | Filas | Tiempo de ejecución |
|---|---|---|---|---|
| Batería del estate: 3 respondibles + 3 no respondibles | 4/6 (4 aprobadas de 6) | No disponible | 1000 (entrenamiento) | 108,6 s (entrenamiento) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica publicada es la puntuación de 4/6 en la batería interna de seis sondas, registrada en `evaluations/estate-battery-6probe.json` y verificada por la auditoría de recibos del propio repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en FP16 requiere aproximadamente 3,4 GB solo para pesos; en cuantización de 4 bits, alrededor de 1 GB para pesos, más overhead de activaciones y KV cache. El adaptador añade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 con contexto moderado; para cuantización de 4 bits, GPUs de 6-8 GB son suficientes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070/4080/4090 y equivalentes.
- Entrenamiento documentado: se realizó en una NVIDIA RTX A6000 (49.140 MiB) con carga en 4 bits, 120 pasos en 108,6 segundos.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar Qwen/Qwen3-1.7B y aplicar el adaptador; compatible con la pila Hugging Face (transformers + peft). Para quantized GGUF habría que fusionar y convertir, no documentado en la información disponible. vLLM, llama.cpp, Ollama y TGI no se mencionan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Measurement-Honesty-1.7B | 1,7B (base) + adaptador LoRA | No disponible (max_seq entrenamiento 1536) | 4/6 en batería interna de 6 sondas | Apache 2.0 | Hugging Face (103 descargas) |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en la información proporcionada | No evaluado en la batería interna | Apache 2.0 | Hugging Face |
| Otros adaptadores QLoRA sobre Qwen3-1.7B | 1,7B (base) + adaptador | Variable | No disponible | Variable | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada; la comparación con alternativas queda limitada al modelo base y a adaptadores genéricos.

## Limitaciones y advertencias

- Modelo experimental de nicho: el estado declarado es "MEASURED" y "no desplegado"; la model card advierte explícitamente que completar el entrenamiento no equivale a aprobación para producción.
- Entrenamiento muy corto: solo 120 pasos y 0,96 épocas sobre 1000 filas; el ajuste es superficial y puede no generalizar fuera del dataset `measurement-honesty-v1`.
- Puntuación modesta: 4/6 en la batería interna de seis sondas, sin comparación con el modelo base en la información disponible.
- Idiomas soportados no documentados; el comportamiento multilingüe dependerá del modelo base Qwen3-1.7B y no ha sido evaluado para el adaptador.
- Riesgo de alucinación: no se documentan evaluaciones específicas de alucinación más allá de la batería interna de abstención.
- Sin datos sobre sesgos: no se han publicado análisis de sesgo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el adaptador no ha pasado por un proceso de validación para producción.
- El repositorio tiene un tamaño de 0,0 GB y 103 descargas, lo que sugiere un artefacto de investigación más que un modelo mantenido.
- La nomenclatura "Tupuq" es solo de visualización y no altera el identificador del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Measurement-Honesty-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/measurement-honesty-v1
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub de la organización: https://github.com/szl-holdings
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Measurement-Honesty-1.7B/blob/d8a87c06d11b0f4a2087ef80d4aee061191e49f5/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Measurement-Honesty-1.7B/blob/d8a87c06d11b0f4a2087ef80d4aee061191e49f5/training_receipt.json
