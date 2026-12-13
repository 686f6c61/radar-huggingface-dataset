# SZLHOLDINGS/SZL-Ouroboros-Auditor-1.7B

## Resumen

SZL-Ouroboros-Auditor-1.7B es un adaptador LoRA (concretamente QLoRA con rsLoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. No se trata de un modelo entrenado desde cero, sino de un ajuste fino ligero que modifica los pesos del transformer de Qwen3-1.7B mediante matrices de bajo rango en las proyecciones de atención (q/k/v/o) y en las capas feed-forward (gate/up/down). El repositorio contiene únicamente los pesos del adaptador en formato safetensors, no el modelo completo.

El modelo se presenta dentro de una campana interna denominada "W28T9 resurrection" y lleva el nombre de visualización "Taripaq Ouroboros-Auditor-1.7B", con una orientación declarada hacia tareas de auditoría y examen. El entrenamiento se realizó sobre el dataset SZLHOLDINGS/verticals-sft-v1, con solo 161 filas de entrenamiento y 120 pasos, lo que indica un ajuste muy acotado y de propósito específico más que un modelo de uso general.

Su relevancia es limitada: se trata de un artefacto experimental de un proveedor poco conocido, con métricas de evaluación escasas (una batería de 6 pruebas con 3 aciertos) y sin despliegue declarado. Resulta útil como ejemplo de adaptador QLoRA reproducible con recibos de entrenamiento auditables, pero no como modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA/QLoRA sobre proyecciones q/k/v/o y gate/up/down |
| Parametros totales | 1.700 millones (modelo base); el adaptador añade un número reducido de parámetros de bajo rango (no disponible con exactitud) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | Carga del base en 4 bits durante el entrenamiento (QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); no incluye pesos del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros. El ajuste emplea QLoRA: el modelo base se carga cuantizado en 4 bits y se entrenan matrices de bajo rango con rsLoRA de rango 8 y alpha 16, con semilla 20260721, sobre las proyecciones de atención (q, k, v, o) y las capas feed-forward (gate, up, down). La configuración de entrenamiento fue de 120 pasos, learning rate 1e-4, batch efectivo de 2x4 y longitud máxima de secuencia de 1536 tokens.

El dataset de entrenamiento es SZLHOLDINGS/verticals-sft-v1 (train.jsonl), con 161 filas y aproximadamente 5,74 épocas sobre ese conjunto. El entrenamiento se ejecutó en una NVIDIA RTX A6000 (49.140 MiB) en la plataforma Massed Compute, con una pérdida final de entrenamiento de 1,538 y un tiempo de ejecución de unos 131,6 segundos. El autor indica explícitamente que el estado es "MEASURED" y que la finalización del entrenamiento no equivale a aprobación de despliegue. No se documenta uso de RLHF ni DPO, ni innovaciones técnicas más allá del propio rsLoRA.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-1.7B.
- Orientación declarada a tareas de auditoría y examen (nombre "Auditor"), aunque no se detallan capacidades concretas verificadas.
- Ajuste fino sobre un dataset vertical específico (verticals-sft-v1), lo que puede especializar respuestas en ese dominio.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; los idiomas soportados no se especifican.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación con adaptadores QLoRA reproducibles: el repositorio incluye recibos de entrenamiento (training_receipt.json) con hiperparámetros, GPU y pérdida, lo que permite replicar o auditar el proceso de ajuste.
- Evaluación de metodologías de auditoría de modelos: dado su nombre y batería de pruebas de 6 sondas, sirve como banco de pruebas para estudiar cómo se documentan y verifican afirmaciones técnicas en model cards.
- Prototipado rápido de asistentes verticales: al ser un adaptador ligero sobre un base de 1,7B, puede integrarse en entornos con recursos limitados para probar respuestas especializadas en el dominio del dataset de entrenamiento.
- Investigación sobre especialización con datos escasos: con solo 161 filas y 120 pasos, es un caso de estudio de hasta qué punto un ajuste mínimo altera el comportamiento del modelo base.
- Docencia y formación en PEFT: su configuración sencilla (rsLoRA r=8, alpha=16) lo hace adecuado para explicar el flujo completo de QLoRA con Unsloth.
- Comparación de recibos y trazabilidad: útil para estudiar formatos de recibos de entrenamiento y auditoría de afirmaciones ("claim check") en repositorios de modelos.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la batería interna del autor, no a benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Conjunto de prueba | Puntuación | Pérdida (medida) | Filas | Tiempo de ejecución |
|---|---|---|---|---|
| Estate battery (3 respondibles + 3 no respondibles) | 3/6 (3 aciertos) | 1,5379545450210572 | 161 | 131,5963 s |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con exactitud; al ser un adaptador sobre un base de 1,7B, el requisito depende de la cuantización del base (un modelo de 1,7B en 4 bits ocupa del orden de 1-2 GB, en FP16 unos 3,4 GB), pero no se confirma en la información.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX A6000; para inferencia, GPUs consumer de gama media podrían ser suficientes, aunque no se especifica.
- ¿Cabe en GPU consumer? Probablemente sí para el base cuantizado, pero no se confirma en la información proporcionada.
- Opciones de despliegue: el adaptador es compatible con PEFT; el despliegue con vLLM, llama.cpp, Ollama o TGI no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Ouroboros-Auditor-1.7B | 1,7B (base) + adaptador | No disponible | Apache 2.0 | Hugging Face (adaptador) | Ajuste QLoRA vertical, evaluación mínima |
| Qwen/Qwen3-1.7B | 1,7B | No disponible | No disponible en la información | Hugging Face | Modelo base sin ajuste |
| Otros adaptadores LoRA sobre Qwen3-1.7B | Variable | Heredado del base | Variable | Hugging Face | No disponible comparación concreta |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Entrenamiento muy acotado (161 filas, 120 pasos): riesgo elevado de sobreajuste al dataset vertical y de degradación de capacidades generales del base.
- Evaluación insuficiente: solo 6 sondas con 3 aciertos; no hay evidencia de rendimiento robusto.
- Riesgo de alucinación: inherente al modelo base y no mitigado por un ajuste tan breve.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- El repositorio contiene solo el adaptador; es necesario descargar el modelo base Qwen3-1.7B por separado.
- El autor advierte que el estado "MEASURED" no implica aprobación de despliegue ni uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluaciones y la naturaleza experimental desaconsejan su uso en producción sin validación propia.
- Sesgos conocidos: no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Ouroboros-Auditor-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub del autor: https://github.com/szl-holdings
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Ouroboros-Auditor-1.7B/blob/369b01dab90c7285383815284180b67c66845459/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Ouroboros-Auditor-1.7B/blob/369b01dab90c7285383815284180b67c66845459/training_receipt.json
