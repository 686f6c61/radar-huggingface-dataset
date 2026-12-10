# repne/scry-0.8b-omni

## Resumen

Scry-0.8B-Omni es un checkpoint de la etapa 3 (Stage-3) del trabajo *Scry: Zero-Decode Prefill Control for Multi-Hop Retrieval*, desarrollado por el usuario repne. Se trata de un modelo derivado de Qwen/Qwen3.5-0.8B, afinado para tareas de recuperación de información (retrieval), reordenación de resultados (reranking) y respuesta a preguntas multi-salto (multi-hop QA) en el contexto de pipelines RAG. Su propuesta técnica central es el control del prefill sin decodificación (zero-decode prefill control), un enfoque que busca extraer señal de recuperación directamente de los estados internos del modelo antes de generar tokens.

El modelo se publica como checkpoint de investigación pre-registrado, con hashes SHA-256 de sus artefactos principales (backbone, cabezas de recuperación y calibración de identificadores), lo que sugiere un interés en la reproducibilidad del experimento. El repositorio ocupa 1,5 GB y se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors.

Por su tamaño (0,8B parámetros) y su enfoque específico en recuperación, está pensado como componente ligero dentro de sistemas RAG y de búsqueda semántica, no como un modelo de propósito general. La información pública disponible es escasa: la model card es mínima y no incluye datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-0.8B (detalles no disponibles) |
| Parametros totales | 0,8B (según el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone) y scry_heads.pt (cabezas en PyTorch) |

## Arquitectura y entrenamiento

El modelo parte del backbone de Qwen/Qwen3.5-0.8B, un transformer de 0,8B parámetros, al que se añaden cabezas específicas de recuperación (scry_heads.pt) y un fichero de calibración de identificadores (id_calibration.json). La innovación declarada es el "zero-decode prefill control": en lugar de generar texto para puntuar documentos, el sistema aprovecha los estados de prefill del modelo para producir señales de recuperación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El checkpoint corresponde a la etapa 3 del pipeline experimental descrito en el paper asociado, y se publica con hashes SHA-256 de cada artefacto para garantizar la integridad y reproducibilidad del experimento. No hay datos públicos sobre la estrategia de entrenamiento de las cabezas ni sobre el proceso de calibración.

## Capacidades

- Recuperación de información (retrieval): puntuación de relevancia de documentos o pasajes.
- Reordenación (reranking): reordenación de candidatos recuperados en pipelines RAG.
- Respuesta a preguntas multi-salto (multi-hop QA): combinación de evidencia de varias fuentes.
- Integración en sistemas RAG: pensado como componente de recuperación dentro de arquitecturas de generación aumentada.
- Control de prefill sin decodificación: extracción de señal de los estados internos del modelo antes de generar tokens.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Reordenación en pipelines RAG: el modelo puede puntuar y reordenar los documentos recuperados por un buscador vectorial antes de pasarlos al generador, mejorando la precisión del contexto final.
- Búsqueda semántica de documentación técnica: uso de las cabezas de recuperación para puntuar fragmentos de documentación y seleccionar los más relevantes para una consulta de desarrollo.
- Preguntas multi-salto sobre bases documentales: combinación de evidencia de varios documentos para responder consultas que requieren encadenar información de fuentes distintas.
- Filtrado de candidatos en motores de búsqueda internos: uso como reranker ligero (0,8B) en entornos con recursos limitados donde un cross-encoder grande sería demasiado costoso.
- Evaluación de relevancia en datasets de QA: componente para anotar o puntuar pares pregunta-documento en procesos de curación de datos.
- Prototipado de investigación en recuperación: al ser un checkpoint pre-registrado con hashes verificables, sirve para reproducir experimentos del paper Scry en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 0,8B en FP16 se estiman en torno a 1,6-2 GB de pesos, más overhead de activaciones y de las cabezas de recuperación.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer (RTX 3060, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible; al publicarse en safetensors con cabezas en PyTorch, el despliegue requeriría el código del repositorio scry-paper más que frameworks estándar como vLLM u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (rerankers/retrievers de 0,8B derivados de Qwen3.5) con datos públicos de rendimiento.

## Limitaciones y advertencias

- Model card mínima: no se documentan datos de entrenamiento, idiomas, contexto ni evaluación, lo que dificulta validar su calidad.
- Checkpoint de investigación: es un Stage-3 pre-registrado de un paper, no un modelo listo para producción; requiere el código asociado para funcionar.
- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-0.8B, podría heredar sesgos del modelo base, pero no hay documentación al respecto.
- Riesgo de alucinación: no evaluado; en tareas de recuperación el riesgo se traslada a falsos positivos en la puntuación de relevancia.
- Limitaciones de contexto e idioma: no documentadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni de validación externa.
- Fecha de creación futura (2026-12-10): conviene verificar la autenticidad y vigencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/repne/scry-0.8b-omni
- Código y paper: https://github.com/repne/scry-paper
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
