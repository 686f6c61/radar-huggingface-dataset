# SZLHOLDINGS/SZL-Paper-Reader-1.7B

## Resumen

SZL-Paper-Reader-1.7B (nombre de visualización Ñawiriq Paper-Reader-1.7B) es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. Se trata de un ajuste fino supervisado (SFT) mediante QLoRA con rsLoRA de rango 8, orientado a tareas de lectura y respuesta sobre artículos académicos. El adaptador se distribuye como un repo PEFT independiente que requiere cargar el modelo base por separado.

El modelo forma parte de la campaña interna "W28T9 resurrection lane" de SZL Holdings, una iniciativa de reconstrucción de artefactos del estate de la organización. El entrenamiento consistió en 120 pasos sobre un conjunto de solo 34 filas (dataset SZLHOLDINGS/papers-sft-v1), con una pérdida final de 1,5558 y un tiempo de ejecución de 102,6 segundos en una NVIDIA RTX A6000. El estado declarado es MEASURED y explícitamente NO DEPLOYED.

La relevancia de este artefacto es limitada: se trata de un adaptador experimental de muy pequeño tamaño de datos, sin benchmarks públicos más allá de una batería interna de 6 pruebas (3 de las cuales falla), sin despliegue declarado y sin métricas comparativas frente a alternativas. Resulta útil como ejemplo de pipeline QLoRA reproducible con receipts auditables, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA; base cargada en 4 bits |
| Parametros totales | 1,7B en el modelo base; el adaptador LoRA es de rango 8 (recuento exacto de parámetros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; max_seq de entrenamiento 1536 |
| Tipos de cuantizacion | base cargada en 4 bits durante entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only del que no se detallan en la card parámetros arquitectónicos adicionales (número de capas, cabezas, dimensión oculta). El ajuste emplea QLoRA con rsLoRA de rango 8 y alpha 16 sobre las proyecciones q/k/v/o y las capas gate/up/down, con semilla 20260721. El modelo base se carga en 4 bits durante el entrenamiento, técnica habitual para reducir el consumo de VRAM en GPUs de gama profesional.

El entrenamiento siguió una programación de 120 pasos con learning rate 1e-4, batch efectivo 2x4 y longitud máxima de secuencia 1536, sobre el dataset SZLHOLDINGS/papers-sft-v1 (train.jsonl, sha256 fec771e22d22d9a9...). El conjunto contiene 34 filas y el entrenamiento completó 24 épocas en 102,6 segundos en una RTX A6000 de 48 GB. No se documenta composición del dataset, número de tokens, ni uso de RLHF/DPO. Los receipts de entrenamiento y evaluación están auditados como VERIFIED en el propio repo.

## Capacidades

- Generación de texto conversacional sobre el modelo base Qwen3-1.7B.
- Lectura y respuesta a preguntas sobre artículos académicos (objetivo declarado del adaptador).
- Respuesta a preguntas formuladas en el dataset de entrenamiento: 3 de 3 pruebas respondibles superadas en la batería interna.
- Rechazo de preguntas no respondibles: no demostrado; las 3 pruebas no respondibles fallaron.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no documentadas.

## Casos de uso

- Prototipado de lectura asistida de papers: el adaptador puede emplearse para experimentar con resumen y respuesta sobre artículos académicos, siempre que se acepte su escasa cobertura de datos (34 filas de entrenamiento) y se valide contra el modelo base.
- Reproducción de pipelines QLoRA: sirve como referencia reproducible de un flujo completo de ajuste con rsLoRA, receipts auditables y dataset versionado por hash, útil para equipos que quieran replicar la metodología.
- Investigación sobre adaptadores de bajo rango: permite estudiar el comportamiento de un adaptador r=8 sobre un modelo de 1,7B en tareas de dominio específico, comparando con el modelo base sin adaptador.
- Evaluación de robustez ante preguntas no respondibles: dado que las 3 pruebas negativas fallan, es un caso de estudio útil para medir y mejorar la calibración de rechazo en adaptadores pequeños.
- Docencia y formación interna: como ejemplo didáctico de entrenamiento SFT con QLoRA, batch pequeño y GPU profesional única, con trazabilidad de métricas.
- Integración en entornos de bajo consumo: al ser un adaptador sobre un modelo de 1,7B, puede desplegarse en GPUs de gama media para pruebas controladas, no para producción sin validación adicional.

## Benchmarks y rendimiento

| Conjunto de pruebas | Resultado | Pérdida | Filas | Tiempo |
|---|---|---|---|---|
| Batería interna del estate (3 respondibles + 3 no respondibles) | 3/6 (a1=PASS, a2=PASS, a3=PASS, u1=FAIL, u2=FAIL, u3=FAIL) | 1,5557704130808512 | 34 | 102,6 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la card; para un modelo de 1,7B en 4 bits se sitúa típicamente entre 1 y 2 GB, pero no se ha medido ni publicado.
- GPU de entrenamiento documentada: NVIDIA RTX A6000 de 48 GB (nodo 0a63cb475677, Massed Compute).
- GPU recomendadas: no especificadas por el autor; el modelo base de 1,7B cabe previsiblemente en GPUs de consumo, pero no hay confirmación oficial.
- Despliegue: no documentado. El repo es un adaptador PEFT que requiere cargar Qwen/Qwen3-1.7B; no se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Paper-Reader-1.7B | 1,7B (base) + adaptador r=8 | no disponible | apache-2.0 | HF, repo PEFT | Adaptador SFT sobre 34 filas; 3/6 en batería interna |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | apache-2.0 | HF | Modelo base sin ajuste; referencia de comparación |
| Alternativas de lectura de papers de 1-2B | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la información proporcionada |

No se dispone de datos de rendimiento comparativos frente a otros adaptadores o modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Dataset de entrenamiento extremadamente pequeño: 34 filas y 24 épocas, con riesgo elevado de sobreajuste y escasa generalización.
- Fallo sistemático en preguntas no respondibles: las 3 pruebas de rechazo fallan, lo que indica baja calibración para abstenerse.
- Sin benchmarks estándar publicados: no hay evidencia de rendimiento frente a MMLU, HumanEval u otros conjuntos reconocidos.
- Estado NO DEPLOYED declarado por el autor: el entrenamiento completado no equivale a aprobación para despliegue.
- Sesgos conocidos: no documentados; al heredar el modelo base Qwen3-1.7B, puede arrastrar los sesgos de este, no evaluados en la card.
- Riesgo de alucinación: no evaluado; la naturaleza del adaptador (lectura de papers) hace especialmente relevante validar las respuestas contra la fuente.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingüe.
- Restricciones de licencia: apache-2.0, permite uso comercial, pero el modelo base Qwen3-1.7B debe verificarse por separado.
- Ausencia de documentación sobre tool calling, agentes o contextos largos: no apto para pipelines que requieran estas capacidades sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Paper-Reader-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/SZLHOLDINGS/papers-sft-v1
- Receipt de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Paper-Reader-1.7B/blob/78f8236eb58922ccdc808b4a5d0e7d0df6de453e/evaluations/estate-battery-6probe.json
- Receipt de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Paper-Reader-1.7B/blob/78f8236eb58922ccdc808b4a5d0e7d0df6de453e/training_receipt.json
- Receipt de entrenamiento (unsloth): https://huggingface.co/SZLHOLDINGS/SZL-Paper-Reader-1.7B/blob/78f8236eb58922ccdc808b4a5d0e7d0df6de453e/training_receipt.unsloth.json
- Organización: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
