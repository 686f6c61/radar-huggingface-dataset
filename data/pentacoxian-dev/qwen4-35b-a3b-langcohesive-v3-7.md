# pentacoxian-dev/Qwen4-35B-A3B-LangCohesive-v3.7

## Resumen

Qwen4-35B-A3B-LangCohesive-v3.7 es una variante del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario pentacoxian-dev. No se trata de un fine-tuning convencional: el autor aplica ediciones de pesos en forma cerrada (closed-form) y de bajo rango sobre 24 de los 975 tensores del modelo base, sin descenso de gradiente, sin LoRA y sin datasets de entrenamiento. El objetivo declarado es reforzar la cohesión multilingüe en conversaciones agénticas de varios turnos, un escenario donde el modelo base tiende a filtrar inglés en respuestas en japonés o a mezclar caracteres chinos en texto japonés.

La arquitectura subyacente es un transformer híbrido con atención dispersa y capas recurrentes Gated DeltaNet, con 40 capas organizadas en bloques de 3 capas DeltaNet más 1 capa de Qwen Sparse Attention, todas seguidas de capas MoE. El modelo declara 35B parámetros totales y 3B activos, aunque el recuento real de safetensors asciende a 56.823.261.843 parámetros, diferencia explicable por la tabla de embeddings n-gram PLE de 20B y la cabeza MTP de 2B que el autor contabiliza aparte. El contexto nativo es de 1.048.576 tokens y la licencia es Apache 2.0.

La relevancia de esta ficha es doble: por un lado documenta una técnica poco habitual de edición directa de pesos orientada a control lingüístico; por otro, sirve como caso de estudio de un modelo derivado con cero descargas y cero likes en el momento de la consulta, lo que obliga a tratar sus métricas autoinformadas con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: 40 capas, 10 bloques de (3 x Gated DeltaNet -> MoE + 1 x Qwen Sparse Attention -> MoE) |
| Parametros totales | 56.823.261.843 (recuento safetensors); el autor declara 35B totales + 20B PLE + 2B MTP |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | BF16 en este repo; GGUF Q4_K_M-Pro en el repo complementario |
| Idiomas soportados | en, ja, zh, ko, fr, de, es, pt, ru, ar, vi, id |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, ~106 GiB) |

## Arquitectura y entrenamiento

El modelo base combina capas recurrentes lineales Gated DeltaNet con capas de Qwen Sparse Attention en una proporción de 3 a 1, intercalando capas MoE con enrutamiento disperso. Incluye además un codificador de visión, una tabla de embeddings n-gram Per-Layer Embedding (PLE) de 20B en la capa 2 y una cabeza Multi-Token Prediction (MTP) de 2B. Esta combinación híbrida busca reducir el coste de atención en contextos muy largos manteniendo capacidad de recuperación precisa.

El proceso de creación no es entrenamiento. El autor aplica ediciones lineales de bajo rango sobre 24 tensores: la cabeza de salida lm_head (ΔFrob del 8,12 %), cinco proyecciones o_proj de atención en las capas 19, 23, 27, 31 y 35, y dieciocho puertas de enrutadores MoE en las capas 8 a 13, 15, 17, 22, 23, 29 y 33 a 39, todas con ΔFrob inferior al 1 %. Los 951 tensores restantes, incluidos el codificador de visión, la tabla PLE, los estados recurrentes DeltaNet, las FFN de expertos y la cabeza MTP, son bit a bit idénticos al modelo base. Las ediciones persiguen cinco objetivos: un subespacio de indicadores de idioma de rango 13 robusto a multi-turno, la supresión de 1.842 compuestos chinos de kanji compartido, una separación ortogonal entre chino tradicional y simplificado segura para japonés, un rompe-bucles activado solo dentro de las etiquetas think y una ganancia léxica de nivel 1. El autor informa de una divergencia KL de validación de 0,09873 y un ΔNLL de +0,02131 sobre 13 idiomas.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text, con codificador de visión intacto respecto al base.
- Modo thinking con etiquetas think, configurable mediante reasoning_effort.
- Cohesión lingüística reforzada en conversaciones multi-turno: el autor reporta una puntuación C_ind en japonés tras trazas think en inglés de 0,905 frente a 0,690 del base.
- Mitigación de mezcla de scripts: supresión de compuestos mandarines en texto japonés y separación entre chino tradicional y simplificado.
- Rompe-bucles específico para razonamiento: escape de rango 1 dentro de las etiquetas think con guarda posterior para evitar reinicios.
- Soporte multilingüe en 12 idiomas: inglés, japonés, chino, coreano, francés, alemán, español, portugués, ruso, árabe, vietnamita e indonesio.
- Conversaciones agénticas multi-turno con prompts cortos de seguimiento tras contextos largos en inglés.
- No se documenta en la información disponible soporte explícito de tool calling ni function calling más allá de lo heredado del modelo base.

