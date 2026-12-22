# SZLHOLDINGS/SZL-Acoustic-Governance-1.7B

## Resumen

SZL-Acoustic-Governance-1.7B (nombre de visualización Uyariq Acoustic-Governance-1.7B) es un adaptador LoRA/QLoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. No se trata de un modelo completo, sino de un adapter PEFT (biblioteca `peft`, formato safetensors) que debe cargarse junto con el modelo base para la generación de texto. El repositorio ocupa 0.0 GB, coherente con un adaptador de rango bajo.

El adaptador se entrenó mediante SFT sobre el dataset SZLHOLDINGS/acoustic-governance-sft-v1, con QLoRA y rsLoRA, en una NVIDIA RTX A6000. Según los receipts del propio repositorio, el entrenamiento registra 26 filas de datos, 120 pasos, 30 épocas, una pérdida final de 0,5109 y un tiempo de ejecución de 99,7 segundos. La evaluación publicada (estate-battery-6probe) reporta 3 aciertos sobre 6 pruebas.

Su relevancia es limitada y de nicho: se presenta como un ejercicio de "receipts-first" dentro de una campaña interna de SZLHOLDINGS, con auditoría de artefactos y trazabilidad criptográfica, más que como un modelo competitivo para producción. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador PEFT sobre Qwen/Qwen3-1.7B) |
| Parametros totales | 1,7B en el modelo base; parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (entrenado con QLoRA; cuantizaciones del adapter no especificadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adapter PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado con QLoRA y rsLoRA sobre Qwen/Qwen3-1.7B, un transformer causal de 1,7B parámetros. El entrenamiento se realizó mediante SFT supervisado sobre el dataset SZLHOLDINGS/acoustic-governance-sft-v1, con 26 filas, 120 pasos y 30 épocas, alcanzando una pérdida de 0,5109 en 99,7 segundos sobre una NVIDIA RTX A6000. No se documentan detalles sobre la composición del dataset, el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

La innovación destacable no es técnica del modelo en sí, sino de proceso: el repositorio incluye receipts auditables (training_receipt.json, training_receipt.unsloth.json, holo-manifest con firma .sig y evaluación estate-battery-6probe) que registran estado MEASURED y resultados verificados. El adaptador se entrenó con Unsloth, según el receipt correspondiente.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Herencia de las capacidades del modelo base Qwen3-1.7B, aunque no se documentan explícitamente en la información disponible.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de adaptadores PEFT en investigación: el repositorio sirve como ejemplo reproducible de un flujo QLoRA/rsLoRA con receipts auditables, útil para estudiar trazabilidad de entrenamiento y verificación de artefactos en pipelines de MLOps.
- Prototipado de ajuste fino sobre Qwen3-1.7B: el adaptador puede cargarse con la librería `peft` sobre el modelo base para experimentar con SFT de bajo coste en una única GPU consumer o profesional.
- Auditoría de artefactos de modelos: los ficheros holo-manifest, firmas .sig y receipts permiten practicar verificación de integridad y procedencia de modelos en entornos de compliance.
- Experimentos de gobernanza acústica (dominio declarado por el nombre del adaptador): uso de nicho para pruebas controladas de comportamiento conversacional en ese dominio, sin garantías de calidad por el tamaño del dataset (26 filas).
- Banco de pruebas de evaluación con sondas: el conjunto estate-battery-6probe (6 pruebas, 3 superadas) puede reutilizarse como ejemplo de evaluación ligera y reproducible de adaptadores.
- Docencia y formación en fine-tuning eficiente: el bajo coste de entrenamiento (99,7 s en RTX A6000, 120 pasos) lo hace adecuado como caso práctico de QLoRA con rsLoRA.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| estate-battery-6probe | 3/6 (pass=3, n=6) | Estado MEASURED; GPU NVIDIA RTX A6000 |
| Pérdida de entrenamiento | 0,5109 | 120 pasos, 30 épocas, 26 filas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el modelo base Qwen3-1.7B en precisión reducida (por ejemplo, 4 bits) suele caber en GPU consumer de 6-8 GB, pero no se documenta en la información proporcionada.
- GPU recomendadas: no disponible; el entrenamiento se realizó en NVIDIA RTX A6000 (49140 MiB).
- Cabe en GPU consumer: probablemente sí con el modelo base cuantizado, aunque no se confirma en la información disponible.
- Opciones de despliegue: carga mediante la librería `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo |
|---|---|---|---|---|
| SZL-Acoustic-Governance-1.7B | 1,7B (base) + adapter | No disponible | Apache 2.0 | Adapter PEFT sobre Qwen3-1.7B |
| Qwen/Qwen3-1.7B | 1,7B | No disponible | Apache 2.0 | Modelo base completo |
| Otros adaptadores LoRA sobre Qwen3-1.7B | Variable | No disponible | Variable | Adapter PEFT |

La comparativa con alternativas concretas no está disponible en la información proporcionada. El único comparable directo documentado es su propio modelo base Qwen/Qwen3-1.7B.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeño (26 filas, 120 pasos): alto riesgo de sobreajuste y de generalización pobre; la evaluación publicada solo supera 3 de 6 pruebas.
- No es un modelo autónomo: requiere cargar Qwen/Qwen3-1.7B y el adaptador con `peft`; no hay pesos completos en el repositorio.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; el tamaño reducido del SFT no permite descartarlo.
- Limitaciones de contexto e idioma: no documentadas; los idiomas soportados figuran como no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el estado del repositorio indica `deploy=NOT` en los receipts, por lo que no está declarado como listo para despliegue.
- El repositorio incluye etiquetas y artefactos de campaña interna (szl-estate, w28t9-resurrection, auditoría 2026-12-21) sin documentación técnica estándar de model card; la información de arquitectura y datos es escasa.
- El nombre de visualización (Uyariq) está en estado "proposed" en un registro de nombres; el repo id no ha cambiado.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Acoustic-Governance-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/acoustic-governance-sft-v1
- Organización: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Receipt de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Acoustic-Governance-1.7B/blob/b8dce43a8c8ab49393a5c1a5810daf67db866ba1/evaluations/estate-battery-6probe.json
- Receipt de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Acoustic-Governance-1.7B/blob/b8dce43a8c8ab49393a5c1a5810daf67db866ba1/training_receipt.json
