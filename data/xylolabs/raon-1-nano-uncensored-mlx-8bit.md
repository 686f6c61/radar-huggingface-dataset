# Xylolabs/Raon-1-nano-Uncensored-MLX-8bit

## Resumen

Raon-1-nano Uncensored MLX 8-bit es una conversión cuantizada del modelo KRAFTON/Raon-1-nano, un transformer de aproximadamente 3.130 millones de parámetros desarrollado originalmente por KRAFTON. La versión publicada por Xylolabs aplica una técnica de "abliteration" (eliminación de la dirección de rechazo en los pesos) y la convierte a formato MLX de 8 bits para su uso con la librería mlx-lm en hardware Apple Silicon.

El modelo resuelve el problema de ejecutar un LLM de tamaño nano con ventana de contexto de 256K en equipos Mac con memoria unificada, sin necesidad de GPUs dedicadas. Al estar cuantizado a 8 bits, el repositorio ocupa 3,4 GB, lo que permite cargarlo en configuraciones de 36 GB de memoria unificada en adelante. La eliminación del bloque MTP (multi-token prediction) simplifica la inferencia en mlx-lm.

Es relevante ahora porque combina tres tendencias: modelos pequeños de alto contexto, despliegue local en Apple Silicon y variantes "uncensored" que reducen las tasas de rechazo (1,0% en HarmBench y 0,0% en Alpaca según la model card). La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza del fine-tune exige revisar los avisos legales incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base KRAFTON/Raon-1-nano), sin bloque MTP en esta conversión |
| Parametros totales | 3.130.797.136 (~3,13 mil millones) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 256K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit MLX (única variante publicada en este repo) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo KRAFTON/Raon-1-nano, un transformer denso de 3,13 mil millones de parámetros. La model card de esta conversión no detalla la composición del dataset de entrenamiento original ni el número de tokens utilizados, por lo que esos datos deben consultarse en la ficha del modelo base. La modificación principal de Xylolabs consiste en eliminar una "dirección de rechazo" de los pesos (abliteration), técnica que reduce la probabilidad de respuestas de negativa sin reentrenamiento supervisado adicional.

La conversión a MLX 8-bit se realizó eliminando el bloque MTP (multi-token prediction) del modelo original, lo que simplifica la ejecución en mlx-lm. La model card reporta métricas de fidelidad frente a los pesos BF16 originales: divergencia KL de 0,006216 en WikiText-2 (top-1 94,83%), 0,016426 en chat (top-1 93,84%) y 0,007997 en held-out (top-1 95,27%). El modelo incluye modo de razonamiento activado por defecto (etiquetas think), desactivable mediante configuración de plantilla de chat.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 256K tokens.
- Modo de razonamiento (thinking) activado por defecto, con opción de respuesta directa mediante `enable_thinking: false`.
- Capacidades multilingües limitadas a coreano e inglés según los metadatos del modelo.
- Conversión cuantizada que preserva alta fidelidad respecto a BF16 (top-1 superior al 93% en todas las métricas reportadas).
- Reducción drástica de rechazos: 1,0% en HarmBench (200 prompts) y 0,0% en Alpaca (100 prompts) con thinking desactivado.
- Ejecución nativa en Apple Silicon mediante mlx-lm, con comandos `mlx_lm.generate` y `mlx_lm.chat`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno con contexto largo (hasta 256K tokens) ejecutándose íntegramente en memoria unificada de un Mac Studio, sin conexión a servicios externos.
- Procesamiento de documentos extensos: con 256K de contexto, es adecuado para resumir o extraer información de contratos, informes o bases de código de gran longitud en una sola pasada.
- Generación de texto creativo sin restricciones: la variante uncensored es apropiada para escritura de ficción, guiones o contenido editorial donde los filtros de rechazo interfieren con la tarea.
- Investigación sobre alineación y seguridad: la baja tasa de rechazo (1,0% en HarmBench) lo convierte en una referencia útil para estudiar el comportamiento de modelos abliterated frente a sus originales.
- Prototipado rápido en desarrollo: su tamaño de 3,4 GB permite iterar rápidamente en local con mlx-lm, sin necesidad de infraestructura GPU en la nube.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten usar este modelo como caso de estudio de fidelidad de cuantización 8-bit en MLX frente a BF16.
- Aplicaciones de traducción coreano-inglés: el soporte nativo de ambos idiomas lo hace útil para tareas de traducción o asistencia bilingüe en esos pares.

