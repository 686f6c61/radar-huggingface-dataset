# rwkv-org/RWKV7-3B-160k-harness

## Resumen
RWKV7-3B-160k-harness es un modelo de lenguaje de 2.947.735.040 parámetros (aproximadamente 2,9B) desarrollado por rwkv-org, construido sobre la base `rwkv7-g1m-2.9b`. Se presenta como un modelo de chat, razonamiento, código y uso de herramientas (tool use) con arquitectura de RNN lineal (`RWKV7ForCausalLM`), licencia Apache 2.0 y soporte bilingüe inglés-chino.

Su relevancia radica en dos características diferenciales: mantiene una huella de memoria constante O(1) sin caché KV, lo que facilita la inferencia en contextos largos, y ofrece control nativo del esfuerzo de razonamiento en cuatro niveles (`off`, `low`, `medium` y `high`) mediante la plantilla de chat incluida. Además, incorpora compatibilidad con harnesses de agentes (como `pi` y `dsh`) y protocolos compatibles con OpenAI para llamadas a herramientas en múltiples turnos.

El modelo está orientado a flujos agénticos de programación y automatización, con mejoras declaradas sobre su versión anterior (v1.0) que reducen en más del 65% los errores en llamadas a herramientas. No se indican resultados de benchmarks disponibles en el material proporcionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV7ForCausalLM (`rwkv7_hf`), transformer con atención lineal de tipo RWKV |
| Parametros totales | 2.947.735.040 (~2,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 160k tokens (según el nombre del modelo; no se detalla en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Precision | bfloat16 (perfil recomendado) |
| Vocabulario | 65536 tokens |
| Capas | 32 |
| Dimensión del modelo (d_model) | 2560 |
| Cabezas de atención | 40 cabezas × 64 |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura `RWKV7ForCausalLM` (`rwkv7_hf`), una variante de RNN lineal de la familia RWKV-7. Cuenta con 32 capas, una dimensión de modelo de 2560 y 40 cabezas de atención de 64 dimensiones cada una, con un vocabulario de 65536 tokens. La característica técnica principal es su memoria de estado constante O(1) sin caché KV, lo que reduce el consumo de memoria en inferencia con contextos largos respecto a un transformer estándar que escala con la longitud de la secuencia.

No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF, DPO o integración de datos de razonamiento. Se menciona la compatibilidad con plantillas de chat para etiquetas think y con protocolos de herramientas (`<tool_call>` y `<tool_response>`), así como la preservación del razonamiento en múltiples turnos. El modelo deriva de `rwkv7-g1m-2.9b`, pero la model card no especifica el proceso de ajuste posterior ni los métodos de entrenamiento intermedio.

## Capacidades
- Generación de texto, razonamiento y respuesta conversacional en inglés y chino.
- Razonamiento matemático: GSM8K y MATH-500.
- Generación de código: HumanEval y tareas de programación agéntica.
- Llamada a herramientas y funciones con protocolo compatible con OpenAI (`<tool_call>` / `<tool_response>`).
- Uso agéntico en múltiples turnos sobre harnesses `pi` y `dsh`.
- Control del nivel de razonamiento mediante `reasoning_effort` con cuatro opciones: `off`, `low`, `medium` (por defecto) y `high`.
- Compatibilidad con plantillas de chat de OpenAI y con entorno de tipo `dsh`/`pi` para fusionar mensajes consecutivos del usuario.
- Preservación de razonamiento en conversaciones multiturno.
- No se documentan capacidades de visión, audio ni modalidades adicionales.

## Casos de uso
- Asistente conversacional con control de coste: con `reasoning_effort="off"` o `"low"` puede responder de forma directa y rápida en chats en tiempo real, útil en atención al cliente o interfaces de baja latencia.
- Atención al cliente multilingüe (inglés-chino): al soportar ambos idiomas y conversaciones multiturno, puede atender consultas en centros de soporte bilingües sin requerir un modelo adicional.
- Automatización de tareas de programación en CI: con la integración via `sgl-rwkv` y `--tool-call-parser qwen25` puede invocar herramientas de lectura y edición de repositorios en pipelines de agentes de código.
- Generación de código asistida: la puntuación declarada de 64,02% en HumanEval (`pass@1`, nivel `medium`) lo hace adecuado para autocompletado y generación de funciones en editores o plataformas de desarrollo.
- Agentes con herramientas externas: la compatibilidad con `tool calling` y la estructura `<tool_call>`/`<tool_response>` permite conectarlo a APIs, bases de datos o servicios REST para resolver flujos autónomos.
- Tareas de razonamiento matemático: con `reasoning_effort="high"` puede afrontar problemas de matemáticas (GSM8K 78,06% y MATH-500 63,20% en nivel `medium`) en entornos educativos o de validación de cálculos.
- Ejecución de agentes en hardware limitado: al tratarse de un modelo de 2,9B parámetros (~5,5 GiB en BF16) con memoria constante O(1), puede desplegarse en entornos con recursos moderados para prototipos de agentes.
- Evaluación interna de harnesses: al estar entrenado específicamente para `pi` y `dsh`, puede utilizarse como base para experimentos de agente dentro de esos entornos.

## Benchmarks y rendimiento
Se han publicado resultados en la model card, evaluados con `temperature=0.8` y `top_p=0.95`. Los resultados estáticos reportan media `avg@3` (media ± desviación estándar) y los harnesses de agentes `avg@32` sobre 256 ejecuciones.

| Benchmark | `low` | `medium` |
|---|---:|---:|
| GSM8K | 76,27% ± 0,72% | 78,06% ± 1,07% |
| MATH-500 | 62,20% ± 1,31% | 63,20% ± 1,11% |
| HumanEval (`pass@1`) | 55,89% ± 2,54% | 64,02% ± 0,61% |
| BFCL-13 (estático) | 70,92% ± 0,50% | 69,72% ± 0,80% |
| BFCL Agentic (memoria) | 20,43% | — |
| BFCL Multi-Turn | 6,75% | — |
| `pi + dsh` global (`avg@32`) | 84,77% (217/256) | 84,38% (216/256) |
| `pi` (4 tareas) | 91,41% | 91,41% |
| `dsh` (4 tareas) | 78,12% | 77,34% |

Desglose de `pi + dsh` (`avg@32`):

| Harness | Tarea | `low` | `medium` |
|---|---|---:|---:|
| `pi` | `t1_read_bug` | 100,0% (32/32) | 100,0% (32/32) |
| `pi` | `t2_write_test` | 84,4% (27/32) | 90,6% (29/32) |
| `pi` | `t3_edit_fix` | 81,2% (26/32) | 75,0% (24/32) |
| `pi` | `t4_no_tool` | 100,0% (32/32) | 100,0% (32/32) |
| `dsh` | `t1_read_bug` | 96,9% (31/32) | 96,9% (31/32) |
| `dsh` | `t2_write_test` | 56,2% (18/32) | 53,1% (17/32) |
| `dsh` | `t3_edit_fix` | 59,4% (19/32) | 62,5% (20/32) |
| `dsh` | `t4_no_tool` | 100,0% (32/32) | 96,9% (31/32) |

Desglose de BFCL stateful con `low`:
- BFCL Agentic (20,43%): `memory_kv 14,84%`, `memory_vector 17,42%`, `memory_rec_sum 29,03%`.
- BFCL Multi-Turn (6,75%): `base 9,00%`, `miss_func 4,50%`, `miss_param 8,50%`, `long_context 5,00%`.

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware
- Tamaño del repo: 5,9 GB; en bfloat16 los pesos ocupan aproximadamente 5,5 GiB (2,9B parámetros).
- VRAM estimada para inferencia: alrededor de 6-7 GB en BF16 si se añade la sobrecarga de activaciones y estado; con cuantización en 4 bits puede reducirse a unos 2-3 GB (no se documentan formatos GGUF/INT4 oficiales, por lo que el dato de cuantización no está disponible).
- GPU recomendadas: no especificadas en la model card. Un modelo de este tamaño puede ejecutarse en GPUs con 8-12 GB de VRAM o superiores; tarjetas como RTX 4090 (24 GB), RTX 3090 (24 GB) o A100/H100 son compatibles.
- Cabe en GPU de consumo: sí, en La familia RTX 30/40 con al menos 8 GB de VRAM.
- Opciones de despliegue documentadas: `transformers` con `trust_remote_code=True` y servidor `sglang` mediante `sgl-rwkv` (flags `--tool-call-parser qwen25` y `--reasoning-parser qwen3`).
- Parámetros de muestreo recomendados: `temperature=0.8`, `top_p=0.95`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de datos comparativos con modelos similares en la información disponible. La model card no incluye comparaciones con otros modelos de la misma categoría (como Qwen, Llama o variantes de RWKV anteriores), por lo que no es posible construir una tabla comparativa con datos rigurosos.

| Aspecto | RWKV7-3B-160k-harness | Alternativas similares |
|---|---|---|
| Parámetros | ~2,9B | no disponible |
| Contexto | 160k | no disponible |
| Licencia | Apache-2.0 | no disponible |
| Benchmarks | GSM8K 78,06%, HumanEval 64,02% (medium) | no disponible |

## Limitaciones y advertencias
- No se han documentado sesgos específicos del modelo; al estar entrenado en inglés y chino, el rendimiento en español u otros idiomas puede ser inferior.
- Riesgo de alucinación: no hay datos publicados, pero al ser un modelo de 2,9B los resultados de razonamiento matemático y código tienen margen de error (HumanEval 64,02%, MATH-500 63,20% en `medium`).
- El BFCL Multi-Turn (6,75%) y BFCL Agentic (20,43%) indican limitaciones en memoria y seguimiento de contexto agéntico, por lo que no se recomienda para flujos que requieran mantener información exacta sobre largas cadenas de herramientas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de `trust_remote_code=True` para cargarse, lo que implica ejecutar código del repositorio; conviene auditar el código antes de su uso en producción.
- No se documentan formatos de cuantización oficiales ni soporte para GGUF/llama.cpp, lo que limita el despliegue en entornos fuera de Python y `sglang`.
- El nombre del modelo indica un contexto de 160k, pero la model card no detalla cómo se comporta en longitudes extremas; el benchmark `BFCL long_context` obtiene 5,00% en nivel `low`, lo que sugiere un rendimiento bajo en ese escenario.
- No hay información sobre cuantización, throughput ni latencia oficial; las estimaciones deben validarse en el hardware objetivo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rwkv-org/RWKV7-3B-160k-harness
- Repositorio de despliegue `sgl-rwkv`: https://github.com/Joluck/sgl-rwkv

No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la información proporcionada.
