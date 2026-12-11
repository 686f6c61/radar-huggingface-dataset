# yusufpapurcu/Bilge-9B-SystemOne

## Resumen

Bilge-9B-SystemOne es un modelo de decisión estructurada construido a partir de BILGEM-AI/Bilge-9B-base, el modelo fundacional bilingüe (turco-inglés) de 9B parámetros desarrollado por TÜBİTAK BİLGEM, basado en la arquitectura Qwen3. El modelo ha sido adaptado mediante LoRA all-linear (r=64, alpha=128) fusionado en los pesos, más una cabeza de decisión específica denominada Joint Schema Head de estilo Clef. El resultado es un modelo que, en lugar de generar texto libre token a token, recibe un estado arbitrario (texto o JSON) y un esquema de preguntas tipadas (`noul`, `choice`, `score`) y devuelve probabilidades calibradas para cada opción permitida en un único forward pass de solo prefill (sin generación de tokens).

La relevancia de este enfoque radica en que elimina la fragilidad del parseo de JSON generado por LLM en pipelines de producción: las decisiones se emiten como distribuciones de probabilidad calibradas, lo que permite umbrales, abstención y enrutamiento determinista. El modelo está pensado para tareas de clasificación, enrutamiento de agentes y toma de decisiones estructuradas en entornos bilingües turco-inglés.

