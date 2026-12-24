# Xylolabs/Qwen3-1.7B-Mobilint-ARIES

## Resumen

Qwen3-1.7B-Mobilint-ARIES es un paquete de pesos cuantizados del modelo Qwen/Qwen3-1.7B de Alibaba, empaquetado por Xylolabs Inc. en formato `.mxqpack` para su ejecución en el acelerador NPU Mobilint ARIES (MLA100). No es un modelo entrenado desde cero: es una conversión del Qwen3-1.7B original (1.700 millones de parámetros, transformer denso con modo de razonamiento) a un formato propietario compilado con `aries-open-compiler` y ejecutable mediante `aries-open-runtime` sobre `aries-open-driver`.

El interés de esta ficha es que permite desplegar un modelo de 1,7B en hardware NPU de bajo consumo (la model card reporta aproximadamente 23-24 W de consumo durante la decodificación) con distintas relaciones de compromiso entre precisión y velocidad: el repo ofrece siete ficheros `.mxqpack` que van de pesos mayoritariamente de 6 bits (1,96 GB) a combinaciones 6/4 bits (1,63 GB) o 4/8 bits (1,98 GB). La pérdida de calidad se mide mediante KL-divergence frente al original en FP32, que obtiene un 56,1 % en MMLU sobre las mismas 1.000 preguntas.

Es relevante ahora para desarrolladores que quieran evaluar inferencia local de Qwen3 en hardware NPU con restricciones de potencia, o como referencia metodológica de cuantización post-entrenamiento con evaluación de divergencia KL y MMLU por fichero. La licencia es Apache 2.0 heredada del modelo base. El repositorio ocupa 16,9 GB en total, aunque cada variante individual es de 1,6-2,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), empaquetado en formato `.mxqpack` para NPU Mobilint ARIES (MLA100) |
| Parametros totales | 1,7 B (heredados de Qwen/Qwen3-1.7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base Qwen3-1.7B; las pruebas del repo usan prompts de 128 tokens y evaluaciones KL de hasta 2.048 tokens) |
| Tipos de cuantizacion | 8-bit con activaciones 16-bit (w8a16o16), 8-bit con activaciones 8-bit (w8a8), mezclas 8/6-bit (w8w6a16o16), 6-bit (w6a16o16), mezclas 4/8-bit (w4a16o16 con pesos mezclados w8) y mezclas 6/4-bit (w6w4a16o16); puede incluir esquema `s8` y `global8` |
| Idiomas soportados | Ingles, coreano y multilingue (segun la model card); las versiones de runtime anteriores a v0.1.5 tokenizaban incorrectamente escrituras como tailandes o hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato compilado de Xylolabs para runtime ARIES); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de aproximadamente 1,7 mil millones de parámetros publicado por Alibaba (Qwen). Sobre esa base, Xylolabs ha aplicado un proceso de cuantización post-entrenamiento y empaquetado específico para la NPU Mobilint ARIES MLA100, produciendo binarios `.mxqpack` que se cargan mediante la librería `mobilint` y el runtime `aries-rt`. Los sufijos de los nombres de fichero indican el esquema de cuantización: peso en 8, 6 o 4 bits, activaciones en 16 u 8 bits, salidas del acumulador en 16 bits y opciones como `global8` o `s8`.

No se documenta en la información disponible el conjunto de datos de entrenamiento ni si hubo etapas de RLHF o DPO; esos detalles corresponden al Qwen3-1.7B original y no se reproducen en la model card. Las variantes incluyen, por ejemplo, `qwen3_1p7b_w6w4a16o16_global8.mxqpack` (pesos mayoritariamente de 6 bits con capas en 4 bits) y `w4a16/qwen3_1p7b_w4a16o16_mixedw8_s8.mxqpack`. La model card indica un cambio el 2026-12-22 que sustituyó el fichero de 4 bits; conviene tener en cuenta la versión de runtime `v0.1.5` o posterior para evitar errores de tokenización en determinados alfabetos.

## Capacidades

- Generacion de texto autoregresiva en ingles, coreano y contextos multilingues, heredada de Qwen3-1.7B.
- Modo de razonamiento del modelo base Qwen3 (la model card del base emplea etiquetas think); la model card de este paquete no detalla cómo se expone ese modo en el runtime ARIES.
- Respuesta a preguntas y tareas de conocimiento general evaluadas con MMLU (55,6 % como máximo en las variantes del repo, frente a 56,1 % del original en FP32).
- Generacion con ventana de prompt medio-larga: el repo incluye evaluaciones KL con 256 y 2.048 tokens, lo que indica soporte de prompts de varios miles de tokens en el runtime.
- Ejecucion en NPU con perfil de potencia medido (aproximadamente 23-24 W en las variantes medidas).
- Soporte de tool calling, agentes, vision, audio o matemáticas avanzadas: no disponible en la informacion proporcionada para este paquete.