## Casos de uso

- Asistentes conversacionales multilingües de largo recorrido: el modelo mantiene el idioma de respuesta tras miles de tokens de sistema en inglés y prompts cortos de seguimiento, gracias a los indicadores de idioma de rango 13 editados en la cabeza de salida.
- Atención al cliente en japonés con backend en inglés: útil cuando el system prompt, las definiciones de herramientas y las trazas de razonamiento están en inglés pero el usuario final escribe en japonés, escenario donde el base filtraba inglés (en_leak de 0,011 en la variante editada).
- Procesamiento de documentos escaneados con visión: al conservar el codificador de visión bit a bit, puede usarse para extracción de información de imágenes y PDF renderizados dentro de un pipeline image-text-to-text.
- Razonamiento largo con contexto masivo: los 1.048.576 tokens de contexto permiten analizar repositorios completos, expedientes o transcripciones extensas en una sola pasada.
- Generación de código dentro de conversaciones agénticas: el autor reporta que los bloques de código quedan protegidos (code_abs de 0,064) frente a las ediciones lingüísticas, lo que permite mantener pipelines de generación y revisión de código.
- Despliegue en hardware de consumo mediante el GGUF complementario Q4_K_M-Pro: el autor verifica conversaciones de 5 turnos con 262K de contexto en una RTX 5090.
- Investigación sobre edición de pesos: sirve como referencia reproducible para estudiar control lingüístico sin entrenamiento, dado que 29 de 33 shards son idénticos al base.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas internas autoinformadas por el autor, no comparables con benchmarks estándar como MMLU o HumanEval.

| Metrica | v3.1-v3.4 | v3.6 | v3.7 (esta version) |
|---|---|---|---|
| ΔFrob de lm_head frente al base | 29,87 % | 7,76 % | 8,12 % |
| KL de validacion 13 idiomas / ΔNLL | 0,16088 / +0,04539 | 0,08773 / +0,01404 | 0,09873 / +0,02131 |
| C_ind en japones multi-turno tras think en ingles | 0,690 (min 0,176) | 0,690 | 0,905 (en_leak 0,011) |
| Cobertura de compuestos chinos JIS-L1 | 146 | 146 | 1.842 |
| Code-switching estricto (zh_nonjis / zh_disc / foreign) | 0 / 0 / 1 | 0 / 0 / 0 | 0 / 0 / 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para BF16: el repo ocupa 113,7 GB, por lo que la inferencia en BF16 requiere al menos 2 GPU de 80 GB (A100, H100) o una H200 de 141 GB.
- VRAM para GGUF Q4_K_M-Pro: aproximadamente 20-24 GB, viable en una RTX 4090 (24 GB) o RTX 5090 (32 GB); el autor verifica esta última con 262K de contexto.
- GPU recomendadas: H100 o A100 80 GB para BF16; RTX 4090, RTX 5090 o L40S para cuantización de 4 bits.
- Cabe en GPU de consumo únicamente en cuantización de 4 bits; en BF16 no.
- Opciones de despliegue: transformers para BF16, llama.cpp u Ollama para el GGUF complementario; no se documenta compatibilidad con vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor menciona verificación en Gaudi2 HPU con atención eager y en RTX 5090, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-LangCohesive-v3.7 | 35B totales / 3B activos (+20B PLE, +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face |
| Variantes GGUF del mismo autor (Q4_K_M-Pro) | Igual, cuantizado | 1.048.576 | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento comparables frente a otros modelos de la misma categoría, por lo que la comparativa se limita al modelo base y a la release cuantizada del propio autor.

## Limitaciones y advertencias

- Métricas autoinformadas: todos los resultados proceden del autor, sin verificación independiente ni benchmarks estándar.
- Cero adopción: el modelo registra 0 descargas y 0 likes, lo que impide validar su comportamiento en producción por terceros.
- Las ediciones de pesos son quirúrgicas pero no auditadas externamente; los efectos sobre tareas distintas de la cohesión lingüística no están medidos.
- Riesgo de alucinación heredado del modelo base, no cuantificado en la información disponible.
- El rompe-bucles está diseñado para el modo thinking con los parámetros por defecto de Qwen4 (temperature 1.0, top_p 0.95, top_k 20); otros ajustes de muestreo pueden alterar su comportamiento.
- El soporte de tool calling y function calling no se documenta explícitamente en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El recuento de parámetros declarado (35B) no coincide con el de safetensors (56,8B), lo que puede confundir en el dimensionado de infraestructura.
- El contexto de 1.048.576 tokens es el nativo del base; no se documenta si las ediciones degradan la recuperación en contextos extremos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pentacoxian-dev/Qwen4-35B-A3B-LangCohesive-v3.7
- Release GGUF complementaria: https://huggingface.co/pentacoxian-dev/Qwen4-35B-A3B-LangCohesive-v3.7-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
