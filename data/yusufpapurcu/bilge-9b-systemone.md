# yusufpapurcu/Bilge-9B-SystemOne

## Resumen

Bilge-9B-SystemOne es un modelo de clasificación de texto y toma de decisiones tipadas ("typed decisions") desarrollado por el usuario yusufpapurcu, afinado a partir del modelo base BILGEM-AI/Bilge-9B-base (arquitectura Qwen3, 9.031.693.312 parámetros). Su propósito no es la generación libre de texto, sino emitir decisiones estructuradas y clasificaciones con probabilidades calibradas, lo que lo orienta a enrutamiento de agentes y pipelines de decisión en producción.

El modelo es bilingüe turco-inglés (etiquetas `tr`, `en`), se distribuye en formato safetensors bajo licencia `bilge-community-1.0` y con acceso restringido (gated) en Hugging Face, lo que exige aceptar las condiciones de uso antes de la descarga. El repositorio ocupa 18,6 GB y el modelo declara compatibilidad con Text Embeddings Inference y con endpoints, además de etiquetas relacionadas con CLEF y JEV y con salida estructurada.

Su relevancia actual radica en el nicho de modelos de decisión: en lugar de competir en generación generalista, propone una interfaz tipada con probabilidades calibradas para que sistemas multiagente y clasificadores de producción puedan consumir decisiones verificables y medibles. La información pública disponible es escasa (2 descargas, 1 like en el momento de la consulta), por lo que muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer, según tag `qwen3`); detalles internos no disponibles |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | turco (`tr`) e inglés (`en`) |
| Licencia | `bilge-community-1.0` (acceso restringido, gated) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 del checkpoint base BILGEM-AI/Bilge-9B-base, con 9.031.693.312 parámetros totales. La model card no detalla la configuración interna (número de capas, dimensiones, cabezas de atención, tipo de atención o mecanismos adicionales), por lo que esos datos se consideran no disponibles.

El ajuste se orienta a clasificación de texto y emisión de decisiones tipadas con probabilidades calibradas, según las etiquetas del repositorio (`systemone`, `decision-model`, `typed-decisions`, `calibrated-probabilities`, `structured-output`, `classification`, `agent-routing`). No se han publicado en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Clasificación de texto y emisión de decisiones estructuradas ("typed decisions") con probabilidades calibradas.
- Salida estructurada orientada a consumo programático, apta para pipelines que requieren decisiones verificables.
- Enrutamiento de agentes (`agent-routing`): selección de herramienta, ruta o acción dentro de un sistema multiagente.
- Capacidad bilingüe turco-inglés.
- Integración con el ecosistema transformers y compatibilidad declarada con Text Embeddings Inference y endpoints.
- Generación de texto libre: el pipeline declarado es `text-classification`; no se documentan capacidades de generación abierta, razonamiento extendido, código, matemáticas, visión, audio ni tool calling clásico.
- No se documenta modo de razonamiento ("thinking mode") ni etiquetas think.

## Casos de uso

- Enrutamiento de peticiones en sistemas multiagente: el modelo clasifica la intención del usuario y devuelve una decisión tipada con probabilidad calibrada, lo que permite derivar la petición al agente o herramienta adecuada con umbrales de confianza configurables.
- Moderación y triaje de contenido en turco e inglés: al emitir probabilidades calibradas, se puede fijar un umbral de aceptación/revisión y auditar las decisiones en producción.
- Clasificación de tickets de soporte: asignación automática de categoría y prioridad en atención al cliente bilingüe (turco/inglés), con la probabilidad asociada para escalar los casos inciertos a un humano.
- Control de calidad en pipelines de datos: filtrado y etiquetado de registros antes de entrenar otros modelos, aprovechando la salida estructurada para registrar la decisión y su confianza.
- Decisión en flujos de negocio (aprobar/rechazar/escalar): el modelo actúa como clasificador de decisión con probabilidades calibradas, integrable vía API en servicios de backend.
- Evaluación y benchmarking de calibración: al declarar probabilidades calibradas, sirve como componente de referencia para medir fiabilidad de decisiones en sistemas de IA, por ejemplo en marcos tipo CLEF/JEV mencionados en las etiquetas.
- Puerta de entrada (gate) en cadenas RAG o de generación: decidir si una consulta debe responderse, recuperarse o rechazarse antes de invocar un modelo generativo más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (16 bits): aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; el repositorio ocupa 18,6 GB.
- En cuantización de 8 bits: del orden de 9-10 GB de VRAM; en 4 bits: del orden de 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas para precisión completa: A100 40/80 GB, H100, L40S o similares de centro de datos.
- GPU de consumo: cabe en RTX 4090 (24 GB) en 16 bits con margen ajustado; en RTX 3090 (24 GB) de forma similar; en GPUs de 8-12 GB requeriría cuantización, no distribuida oficialmente.
- Opciones de despliegue: transformers (librería declarada), Text Embeddings Inference (compatibilidad declarada) y endpoints de Hugging Face; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-SystemOne | 9,03 B | no disponible | Clasificación / decisiones tipadas | bilge-community-1.0 (gated) | Hugging Face, acceso restringido |
| BILGEM-AI/Bilge-9B-base | no disponible | no disponible | Modelo base (generación) | no disponible | Hugging Face |
| Qwen3 (modelos de ~8-9 B de la familia) | ~8-9 B | no disponible en esta ficha | Generación generalista | según variante | Hugging Face |

La comparación con alternativas de la misma categoría (clasificadores de decisión de ~9 B) no está disponible en la información proporcionada. El único comparable directo documentado es el modelo base BILGEM-AI/Bilge-9B-base, del que este checkpoint es un afinado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado principalmente en turco e inglés, el comportamiento fuera de esos idiomas no está garantizado.
- Riesgo de alucinación: el pipeline es de clasificación, pero al estar construido sobre un modelo base generativo de 9 B, las salidas estructuradas deben validarse contra un esquema antes de usarse en producción.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada; solo se declaran turco e inglés.
- Licencia: `bilge-community-1.0` con acceso restringido (gated); es imprescindible revisar las condiciones antes de cualquier uso comercial, que pueden estar sujetas a restricciones.
- Caveats de producción: el modelo tiene un historial de uso muy bajo (2 descargas, 1 like), sin benchmarks públicos ni documentación de calibración verificable; se recomienda evaluar la calibración real de las probabilidades sobre datos propios antes de confiar en los umbrales.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo sin conversión propia.

## Enlaces

- Hugging Face: https://huggingface.co/yusufpapurcu/Bilge-9B-SystemOne
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