## Casos de uso

- Inferencia local de bajo consumo en borde: desplegar Qwen3-1.7B en una NPU ARIES MLA100 con un consumo medido de 23,2-23,9 W durante la decodificación, adecuado para dispositivos con presupuesto térmico y energético limitado.
- Asistente de chat en coreano e inglés: elegir `qwen3_1p7b_w8w6a16o16_global8.mxqpack` (2,17 GB) para obtener la menor divergencia KL (0,0047 / 0,0041) con 33,3 tok/s y 0,19 s hasta el primer token.
- Generación de texto interactiva de baja latencia: usar `qwen3_1p7b_w6w4a16o16_global8.mxqpack` (1,63 GB) si se prioriza el primer token (0,16 s) y el throughput (45,7 tok/s) aceptando una KL de 0,0785 y un 54,5 % en MMLU.
- Evaluación comparada de técnicas de cuantización: los siete ficheros permiten medir el compromiso tamaño/calidad/velocidad con métricas reproducibles (KL a 256 y 2.048 tokens, MMLU sobre 1.000 preguntas) mediante `npu-benchmarks`.
- Pipelines de procesamiento de texto por lotes en el edge: con 24,7-36,3 tok/s según variante y prompts de 128 tokens, el modelo es utilizable para resúmenes, clasificación y extracción sobre entradas de varios cientos de tokens.
- Integración en aplicaciones embebidas con requisito de licencia permisiva: Apache 2.0 permite redistribución y uso comercial, siempre que se cumplan las condiciones de atribución del `NOTICE`.
- Sustitución de pesos 8-bit por mezclas mixtas en instalaciones con almacenamiento restringido: el fichero de 1,63 GB reduce el espacio frente a los 2,38 GB de las variantes w8 completas, útil cuando el almacenamiento del dispositivo es la restricción principal.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. KL se calcula frente al original en FP32; la velocidad corresponde a 128 tokens generados tras un prompt de 128 tokens.

| Fichero | Pesos | Tamano | KL 256 tok (wiki / chat) | KL 2.048 tok | MMLU | Decode | Primer token | Potencia |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `qwen3_1p7b_w6a16o16_global8.mxqpack` | mayoritariamente 6-bit | 1,96 GB | 0,0140 / 0,0138 | 0,0110 | 53,3 % | 36,0 tok/s | 0,28 s | 23,5 W |
| `qwen3_1p7b_w8w6a16o16_global8.mxqpack` | 8 y 6-bit | 2,17 GB | 0,0047 / 0,0041 | 0,0040 | 55,3 % | 33,3 tok/s | 0,19 s | 23,9 W |
| `qwen3_1p7b_w6w4a16o16_global8.mxqpack` | 6 y 4-bit | 1,63 GB | 0,0785 / 0,0664 | 0,0649 | 54,5 % | 45,7 tok/s | 0,16 s | 23,2 W |
| `qwen3_1p7b_w8a16o16_global8.mxqpack` | 8-bit | 2,38 GB | 0,0146 / 0,0088 | - | - | 29,7 tok/s | 0,07 s* | 23,9 W |
| `qwen3_1p7b_w8a16o16_s8.mxqpack` | 8-bit | 2,38 GB | 0,0134 / 0,0185 | 0,0086 | 54,8 % | 24,7 tok/s | 1,71 s* | - |
| `w8a8/qwen3_1p7b_w8a8_4core.mxqpack` | 8-bit, activaciones 8-bit | 2,37 GB | 0,0199 / 0,0303 | 0,0208 | 54,6 % | 25,4 tok/s | 1,64 s* | - |
| `w4a16/qwen3_1p7b_w4a16o16_mixedw8_s8.mxqpack` | 4 y 8-bit | 1,98 GB | 0,0548 / 0,0593 | 0,0512 | 55,6 % | 36,3 tok/s | 2,83 s | 23,7 W |

\* Primer token medido con prompt de 12 tokens (Global8) o de 51 tokens; el resto con prompt de 128 tokens. Referencia: el original en FP32 obtiene 56,1 % en MMLU sobre las mismas 1.000 preguntas.

