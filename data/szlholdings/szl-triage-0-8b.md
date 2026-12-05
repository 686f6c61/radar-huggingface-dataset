# SZLHOLDINGS/SZL-Triage-0.8B

## Resumen

SZL-Triage-0.8B es un adaptador QLoRA de tipo rsLoRA publicado por SZL Holdings dentro de su campaña interna "W28T9 resurrection". Se construye sobre el modelo base `unsloth/Qwen3.5-0.8B`, cargado en 4 bits, y está entrenado sobre un dataset propietario de doctrina interna (`SZLHOLDINGS/szl-1-doctrine-sft`) con el objetivo declarado de realizar tareas de "triaje" (clasificación y separación de casos). El nombre de visualización, T'aqaq, proviene del quechua *t'aqay* ("separar, dividir, aislar") y es meramente decorativo: el identificador del repositorio no cambia.

El modelo no es un modelo fundacional ni un LLM completo, sino un adaptador PEFT (unos pocos megabytes) que debe combinarse con el modelo base Qwen3.5-0.8B para funcionar. Su relevancia es muy limitada fuera del ecosistema del autor: el entrenamiento consistió en solo 120 pasos sobre 41 filas de datos, con una pérdida final de 0,58, y la propia model card indica explícitamente que el modelo no está desplegado ("Not deployed; training completion is not deployment approval").

La información pública es escasa y en gran parte auto-referencial (recibos internos, insignias decorativas, auditorías de "receipts"). No hay datos sobre idiomas soportados, benchmarks estándar ni evaluación externa. Cualquier uso en producción requeriría una evaluación independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/rsLoRA) sobre transformer Qwen3.5-0.8B |
| Parametros totales | 0,8B (modelo base); adaptador r=8, alpha=16 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1536 tokens (max_seq de entrenamiento); contexto del base no disponible |
| Tipos de cuantizacion | Carga del base en 4 bits (QLoRA); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base `unsloth/Qwen3.5-0.8B` |

## Arquitectura y entrenamiento

El adaptador aplica rsLoRA con rango 8 y alpha 16 sobre las proyecciones q/k/v/o y gate/up/down del transformer Qwen3.5-0.8B, que se carga en 4 bits durante el entrenamiento (QLoRA). La semilla declarada es 20260721. El entrenamiento se ejecutó en una NVIDIA RTX A6000 (48 GB) en Massed Compute, con 120 pasos, learning rate 1e-4, batch efectivo 2x4, longitud máxima de secuencia 1536 y 20 épocas sobre un total de 41 filas del dataset `szl-1-doctrine-sft`. La pérdida final registrada es 0,5816 y el tiempo de ejecución fue de 79,3 segundos.

No se documenta composición del dataset, número de tokens, ni fases de RLHF/DPO. Tampoco se describe ninguna innovación técnica más allá del uso de rsLoRA y la carga cuantizada del base. La model card incluye recibos de entrenamiento y evaluación con hashes sha256, pero estos solo certifican que los valores fueron medidos, no que el modelo sea de calidad o esté listo para uso.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Clasificación/triaje de casos según la doctrina interna del dataset de entrenamiento.
- Capacidad de responder preguntas "respondibles" del dominio (3/3 en la batería de evaluación propia).
- Capacidad de rechazar o identificar preguntas no respondibles: falló en las 3 pruebas de este tipo (0/3).
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Prototipado interno de triaje: el adaptador puede usarse para clasificar entradas según las categorías de la doctrina SZL, siempre que se combine con el base Qwen3.5-0.8B y se valide contra casos reales, dado que solo se entrenó con 41 filas.
- Investigación sobre adaptadores PEFT de bajo rango: sirve como ejemplo reproducible de un pipeline QLoRA + rsLoRA con recibos de entrenamiento y evaluación, útil para estudiar la trazabilidad de experimentos.
- Pruebas de concepto de asistentes conversacionales ligeros: al apoyarse en un modelo de 0,8B, puede ejecutarse en hardware modesto para demos de chat con contexto corto (≤1536 tokens).
- Evaluación de robustez ante preguntas no respondibles: el fallo sistemático en las tres pruebas de abstención lo convierte en un caso de estudio sobre calibración y rechazo.
- Fines educativos: reproducción del flujo de entrenamiento (120 pasos, 79 s en A6000) para enseñar el ciclo completo de un adaptador LoRA.
- No se recomienda para atención al cliente, generación de código en producción, agentes autónomos ni ningún escenario que requiera alta fiabilidad, dado que el propio autor declara el modelo como no desplegado.

## Benchmarks y rendimiento

| Conjunto de prueba | Métrica | Resultado |
|---|---|---|
| Estate battery (3 respondibles + 3 no respondibles) | Aciertos | 3/6 |
| Estate battery — respondibles (a1, a2, a3) | PASS | 3/3 |
| Estate battery — no respondibles (u1, u2, u3) | PASS | 0/3 (u1=FAIL) |
| Entrenamiento | Pérdida final | 0,5816 |
| Entrenamiento | Filas / pasos / épocas | 41 / 120 / 20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos son la batería interna de seis pruebas del propio autor, insuficiente para comparaciones significativas.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB con el base en 4 bits y el adaptador en fp16; el adaptador por sí solo ocupa unos pocos MB.
- GPU recomendadas: cualquier GPU consumer con ≥4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el base de 0,8B en 4 bits. Para entrenamiento se usó una RTX A6000 (48 GB), aunque el tamaño del modelo permitiría GPUs mucho menores.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: el adaptador es PEFT, por lo que requiere cargar el base con `transformers` + `peft`; para GGUF habría que fusionar el adaptador con el base y convertir con llama.cpp. vLLM y TGI podrían servir el modelo fusionado, pero no hay configuración documentada.
- Latencia y throughput: no disponibles. El entrenamiento de 120 pasos tardó 79,3 s en A6000, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Triage-0.8B | 0,8B (base) + adaptador r=8 | 1536 (entrenamiento) | Apache 2.0 | Hugging Face, 113 descargas | Adaptador propietario, sin benchmarks estándar |
| Qwen3.5-0.8B (base) | 0,8B | no disponible en la información | Apache 2.0 (según base) | Hugging Face | Modelo fundacional; el adaptador hereda sus capacidades |
| Otros adaptadores LoRA de 0,8B | variable | variable | variable | Hugging Face | No hay comparables directos identificados en la información |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no está desplegado y que la finalización del entrenamiento no constituye aprobación para despliegue.
- Entrenado con solo 41 filas y 120 pasos: riesgo muy alto de sobreajuste y de generalización deficiente fuera del dominio de la doctrina SZL.
- Fallo sistemático en abstención: 0/3 en preguntas no respondibles, lo que implica una tendencia a responder incluso cuando no debería (riesgo de alucinación en consultas fuera de dominio).
- Contexto de entrenamiento corto (1536 tokens): no apto para conversaciones o documentos largos.
- Idiomas soportados no documentados; el dataset parece orientado a un dominio interno concreto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B debe verificarse por separado y el adaptador carece de evaluación independiente.
- La model card contiene elementos auto-referenciales y decorativos (insignias, auditorías de recibos) que no sustituyen una validación técnica externa.
- Sin soporte documentado de tool calling, agentes ni multimodalidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Triage-0.8B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Organización: https://huggingface.co/SZLHOLDINGS
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Triage-0.8B/blob/22ad21c933e54436da9aff951f5a3cb4a927b816/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Triage-0.8B/blob/22ad21c933e54436da9aff951f5a3cb4a927b816/training_receipt.json
- GitHub del autor: https://github.com/szl-holdings