Con 9.031.693.312 parámetros totales, ventana de contexto heredada de la base Qwen3 y licencia comunitaria propia (bilge-community-1.0), el modelo se distribuye en safetensors con un tamaño de repositorio de 18,6 GB. Su pipeline declarado es text-classification y su formato de salida es un objeto estructurado de decisiones con probabilidades por campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM, 36 capas, hidden_size=4096) + Joint Schema Head estilo Clef |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Bilge-9B-base) |
| Tipos de cuantizacion | no disponible (el repo publica safetensors en precision original; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | tr (turco), en (ingles) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | safetensors (model-*.safetensors + index), joint_head.safetensors, calibration.json |

## Arquitectura y entrenamiento

El backbone es BILGEM-AI/Bilge-9B-base, un Qwen3ForCausalLM de 36 capas con hidden_size=4096, adaptado con LoRA all-linear (r=64, alpha=128) y fusionado limpiamente en safetensors fragmentados, sin dependencia de PEFT en tiempo de ejecución. Sobre el backbone se añade una Joint Schema Head de estilo Clef: una cabeza de decisión multicapa con width=1024, dos bloques EvidenceRoutingLayer de cross-attention y cuatro bloques TransformerDecoderLayer de razonamiento conjunto entre campos, 16 cabezas de atención, ffn=4096, y un scorer que combina prior léxico del embedding de salida, similitud coseno y un MLP residual.

El entrenamiento de calibración utiliza reglas de puntuación estrictamente propias (Soft/Label-Smoothed Cross-Entropy, Brier Score y Ordinal Ranked Probability Score) junto con aumento de datos por permutación dinámica del orden de opciones y preguntas. Posteriormente se aplica temperature scaling post-hoc por tipo de pregunta sobre un split de calibración reservado, con temperaturas noul=0.91, choice=1.053 y score=1.026. La innovación clave es el modo de inferencia System One: un único forward pass de solo prefill con output_tokens=0 que produce simultáneamente las probabilidades de todas las opciones de todas las preguntas del esquema.

## Capacidades

- Toma de decisiones estructurada tipada: soporta tres tipos de pregunta (`noul` binaria, `choice` entre criterios con descripción, `score` ordinal con criterios ordenados).
- Salida de probabilidades calibradas por opción, apta para umbrales y abstención.
- Inferencia en un solo forward pass de prefill (output_tokens=0), sin generación autoregresiva ni parseo de JSON.
- Procesamiento de estado de entrada en texto libre o JSON.
- Enrutamiento de agentes y clasificación multi-campo simultánea (varias preguntas en una misma pasada).
- Capacidades bilingües turco-inglés.
- API Python (`systemone()`) y servidor HTTP compatible con el endpoint `/v1/systemone` (FastAPI).
- Compatibilidad declarada con el ecosistema Jev y con text-embeddings-inference / endpoints_compatible.
- No se documentan capacidades de visión, audio, tool calling generativo ni razonamiento multi-paso en texto libre.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo recibe el texto del ticket como `state` y un esquema con preguntas `choice` (departamento: facturación, logística, soporte técnico) y `score` (urgencia), devolviendo probabilidades calibradas que permiten asignar el ticket con umbral de confianza y derivar a revisión humana los casos ambiguos.
- Detección de incidentes en producción: a partir de una alerta o log en JSON, se pregunta `noul` (¿hay un servicio caído?) y `score` (severidad), lo que permite disparar automatizaciones de guardia sin parsear texto generado.
- Clasificación de correos y solicitudes entrantes: uso de preguntas `choice` con criterios descritos para categorizar por tipo de petición y `noul` para flags como "requiere respuesta legal", en una sola pasada por lote.
- Enrutamiento dentro de pipelines de agentes: el modelo actúa como cabecera de decisión que selecciona la siguiente herramienta o rama del flujo a partir del estado de la conversación, sustituyendo al LLM generador en el paso de decisión.
- Procesamiento de facturas y documentos financieros: preguntas `choice` para tipo de documento y `noul` para flags de anomalía, con probabilidades que alimentan reglas de negocio.
- Moderación y triaje de contenido en turco e inglés: preguntas `noul` sobre categorías prohibidas y `score` de gravedad, aprovechando el soporte bilingüe.
- Observabilidad de trazas de agentes: clasificación de trazas en workflows de `agent_trace_observability` para detectar fallos o pasos anómalos, según el benchmark incluido en la model card.

## Benchmarks y rendimiento

Resultados en splits de test estrictamente reservados, según la model card:

| Benchmark (test reservado) | Registros | Preguntas | Accuracy | Macro-F1 | Exact-Case Match | Brier (↓) | ECE (↓) |
|---|---:|---:|---:|---:|---:|---:|---:|
| LocalLLaMA/typed-decisions (4 workflows) | 400 | 2000 | 76,40% | 62,92% | 31,00% | 0,0580 | 0,1373 |
| SargeDev/jev-distill-corpus-v3 (noul/choice/score) | 1050 | 1050 | 70,76% | 55,75% | 70,76% | 0,0893 | 0,1226 |
| ZefanCai/Open-Jev-v1.1 (restricciones JSON) | 600 | 600 | 56,83% | 14,22% | 56,83% | 0,5619 | 0,1581 |
| Turkish System One Suite (NLI, sentimiento/score, tema, workflows) | 1100 | 1925 | 91,22% | 82,50% | 87,36% | 0,1371 | 0,0479 |

Desglose por workflow en LocalLLaMA/typed-decisions:

| Workflow | Registros | Accuracy por pregunta | Macro-F1 | Exact-Case Match | Brier (↓) | ECE (↓) |
|---|---:|---:|---:|---:|---:|---:|
| agent_trace_observability | 100 | 68,40% | 59,53% | 23,00% | 0,0587 | 0,1346 |
| customer_service | 100 | 79,00% | 72,57% | 36,00% | 0,0603 | 0,1415 |
| invoice_processing | 100 | 83,20% | 59,51% | 39,00% | 0,0656 | 0,1112 |
| security_incidents | 100 | 75,00% | 55,35% | 26,00% | 0,0474 | 0,1754 |

La model card menciona además un desglose de SargeDev/jev-distill-corpus-v3 por tipo de pregunta (accuracy, Brier, ECE y KL al profesor), pero los valores numéricos de esa tabla no están completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 18,6 GB en safetensors; el backbone de 9B en bf16 requiere aproximadamente 18 GB solo para pesos, más la Joint Schema Head (width=1024, ffn=4096) y los estados de activación del prefill. En la práctica, se recomienda al menos 24 GB de VRAM para bf16 con margen de contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto moderado; GPUs de 16 GB requerirían cuantización, no publicada en el repo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16, con margen limitado según la longitud del estado de entrada; en RTX 4080/4070 Ti (16 GB) no sin cuantización.
- Opciones de despliegue: transformers (carga vía `load_release_model`), servidor FastAPI incluido (`serve_systemone.py`, endpoint `/v1/systemone`), y compatibilidad declarada con text-embeddings-inference y endpoints_compatible. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; al ser prefill-only sin generación, la latencia escala con la longitud del estado y el número de preguntas del esquema, no con tokens de salida.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparativa numérica fiable. Cualitativamente, Bilge-9B-SystemOne se diferencia de los LLM generativos de tamaño similar (por ejemplo, Qwen3-8B o Llama-3.1-8B) en que no genera texto sino probabilidades calibradas por campo, y de clasificadores BERT/T5 en que soporta esquemas multi-pregunta tipados con calibración explícita (Brier, ECE) y contexto de backbone de 9B.

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-SystemOne | 9,03B | no disponible | Probabilidades calibradas por campo | bilge-community-1.0 | Hugging Face |
| Qwen3-8B (generativo) | ~8B | no disponible en la informacion | Texto libre | Apache 2.0 (segun modelo base Qwen3) | Hugging Face |
| Clasificadores encoder tipo BERT | <1B | corto | Etiqueta unica | variable | Hugging Face |

Los datos de Qwen3-8B y de clasificadores encoder no proceden de la información proporcionada y se incluyen solo como referencia de categoria; no se comparan métricas de rendimiento.

## Limitaciones y advertencias

- El modelo no genera texto libre: cualquier caso de uso que requiera respuestas redactadas, resúmenes o diálogo generativo queda fuera de su diseño.
- Los resultados en Open-Jev-v1.1 muestran un Macro-F1 de 14,22%, lo que indica un rendimiento muy desequilibrado entre clases en ese benchmark; no debe asumirse robustez uniforme entre tareas.
- El Exact-Case Match en typed-decisions es del 31,00%: la coherencia de la decisión completa (todas las preguntas correctas a la vez) es baja, aunque la accuracy por pregunta sea del 76,40%.
- El ECE en varios benchmarks (hasta 0,1754 en security_incidents) indica calibración imperfecta pese al temperature scaling; en producción conviene validar umbrales sobre datos propios.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de un modelo fundacional turco-inglés, pueden heredarse sesgos del corpus de Bilge-9B-base.
- Riesgo de alucinación: reducido en el sentido de que no genera texto, pero las probabilidades pueden ser erróneas o sobreconfiadas en estados fuera de distribución.
- Cobertura lingüística limitada a turco e inglés; no se documenta soporte de castellano ni de otros idiomas.
- Licencia bilge-community-1.0 (license: other): es necesario revisar los términos completos antes de uso comercial; no se detallan en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validación comunitaria independiente de los resultados publicados.
- Requiere cargar código Python del repositorio (`joint_schema_model.py`) para la inferencia, lo que implica confiar en el código del autor; conviene auditar antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusufpapurcu/Bilge-9B-SystemOne
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset de evaluación LocalLLaMA/typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Dataset de evaluación SargeDev/jev-distill-corpus-v3: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Dataset de evaluación ZefanCai/Open-Jev-v1.1: https://huggingface.co/datasets/ZefanCai/Open-Jev-v1.1
