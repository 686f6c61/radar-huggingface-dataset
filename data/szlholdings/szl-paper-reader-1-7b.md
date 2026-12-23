# SZLHOLDINGS/SZL-Paper-Reader-1.7B

## Resumen

SZL-Paper-Reader-1.7B (nombre de visualización Ñawiriq Paper-Reader-1.7B) es un adaptador QLoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. Se trata de un ajuste fino ligero, no de un modelo completo: el repositorio contiene únicamente pesos PEFT (rsLoRA de rango 8) que deben cargarse sobre el modelo base en precisión de 4 bits. El objetivo declarado es la lectura y el análisis de artículos académicos, entrenado con el conjunto de datos SZLHOLDINGS/papers-sft-v1.

El adaptador se entrenó con 34 filas y 120 pasos (24 épocas efectivas), con una pérdida de entrenamiento medida de 1,5558 y un tiempo de ejecución de 102,65 segundos sobre una NVIDIA RTX A6000. El autor marca explícitamente el estado como "MEASURED" y "NOT DEPLOYED": los receipts verifican que el entrenamiento se ejecutó, pero no que el modelo esté listo para producción. La evaluación disponible es una batería de 6 sondas (3 respondibles y 3 no respondibles) con un resultado de 3/6.

Su relevancia práctica es limitada pero ilustrativa: sirve como ejemplo de adaptador de bajo coste para tareas de lectura de papers sobre un modelo de 1,7B parámetros, y como caso de estudio de trazabilidad de entrenamiento mediante receipts. No se han publicado especificaciones detalladas de arquitectura, idiomas ni benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-1.7B); adaptador PEFT rsLoRA r=8, alpha=16 sobre q/k/v/o y gate/up/down |
| Parametros totales | 1,7B en el modelo base; el adaptador no declara recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la longitud máxima de secuencia en entrenamiento fue 1536) |
| Tipos de cuantizacion | QLoRA (carga del base en 4 bits durante el entrenamiento); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer de 1,7B parámetros. La técnica de ajuste es QLoRA con rsLoRA (r=8, alpha=16) sobre las proyecciones de atención (q, k, v, o) y las proyecciones del MLP (gate, up, down), con semilla 20260721. El modelo base se cargó en 4 bits durante el entrenamiento.

El entrenamiento utilizó el conjunto SZLHOLDINGS/papers-sft-v1 (train.jsonl, sha256 fec771e22d22d9a9...), con 34 filas, 120 pasos, learning rate 1e-4, batch 2x4 y longitud máxima de secuencia 1536. Se ejecutó en una NVIDIA RTX A6000 (Massed Compute, nodo 0a63cb475677) durante 102,6487 segundos, con 24 épocas efectivas y pérdida de entrenamiento de 1,5557704130808512. No se menciona RLHF, DPO ni innovaciones técnicas adicionales más allá del uso de rsLoRA y QLoRA.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Lectura y análisis de artículos académicos, presumiblemente orientada al dominio del dataset papers-sft-v1.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- No se documentan capacidades especiales (modo thinking, visión, audio) más allá de las heredadas del modelo base Qwen3-1.7B, que no se detallan en la ficha.

## Casos de uso

- Lectura asistida de papers: el adaptador está entrenado específicamente sobre un conjunto de artículos académicos (papers-sft-v1), por lo que puede emplearse para resumir o responder preguntas sobre textos científicos en un entorno de bajo coste.
- Prototipado de asistentes de revisión bibliográfica: al ser un adaptador pequeño sobre 1,7B, permite iterar rápidamente sobre preguntas y respuestas sobre papers antes de escalar a modelos mayores.
- Experimentación con QLoRA y rsLoRA: sirve como referencia reproducible de un ajuste fino de bajo coste con receipts de entrenamiento verificables.
- Evaluación de trazabilidad de modelos: los receipts (training_receipt.json, estate-battery-6probe.json) permiten auditar el proceso de entrenamiento y la evaluación, útil en entornos que exigen documentación de origen.
- Integración en pipelines de experimentación: al cargarse como adaptador PEFT sobre Qwen3-1.7B, puede combinarse con el modelo base en flujos de generación de texto con requisitos moderados de recursos.
- Base para ajustes adicionales: el adaptador puede servir como punto de partida para continuar el ajuste con más datos del mismo dominio.

## Benchmarks y rendimiento

| Conjunto de sondas | Puntuación | Pérdida (MEASURED) | Filas | Tiempo de ejecución |
|---|---|---|---|---|
| Estate battery: 3 respondibles + 3 no respondibles | 3/6 | no disponible | 6 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre Qwen3-1.7B, la carga del modelo base en 4 bits requiere aproximadamente 1-2 GB de VRAM, y en fp16 en torno a 3,5-4 GB, aunque estos valores no están confirmados en la ficha.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA RTX A6000 (49.140 MiB).
- Cabe en GPU de consumo: probablemente sí en tarjetas con 6-8 GB o más al usar cuantización de 4 bits, aunque no está documentado.
- Opciones de despliegue: no disponibles; el repositorio usa la librería `peft`, por lo que el despliegue requiere cargar el adaptador sobre Qwen/Qwen3-1.7B.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Paper-Reader-1.7B | 1,7B (base) + adaptador | no disponible | 3/6 en batería de 6 sondas | apache-2.0 | Hugging Face (156 descargas) |
| Qwen/Qwen3-1.7B | 1,7B | no disponible | no disponible | no disponible | Hugging Face |
| Adaptadores QLoRA similares sobre modelos 1-2B | variable | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente "NOT DEPLOYED": el entrenamiento completado no equivale a aprobación para despliegue.
- El conjunto de entrenamiento es muy pequeño (34 filas, 120 pasos), lo que limita la generalización y aumenta el riesgo de sobreajuste.
- La evaluación es una batería de 6 sondas con resultado 3/6, insuficiente para caracterizar el rendimiento.
- No se documentan sesgos conocidos ni comportamiento multilingüe.
- Riesgo de alucinación no evaluado.
- La licencia apache-2.0 se aplica al adaptador; deben respetarse además las condiciones del modelo base Qwen/Qwen3-1.7B.
- No se especifican requisitos de hardware ni formatos de cuantización para inferencia.
- El repositorio tiene un tamaño de 0,0 GB, coherente con un adaptador ligero; no contiene pesos completos del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Paper-Reader-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/papers-sft-v1
- Organización: https://huggingface.co/SZLHOLDINGS
- Receipt de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Paper-Reader-1.7B/blob/78f8236eb58922ccdc808b4a5d0e7d0df6de453e/evaluations/estate-battery-6probe.json
- Receipt de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Paper-Reader-1.7B/blob/78f8236eb58922ccdc808b4a5d0e7d0df6de453e/training_receipt.json
- Receipt de entrenamiento (unsloth): https://huggingface.co/SZLHOLDINGS/SZL-Paper-Reader-1.7B/blob/78f8236eb58922ccdc808b4a5d0e7d0df6de453e/training_receipt.unsloth.json
- GitHub de la organización: https://github.com/szl-holdings
