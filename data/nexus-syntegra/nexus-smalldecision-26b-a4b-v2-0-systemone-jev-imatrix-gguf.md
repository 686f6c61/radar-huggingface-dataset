# nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev-IMatrix-GGUF

## Resumen

Nexus SmallDecision 26B A4B v2.0 SystemOne Jev es un modelo de clasificación y toma de decisiones de tipo "System One" desarrollado por nexus-syntegra. No genera texto: lee un estado descrito en lenguaje natural junto con preguntas tipadas sobre ese estado y devuelve, en un único forward pass, una probabilidad para cada respuesta posible. Admite preguntas de sí/no, de elección entre hasta 255 opciones y de puntuación ordenada con hasta 10 niveles.

El modelo está construido sobre Gemma 4 26B-A4B (NVFP4), una arquitectura Mixture-of-Experts de aproximadamente 25,2 mil millones de parámetros totales con unos 4 mil millones activos, a la que se le ha fusionado un adaptador LoRA de fuerza 0.75. Este repositorio concreto contiene cuantizaciones GGUF con calibración IMatrix para ejecución en llama.cpp, e incluye el runtime necesario en la carpeta `nexus_systemone/`.

Su relevancia actual radica en que aborda decisiones de software tipadas (intención, sentimiento, selección de herramienta) sin decodificación autorregresiva: una pasada, sin escritura de texto y con confianza calibrada (ECE de 0,0687 frente a 0,3680 de Gemma base en MMLU-Pro). Está publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Gemma 4 26B-A4B NVFP4 con adaptador LoRA fusionado) |
| Parametros totales | 25.233.910.814 (≈25,2 mil millones) |
| Parametros activos | ≈4 mil millones (A4B) |
| Longitud de contexto | No disponible de forma explícita; la disposición "read twice" cubre solicitudes de hasta 3.000 tokens |
| Tipos de cuantizacion | GGUF con IMatrix; K-quants (p. ej. Q6_K de 22,6 GB), IQ4_XS-dyn de 15,0 GB y variantes `-dyn` que mantienen atención, MLP denso y embeddings a 8 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en weights completos está en el repositorio `nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev` |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts derivado de Gemma 4 26B-A4B (en cuantización NVFP4) al que se le ha incorporado un adaptador LoRA mediante un "uniform soup" de cuatro ejecuciones de ajuste fino. Esas ejecuciones entrenan únicamente en las posiciones de respuesta, de modo que el texto de estado nunca se entrena como lenguaje. El resultado se sirve en la disposición "read twice": el estado y la pregunta se escriben dos veces y la respuesta se lee en un token `<ans>` tras la segunda copia; las solicitudes que superan los 3.000 tokens se escriben una sola vez, con el estado primero.

El entrenamiento empleó 165.747 ítems (contados una vez por ejecución): 165.717 sin vínculo con benchmarks de la tarjeta y 30 descripciones de funciones de BFCL, sin casos de prueba ni respuestas. Fuentes públicas incluidas: MASSIVE y MultiDoGO (intenciones), ABCD (diálogos de atención al cliente), DynaSent (sentimiento), xLAM y Hermes (function calling), documentación de funciones de BFCL y synth-intents-v1 generado por un modelo profesor. El autor declara modo zero-shot estricto con respecto a los benchmarks puntuados, aunque no se dispone de detalles completos sobre número total de tokens de entrenamiento ni metodología de RLHF/DPO.

## Capacidades

- Clasificación zero-shot con salida probabilística en un solo forward pass, sin generar texto.
- Preguntas de sí/no, elección entre hasta 255 opciones y puntuación ordenada de hasta 10 niveles.
- Clasificación de intenciones y análisis de sentimiento.
- Selección de herramientas y function calling (entrenado con datos de xLAM, Hermes y BFCL).
- Respuestas calibradas: la probabilidad devuelta es una guía fiable de la precisión.
- Soporte de conversación multi-turno (tag `conversational`), pensado para lectura de estado textual.
- Modelo en inglés; no se declaran otros idiomas.

## Casos de uso

- Enrutamiento de intenciones en asistentes: el modelo responde con probabilidades para etiquetas prefijadas (por ejemplo, hasta 255 intenciones) sobre el último mensaje, lo que permite umbralizar y delegar en otros sistemas.
- Clasificación de sentimiento en reseñas o tickets: ofrece una distribución sobre niveles (hasta 10) para priorizar colas de atención con un score continuo.
- Function/tool calling en agentes: dado el estado y una lista de herramientas candidatas, devuelve la probabilidad de cada una, facilitando la selección sin generación libre.
- Moderación y filtrado: preguntas binarias ("¿es spam?", "¿contiene PII?") resueltas en una pasada con baja latencia (mediana de 55,6 ms con un cliente en el motor; 24,7 req/s con 16 clientes en una RTX 5090).
- Pipelines de CI/CD para agentes: al ser replicable con kernels batch-invariant, las decisiones son reproducibles independientemente del batch, útil para tests de regresión.
- Enrutamiento de consultas en sistemas RAG: decidir si una pregunta debe responderse con documentos o escalar a otro modelo, usando la probabilidad calibrada como umbral.
- Clasificación en producción con presupuesto limitado: la variante IQ4_XS-dyn de 15,0 GB ocupa dos tercios del Q6_K manteniendo la concordancia con vLLM.

