# vInfer-ai/vInfer-Decision-9B

## Resumen

vInfer-Decision-9B es un modelo de decisión estructurada desarrollado por vInfer-ai. A diferencia de un modelo generativo convencional, no produce texto libre: recibe un estado (texto o JSON) junto con una o varias preguntas en lenguaje natural y devuelve, en un único forward pass, una distribución de probabilidad calibrada sobre cada opción de respuesta. Está construido sobre el backbone Qwen3.5, una arquitectura híbrida que combina Gated DeltaNet con atención clásica, y cuenta con 9.075.566.285 parámetros.

El modelo resuelve el problema de tomar decisiones discretas y auditables (clasificación, enrutado, validación de extracciones, políticas) donde se necesitan probabilidades en lugar de generación de texto. Al no decodificar tokens, el coste de una decisión equivale a un solo prefill y su latencia depende únicamente de la longitud de la entrada, lo que lo hace adecuado para pipelines de alto volumen.

Es relevante ahora porque ofrece una interfaz tipada de decisión (preguntas sí/no, elección múltiple de hasta 52 opciones y puntuaciones de 0 a 9) con calibración explícita, publicada bajo licencia Apache 2.0 y con soporte para varios idiomas de entrada, principalmente inglés y vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (Gated DeltaNet + atención) con cabeza de decisión (schema head) |
| Parametros totales | 9.075.566.285 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (existe una variante NVFP4 para el modelo hermano Guard-9B; para este modelo no se documenta) |
| Idiomas soportados | inglés (en), vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5, una arquitectura híbrida que intercala capas de Gated DeltaNet (atención lineal con estado recurrente) con capas de atención estándar. Sobre ese backbone se añade una cabeza de decisión (schema head) que lee los estados ocultos correspondientes a cada pregunta y a cada opción, y puntúa conjuntamente todas las opciones de una misma pregunta. Esto permite responder varias preguntas sobre un mismo estado en un solo forward pass, sin generación autorregresiva.

La cabeza de decisión deriva de Cloudflare Clef (Apache 2.0) y el backbone de Qwen3.5 (Apache 2.0). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card sí enfatiza un objetivo de calibración de probabilidades (evaluado mediante Brier score), lo que sugiere un entrenamiento orientado a la calibración, pero no se especifican los detalles del procedimiento.

## Capacidades

- Decisión estructurada con salida de probabilidades calibradas por opción, sin generación de texto.
- Preguntas de tipo sí/no (etiquetadas como `noul` en la model card), devueltas como opciones `true` / `false`.
- Elección múltiple de hasta 52 opciones, devueltas como letras `A`, `B`, … en el orden proporcionado.
- Puntuación en escala de 0 a 9 (tipo `score`).
- Respuesta a varias preguntas sobre un mismo estado en una sola pasada (`decide_batch` para múltiples estados con múltiples preguntas).
- Entrada en texto plano o JSON, lo que permite alimentar registros estructurados directamente.
- Capacidades multilingües limitadas a inglés y vietnamita.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito; no es un modelo generativo.

## Casos de uso

- Clasificación de siniestros y reclamaciones: dado un texto de parte de siniestro, el modelo devuelve la distribución sobre las decisiones de cobertura aplicables (por ejemplo, `deny_repeated_seepage` con 0,81), lo que permite umbralizar y derivar a revisión humana los casos con baja confianza.
- Enrutado de tickets y solicitudes: con una pregunta de elección múltiple sobre el departamento o cola destino, se obtiene una probabilidad por cola en un solo prefill, adecuado para alto volumen y latencia acotada.
- Validación de extracciones: comprobar si un campo extraído por un pipeline de parsing es coherente con el documento fuente mediante preguntas sí/no, usando la probabilidad como señal de aceptación o revisión.
- Moderación y políticas internas (no de seguridad): aplicar reglas de negocio o de cumplimiento sobre textos o JSON, con probabilidad calibrada para fijar umbrales auditables.
- Triaje de atención al cliente: puntuar la urgencia o el sentimiento en escala 0–9 sobre el mensaje entrante y priorizar la cola en función de la puntuación.
- Decisión sobre datos estructurados: al aceptar JSON como estado, puede evaluar registros de formularios o eventos y emitir decisiones de negocio (aprobación, revisión, rechazo) con probabilidades por opción.
- Procesamiento por lotes de documentos en vietnamita e inglés: `decide_batch` permite procesar muchos estados con varias preguntas cada uno en una sola llamada.

## Benchmarks y rendimiento

Resultados medidos de extremo a extremo a través del repositorio (`AutoModel`, `decide_batch`, BF16) sobre JevBench-mini v0.1.0, un benchmark general de decisión (no de seguridad):

| Métrica | Valor |
|---|---|
| Puntuación JevBench-mini (↑) | 81,3 |
| Precisión en preguntas con etiqueta dorada (↑) | 90,8% (1.938 preguntas) |
| Brier score (↓) | 0,118 |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (el repositorio ocupa 18,4 GB), más overhead de activaciones y contexto; en la práctica se recomienda al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; para GPUs con menos memoria sería necesaria cuantización, cuyos formatos no se documentan para este modelo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con margen ajustado; en GPUs de 16 GB requeriría cuantización no documentada.
- Opciones de despliegue: `transformers` (versión con soporte de Qwen3.5, probada con 5.21) con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card indica que una decisión cuesta un único prefill y que la latencia depende solo de la longitud de entrada; no se proporcionan cifras concretas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. A continuación se comparan características estructurales con alternativas de la misma familia y categoría, marcando como no disponible lo que no se conoce.

| Modelo | Parámetros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vInfer-Decision-9B | ~9B | no disponible | Probabilidades por opción (decisión estructurada) | Apache 2.0 | Hugging Face |
| vInfer-Guard-9B | ~9B (no confirmado) | no disponible | Guardrail de seguridad (EN/VI) | Apache 2.0 | Hugging Face |
| vInfer-Guard-9B-NVFP4 | ~9B (no confirmado) | no disponible | Guardrail cuantizado NVFP4 para Blackwell | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos de decisión comparables de otros desarrolladores en la documentación consultada.

## Limitaciones y advertencias

- No está entrenado para seguridad: no debe usarse como guardrail; para ello el autor remite a vInfer-Guard-9B.
- Las probabilidades son tan buenas como la pregunta formulada; se recomienda una pregunta clara por campo y validar el umbral sobre datos propios antes de confiar en él.
- Límites estructurales: elección múltiple hasta 52 opciones y puntuaciones de 0 a 9.
- Idiomas soportados limitados a inglés y vietnamita; el rendimiento en castellano no está documentado.
- Riesgo de sesgo y de calibración deficiente fuera de la distribución de entrenamiento; no se documentan evaluaciones de sesgo.
- No genera texto, por lo que no sirve para tareas de resumen, redacción o razonamiento abierto.
- Requiere `trust_remote_code=True` y una versión de Transformers con soporte de Qwen3.5, lo que añade dependencia de código remoto en producción.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución correspondiente a Qwen3.5 y Cloudflare Clef.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vInfer-ai/vInfer-Decision-9B
- Modelo hermano de seguridad: https://huggingface.co/vInfer-ai/vInfer-Guard-9B
- Variante cuantizada NVFP4 del guard: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-NVFP4
- Dataset de evaluación JevBench: https://huggingface.co/datasets/JevBench/jevbench
