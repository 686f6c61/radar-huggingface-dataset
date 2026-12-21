# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-1.7B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo Qwen/Qwen3-1.7B (desarrollado por Alibaba Qwen) preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (familia Blackhole/Wormhole) mediante el formato de bloques de coma flotante propio de la arquitectura Tensix (`bfloat4_b` y `bfloat8_b`). No es un modelo nuevo: es un artefacto de despliegue que empaqueta los pesos en mosaicos (tiles) Tensix para su carga directa con `tensix-runner` o `tt-metal`/`ttnn`.

El modelo base Qwen3-1.7B es un transformer denso causal de 1.7 B de parámetros (1.4 B sin embeddings), 28 capas, atención con GQA (16 cabezas Q, 8 KV) y ventana de contexto de 32.768 tokens. Soporta conmutación entre modo razonamiento (thinking) y modo directo, tool calling y más de 100 idiomas según la documentación de Qwen.

Su relevancia radica en que demuestra la cuantización a 4 y 8 bits en bloque específica para hardware Tenstorrent, con métricas de divergencia (KL a BF16) y rendimiento energético publicadas en Blackhole p300c. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), cuantizado a bloques Tensix `bfloat4_b`/`bfloat8_b` |
| Parametros totales | 1.7 B (1.4 B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat4_b` + `bfloat8_b` (carpeta `bfp4-packed/`); solo `bfloat8_b` (carpeta `bfp8-packed/`); resto de tensores en BF16 |
| Idiomas soportados | La model card del modelo base declara más de 100 idiomas; los tags del repo indican `en` y `ko` (los benchmarks KL se evaluaron en inglés y coreano) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Tensix tiles empaquetados (safetensors); descomprimibles a BF16 con `tensix_bfp.packed unpack` |

Tamaño de las carpetas empaquetadas: 2.402 GB (`bfp4-packed/`) y 2.758 GB (`bfp8-packed/`).

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 28 capas con atención por grupos (GQA: 16 cabezas de query y 8 de key/value) y 32.768 tokens de contexto. Qwen3 se entrenó en dos fases (preentrenamiento y postentrenamiento) e incorpora un modo de razonamiento con etiquetas think que puede activarse o desactivarse dentro del mismo modelo. La model card del modelo base menciona mejoras en alineación con preferencias humanas, capacidades de agente y soporte multilingüe, pero no detalla el número de tokens de entrenamiento ni la composición del dataset en la información disponible.

La contribución de Xylolabs es la cuantización en bloque a formatos nativos de Tensix. En `bfp4-packed/` se cuantizan a `bfloat4_b` las proyecciones gate y up del MLP, a `bfloat8_b` la atención y la proyección down del MLP, y el resto de tensores permanecen en BF16. En `bfp8-packed/` toda la atención y el MLP usan `bfloat8_b`. La divergencia media KL frente a BF16 es de 0,04263 para `bfp4-packed/` (medida sobre 16.240 posiciones en inglés y coreano) y de 0,0016 para `bfp8-packed/`. La decodificación greedy reproduce la salida de Transformers en 32/32 casos en la mayoría de configuraciones y 31+1/32 en `bfp8` con 1 chip, con PCC mínimo por capa de al menos 0,999947.

## Capacidades

- Generación de texto causal en modo directo y en modo razonamiento con etiquetas think.
- Razonamiento matemático y lógico, con mejoras declaradas por Qwen frente a QwQ en modo thinking.
- Generación de código y seguimiento de instrucciones.
- Tool calling y function calling en ambos modos (thinking y no thinking).
- Capacidades de agente y razonamiento multi-paso según la documentación de Qwen3.
- Multilingüe: más de 100 idiomas y dialectos según el modelo base; los tags del repo restringen el foco a inglés y coreano.
- No se declaran capacidades de visión ni audio en esta ficha.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el artefacto está pensado para cargarse directamente con `tensix-runner` sobre Blackhole (TT-QuietBox 2) o hardware Tensix compatible, usando los formatos `bfloat4_b`/`bfloat8_b` nativos del chip.
- Inferencia de baja potencia en el borde: con 68,3 W y 0,346 J/token en `bfp4-packed/` a 1 chip, es adecuado para entornos con presupuesto energético restringido donde se prioriza eficiencia sobre latencia mínima.
- Asistentes conversacionales multi-turno: los 32.768 tokens de contexto permiten mantener historiales largos de conversación y documentos de referencia en el prompt.
- Generación de código asistida en local: el modelo base soporta tool calling, lo que permite integrarlo en flujos de autocompletado o revisión de código ejecutados en hardware propio.
- Razonamiento matemático por lotes: el modo thinking con etiquetas think permite resolver problemas paso a paso en pipelines offline donde no importa la latencia interactiva.
- Evaluación de cuantización en hardware alternativo: útil para investigadores que comparan la fidelidad de `bfloat4_b` frente a `bfloat8_b` usando las métricas KL publicadas y el código de `tensix-bfp-gptq`.
- Prototipado de agentes con herramientas: el soporte de function calling en modo no thinking permite construir agentes ligeros con latencia reducida.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, reloj de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 10.049,47 | 178,04 | 140,94 | 197,30 | 68,3 | 0,346 |
| `bfp4-packed/` | 2 | 10.015,56 | 230,64 | 187,95 | 254,79 | 110,5 | 0,433 |
| `bfp4-packed/` | 4 | 7.752,57 | 206,49 | 170,13 | 223,03 | 184,7 | 0,828 |
| `bfp8-packed/` | 1 | 6.411,89 | 158,44 | 131,13 | 172,67 | 69,6 | 0,403 |
| `bfp8-packed/` | 2 | 10.051,21 | 217,54 | 177,83 | 237,90 | 119,7 | 0,503 |
| `bfp8-packed/` | 4 | 9.880,00 | 192,74 | 166,15 | 227,79 | 194,1 | 0,852 |

Fidelidad de cuantización:

| Carpeta | Formato | Tamaño empaquetado (GB) | KL medio a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b` (gate/up MLP) + `bfloat8_b` (atención y down MLP) | 2,402 | 0,04263 |
| `bfp8-packed/` | `bfloat8_b` (atención y MLP) | 2,758 | 0,0016 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c; la model card menciona también Wormhole como marca de Tenstorrent). No está pensado para GPU convencionales.
- VRAM estimada: no aplica en el sentido habitual; el modelo se ejecuta sobre memoria del chip Tensix. El tamaño empaquetado es de 2,402 GB (`bfp4-packed/`) y 2,758 GB (`bfp8-packed/`).
- Configuraciones probadas: 1, 2 y 4 chips. El mejor rendimiento sostenido se obtiene con 2 chips (254,79 tok/s en `bfp4`).
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) y `tt-metal`/`ttnn 0.83.0`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el consumo oscila entre 68,3 W (1 chip) y 194,1 W (4 chips).
- No cabe en GPU de consumo: el formato de pesos es específico de Tensix, aunque puede desempaquetarse a BF16 con `tensix_bfp.packed unpack` para su uso en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| Qwen3-1.7B-Tenstorrent-Tensix-BFP4 (este) | 1,7 B | 32.768 | Tensix `bfloat4_b`/`bfloat8_b`, Blackhole | Apache 2.0 |
| Qwen/Qwen3-1.7B (base) | 1,7 B | 32.768 | BF16/FP16, GPU y CPU | Apache 2.0 |
| Cuantizaciones GGUF de Qwen3-1.7B | 1,7 B | 32.768 | GGUF (Q4/Q8), llama.cpp | Apache 2.0 |

Comparativa de rendimiento entre estas alternativas: no disponible en la información proporcionada. La ventaja declarada de esta versión es la ejecución nativa en Tensix con métricas de energía por token, algo que las alternativas orientadas a GPU no ofrecen.

## Limitaciones y advertencias

- Es un proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc., según la propia model card.
- Los pesos están en formato Tensix empaquetado; no son cargables directamente en Transformers sin descomprimir a BF16.
- La cuantización `bfp4-packed/` introduce una divergencia KL media de 0,04263 frente a BF16, superior a la de `bfp8-packed/` (0,0016); para tareas sensibles a la precisión conviene usar `bfp8`.
- La evaluación de KL se limitó a inglés y coreano (16.240 posiciones); el comportamiento en otros idiomas no está verificado en esta ficha.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos para esta cuantización; hereda los del modelo base Qwen3-1.7B.
- Licencia Apache 2.0 permite uso comercial, pero el aviso de marcas de Tenstorrent debe respetarse.
- El número de descargas (46) y likes (0) indica adopción muy temprana; no hay evidencia de uso en producción.
- La model card advierte de posibles repeticiones infinitas en el modelo base si no se ajustan los parámetros de muestreo recomendados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-1.7b-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