## Benchmarks y rendimiento

| Benchmark | Modelo (SmallDecision) | Gemma base | Diferencia |
|---|---|---|---|
| MMLU-Pro (exactitud) | 60,15 % | 52,51 % | +7,64 pts |
| MMLU-Pro sin offset por posición | 60,15 % | — | +5,81 pts |
| ECE en MMLU-Pro (menor es mejor) | 0,0687 | 0,3680 | Mejora |
| ECE en conjunto propio held-out | 0,0093 | 0,1166 | Mejora |
| nibzard banking77 | — | — | +1,95 pts |
| SST-5 completo | — | — | +1,94 pts |
| nibzard clinc150 | — | — | +1,51 pts |
| IMDB polarity-choice | — | — | +0,55 pts |
| IMDB polarity | — | — | -0,25 pts |

Latencia y rendimiento medidos por el autor en el motor (sin servidor web): mediana de 55,6 ms con 1 cliente y 24,7 req/s con 16 clientes en RTX 5090 usando kernels batch-invariant; con kernels por defecto, 42,5 ms y 32,0 req/s (no reproducibles entre batches). No se publican resultados adicionales de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~15 GB para IQ4_XS-dyn (4 bits con atención/MLP/embeddings a 8 bits) y ~22,6 GB para Q6_K; el repositorio completo ocupa 72,6 GB.
- GPU recomendadas: RTX 5090 (referencia del autor), GPUs con ≥16 GB para IQ4_XS-dyn y ≥24 GB para Q6_K; A100/H100 únicamente si se requiere mayor concurrencia.
- Cabe en GPU consumer: sí, en RTX 4080/4090 (16-24 GB) con IQ4_XS-dyn; en 24 GB también Q6_K.
- Despliegue: llama.cpp mediante los GGUF publicados; el modelo requiere el runtime `nexus_systemone/` incluido en el repositorio. No se indica soporte de vLLM ni TGI en esta información (etiqueta `inference: false` en el modelo base).
- Latencia/throughput: 55,6 ms de mediana y 24,7 req/s con 16 clientes en RTX 5090 (batch-invariant); 42,5 ms y 32,0 req/s con kernels por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexus SmallDecision 26B A4B (este) | 25,2 B totales / ~4 B activos | ≤3.000 tokens en disposición read twice | MMLU-Pro 60,15 %; ECE 0,0687 | Apache-2.0 | GGUF público en Hugging Face |
| Gemma 4 26B-A4B (base) | 25,2 B / ~4 B activos | No disponible | MMLU-Pro 52,51 %; ECE 0,3680 | Apache-2.0 (según el repo) | Pública |
| Jev (System One original) | No disponible | No disponible | No disponible | Apache-2.0 (según repo) | Pública |

No se dispone de más comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el tag de idioma es `en`.
- Salida exclusivamente probabilística: no genera explicaciones ni texto; requiere el runtime `nexus_systemone/` para funcionar como se pretende.
- Ventana efectiva según diseño: la disposición read twice se aplica hasta 3.000 tokens; solicitudes más largas se escriben una vez, con un formato distinto que puede afectar a las probabilidades.
- Riesgo de sesgos: heredados de los datasets de entrenamiento (MASSIVE, MultiDoGO, ABCD, DynaSent, xLAM, Hermes, datos del modelo profesor) y del modelo base Gemma.
- Zero-shot no significa ausencia de datos públicos de dominio; 30 descripciones de funciones BFCL introducen una pequeña fuga en un benchmark de Decision Index.
- Uso comercial permitido por Apache-2.0, pero conviene verificar el cumplimiento de la licencia de Gemma 4 y de cada dataset incluido en el entrenamiento.
- Los kernels por defecto (más rápidos) no son reproducibles entre lotes; para determinismo usar los batch-invariant, con la latencia asociada.
- El ECE en MMLU-Pro (0,0687) es menos favorable que en el conjunto propio (0,0093); la calibración externa no es perfecta.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev-IMatrix-GGUF
- Modelo base: https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev
- Paper referenciado (arxiv:2204.08582): https://arxiv.org/abs/2204.08582
- Paper referenciado (arxiv:2012.15349): https://arxiv.org/abs/2012.15349
- Paper referenciado (arxiv:2406.18518): https://arxiv.org/abs/2406.18518
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
