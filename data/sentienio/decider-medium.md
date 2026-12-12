# SentienIO/decider-medium

## Resumen

Decider Medium es un modelo de clasificación de texto en inglés desarrollado por SentienIO, diseñado específicamente para la verificación de hechos y la detección de alucinaciones. Se trata de un cross-encoder que recibe un par formado por un pasaje de evidencia y una afirmación, y devuelve una puntuación de tres vías: la evidencia apoya la afirmación (entailment), la contradice (contradiction) o no la responde (neutral). Su función principal es comprobar respuestas generadas por IA contra documentos recuperados, validar resúmenes o detectar promesas excesivas en respuestas de atención al cliente.

El modelo se construye a partir de un checkpoint NLI derivado de `tasksource/ModernBERT-base-nli`, una arquitectura ModernBERT de tipo encoder con 149,6 millones de parámetros totales. Está afinado sobre 114.455 pares de evidencia y afirmación con objetivos suaves de tres clases, y emplea un umbral de corte calibrado (0,3919) para la decisión binaria de "apoyado o no apoyado". Su ventana de contexto es de 512 tokens, incluyendo tokens especiales.

Es relevante ahora porque ofrece una alternativa ligera y desplegable en CPU (598 MB en FP32, 22,31 ms de mediana por par en un Intel Core i9-14900F) para tareas de verificación factual en pipelines RAG, donde la detección de alucinaciones es un requisito de producción. Su licencia Apache 2.0 y su compatibilidad con text-embeddings-inference facilitan la integración en infraestructuras existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), cross-encoder de clasificación de secuencias |
| Parametros totales | 149.607.171 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (incluye tokens especiales) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, FP32 en descarga) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Decider Medium es un cross-encoder basado en ModernBERT, un transformer encoder con atención bidireccional que procesa conjuntamente el par evidencia-afirmación. El modelo parte de un checkpoint NLI de proyecto derivado de `tasksource/ModernBERT-base-nli` y se afina para la tarea de clasificación de tres vías (entailment, contradiction, neutral). La cabeza de clasificación produce logits que, tras softmax, se interpretan como probabilidades de soporte, contradicción o falta de respuesta.

El entrenamiento utilizó 114.455 pares de evidencia y afirmación con objetivos suaves de tres clases. Cada época completa añadió 49.052 muestras extraídas de un pool de 42.660 ejemplos de replay. El checkpoint se seleccionó en la época 3,5 (paso 35.770) sobre datos de desarrollo del proyecto. Los umbrales de soporte se calibraron para maximizar la precisión balanceada usando 6.031 ejemplos de validación y 3.270 ejemplos difíciles de desarrollo, y se congelaron antes de las ejecuciones públicas completas. La truncación se aplica primero a la evidencia y, si la afirmación sola impide que el par quepa, se usa truncación longest-first, lo que puede provocar pérdida de evidencia tardía.

## Capacidades

- Clasificación de tres vías para verificación factual: determina si un pasaje apoya, contradice o no responde a una afirmación.
- Detección de alucinaciones: compara respuestas generadas por IA contra documentos recuperados para identificar afirmaciones no sustentadas.
- Validación de resúmenes: comprueba si las afirmaciones de un resumen están respaldadas por el texto fuente.
- Verificación de políticas y respuestas de atención al cliente: detecta promesas que exceden lo permitido por una política documentada.
- Puntuación de soporte calibrada: devuelve una probabilidad de soporte que se compara con un umbral global (0,3919) para una decisión binaria.
- Procesamiento en CPU: optimizado para inferencia sin GPU, con latencia de decenas de milisegundos por par.
- Integración con pipelines RAG: compatible con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificación de respuestas RAG: en un pipeline de generación aumentada por recuperación, Decider Medium recibe el documento recuperado y la afirmación generada por el LLM, y puntúa si la evidencia respalda la respuesta. Su ventana de 512 tokens permite comprobar pasajes de longitud moderada con una latencia de 22 ms en CPU, adecuada para filtrado en tiempo real.
- Detección de alucinaciones en producción: se integra como capa de validación tras un modelo generativo para marcar respuestas no sustentadas antes de mostrarlas al usuario. El umbral calibrado (0,3919) permite ajustar el equilibrio entre falsos positivos y falsos negativos según la tolerancia al riesgo.
- Validación automática de resúmenes: dado un documento y un resumen generado, se descompone el resumen en afirmaciones atómicas y se verifica cada una contra el texto fuente, marcando las que no estén respaldadas.
- Control de calidad en atención al cliente: se comprueba que las respuestas de agentes o chatbots no prometan condiciones que la política de la empresa no contempla, comparando cada afirmación con el documento de política.
- Moderación de contenido factual: en foros o plataformas colaborativas, se verifica que las afirmaciones de los usuarios estén respaldadas por las fuentes citadas o por documentación de referencia.
- Auditoría de bases de conocimiento: se contrastan pares de afirmaciones y documentos internos para detectar inconsistencias o afirmaciones huérfanas de evidencia antes de publicar una base de conocimiento.
- Filtrado en pipelines de anotación: se usa como preetiquetador para triage de pares evidencia-afirmación, priorizando los casos ambiguos para revisión humana y reduciendo el coste de anotación.

