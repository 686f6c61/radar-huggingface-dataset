# Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP es un paquete de pesos cuantizados de mistralai/Ministral-3-14B-Instruct-2512-BF16, publicado por Xylolabs para su ejecución en aceleradores Tenstorrent Wormhole y Blackhole (arquitectura Tensix). Se trata de un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., que adapta un modelo de lenguaje de 14B parámetros a un formato de bloque en coma flotante (block floating point) compatible con tt-metal/ttnn y con el runner tensix-runner.

El paquete incluye únicamente el decodificador de texto: la parte de visión del modelo base ha sido omitida. Se ofrecen dos variantes empaquetadas, `text-bfp4-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en BF16, 10,593 GB) y `text-bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en BF16, 15,627 GB). La relevancia de esta ficha radica en que permite ejecutar un modelo de 14B con licencia Apache 2.0 sobre NPUs de Tenstorrent con métricas de rendimiento y consumo energético medidas por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (decodificador de texto; visión omitida) |
| Parametros totales | 14B (según nombre del modelo y modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP) y `bfloat8_b` (atención/MLP); resto en BF16 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en formato Tensix (unpack a BF16 con tensix_bfp.packed) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 14B parámetros de Mistral AI, ajustado para instrucciones (Instruct) con fecha de corte 2512. Xylolabs no entrena el modelo: cuantiza los pesos del decodificador de texto mediante block floating point en bloques `bfloat4_b` y `bfloat8_b` para que encajen en la memoria y el flujo de ejecución de los chips Tensix. El proceso de cuantización es de tipo GPTQ (según el repositorio tensix-bfp-gptq), y el autor reporta una divergencia KL media de 0,01849 para la variante BFP4 y de 0,00046 para la BFP8, medida sobre 12.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa: las mediciones se realizan con MTP (multi-token prediction) desactivado.

## Capacidades

- Generación de texto en 11 idiomas (inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe).
- Instrucciones conversacionales (variante Instruct del modelo base).
- Razonamiento y generación de código heredados del modelo base Mistral.
- No incluye visión: el decodificador de texto se empaqueta sin el codificador de imagen del modelo base.
- Soporte de tool calling y agentes: no disponible en la información proporcionada para esta cuantización.
- Modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en hardware Tenstorrent: despliegue del modelo en Wormhole o Blackhole (por ejemplo, TT-QuietBox 2 con 1, 2 o 4 chips) usando tensix-runner, con throughput medido de 20,77 a 28,86 tok/s en generación.
- Evaluación de cuantización BFP: comparación de las variantes BFP4 y BFP8 para medir el compromiso entre tamaño (10,593 GB frente a 15,627 GB), calidad (KL 0,01849 frente a 0,00046) y velocidad.
- Asistentes conversacionales multilingües: el modelo cubre 11 idiomas, lo que permite atender consultas en español, francés, alemán, árabe o japonés con un único despliegue.
- Procesamiento de texto por lotes en entornos con restricciones energéticas: las mediciones del autor reportan 3,222 J/token en BFP4 con un chip y 70,6-74,8 W de consumo, útil para cargas donde la eficiencia energética es crítica.
- Investigación en formatos block floating point: el paquete sirve como referencia reproducible para estudiar el impacto de `bfloat4_b` en capas MLP frente a `bfloat8_b` en atención.
- Generación de código y documentación técnica: al heredar las capacidades Instruct del modelo base, puede integrarse en pipelines de asistencia a desarrolladores sobre NPUs Tenstorrent.
- Prototipado de agentes con contexto medio: aunque no se documenta la ventana de contexto, el modelo base de 14B es adecuado para tareas de razonamiento de varios pasos en entornos de laboratorio.

## Benchmarks y rendimiento

El autor publica métricas de rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada simple, MTP desactivado, ttnn 0.83.0, tensix-runner 2b70968; TP4 con FABRIC_1D_RING). Todas las filas coinciden con la referencia FP32 en 32/32 pasos greedy (PCC mínimo por capa ≥ 0,999968).

| Variante | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-bfp8-packed | 1 | 3.173,27 | 20,77 | 19,78 | 20,66 | 70,6 | 3,420 |
| text-bfp8-packed | 2 | 3.929,34 | 25,03 | 23,65 | 24,90 | 120,2 | 4,826 |
| text-bfp8-packed | 4 | 4.211,81 | 28,72 | 26,89 | 28,55 | 203,3 | 7,123 |
| text-bfp4-packed | 1 | 3.179,01 | 23,32 | 22,07 | 23,23 | 74,8 | 3,222 |
| text-bfp4-packed | 2 | 3.955,53 | 25,42 | 24,00 | 25,27 | 117,9 | 4,665 |
| text-bfp4-packed | 4 | 4.238,19 | 28,86 | 27,01 | 28,67 | 200,6 | 6,997 |

Calidad de cuantización (KL media sobre 12.104 posiciones):

| Variante | Tamaño empaquetado (GB) | KL media |
|---|---:|---:|
| text-bfp4-packed | 10,593 | 0,01849 |
| text-bfp8-packed | 15,627 | 0,00046 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (chips Tensix). El autor mide sobre Blackhole `p300c` (180 W TDP).
- VRAM: no aplica VRAM de GPU; el modelo se ejecuta en memoria de los chips Tensix. Tamaño empaquetado: 10,593 GB (BFP4) o 15,627 GB (BFP8); el repositorio completo ocupa 23,5 GB.
- Configuraciones validadas: 1, 2 o 4 chips Blackhole (TT-QuietBox 2), con paralelismo tensorial TP4 sobre FABRIC_1D_RING.
- GPU de consumo: no compatible de forma nativa; el formato Tensix requiere tensix-runner. Es posible desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` para ejecutar en GPUs convencionales, aunque no se documentan requisitos de VRAM para ese caso.
- Despliegue: tensix-runner (versión 2b70968 o posterior), ttnn 0.83.0, tt-metal y tt-forge. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20,77-28,86 tok/s en generación (tg128) y 3.173-4.238 tok/s en prefill (pp512), según variante y número de chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Ministral-3-14B-Tensix-BFP4-MLP | 14B | no disponible | Tensix BFP4/BFP8, NPU Tenstorrent | Apache 2.0 | Hugging Face (97 descargas) |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible | BF16, GPU/CPU | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo base (GPTQ/AWQ/GGUF) | 14B | no disponible | GPU/CPU | Apache 2.0 | no disponible en la información proporcionada |

La comparativa se limita al modelo base y a cuantizaciones genéricas; no se dispone de datos de otros modelos de 14B en la información proporcionada.

## Limitaciones y advertencias

- Solo decodificador de texto: la visión del modelo base está omitida, por lo que no admite entradas de imagen.
- La variante BFP4 introduce una divergencia KL de 0,01849, notablemente mayor que la BFP8 (0,00046); puede degradar la calidad en tareas sensibles.
- Requiere hardware Tenstorrent y tensix-runner 2b70968 o posterior; no es ejecutable directamente en GPUs sin desempaquetado previo.
- La licencia Apache 2.0 del modelo base añade la restricción de no usar el modelo de forma que infrinja derechos de terceros, incluidos derechos de propiedad intelectual.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan sesgos conocidos, riesgo de alucinación ni límites de contexto específicos en la información disponible.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Las métricas de rendimiento provienen del autor y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del autor: BENCHMARKS.md (referenciado en la model card, sin URL directa en la información proporcionada)
