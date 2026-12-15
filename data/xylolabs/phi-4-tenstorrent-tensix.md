# Xylolabs/phi-4-Tenstorrent-Tensix

## Resumen

Phi-4-Tenstorrent-Tensix es una cuantización y reempaquetado de los pesos de microsoft/phi-4 realizada por Xylolabs para su ejecución nativa sobre aceleradores Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo: mantiene la arquitectura y el comportamiento del Phi-4 original, pero transforma los tensores a un formato de bloques en coma flotante (block floating point, BFP) con disposición en baldosas (tiles) compatible con la pila tt-metal/ttnn y con el runtime tensix-runner.

Se distribuye en dos variantes: BFP8 (atención y MLP en bfloat8_b, resto en bf16, 16,544 GB) y BFP4 (gate/up del MLP y atención en bfloat4_b, down del MLP en bfloat8_b, resto en bf16, 11,563 GB). La variante BFP8 reporta una divergencia media de KL de 0,00071 frente a BF16, mientras que BFP4 sube a 0,02224, lo que permite elegir entre fidelidad y huella de memoria.

El interés actual del repositorio es la disponibilidad de pesos listos para NPU de Tenstorrent con métricas de rendimiento medidas sobre Blackhole (TT-QuietBox 2), algo poco habitual en el ecosistema open source, donde la mayoría de cuantizaciones se orientan a GPU NVIDIA o CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de microsoft/phi-4), con pesos reempaquetados en tiles Tensix |
| Parametros totales | No disponible en la información proporcionada (hereda los de microsoft/phi-4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de microsoft/phi-4) |
| Tipos de cuantizacion | Block floating point: bfloat8_b y bfloat4_b (BFP8 y BFP4), con capas residuales en bf16 |
| Idiomas soportados | Inglés (etiqueta oficial `en`); las métricas de KL se evaluaron también sobre coreano |
| Licencia | MIT |
| Formato de pesos | Safetensors con tiles Tensix empaquetados (`bfp8-packed/`, `bfp4-packed/`); descomprimibles a rejilla BF16 safetensors |

## Arquitectura y entrenamiento

El modelo no ha sido reentrenado: es una transformación de los pesos de microsoft/phi-4. La arquitectura subyacente es la de Phi-4, un transformer decoder-only denso, y el trabajo de Xylolabs consiste en aplicar una cuantización de bloques en coma flotante (BFP) con empaquetado en baldosas específico para la matriz de cómputo Tensix. La cuantización se realizó mediante la herramienta tensix-bfp-gptq, que produce pesos directamente consumibles por tt-metal/ttnn y tt-forge.

La variante BFP8 cuantiza atención y MLP en bfloat8_b dejando el resto en bf16; la BFP4 baja atención y las proyecciones gate/up del MLP a bfloat4_b y mantiene la proyección down del MLP en bfloat8_b. La fidelidad se midió con divergencia KL frente a BF16 sobre 16.280 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat. En dispositivo, 32 tokens greedy coinciden con transformers sobre los mismos pesos dentro de un paso de bfloat16, y las capas 0, 20 y 39 alcanzan PCC >= 0,99999.

No se documenta en la información disponible ningún proceso de RLHF, DPO ni datos de entrenamiento adicionales: todo ello corresponde al modelo base.

## Capacidades

