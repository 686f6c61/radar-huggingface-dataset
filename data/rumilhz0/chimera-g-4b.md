# Rumilhz0/Chimera-G-4B

## Resumen

Chimera-G-4B es un modelo de reranking listwise de 4B parámetros derivado de Qwen/Qwen3-Reranker-4B, desarrollado por el usuario Rumilhz0 como parte de la serie Chimera-G. Está diseñado específicamente como juez de memoria y modelo de enrutamiento para pipelines de RAG y memoria de agentes (Chimera Memory), con soporte nativo para reranking listwise en entornos locales.

Se distribuye bajo licencia Apache 2.0 en formato compacto: un QLoRA BF16 con la cabeza `Chimera-LBNL-v2` (Set-Transformer) y el `lm_head` eliminado, lo que reduce el peso a 364 MB en safetensors. Su huella de VRAM es de ~8,5 GB en BF16 y 2,00 GB en NF4 con `--embed-on-cpu`, lo que permite ejecutarlo en GPU consumer de 6 GB. El modelo declara un ROC-AUC a ciegas de 0,9252 y NDCG@4 de 0,9090, orientado a seleccionar y ordenar documentos recuperados antes de pasarlos a un LLM generador.

Su relevancia radica en que cubre una pieza habitualmente infravalorada de los pipelines RAG (el reranker de memoria de agente) con un modelo pequeño, local, con licencia permisiva y con métricas publicadas de recuperación dura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-Reranker-4B) + cabeza `Chimera-LBNL-v2` Set-Transformer; fine-tuning QLoRA |
| Parametros totales | 4B (según el modelo base Qwen3-Reranker-4B; el repo pesa 0,4 GB por el `lm_head` eliminado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y NF4 (bitsandbytes >= 0.45.0) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (QLoRA BF16 compacto, 364 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Reranker-4B de Alibaba Cloud y se ha ajustado mediante QLoRA, sustituyendo la salida original por una cabeza `Chimera-LBNL-v2` basada en Set-Transformer para puntuación listwise de conjuntos de documentos. El `lm_head` original se ha eliminado para reducir el tamaño del checkpoint a 364 MB en safetensors.

Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información publicada. El autor indica que solo se distribuyen pesos limpios y archivos de configuración, sin logs privados ni datasets propietarios. La afinación está orientada a la tarea de reranking listwise y a la evaluación de memoria de agente, no a generación abierta.

## Capacidades

- Reranking listwise de un conjunto de documentos candidatos devueltos por un retriever.
- Puntuación de relevancia orientada a memoria de agentes (agent-memory).
- Integración como servidor local con endpoints `/v1/rerank` y `/v1/spinal`.
- Soporte de cuantización NF4 con opción `--embed-on-cpu` para liberar VRAM.
- Multilingüe limitado a chino e inglés.
- Enrutamiento/juicio de memoria dentro de pipelines RAG.
- No es un modelo generador: no produce texto libre ni razonamiento abierto.

## Casos de uso

- **Reranking en pipelines RAG corporativos**: el modelo se sitúa entre el retriever (vectorial o BM25) y el LLM generador para reordenar los N documentos candidatos con puntuación listwise, mejorando la precisión del contexto entregado.
- **Memoria de agentes conversacionales**: en un agente que acumula recuerdos a largo plazo, Chimera-G-4B puntúa qué fragmentos de memoria son relevantes para el turno actual antes de inyectarlos en el prompt, reduciendo ruido y coste de tokens.
- **Enrutamiento de herramientas y contexto**: el tag `agent-memory` y el endpoint `/v1/spinal` sugieren uso como juez para decidir qué memoria o documento entra en cada paso de un agente multi-paso.
- **Búsqueda semántica sobre documentación técnica en inglés y chino**: al soportar ambos idiomas, puede reordenar resultados en bases de conocimiento bilingües sin depender de APIs en la nube.
- **Despliegue local en estaciones de trabajo**: con 2,00 GB en NF4 y `--embed-on-cpu`, cabe en GPUs de 6 GB como una RTX 3060 Laptop, permitiendo RAG completamente offline.
- **Evaluación offline de retrievers**: uso del modelo como juez para calcular NDCG@k y métricas de precisión sobre conjuntos de evaluación propios antes de desplegar un pipeline.
- **Filtrado previo a generación con LLM grande**: como etapa de bajo coste que descarta documentos irrelevantes, reduciendo el número de llamadas a un modelo generador más caro.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Blind ROC-AUC | 0,9252 |
| Blind ROC-AUC (1P) | 0,9215 |
| NDCG@4 | 0,9090 |
| Hard-split @Rec80% FP | 104 |
| Peak F1 | 0,7040 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible. Las métricas anteriores son las reportadas por el autor en su model card.

## Requisitos de hardware

- VRAM estimada: ~8,5 GB en BF16; 2,00 GB en NF4 con `--embed-on-cpu`.
- GPU recomendadas: estaciones de trabajo con 16 GB o más (tier 4 según el autor); funcional en GPUs de 6 GB con cuantización NF4.
- Cabe en GPU consumer: sí, en RTX 3060 Laptop 6 GB con NF4 y en GPUs de 8–12 GB con BF16 o NF4 según margen.
- Opciones de despliegue: servidor propio `chimera-g` (Python, `pip install -e .`) con endpoints `/v1/rerank` y `/v1/spinal`; cuantización NF4 vía `bitsandbytes >= 0.45.0`. No se documenta soporte de vLLM, llama.cpp ni Ollama.
- Latencia: `<500 ms` en GPUs de 16 GB o más; `3,24 s` en RTX 3060 Laptop 6 GB con NF4.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo | Disponibilidad |
|---|---|---|---|---|---|
| Chimera-G-4B | 4B | no disponible | Apache 2.0 | Reranker listwise (QLoRA) | Hugging Face (Rumilhz0) |
| Qwen/Qwen3-Reranker-4B | 4B | no disponible | Apache 2.0 | Reranker base | Hugging Face (Qwen) |
| bge-reranker-v2-m3 (referencia BAAI) | ~568M | no disponible | MIT | Reranker cross-encoder | Hugging Face (BAAI) |

Chimera-G-4B es un derivado afinado de Qwen3-Reranker-4B con una cabeza listwise específica y métricas publicadas de recuperación dura. Frente a rerankers de menor tamaño como bge-reranker-v2-m3, ofrece mayor capacidad de parámetros pero también mayor huella de VRAM (2 GB en NF4 frente a menos de 1 GB típico en un modelo de ~500M). No hay comparativa oficial de rendimiento frente a estos modelos en la información disponible.

## Limitaciones y advertencias

- Solo cubre chino e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Es un modelo de ranking, no un generador: no debe usarse para producir respuestas finales.
- La longitud máxima de contexto no está documentada, lo que dificulta planificar entradas con documentos largos.
- Las métricas reportadas (ROC-AUC 0,9252, NDCG@4 0,9090) provienen del propio autor y no se han validado de forma independiente.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: es un modelo recién publicado, sin ecosistema comunitario ni validación externa.
- El autor declara que no está afiliado ni respaldado por Qwen Team / Alibaba Cloud.
- El despliegue depende del servidor `chimera-g` del autor; no hay integración documentada con ecosistemas estándar como vLLM, TGI o llama.cpp.
- Riesgo de alucinación relevante en la puntuación cuando los documentos son ambiguos o fuera de dominio, al no disponer de métricas de calibración publicadas.
- Licencia Apache 2.0 permite uso comercial, pero los términos del modelo base Qwen3-Reranker-4B (también Apache 2.0) deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumilhz0/Chimera-G-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Repositorio Chimera-G: https://github.com/rumilhz/chimera-g
- Repositorio Chimera Memory: https://github.com/rumilhz/chimera-memory
