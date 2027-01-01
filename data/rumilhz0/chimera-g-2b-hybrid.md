# Rumilhz0/Chimera-G-2B-Hybrid

## Resumen

Chimera-G-2B-Hybrid es un modelo de reranking listwise de 2B parámetros desarrollado por el usuario Rumilhz0 como parte de la serie Chimera-G, orientada a la evaluación de memoria local y el enrutado de documentos en pipelines RAG de agentes de IA. Se construye como un fine-tune de Qwen/Qwen3.5-2B con un cabezal adicional denominado Chimera-LBNL-v2 (Set-Transformer) sobre una LoRA compacta en BF16, distribuida en un único fichero safetensors de 212 MB. Su función principal es puntuar y reordenar listas de documentos candidatos recuperados por un sistema de memoria de agente, resolviendo el problema de la reordenación de alta precisión en entornos con restricciones de VRAM.

El modelo se publica con licencia Apache 2.0 y soporta inglés y chino. La relevancia actual del modelo reside en que propone una alternativa local, ligera y de código abierto a los rerankers propietarios para pipelines RAG, con un consumo de VRAM declarado de 2,5-3,8 GB en NF4 y ~5,0 GB en BF16, y una latencia mediana de 972 ms por pasada sobre 28 documentos en una RTX 3060 Laptop de 6 GB. El autor reporta resultados en un benchmark ciego con ROC-AUC de 0,9208 en BF16 y 0,9153 en NF4, y PR-AUC de 0,7720.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Set-Transformer con cabezal LBNL-v2 sobre base Qwen/Qwen3.5-2B con adaptador LoRA BF16 |
| Parametros totales | ~2B (modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NF4 (bitsandbytes >= 0.45.0) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (212 MB, LoRA BF16 + cabezal) |

## Arquitectura y entrenamiento

El modelo se apoya en Qwen/Qwen3.5-2B como base y añade una LoRA en BF16 junto con un cabezal específico para reranking denominado Chimera-LBNL-v2, implementado como Set-Transformer sobre el conjunto de documentos candidatos. Esta configuración permite la reordenación listwise, es decir, puntuar los documentos de forma conjunta teniendo en cuenta sus interacciones dentro de la lista, en lugar de evaluar cada documento de forma independiente. En la model card se declara la dependencia de `transformers>=5.0` para cargar el conjunto de pesos.

No se proporcionan detalles sobre el volumen de datos de entrenamiento, la composición del dataset, el proceso de optimización ni si se emplearon técnicas de alineación como RLHF o DPO. El autor indica que solo se distribuyen pesos limpios en safetensors y ficheros de configuración, sin logs de usuarios ni datasets propietarios. Como innovación técnica, la model card menciona el uso de `flash-linear-attention` en Linux como vía para reducir la latencia frente a una implementación pura de PyTorch, y describe el cabezal como un Set-Transformer orientado a la clasificación listwise de documentos.

## Capacidades

- Reranking listwise de listas de documentos candidatos para pipelines RAG.
- Puntuación de relevancia y reordenación de resultados dentro de un conjunto de hasta al menos 28 documentos por pasada (según la medición de latencia reportada).
- Integración con memoria de agente para decidir qué fragmentos recuperados son más relevantes.
- Funcionamiento en modo bilingüe inglés y chino.
- Cuantización NF4 con bitsandbytes para reducir el consumo de VRAM.
- Servidor HTTP local con endpoint `/v1/rerank` (y `/v1/spinal` opcional) a través del paquete `chimera-g`.
- No se declara soporte de generación de texto libre, tool calling, visión ni audio: la tarea declarada en el pipeline es `text-ranking`.

## Casos de uso

- Reordenación de resultados en un RAG de documentación técnica: tras una recuperación vectorial inicial, el modelo puntúa y reordena los candidatos según la consulta del usuario, mejorando el ranking final antes de pasarlos al modelo generador. Es adecuado porque está entrenado específicamente para listwise reranking bilingüe.
- Memoria de agente en asistentes conversacionales: el modelo decide qué recuerdos de la memoria persistente del agente son más relevantes para la consulta actual, reduciendo la contaminación del contexto con fragmentos irrelevantes.
- Pipeline de atención al cliente sobre base de conocimiento: se usa como segunda etapa de recuperación para seleccionar las respuestas y artículos procedentes de una búsqueda híbrida (BM25 + densa), priorizando los más pertinentes antes de generar la respuesta.
- Enrutado de consultas y documentos en agentes multi-herramienta: el modelo puntúa los documentos candidatos que describen herramientas o fuentes disponibles y permite al orquestador seleccionar las más adecuadas para cada paso.
- Sistemas de búsqueda híbrida en producción: integración en un endpoint HTTP con `/v1/rerank` para reordenar resultados de un motor de búsqueda y devolver los K mejores con puntuaciones de relevancia.
- Filtrado de candidatos en pipelines de extracción de evidencia: dado un conjunto de fragmentos recuperados de artículos o informes, reordena y descarta los de baja puntuación para reducir el coste de un modelo generador posterior.
- Despliegue en entornos con GPUs de 6-12 GB: al consumir 2,5-3,8 GB en NF4, cabe en portátiles y estaciones de trabajo con GPU de gama media, lo que permite reranking local sin dependencia de APIs externas.

## Benchmarks y rendimiento

Se reportan resultados de un benchmark ciego propio, no de benchmarks estándar públicos:

| Metrica | BF16 | NF4 |
|---|---|---|
| Blind ROC-AUC (1P) | 0,9208 | 0,9153 |
| PR-AUC | 0,7720 | no disponible |
| Hard-split @Rec80% FP | 106 | 117 |
| Latencia p50 (28 docs, RTX 3060 Laptop 6 GB, PyTorch puro) | no disponible | 972 ms |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 2,5-3,8 GB en cuantización NF4; ~5,0 GB en BF16.
- GPU recomendadas: el autor clasifica el modelo en el Tier 3 (8-12 GB) de su matriz de hardware, destinado a inferencia de una sola pasada de alta precisión. Se ha validado en una RTX 3060 Laptop con 6 GB en cuantización NF4.
- Cabe en GPU de consumo: sí, en GPUs con al menos 6 GB de VRAM en NF4; en BF16 se requiere aproximadamente 5 GB, lo que incluye tarjetas de 8 GB como la RTX 3060 Ti o la RTX 4060.
- Opciones de despliegue: servidor incluido en el paquete `chimera-g` (`python -m chimera_g.server --model Rumilhz0/Chimera-G-2B-Hybrid --quant nf4 --port 18474`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 972 ms de mediana (p50) para 28 documentos en Windows con PyTorch puro; el autor indica que puede reducirse en Linux con `flash-linear-attention`.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chimera-G-2B-Hybrid | ~2B (base Qwen3.5-2B) | no disponible | Reranking listwise | Apache 2.0 | Hugging Face + servidor chimera-g |
| Qwen/Qwen3.5-2B | ~2B | no disponible | Generación de texto (modelo base) | Apache 2.0 | Hugging Face |
| Otros rerankers de la serie Chimera-G | no disponible en la información | no disponible | Reranking listwise | Apache 2.0 | GitHub rumilhz/chimera-g |

No se dispone de datos comparativos con otros rerankers de la misma categoría (por ejemplo, modelos tipo cross-encoder o rerankers de terceros) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para tareas de ranking y reordenación; no debe utilizarse para generación de texto libre ni como modelo conversacional.
- Solo se declaran idiomas zh y en; el comportamiento en castellano o en otros idiomas no está verificado y previsiblemente degradará la calidad de la reordenación.
- Los resultados del benchmark son un benchmark ciego propio del autor, no benchmarks públicos reproducibles por terceros; no se publican los detalles del conjunto de evaluación.
- La dependencia de `transformers>=5.0` puede suponer problemas de compatibilidad con entornos actuales si no se actualiza el stack.
- El modelo se distribuye como LoRA + cabezal sobre Qwen/Qwen3.5-2B, lo que obliga a cargar la base completa; no es un modelo autónomo de un solo fichero.
- Al ser un derivado no oficial de Qwen/Qwen3.5-2B, el autor advierte de que no está afiliado ni respaldado por Qwen Team (Alibaba Cloud).
- No se documentan sesgos conocidos, aunque al entrenarse sobre datos no descritos y en dos idiomas, el rendimiento puede variar según el dominio y la distribución de los documentos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los ficheros LICENSE y NOTICE del repositorio.
- El número de descargas y likes es 0 en el momento de la ficha, lo que indica que el modelo acaba de publicarse y carece de validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Rumilhz0/Chimera-G-2B-Hybrid
- Repositorio Chimera-G: https://github.com/rumilhz/chimera-g
- Repositorio Chimera Memory: https://github.com/rumilhz/chimera-memory
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