- Generación de texto en inglés, heredada de Phi-4.
- Razonamiento y matemáticas (capacidades del modelo base; no se aportan benchmarks específicos en este repositorio).
- Generación de código (capacidad del modelo base).
- Conversación con plantilla de chat, validada en las métricas de KL.
- Inferencia en dispositivo sobre NPU Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Desempaquetado a rejilla BF16 para su uso con transformers o tt-transformers.
- No se documenta soporte de tool calling, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Inferencia en NPU Tenstorrent: despliegue de Phi-4 sobre Wormhole o Blackhole usando tensix-runner, aprovechando los pesos ya empaquetados en tiles y evitando conversiones en tiempo de ejecución.
- Evaluación de cuantización BFP: comparación directa entre BFP8 (KL 0,00071) y BFP4 (KL 0,02224) para decidir el compromiso entre fidelidad y memoria en un pipeline de producción.
- Servicio de chat en inglés de baja potencia: la variante BFP8 consume 74,9 W en decodificación sobre un chip Blackhole, adecuada para entornos con restricciones energéticas.
- Prototipado en tt-forge/tt-metal: uso de los pesos como referencia para validar kernels o modelos compilados en la pila de Tenstorrent.
- Investigación en formatos de bloque: el repositorio sirve como caso reproducible de cuantización GPTQ con formatos bfloat8_b/bfloat4_b y métricas KL publicadas.
- Despliegue híbrido: descomprimir a rejilla BF16 con tensix_bfp.packed unpack para ejecutar el mismo modelo en transformers y comparar salidas con la ejecución en NPU.

## Benchmarks y rendimiento

Rendimiento medido en un chip Blackhole de una placa p300c (TT-QuietBox 2), batch 1, decodificación trazada sin MTP, relojes de fábrica, media de 3 ejecuciones con tensix-runner (commit 5fd3503) sobre TT-NN 0.83.0:

| Metrica | BFP8 packed |
|---|---|
| Prefill pp512 (tok/s) | 2.534 |
| Primer token con prompt de 512 tokens (ms) | 202,1 |
| Decode tg128 (tok/s) | 18,9 |
| Decode a profundidad 4096 (tok/s) | 17,7 |
| Potencia en decode (W) | 74,9 |

Fidelidad frente a BF16:

| Variante | Tamano (GB) | KL media |
|---|---:|---:|
| BFP4 packed | 11,563 | 0,02224 |
| BFP8 packed | 16,544 | 0,00071 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; el rendimiento publicado corresponde a un chip Blackhole de placa p300c (TT-QuietBox 2).
- Memoria: 16,544 GB para BFP8 y 11,563 GB para BFP4 en disco; el repositorio completo ocupa 26,0 GB.
- No está pensado para GPU consumer: los pesos están en formato de tiles Tensix, no en GGUF ni safetensors estándar.
- Software: tensix-runner (commit e4361257 o posterior), TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0.
- Despliegue alternativo: descomprimir a rejilla BF16 y ejecutar con transformers o tt-transformers en el hardware que corresponda.
- Latencia y throughput: 202,1 ms hasta el primer token con prompt de 512 tokens; 18,9 tok/s en decode tg128 y 17,7 tok/s a profundidad 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/phi-4-Tenstorrent-Tensix (BFP8) | Heredados de phi-4 | No disponible | MIT | NPU Tenstorrent Wormhole/Blackhole | Cuantización BFP8/BFP4 con tiles Tensix |
| microsoft/phi-4 | No disponible en la información | No disponible | MIT | GPU/CPU genéricos | Modelo base en BF16 |
| Cuantizaciones GGUF de phi-4 | Heredados de phi-4 | No disponible | MIT | CPU y GPU consumer | Formato GGUF, no compatible con Tensix |

No se dispone de datos de benchmarks de calidad para establecer una comparación de rendimiento frente a otras cuantizaciones de Phi-4.

## Limitaciones y advertencias

- Solo inglés como idioma oficial; las métricas de KL incluyen coreano, pero no hay garantía de calidad multilingüe.
- La variante BFP4 introduce una divergencia KL de 0,02224, notablemente mayor que BFP8 (0,00071); para tareas sensibles conviene BFP8 o BF16.
- Los pesos están empaquetados en tiles Tensix: no son cargables directamente por transformers, llama.cpp, vLLM ni Ollama sin desempaquetar.
- Dependencia de versiones concretas de tensix-runner, TT-NN, KMD y firmware; cambios de versión pueden romper la compatibilidad.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- Riesgo de alucinación y sesgos heredados de microsoft/phi-4; no se documentan evaluaciones de seguridad en este repositorio.
- Las métricas de rendimiento corresponden a un único chip Blackhole con batch 1; no hay datos para Wormhole ni para lotes mayores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/phi-4
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
