# Xylolabs/Qwen3.6-27B-MLX-8bit

## Resumen

Qwen3.6-27B-MLX-8bit es una conversión cuantizada a 8 bits del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs para su uso con la librería MLX de Apple en equipos con silicio de la compañía. El modelo base es un transformer de la familia Qwen3.5/Qwen3.6 de Alibaba, con 26.895.993.856 parámetros totales (aproximadamente 27B) y licencia Apache 2.0. La conversión está pensada exclusivamente para generación de texto: se han eliminado la torre de visión y la capa MTP (multi-token prediction) del modelo original.

La relevancia de esta ficha radica en que ofrece una alternativa de cuantización de alta fidelidad (8 bits) con métricas de degradación explícitas frente al modelo BF16 de referencia, algo poco habitual en publicaciones de cuantización. Según la model card, la variante 8-bit alcanza un 98,00% de coincidencia top-1 en WikiText-2 y un 98,56% en texto held-out, con divergencia KL de 0,002949 y 0,001016 respectivamente, lo que la sitúa como la opción de mayor calidad dentro de la familia de cuantizaciones publicada por el mismo autor.

El modelo está orientado a desarrolladores que trabajan en macOS con Apple Silicon (M5 Max, M5 Ultra) y necesitan ejecutar un modelo de ~27B parámetros en memoria unificada, con soporte de contexto largo (hasta 256K tokens en configuraciones de 64 GB o más) y modo de razonamiento activado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.6); sin torre de visión ni capa MTP en esta conversión |
| Parametros totales | 26.895.993.856 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K tokens según memoria disponible (80K con 48 GB, 140K con 36 GB en 4-bit, 256K con 64 GB o más en 8-bit) |
| Tipos de cuantizacion | 8-bit (esta variante); el autor publica también 3-bit, 4-bit mixto (4/6-bit) y 6-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx-lm` 0.32.2 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.6-27B más allá de su pertenencia a la familia Qwen3.5/Qwen3.6 y de que se trata de un transformer de ~27B parámetros. La model card de esta conversión no incluye datos sobre composición del dataset de entrenamiento, número de tokens, ni si hubo fases de RLHF o DPO; esos detalles corresponderían a la model card del modelo base Qwen/Qwen3.6-27B, que no se ha proporcionado.

La innovación técnica destacable de esta publicación es el proceso de cuantización. Para la variante 8-bit se aplica cuantización de 8 bits sobre las proyecciones del modelo; el autor menciona que su variante 4-bit mixta emplea 6 bits en 20 proyecciones sensibles (`mlp.down_proj` en capas 0-7 y 56-63, y `self_attn.v_proj` en capas 3, 7, 59 y 63), refinadas con OBS de dos pasadas ordenado por Hessiano y reajuste completo de escalas y sesgos por Hessiano. La conversión elimina la torre de visión y la capa MTP, por lo que el modelo resultante es solo texto. El modelo "piensa" por defecto (modo de razonamiento activado), y puede desactivarse mediante `enable_thinking: false` en la configuración de la plantilla de chat.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen3.6-27B.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable por configuración.
- Razonamiento multi-paso y resolución de problemas, presumiblemente heredado del modelo base (no verificado en esta conversión).
- Generación de código y matemáticas: capacidad esperable del modelo base, no documentada explícitamente en esta model card.
- Soporte de tool calling / function calling: no documentado en esta model card.
- Capacidades de agente: no documentadas en esta model card.
- Capacidades multilingües: no disponibles (el campo de idiomas no está relleno).
- Visión: no soportada (la torre de visión se ha eliminado en esta conversión).
- Audio: no soportado.

## Casos de uso

- Asistente conversacional local en macOS: ejecutable con `mlx_lm.chat` en un Mac Studio con 48 GB o más de memoria unificada, adecuado para conversaciones multi-turno con contexto de hasta 80K-256K tokens según el equipo.
- Procesamiento de documentos largos en local: con 256K tokens de contexto en configuraciones de 64 GB o más, permite resumir o analizar contratos, informes o codebases completos sin salir del equipo.
- Generación de código en entornos Apple Silicon: integrable en flujos de trabajo de desarrollo en macOS mediante `mlx-lm`, aprovechando el modo de razonamiento para tareas de depuración o explicación de código.
- Prototipado e investigación en NLP: la disponibilidad de cuatro niveles de cuantización (3, 4, 6 y 8 bits) con métricas de degradación publicadas permite elegir el equilibrio calidad/memoria adecuado para experimentos reproducibles.
- Razonamiento matemático asistido: el modo de razonamiento por defecto favorece tareas de resolución de problemas paso a paso, aunque no se han publicado benchmarks específicos en esta conversión.
- Despliegue en estaciones de trabajo de alta memoria: con 512 GB de memoria unificada (M5 Ultra, 80-core GPU) se puede mantener el contexto completo de 256K tokens con la variante 8-bit, útil para análisis de corpus extensos.
- Evaluación comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md con comparaciones entre variantes, útil para investigadores que estudian el impacto de la cuantización en la fidelidad del modelo.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (no benchmarks de capacidad como MMLU o HumanEval). Se comparan las variantes del autor frente al modelo BF16 de referencia:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,58 GB | 0,002949 | 98,00% | 0,001016 | 98,56% |
| Xylolabs MLX 6-bit | 21,856383 GB | 0,005205 | 97,564% | 0,003258 | 98,029% |
| Xylolabs MLX 4-bit (mixto 4/6-bit) | 15,494803 GB | 0,028544 | 93,564% | 0,036375 | 94,108% |
| Xylolabs MLX 3-bit | 13,400928 GB | 0,081288 | 88,784% | 0,114786 | 88,716% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 28,6 GB para la variante 8-bit (tamaño del repo); 15,5 GB para la 4-bit; 21,9 GB para la 6-bit; 13,4 GB para la 3-bit.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). La model card cita Mac Studio M5 Max (32 o 40 núcleos GPU) y Mac Studio M5 Ultra (80 núcleos GPU).
- Compatibilidad con GPU de consumo: no aplica a GPU NVIDIA/AMD; el formato MLX está diseñado para memoria unificada de Apple Silicon. No se documenta soporte en MacBook con menos de 36 GB.
- Opciones de despliegue: `mlx-lm` 0.32.2 (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Contexto máximo por hardware según la model card:
  - 36 GB (M5 Max, 32-core GPU): 140K tokens con la variante 4-bit.
  - 48 GB (M5 Max, 40-core GPU): 80K tokens con la variante 8-bit.
  - 64 GB o más (M5 Max/Ultra): 256K tokens con la variante 8-bit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-8bit | ~27B | hasta 256K | 8-bit MLX | Apache 2.0 | Hugging Face (77 descargas) |
| Xylolabs/Qwen3.6-27B-MLX-4bit | ~27B | hasta 140K (36 GB) | 4-bit mixto MLX | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.6-27B-MLX-6bit | ~27B | no disponible | 6-bit MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-27B (base) | ~27B | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (mismo tamaño y misma tarea) en la documentación proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión y la capa MTP se han eliminado, por lo que no admite entradas de imagen ni decodificación especulativa basada en MTP.
- Exclusivo de MLX: no es utilizable con vLLM, llama.cpp, Ollama ni TGI; requiere Apple Silicon y `mlx-lm` 0.32.2.
- Idiomas no declarados: el campo de idiomas está vacío, por lo que no se puede garantizar cobertura multilingüe más allá de la del modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas en esta conversión.
- Sesgos: no documentados en la model card; se heredan del modelo base Qwen3.6-27B.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo LICENSE y consultar NOTICE por la conversión y cuantización realizadas por Xylolabs.
- Contexto efectivo dependiente de la memoria: con 48 GB solo se alcanzan 80K tokens en 8-bit; para 256K se requieren 64 GB o más.
- Modo de razonamiento activado por defecto: puede incrementar la latencia y el consumo de tokens si no se desactiva explícitamente.
- Métricas de fidelidad limitadas: las cifras KL y top-1 miden la proximidad al BF16, no la calidad absoluta del modelo en tareas downstream.
- Repositorio con pocas descargas (77) y sin likes: menor validación comunitaria que el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
