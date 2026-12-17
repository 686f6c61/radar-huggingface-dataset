# schukka271/f2llm-v2-0.6b-ft

## Resumen

`schukka271/f2llm-v2-0.6b-ft` es un modelo de embeddings denso de 596 millones de parámetros, derivado de `codefuse-ai/F2LLM-v2-0.6B` (basado a su vez en la arquitectura Qwen3), y ajustado mediante fine-tuning para una tarea de recuperación muy específica: dado el resumen de una solicitud 510(k) de la FDA (nombre del dispositivo, indicaciones de uso y descripción), recuperar y ordenar solicitudes 510(k) anteriores que podrían citarse como *predicate devices*.

El modelo se publica como parte del proyecto final del curso COMS 4705, *Retrieving 510(k) Predicate Devices with Fine-Tuned Text Embeddings*, desarrollado por Julianna Lamm, Saumil Harsha Chukka y Keyvan Azami Gharehtapeh. Es relevante porque demuestra cómo un embedder generalista de 0,6B puede especializarse con datos regulatorios públicos (resúmenes 510(k) aprobados entre 2010 y 2023) para resolver un problema de búsqueda semántica real en el ámbito del cumplimiento regulatorio sanitario, con un pipeline de entrenamiento reproducible y código abierto.

El modelo usa la librería `sentence-transformers`, se distribuye en formato safetensors con licencia Apache 2.0 y está orientado a inglés. La longitud de contexto de entrenamiento es de 1.024 tokens, con pooling sobre el último token.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) adaptado como embedder denso |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (longitud de entrenamiento) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento; el repo ocupa 2,4 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | sentence-transformers |
| Pipeline | feature-extraction |
| Modelo base | codefuse-ai/F2LLM-v2-0.6B |
| Pooling | último token (last-token pooling) |

## Arquitectura y entrenamiento

El modelo parte de `codefuse-ai/F2LLM-v2-0.6B`, un embedder denso construido sobre Qwen3 (decoder transformer) con 596 millones de parámetros. Sobre esa base se aplicó un fine-tuning supervisado con pérdida InfoNCE (temperatura 0,05), combinando negativos en lote (*in-batch negatives*) y un negativo duro por par generado con TF-IDF. Se aplicó *false-negative masking* para evitar penalizar pares que podrían ser positivos legítimos, y se usó GradCache para permitir lotes efectivos grandes con memoria limitada.

Los datos de entrenamiento son pares (sujeto, predicate citado) extraídos de resúmenes públicos 510(k) aprobados entre 2010 y 2023. La selección de modelo se hizo sobre datos de 2024 (dev) y la evaluación final sobre 2025-26 (test). El entrenamiento se ejecutó durante 2 épocas (se conservó la época 2), con lotes de 64 y secuencias de 1.024 tokens. Las consultas incorporan una instrucción de tarea definida en `design.json`, y el procedimiento exacto de carga y codificación está en `fdasearch/emb_designs/embed.py` del repositorio del proyecto.

## Capacidades

- Generación de embeddings densos para búsqueda semántica y recuperación (*retrieval*) de documentos.
- Recuperación y ordenación de *predicate devices* 510(k) a partir de resúmenes regulatorios.
- Codificación de texto en inglés con pooling sobre el último token.
- Integración con `sentence-transformers` y con Text Embeddings Inference (tag `text-embeddings-inference`, `endpoints_compatible`).
- Soporte de instrucciones de tarea en la consulta (definidas en `design.json`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito: es un modelo exclusivamente de embeddings.

## Casos de uso

- Recuperación de predicate devices para solicitudes 510(k): dado el resumen de un nuevo dispositivo, el modelo codifica la consulta y recupera los resúmenes 510(k) anteriores más similares, que el equipo regulatorio puede revisar como posibles predicados citables.
- Búsqueda semántica en bases de datos regulatorias: indexar resúmenes 510(k) históricos y ofrecer búsqueda por similitud vectorial sobre descripciones de dispositivos e indicaciones de uso.
- Priorización de revisión regulatoria: ordenar candidatos a predicate por relevancia para reducir el número de resúmenes que un especialista debe leer manualmente.
- Deduplicación y agrupación de dispositivos: agrupar solicitudes 510(k) con descripciones equivalentes o muy próximas para análisis de mercado o auditoría.
- Análisis de evolución tecnológica: recuperar dispositivos similares a lo largo del tiempo (2010-2023) para estudiar cómo evolucionan las indicaciones de uso de una categoría.
- Sistemas de recomendación documental interna: integrar el embedder en un pipeline RAG o de búsqueda documental dentro de una empresa de dispositivos médicos para localizar precedentes regulatorios.
- Evaluación comparativa de pipelines de recuperación: servir como componente de referencia en experimentos de *retrieval* con negativos duros y *false-negative masking*.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados están en las Tablas 1-2 del informe del proyecto (`docs/paper/final/report.pdf` del repositorio), pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB en precisión de entrenamiento (tamaño del repo); alrededor de 1,2 GB en fp16 y menos de 1 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100.
- Cabe en GPU de consumo: sí, en tarjetas consumer con 4 GB o más de VRAM.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI, compatible con endpoints), y despliegue estándar con PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización |
|---|---|---|---|---|
| schukka271/f2llm-v2-0.6b-ft | 596 M | 1.024 tokens | Apache 2.0 | Recuperación de predicate devices FDA 510(k) |
| codefuse-ai/F2LLM-v2-0.6B | 596 M | no disponible | Apache 2.0 | Embedder generalista (modelo base) |
| Qwen3-Embedding-0.6B | ~600 M | no disponible | no disponible | Embedder generalista multilingüe |

La comparativa se limita al modelo base y a embedders de tamaño similar; no se dispone de resultados de benchmarks que permitan comparar rendimiento numérico entre ellos.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés: no se garantiza un rendimiento adecuado en otros idiomas.
- Dominio muy restringido: el fine-tuning está orientado a resúmenes 510(k) de dispositivos médicos; su uso fuera de ese dominio no está validado.
- Longitud de contexto de 1.024 tokens: los resúmenes más largos pueden requerir truncado o fragmentación.
- Riesgo de alucinación no aplica directamente (es un modelo de embeddings, no generativo), pero sí existe riesgo de recuperar predicados poco relevantes si la consulta se aleja de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base.
- Modelo de proyecto académico con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni mantenimiento continuado.
- La reproducibilidad depende de `design.json` y `train_config.json` del repositorio; sin ellos, la codificación de consultas puede diferir de la usada en los experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schukka271/f2llm-v2-0.6b-ft
- Modelo base: https://huggingface.co/codefuse-ai/F2LLM-v2-0.6B
- Repositorio del proyecto: https://github.com/schukka28/predicate-data-pipeline
- Informe del proyecto: `docs/paper/final/report.pdf` (dentro del repositorio)
