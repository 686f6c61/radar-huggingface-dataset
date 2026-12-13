# SZLHOLDINGS/SZL-Doctrine-Abstain-1.7B

## Resumen

SZL-Doctrine-Abstain-1.7B es un adaptador LoRA (QLoRA con rsLoRA) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por SZL Holdings dentro de su campaña interna W28T9 "resurrection". No es un modelo completo, sino un adaptador PEFT que debe cargarse junto al modelo base para funcionar. Su propósito declarado es una "doctrina de abstención": el adaptador se entrena para que el modelo se retraiga o rechace responder en lugar de generar contenido cuando no dispone de información fiable.

El adaptador se entrenó sobre el dataset SZLHOLDINGS/abstention-doctrine-sft-v1 (95 filas, 120 pasos, 10 épocas) con un rango r=8 y alpha=16 aplicado a las proyecciones q/k/v/o y gate/up/down, usando una GPU NVIDIA RTX A6000. La model card es muy explícita sobre su estado: MEASURED pero no desplegado, y advierte que la finalización del entrenamiento no equivale a aprobación para despliegue.

Es relevante ahora como ejemplo de adaptadores de bajo coste orientados a robustez conversacional (abstención controlada), un patrón cada vez más demandado para reducir alucinaciones en asistentes. No obstante, el modelo es de nicho, con 98 descargas, 0 likes y sin datos publicados de benchmarks más allá de una batería interna de 6 pruebas que reporta 6/6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA + rsLoRA) sobre transformer Qwen3-1.7B |
| Parametros totales | No disponible (adaptador; el base Qwen3-1.7B tiene 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (max_seq de entrenamiento: 1536) |
| Tipos de cuantizacion | Carga del base en 4-bit durante entrenamiento; cuantizaciones del adaptador no especificadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1.7B parámetros. La técnica empleada es QLoRA: el modelo base se carga en 4 bits y se entrena un adaptador de bajo rango con rsLoRA (rank-stabilized LoRA), con r=8, alpha=16 y seed 20260721, aplicado a las proyecciones de atención q/k/v/o y a las capas feed-forward gate/up/down. El entrenamiento usó 120 pasos con learning rate 1e-4, batch efectivo 2x4, longitud máxima de secuencia 1536 y 10 épocas sobre 95 filas del dataset abstention-doctrine-sft-v1, con una pérdida de entrenamiento final de 1.676 y un tiempo de ejecución de 160 segundos en una RTX A6000.

La innovación declarada no está en la arquitectura sino en el objetivo de entrenamiento: una "doctrina de abstención" supervisada (SFT) para que el modelo aprenda a rechazar o retraerse ante consultas fuera de su ámbito. No se documentan fases de RLHF o DPO, ni composición detallada del dataset más allá del número de filas. La model card incluye recibos de entrenamiento auditables con hashes sha256 y una auditoría que marca como VERIFIED los estados MEASURED y PASS.

## Capacidades

- Generación de texto conversacional sobre el base Qwen3-1.7B.
- Abstención controlada: comportamiento entrenado para retraerse o rechazar respuestas ante incertidumbre o fuera de dominio.
- Herencia de las capacidades del base Qwen3-1.7B (razonamiento básico, código y multilingüismo), aunque el adaptador no las refuerza específicamente.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Asistentes con política de abstención: el adaptador puede integrarse en un chatbot que deba declinar responder cuando la consulta quede fuera del ámbito documentado, reduciendo respuestas inventadas en dominios sensibles (legal, médico, financiero).
- Filtrado previo en pipelines RAG: usar el modelo como capa de verificación que decide si una pregunta está cubierta por la base de conocimiento antes de invocar un modelo mayor, ahorrando coste y latencia.
- Moderación de respuestas en entornos educativos: el modelo puede retraerse ante preguntas ambiguas o potencialmente dañinas, derivando a un humano.
- Prototipado rápido de políticas de rechazo: al ser un adaptador de 1.7B sobre base abierta, permite iterar sobre la doctrina de abstención con coste de entrenamiento mínimo (160 segundos en una A6000).
- Investigación sobre calibración y alucinación: sirve como caso de estudio reproducible de SFT orientado a abstención, con recibos auditables y dataset público vinculado.
- Despliegue en entornos con recursos limitados: al combinar un base de 1.7B con un adaptador pequeño, puede ejecutarse en GPU de consumo para tareas de clasificación de rechazo o triaje conversacional.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Batería interna estate-battery-6probe | 6/6 (PASS) | 6 pruebas, estado MEASURED, GPU RTX A6000 |
| Pérdida de entrenamiento | 1.676 | 120 pasos, 10 épocas, 95 filas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica pública es una batería interna de 6 pruebas sin detalle de contenido ni comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada: el base Qwen3-1.7B en 4 bits ocupa aproximadamente 1-1.5 GB; en fp16 en torno a 3.5 GB; el adaptador añade unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; una RTX 3060, RTX 4060 o superior es suficiente. El entrenamiento se realizó en una RTX A6000 (48 GB), pero no es necesaria para inferencia.
- Cabe en GPU de consumo: sí, en la mayoría de GPU modernas con 6 GB o más.
- Opciones de despliegue: PEFT con transformers (carga del adaptador sobre el base), llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF, vLLM tras fusión, TGI tras fusión.
- Latencia y throughput: no disponibles. El tiempo de entrenamiento (160 s) no es indicativo de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Doctrine-Abstain-1.7B | Adaptador sobre 1.7B | No disponible | Abstención supervisada | Apache 2.0 | Hugging Face (98 descargas) |
| Qwen3-1.7B (base) | 1.7B | No disponible en esta ficha | Modelo generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores de abstención similares | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre adaptadores comparables de abstención en la documentación proporcionada. La comparación natural es con el propio base Qwen3-1.7B, que ofrece capacidades generales sin la política de rechazo entrenada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere cargar Qwen/Qwen3-1.7B y la librería PEFT; no funciona por sí solo.
- Estado declarado como MEASURED pero no desplegado; la propia model card advierte que completar el entrenamiento no es aprobación para producción.
- Dataset de entrenamiento muy pequeño (95 filas, 10 épocas): alto riesgo de sobreajuste y de generalización limitada de la doctrina de abstención.
- Sin datos publicados de benchmarks estándar ni de evaluación de sesgos; no se puede verificar su calidad frente a alternativas.
- Idiomas soportados no declarados; el comportamiento multilingüe no está garantizado.
- Riesgo de abstención excesiva: un modelo entrenado para retraerse puede rechazar consultas legítimas, degradando la experiencia de usuario.
- Riesgo de alucinación heredado del base Qwen3-1.7B, especialmente en dominios no cubiertos por la doctrina.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación independiente desaconseja su uso en producción sin validación propia.
- La model card contiene elementos promocionales (banners, métricas "holo", nombres en quechua) que no aportan información técnica verificable.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Doctrine-Abstain-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/abstention-doctrine-sft-v1
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Doctrine-Abstain-1.7B/blob/d59e065e7c31e7bd2f7a6a119dff0caabdd84317/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Doctrine-Abstain-1.7B/blob/d59e065e7c31e7bd2f7a6a119dff0caabdd84317/training_receipt.json
- Organización: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub de la organización: https://github.com/szl-holdings