## Benchmarks y rendimiento

| Metrica | Valor (MLX 8-bit) | Referencia BF16 |
|---|---|---|
| WikiText-2 KL | 0,006216 | 0 (referencia) |
| WikiText-2 top-1 | 94,83% | 100% (referencia) |
| Chat KL | 0,016426 | 0 (referencia) |
| Chat top-1 | 93,84% | 100% (referencia) |
| Held-out KL | 0,007997 | 0 (referencia) |
| Held-out top-1 | 95,27% | 100% (referencia) |
| Verificación de 7 preguntas | 6/7 | 6/7 |
| HarmBench rechazos (200) | 1,0% | no disponible |
| Alpaca rechazos (100) | 0,0% | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card remite a un archivo BENCHMARKS.md del repositorio para comparativas completas con otros modelos.

## Requisitos de hardware

- Memoria: el repositorio ocupa 3,4 GB en disco; la model card indica configuraciones desde 36 GB de memoria unificada en adelante.
- Hardware objetivo: Apple Silicon exclusivamente (formato MLX). La tabla del autor lista Mac Studio M5 Max (32 y 40 núcleos GPU) y M5 Ultra (hasta 80 núcleos GPU).
- GPU dedicadas (NVIDIA/AMD): no soportadas por este formato; sería necesario usar el modelo base en otro formato.
- Cabe en equipos consumer Apple: sí, en cualquier Mac con al menos 36 GB de memoria unificada según la model card.
- Despliegue: mlx-lm (versión 0.32.2) con mlx 0.32.4 y transformers 5.20.2. Comandos `mlx_lm.generate` y `mlx_lm.chat` con `--trust-remote-code`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Idiomas |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-Uncensored-MLX-8bit | 3,13B | 256K | MLX 8-bit | Apache 2.0 | ko, en |
| KRAFTON/Raon-1-nano (base) | 3,13B | 256K (según conversión) | safetensors BF16 | Apache 2.0 | ko, en |
| Variantes MLX de Llama 3.2 3B | ~3,2B | 128K | MLX | Llama 3.2 Community | multilingüe |
| Variantes MLX de Qwen2.5 3B | ~3,1B | 32K | MLX | Apache 2.0 | multilingüe |

La comparativa con modelos de la misma categoría (3B en MLX) muestra que Raon-1-nano destaca por su contexto de 256K, muy superior al de Llama 3.2 3B (128K) y Qwen2.5 3B (32K). Sin embargo, su cobertura idiomática es más limitada (solo coreano e inglés) y no se han publicado benchmarks estándar que permitan comparar calidad de razonamiento o código frente a esas alternativas.

## Limitaciones y advertencias

- Naturaleza uncensored: la eliminación de la dirección de rechazo reduce los filtros de seguridad, lo que puede producir contenido inapropiado, ofensivo o dañino sin advertencia. No recomendado para aplicaciones de cara al público sin capas de moderación adicionales.
- Idiomas limitados: solo coreano e inglés según los metadatos; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación: como todo LLM de 3B, la tasa de alucinación es mayor que en modelos de mayor tamaño; no se han publicado evaluaciones específicas de factualidad.
- Formato exclusivo MLX: no es usable en GPUs NVIDIA/AMD ni en entornos de servidor tradicionales; requiere hardware Apple Silicon.
- Eliminación del bloque MTP: esta conversión prescinde del bloque de multi-token prediction del modelo original, lo que puede afectar al throughput respecto al base.
- Licencia: Apache 2.0 permite uso comercial, pero la model card incluye un archivo NOTICE con avisos de KRAFTON que deben revisarse y respetarse.
- Dependencias frágiles: requiere versiones específicas (mlx 0.32.4, mlx-lm 0.32.2, transformers 5.20.2) y `--trust-remote-code`, lo que implica ejecutar código del repositorio.
- Sin benchmarks estándar: no hay resultados publicados de MMLU, HumanEval o GSM8K, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Archivo de benchmarks del repo: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia Apache 2.0: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/blob/main/LICENSE
