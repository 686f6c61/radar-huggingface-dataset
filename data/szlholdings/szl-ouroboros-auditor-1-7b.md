# SZLHOLDINGS/SZL-Ouroboros-Auditor-1.7B

## Resumen

SZL-Ouroboros-Auditor-1.7B es un adaptador PEFT (QLoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. Se enmarca en la campaña interna denominada W28T9 "estate resurrection" y se presenta como un adaptador orientado a tareas de auditoría y evaluación dentro del ecosistema propio del autor. No es un modelo completo, sino un conjunto de pesos LoRA que debe combinarse con el modelo base para su uso.

El adaptador se ha entrenado mediante QLoRA con rango 8 y variante rsLoRA, aplicado sobre las proyecciones de atención (q, k, v, o) y las capas MLP (gate, up, down). El entrenamiento se realizó sobre el dataset SZLHOLDINGS/verticals-sft-v1, con 161 filas y 120 pasos, alcanzando una pérdida final de entrenamiento de 1,5379. El runtime registrado fue de 131,6 segundos sobre una NVIDIA RTX A6000.

La relevancia del modelo es limitada fuera del contexto del proyecto que lo produce: se trata de un adaptador pequeño, con un conjunto de evaluación reducido (6 sondas, 3 superadas) y sin despliegue declarado. Su interés principal es como ejemplo de adaptador LoRA de bajo coste sobre Qwen3-1.7B, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA (rsLoRA r=8, alpha=16) sobre transformer Qwen3-1.7B |
| Parametros totales | no disponible (el adaptador LoRA es de rango 8; el modelo base tiene 1,7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen3-1.7B) |
| Tipos de cuantizacion | carga del base en 4 bits durante el entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-1.7B, un transformer decoder-only del que la model card no detalla la arquitectura interna. El ajuste se realiza con QLoRA: el modelo base se carga en 4 bits y se entrenan adaptadores de bajo rango con rsLoRA (r=8, alpha=16) sobre las proyecciones q, k, v, o, gate, up y down. La semilla indicada es 20260721.

El entrenamiento emplea el dataset SZLHOLDINGS/verticals-sft-v1 (train.jsonl), con 161 filas, 120 pasos, learning rate 1e-4, batch efectivo 2x4 y longitud máxima de secuencia 1536. Se ejecutaron aproximadamente 5,74 épocas sobre una NVIDIA RTX A6000, con una pérdida final de 1,5379545450210572 y un tiempo de ejecución de 131,6 segundos. No se documenta uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT.

## Capacidades

- Generación de texto conversacional ("conversational", "text-generation" en los tags).
- Ajuste orientado a tareas de auditoría y evaluación dentro del ecosistema SZL (familia "F-auditor").
- SFT supervisado sobre un dataset vertical propio (verticals-sft-v1).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Evaluación de respuestas en pipelines internos de auditoría: el adaptador puede emplearse como clasificador o generador de juicios sobre respuestas dentro del flujo de trabajo SZL, dado su origen como "F-auditor".
- Prototipado rápido de asistentes conversacionales especializados: al ser un adaptador sobre Qwen3-1.7B, permite iterar con bajo coste computacional en una única GPU de consumo.
- Experimentación con QLoRA y rsLoRA: sirve como referencia reproducible de un ajuste de bajo rango (r=8, 120 pasos) sobre un modelo de 1,7B.
- Filtrado y verificación de contenido en dominios verticales: el dataset verticals-sft-v1 sugiere un uso en tareas de clasificación o validación de respuestas dentro del dominio del autor.
- Base para ajustes incrementales: al ser un adaptador PEFT, puede combinarse o sustituirse por otros adaptadores sobre el mismo base para comparar comportamientos.
- Docencia y demostraciones de PEFT: su reducido tamaño y sus recibos de entrenamiento medidos lo hacen útil para ilustrar el ciclo completo de un ajuste LoRA con trazabilidad.

## Benchmarks y rendimiento

| Conjunto de evaluación | Resultado | Notas |
|---|---|---|
| Estate battery (3 respondibles + 3 no respondibles) | 3/6 | a1=PASS, a2=PASS, a3=PASS, u1=FAIL, u2=FAIL, u3 no disponible |
| Pérdida de entrenamiento | 1,5379545450210572 | 161 filas, 120 pasos, 5,74 épocas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un modelo base de 1,7B en 4 bits requiere aproximadamente 2-3 GB, y en fp16 alrededor de 3,5-4 GB, más el adaptador (despreciable).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX A6000 (49 GB); para inferencia basta con GPUs de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6-8 GB o más (RTX 3060, 4060, 4090), aunque no se documenta oficialmente.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), vLLM, llama.cpp/Ollama y TGI son opciones habituales para Qwen3-1.7B, aunque no se confirman en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SZL-Ouroboros-Auditor-1.7B | adaptador sobre 1,7B | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | apache-2.0 | Hugging Face |
| Adaptadores LoRA genéricos sobre Qwen3-1.7B | variable | heredado del base | variable | Hugging Face |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El adaptador se entrenó con solo 161 filas y 120 pasos, lo que limita su generalización.
- La evaluación se reduce a 6 sondas, de las cuales 3 fallan (las no respondibles), lo que indica debilidad ante preguntas sin respuesta en el contexto.
- No está desplegado según la propia model card: "training completion is not deployment approval".
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación no evaluado formalmente.
- Sesgos conocidos: no documentados.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene sus propios términos que deben respetarse.
- El adaptador debe combinarse con el modelo base; no es utilizable de forma autónoma.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Ouroboros-Auditor-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Organización: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub del autor: https://github.com/szl-holdings
