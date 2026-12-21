# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Thinking-2507-Tenstorrent-Tensix es una redistribución cuantizada del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por Xylolabs, que adapta los pesos originales al formato de tiles de las aceleradoras Tenstorrent Tensix (Blackhole y Wormhole) mediante cuantización en bloque de punto flotante (`bfloat4_b` y `bfloat8_b`). El modelo base es un transformer causal de 4.0B parámetros (3.6B sin embeddings), 36 capas y 262.144 tokens de contexto nativo, especializado exclusivamente en modo razonamiento (etiquetas think).

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de 4B parámetros sobre hardware no-GPU de Tenstorrent, con dos variantes empaquetadas: `bfp4-packed` (3,612 GB) y `bfp8-packed` (5,428 GB), con divergencias KL respecto a BF16 de 0,04599 y 0,00087 respectivamente sobre 16.256 posiciones en inglés y coreano. El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV |
| Parametros totales | 4.0B (3.6B sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | `bfloat4_b` (atención y MLP) y `bfloat8_b` (atención y MLP); resto de tensores en BF16; formato block floating point en tiles Tensix |
| Idiomas soportados | No disponible de forma explícita; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (safetensors), carpetas `bfp4-packed/` y `bfp8-packed/`; desempaquetables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal denso de 4.0B parámetros con 36 capas, atención con GQA (32 cabezas de consulta y 8 de clave-valor) y una ventana de contexto nativa de 262.144 tokens. La versión 2507 se entrenó para reforzar la capacidad de razonamiento en tareas lógicas, matemáticas, científicas y de programación, además de mejorar el seguimiento de instrucciones, el uso de herramientas y la alineación con preferencias humanas. El modelo opera únicamente en modo thinking: la plantilla de chat por defecto incluye la etiqueta de apertura think, por lo que es normal que la salida contenga solo la etiqueta de cierre think sin la de apertura.

Xylolabs no ha vuelto a entrenar el modelo, sino que ha aplicado cuantización en bloque de punto flotante (block floating point) sobre los tensores de atención y MLP, almacenándolos como tiles Tensix en dos precisiones (`bfloat4_b` y `bfloat8_b`), mientras que el resto de tensores permanecen en BF16. La cuantización se realizó con la herramienta `tensix-bfp-gptq` y se valida mediante divergencia KL frente a BF16 sobre 16.256 posiciones en inglés y coreano (plantilla plana y de chat): 0,04599 para BFP4 y 0,00087 para BFP8. En Blackhole `p300c`, las capas 0, 18 y 35 alcanzan un PCC ≥ 0,999941 y la decodificación greedy de 32 tokens coincide con Transformers en 32/32 casos para BFP4 (2c/4c) y BFP8 (2c), y en 31+1/32 para BFP8 (1c/4c).

## Capacidades

- Generación de texto en modo razonamiento exclusivo (etiquetas think), con cadenas de pensamiento más largas que la versión anterior.
- Razonamiento lógico, matemáticas, ciencia y benchmarks académicos de nivel experto.
- Generación y comprensión de código.
- Seguimiento de instrucciones y alineación con preferencias humanas mejoradas respecto a Qwen3-4B-Thinking.
- Uso de herramientas (tool calling) y soporte para flujos de agentes con razonamiento multi-paso.
- Comprensión de contexto largo de hasta 262.144 tokens.
- Capacidades multilingües: no detalladas en la información disponible; la evaluación de cuantización cubre inglés y coreano.
- No soporta modo no-thinking: la plantilla de chat fuerza el razonamiento.

## Casos de uso

- Razonamiento matemático y científico en entornos de investigación: el modelo puede resolver problemas de varios pasos con cadenas de pensamiento extensas, adecuado para validación de demostraciones o generación de soluciones paso a paso gracias a su modo thinking dedicado.
- Generación de código asistida en pipelines de desarrollo: con soporte de tool calling y 262.144 tokens de contexto, puede integrarse en flujos de revisión de código o generación de parches donde se requiera razonar sobre repositorios completos.
- Agentes autónomos multi-paso: la combinación de razonamiento explícito y uso de herramientas permite orquestar tareas con múltiples llamadas a funciones en entornos de automatización.
- Atención al cliente compleja: el contexto de 262.144 tokens permite mantener conversaciones multi-turno con historiales extensos y documentación de referencia adjunta.
- Despliegue en hardware Tenstorrent para inferencia de bajo consumo: las variantes BFP4 y BFP8 están optimizadas para Blackhole y Wormhole, con consumos medidos de 71 W a 218 W según configuración, lo que habilita escenarios de borde o centros de datos con restricciones energéticas.
- Evaluación y benchmarking de cuantización en aceleradores Tensix: el repositorio incluye métricas de KL y throughput que permiten comparar precisiones y configuraciones de chips en un caso real de razonamiento.
- Procesamiento de documentos largos con razonamiento: análisis de contratos, informes técnicos o artículos científicos de hasta 262.144 tokens con cadenas de razonamiento para extracción de conclusiones.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 publicados en la model card (comparados con Qwen3-4B Thinking y Qwen3-30B-A3B Thinking):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78.5 | 70.4 | 74.0 |
| MMLU-Redux | 89.5 | 83.7 | 86.1 |
| GPQA | 65.8 | 55.9 | 65.8 |
| SuperGPQA | 51.8 | 42.7 | 47.8 |

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 2 | 7.898,62 | 154,25 | 128,55 | 167,22 | 128,0 | 0,766 |
| `bfp4-packed/` | 4 | 6.617,06 | 137,90 | 120,48 | 158,04 | 200,8 | 1,271 |
| `bfp8-packed/` | 1 | 4.269,58 | 78,79 | 69,69 | 83,33 | 71,0 | 0,853 |
| `bfp8-packed/` | 2 | 6.576,27 | 123,18 | 106,53 | 134,43 | 134,1 | 0,998 |
| `bfp8-packed/` | 4 | 7.873,68 | 132,62 | 114,67 | 143,86 | 218,2 | 1,517 |

## Requisitos de hardware

- VRAM equivalente: no aplica en el sentido tradicional; los pesos están diseñados para memoria de aceleradores Tenstorrent Tensix. Tamaño empaquetado: 3,612 GB (`bfp4-packed`) y 5,428 GB (`bfp8-packed`).
- Hardware objetivo: Tenstorrent Blackhole `p300c` (probado en TT-QuietBox 2) y, por la nomenclatura de tiles Tensix, plataformas Wormhole; no se especifican requisitos para GPU convencionales.
- Configuraciones probadas: 1, 2 y 4 chips Blackhole según la tabla de rendimiento; BFP8 funciona con 1 chip a 83,33 tok/s sostenidos y 71 W.
- No cabe en GPU de consumo en su formato actual: los pesos están en tiles Tensix y requieren `tensix-runner` o desempaquetado previo a BF16 (que ocuparía aproximadamente 8 GB en BF16 para 4.0B parámetros).
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) con `ttnn 0.83.0`; desempaquetado a BF16 mediante `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks en Blackhole; el mejor caso sostenido es 167,22 tok/s con BFP4 en 2 chips y 0,766 J/tok.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Qwen3-4B-Thinking-2507-Tenstorrent-Tensix (BFP4/BFP8) | 4.0B | 262.144 | Apache 2.0 | Hugging Face (Xylolabs) | Cuantizado para tiles Tensix; requiere hardware Tenstorrent |
| Qwen3-4B-Thinking-2507 (base) | 4.0B | 262.144 | Apache 2.0 | Hugging Face (Qwen) | Pesos BF16 originales; ejecutable en GPU con vLLM, TGI, llama.cpp |
| Qwen3-4B Thinking | 4.0B | No disponible en la información | Apache 2.0 | Hugging Face (Qwen) | Versión anterior; MMLU-Pro 70,4 frente a 74,0 de la 2507 |
| Qwen3-30B-A3B Thinking | 30B totales (MoE) | No disponible en la información | Apache 2.0 | Hugging Face (Qwen) | Mayor rendimiento en benchmarks (MMLU-Pro 78,5) pero mucho mayor huella |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un derivado del modelo base, hereda los sesgos de Qwen3-4B-Thinking-2507.
- Riesgo de alucinación: presente como en cualquier LLM; el modo thinking prolongado no elimina el riesgo y puede aumentar la latencia.
- Limitaciones de contexto o idioma: el contexto nativo es de 262.144 tokens, pero no se detallan los idiomas oficialmente soportados; la evaluación de cuantización solo cubre inglés y coreano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- Caveats para producción: los pesos solo son utilizables en hardware Tenstorrent con `tensix-runner` (commit `ce67aea` o posterior) y `ttnn 0.83.0`; no son compatibles directamente con vLLM, llama.cpp u Ollama sin desempaquetado a BF16. La variante BFP4 introduce una divergencia KL de 0,04599, mayor que la de BFP8 (0,00087), lo que puede afectar a tareas sensibles a la precisión. El modelo solo funciona en modo thinking, lo que incrementa el consumo de tokens y la latencia frente a modelos instruct convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