## Benchmarks y rendimiento

| Modelo (umbral 0,5) | HoVer accuracy | RAGTruth hallucination F1 | SciTail accuracy |
|---|---:|---:|---:|
| Decider Small | 57,98% | 53,39% | 78,60% |
| Decider Medium | 73,15% | 48,25% | 85,28% |
| Jev 1.14 | 76,75% | 75,12% | no disponible |
| Kev 4B r10 | 59,68% | 67,52% | no disponible |
| Laya | 55,75% | 48,82% | no disponible |

Las puntuaciones de Jev, Kev y Laya provienen del leaderboard fijado (Decision Index). Los guiones indican resultados de split completo no disponibles. HoVer y RAGTruth son dos componentes públicos del Decision Index; el índice completo requiere evaluaciones privadas. Las métricas de Decider Medium se obtuvieron con pesos congelados en BF16 sobre GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; 598 MB en FP32 en CPU. En GPU, el modelo cabe holgadamente en cualquier tarjeta con al menos 1 GB de VRAM en FP32 o BF16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) para inferencia por lotes; el modelo es lo suficientemente pequeño como para no necesitar GPU dedicada.
- Cabe en GPU consumer: sí, en todas las GPU consumer con más de 1 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: transformers (con torch>=2.6,<3 y transformers>=5.24.1,<6 en Python 3.11+), text-embeddings-inference, endpoints compatibles.
- Latencia y throughput: mediana de 22,31 ms por par corto (25 tokens) en CPU Intel Core i9-14900F con cuatro hilos, en mediciones en caliente con pesos v0.2. El throughput escala linealmente con el número de hilos y por lotes en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HoVer accuracy | RAGTruth F1 | SciTail accuracy | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| Decider Medium | 149,6 M | 512 | 73,15% | 48,25% | 85,28% | Apache 2.0 | Hugging Face |
| Decider Small | no disponible | 256 | 57,98% | 53,39% | 78,60% | Apache 2.0 | Hugging Face |
| Jev 1.14 | no disponible | no disponible | 76,75% | 75,12% | no disponible | no disponible | Leaderboard Decision Index |
| Kev 4B r10 | no disponible (4B según nombre) | no disponible | 59,68% | 67,52% | no disponible | no disponible | Leaderboard Decision Index |
| Laya | no disponible | no disponible | 55,75% | 48,82% | no disponible | no disponible | Leaderboard Decision Index |

Decider Medium supera a Decider Small en HoVer y SciTail, pero queda por debajo en RAGTruth F1. Frente a Jev 1.14, Decider Medium es inferior en ambas métricas públicas, aunque Jev no reporta SciTail. Frente a Kev 4B r10 y Laya, Decider Medium obtiene mejor accuracy en HoVer y mejor F1 en RAGTruth que Laya, pero peor F1 en RAGTruth que Kev. Los datos de parámetros, contexto y licencia de los modelos del leaderboard no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni evaluado para otros idiomas.
- La ventana de contexto es de 512 tokens incluyendo tokens especiales; la truncación se aplica primero a la evidencia, por lo que evidencia tardía puede perderse y afectar a la verificación.
- El umbral de soporte (0,3919) está calibrado para precisión balanceada sobre datos de desarrollo del proyecto; puede requerir reajuste para dominios específicos.
- Riesgo de alucinación del propio clasificador: al ser un modelo discriminativo, puede producir falsos positivos o falsos negativos en afirmaciones ambiguas o con evidencia parcial.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al entrenarse sobre datos NLI, puede heredar sesgos de esos corpus.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos de los modelos base (`tasksource/ModernBERT-base-nli` y `cross-encoder/nli-MiniLM2-L6-H768`) por si imponen condiciones adicionales.
- En producción, se recomienda combinar la puntuación del modelo con reglas de negocio y revisión humana en casos de baja confianza.
- El modelo solo ve el texto proporcionado; no tiene acceso a fuentes externas ni capacidad de recuperación.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/SentienIO/decider-medium)
- [Decider Small](https://huggingface.co/SentienIO/decider-small)
- [Modelo base: tasksource/ModernBERT-base-nli](https://huggingface.co/tasksource/ModernBERT-base-nli)
- [Base de Decider Small: cross-encoder/nli-MiniLM2-L6-H768](https://huggingface.co/cross-encoder/nli-MiniLM2-L6-H768)
- [Notebook público (descarga)](https://huggingface.co/SentienIO/decider-medium/resolve/v0.3/decider.ipynb?download=true)
- [Repositorio GitHub de ejemplos](https://github.com/sentien-io/decider/blob/main/examples/decider.ipynb)
- [Leaderboard Decision Index (snapshot)](https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/ef514b2341041e31d20ac0515271d5b3582b3022/data/index.json)
- [Scorer Decision Index](https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d)