## Requisitos de hardware

- Hardware de destino: NPU Mobilint ARIES (MLA100), accesible como `/dev/aries0`. No se documenta ejecución en GPU NVIDIA/AMD ni en CPU convencional con este formato `.mxqpack`.
- VRAM: no aplica en el sentido habitual; el requisito es la memoria del NPU y del sistema. Los pesos ocupan entre 1,63 GB y 2,38 GB según variante, y el repositorio completo 16,9 GB.
- Memoria recomendada: al menos 2,4 GB de almacenamiento por variante; para mantener varias variantes conviene reservar varios GB.
- Software requerido: `aries-open-driver` y `aries-rt` v0.1.5 o superior; versiones anteriores tokenizan mal tailandés, hindi y escrituras similares. El paquete se distribuye mediante la librería `mobilint`.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el formato no es GGUF, safetensors ni otro estándar ejecutable en llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: 24,7-45,7 tok/s de decodificación según variante; primer token entre 0,07 s y 2,83 s según fichero y longitud de prompt; consumo 23,2-23,9 W en las variantes medidas.
- Comando de ejemplo de la model card: `aries-rt pack-llm qwen3-1p7b-aries/qwen3_1p7b_w6a16o16_global8.mxqpack --chat --prompt "..." --max-tokens 32`.

## Comparativa con modelos similares

No hay datos suficientes para comparar directamente con otros paquetes para NPU; la comparativa se hace contra el propio Qwen3-1.7B y frente a otras formas de ejecutar modelos de 1,7-2B.

| Modelo / variante | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Mobilint-ARIES (esta ficha) | 1,7 B | no disponible en la model card | MMLU 53,3-55,6 %; 24,7-45,7 tok/s en ARIES MLA100 | Apache 2.0 | Hugging Face, formato `.mxqpack` |
| Qwen/Qwen3-1.7B (original) | 1,7 B | no disponible en la informacion proporcionada | MMLU 56,1 % en FP32 (referencia del repo) | Apache 2.0 | Hugging Face, pesos safetensors |
| Otras cuantizaciones de Qwen3-1.7B (GGUF, AWQ, etc.) | 1,7 B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Dependencia estricta del ecosistema ARIES: el formato `.mxqpack` no es portable; requiere driver, runtime y compilador de Xylolabs/Mobilint y hardware MLA100.
- Perdida de calidad medible: todas las variantes pierden entre 0,5 y 2,8 puntos de MMLU frente al original (53,3-55,6 % frente a 56,1 %). La variante más agresiva (`w6w4a16o16`) tiene una KL de 0,0785 frente a 0,0047 de la versión w8w6, es decir, una divergencia más de diez veces mayor.
- Tokenización: las versiones de runtime anteriores a v0.1.5 producen errores con tailandés, hindi y escrituras similares; hay que fijar la versión o posterior.
- Repositorio de 16,9 GB: descargar el repo completo en `hf download` sin filtro consume mucho más espacio del necesario si solo se usa una variante.
- Licencia y marcas: Apache 2.0 permite uso comercial, pero la model card exige cumplir el `NOTICE`. El proyecto es comunitario y no está afiliado a Mobilint; los nombres Mobilint y ARIES son marcas registradas de Mobilint, Inc.
- Riesgo de alucinación: propio de un modelo de 1,7 B cuantizado, con divergencia KL frente al FP32; no se publiktan evaluaciones específicas de alucinación en la información disponible.
- Capacidades avanzadas no verificadas: no hay evidencia en la model card de tool calling, uso agéntico, visión o audio en este paquete.
- Adopción mínima: 0 descargas y 0 likes en el momento de la consulta, sin documentación de terceros ni resultados de usuarios independientes.
- Cobertura de idiomas: se declaran inglés, coreano y multilingüe, pero la evaluación reportada es MMLU (mayoritariamente inglés); no hay métricas específicas para español.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Compilador ARIES: https://github.com/XylolabsInc/aries-open-compiler
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Driver ARIES: https://github.com/XylolabsInc/aries-open-driver
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Benchmarks del paquete: https://huggingface.co/Xylolabs/Qwen3-1.7B-Mobilint-ARIES/blob/main/BENCHMARKS.md
- Repositorio de utilidades de cuantización (imágenes y tooling): https://github.com/XylolabsInc/tensix-bfp-gptq
