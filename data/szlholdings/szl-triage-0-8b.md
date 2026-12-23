# SZLHOLDINGS/SZL-Triage-0.8B

## Resumen

SZL-Triage-0.8B (nombre de visualización T'aqaq Triage-0.8B) es un adaptador LoRA/rsLoRA de tipo PEFT publicado por SZLHOLDINGS sobre el modelo base unsloth/Qwen3.5-0.8B, orientado a generación de texto conversacional dentro de la campaña interna W28T9 resurrection. No es un modelo completo: el repositorio contiene únicamente los pesos del adaptador, que deben cargarse sobre el modelo base Qwen3.5-0.8B para su uso.

El adaptador se entrenó con QLoRA (carga del base en 4 bits) y rsLoRA con rango r=8 y alpha=16 aplicado a las proyecciones q/k/v/o y gate/up/down, sobre el conjunto de datos SZLHOLDINGS/szl-1-doctrine-sft (41 filas, 120 pasos, 20 épocas, max_seq 1536, learning rate 1e-4). Su relevancia actual es limitada: se trata de un artefacto experimental de trazabilidad interna, con estado declarado MEASURED y explícitamente no desplegado, más que de un modelo listo para producción.

La escala nominal de 0.8B corresponde al modelo base; el adaptador añade una fracción mínima de parámetros. La ficha debe interpretarse como documentación de un adaptador de nicho, no como un modelo generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/rsLoRA (PEFT) sobre transformer Qwen3.5-0.8B; rango r=8, alpha=16, en q/k/v/o y gate/up/down |
| Parámetros totales | No disponible (0.8B corresponde al modelo base; el adaptador añade una fracción mínima) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (max_seq de entrenamiento: 1536) |
| Tipos de cuantización | No disponible (entrenado con carga base en 4 bits; el adaptador se distribuye en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de bajo rango (rsLoRA, r=8, alpha=16) montado sobre el modelo base unsloth/Qwen3.5-0.8B, cargado en 4 bits durante el entrenamiento (QLoRA). Las matrices adaptadoras se insertan en las proyecciones de atención q/k/v/o y en las proyecciones del bloque MLP gate/up/down, con semilla 20260721. No se modifica la arquitectura del transformer subyacente; el adaptador solo ajusta un subconjunto de pesos.

El entrenamiento se realizó sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft (41 filas, sha256 del archivo szl_dataset.jsonl registrado), con una planificación de 120 pasos, learning rate 1e-4, batch 2x4, longitud máxima de secuencia 1536 y 20 épocas, en una GPU NVIDIA RTX A6000 (Massed Compute, nodo 0a63cb475677). La pérdida de entrenamiento final registrada es 0.5816 y el tiempo de ejecución 79.3 segundos. El autor declara estado MEASURED y "NOT DEPLOYED": la finalización del entrenamiento no implica aprobación de despliegue. No se documentan fases de RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tags conversational).
- Ajuste especializado de dominio sobre el modelo base Qwen3.5-0.8B mediante adaptador LoRA/rsLoRA.
- Capacidad de razonamiento, código o matemáticas: no disponible de forma específica; hereda lo que ofrezca el modelo base, sin documentación adicional en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación interna de adaptadores LoRA: el repositorio sirve como referencia reproducible de un pipeline QLoRA/rsLoRA con recibos de entrenamiento y auditoría, útil para validar metodologías de ajuste fino en equipos de investigación.
- Clasificación o triaje de textos de dominio acotado: dado el nombre "Triage" y el entrenamiento sobre un dataset de doctrina interna de 41 filas, el adaptador está pensado para tareas de separación o clasificación dentro de un flujo interno muy específico, no para uso general.
- Reproducción de experimentos: los recibos (training_receipt.json, evaluations/estate-battery-6probe.json) permiten reproducir el entrenamiento en hardware equivalente (RTX A6000) y verificar la pérdida y el tiempo de ejecución.
- Prototipado de asistentes conversacionales ligeros: al montar sobre un base de 0.8B, puede ejecutarse en GPU de consumo para pruebas de concepto de chat de bajo coste, siempre que el dominio coincida con el dataset de ajuste.
- Auditoría de trazabilidad de modelos: los campos de auditoría (szl-audit:2026-12-21, claim check VERIFIED) lo convierten en un ejemplo de documentación con recibos verificables para equipos de gobernanza de IA.
- Integración como adaptador intercambiable: al ser PEFT, puede cargarse y descargarse dinámicamente sobre el mismo base Qwen3.5-0.8B para comparar variantes de ajuste sin duplicar pesos completos.

## Benchmarks y rendimiento

| Prueba | Resultado | Fuente |
|---|---|---|
| estate-battery-6probe | 3/6 (pass=3, n=6) | evaluations/estate-battery-6probe.json |
| Pérdida de entrenamiento | 0.5816 | training_receipt.json |
| Tiempo de entrenamiento | 79.3 s (120 pasos, 20 épocas) | training_receipt.json |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única evaluación registrada es una batería interna de 6 sondas con 3 aciertos, sin comparativa con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un base de 0.8B, la huella es la del base más el adaptador (del orden de pocos GB en cuantización de 4 bits, estimación orientativa no confirmada en la documentación).
- GPU recomendadas: el entrenamiento se realizó en NVIDIA RTX A6000 (49 GB); para inferencia de un base de 0.8B son suficientes GPU de consumo, aunque no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente sí (base de 0.8B), sin cifras confirmadas.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base); no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Triage-0.8B (adaptador sobre Qwen3.5-0.8B) | 0.8B base + adaptador r=8 | No disponible | 3/6 en batería interna de 6 sondas | apache-2.0 | Hugging Face (164 descargas) |
| unsloth/Qwen3.5-0.8B (modelo base) | 0.8B | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face |
| Otros adaptadores LoRA de 0.8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoría; el único comparable directo identificable es el modelo base sobre el que se monta.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere cargar unsloth/Qwen3.5-0.8B y aplicar los pesos PEFT; no funciona de forma independiente.
- Entrenado con solo 41 filas y 120 pasos: riesgo alto de sobreajuste y de generalización muy limitada fuera del dominio del dataset szl-1-doctrine-sft.
- Estado declarado "NOT DEPLOYED": el propio autor advierte de que la finalización del entrenamiento no implica aprobación para despliegue en producción.
- Evaluación mínima: 3/6 en una batería interna de 6 sondas; no hay benchmarks estándar que permitan estimar calidad general.
- Idiomas no declarados: no se puede asumir soporte multilingüe más allá de lo que herede el modelo base.
- Riesgo de alucinación: no cuantificado; en modelos de 0.8B y con ajuste sobre datos escasos, el riesgo es elevado.
- Sesgos conocidos: no documentados.
- Licencia apache-2.0 en el adaptador; deben verificarse las condiciones del modelo base Qwen3.5-0.8B antes de uso comercial.
- Artefacto de trazabilidad interna (campaña W28T9, auditoría 2026-12-21): su propósito principal es experimental y de auditoría, no de uso general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Triage-0.8B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Organización: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Triage-0.8B/blob/22ad21c933e54436da9aff951f5a3cb4a927b816/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Triage-0.8B/blob/22ad21c933e54436da9aff951f5a3cb4a927b816/training_receipt.json
- Recibo de entrenamiento (unsloth): https://huggingface.co/SZLHOLDINGS/SZL-Triage-0.8B/blob/22ad21c933e54436da9aff951f5a3cb4a927b816/training_receipt.unsloth.json
