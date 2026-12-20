# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.1-8B-Instruct-Tenstorrent-Tensix es una exportación cuantizada de `meta-llama/Llama-3.1-8B-Instruct` preparada por Xylolabs para su ejecución sobre aceleradores Tenstorrent con núcleos Tensix (Blackhole y, por extensión del stack, Wormhole). No es un modelo nuevo: es el mismo transformer denso de 8.000 millones de parámetros de Meta, con los pesos reorganizados en formato "tile-packed block-floating-point" (`bfloat8_b` y `bfloat4_b`) para que el runtime `tensix-runner` y la librería `ttnn` los consuman directamente sin conversión en tiempo de carga.

El problema que resuelve es puramente de despliegue: los NPU de Tenstorrent no ejecutan `bf16` de forma nativa con el rendimiento esperado, y esta exportación ofrece dos niveles de precisión empaquetada (7,163 GB en `bfp4-packed` y 9,535 GB en `bfp8-packed`) con métricas de degradación medidas (KL medio de 0,02282 y 0,00085 respectivamente sobre 16.056 posiciones de WikiText-2 y Wikipedia en coreano). Es relevante para quien quiera servir un modelo de 8B en hardware Tenstorrent con trazabilidad de calidad y números de rendimiento publicados en Blackhole p300c.

La ficha se centra en el artefacto de despliegue; las capacidades del modelo subyacente (contexto de 128.000 tokens, tool calling, multilingüe en ocho idiomas) son las de Llama 3.1 8B Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), derivado de Llama 3.1 8B Instruct |
| Parametros totales | 8.000 millones (aproximadamente, según el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base; no se documenta en la model card de este export) |
| Tipos de cuantizacion | Block floating point empaquetado: `bfloat8_b`, `bfloat4_b` y `bf16` (capas residuales); dos carpetas: `bfp4-packed/` y `bfp8-packed/` |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | `safetensors` empaquetados en tiles (formato propietario de Xylolabs, requiere `tensix-runner` o desempaquetado con `tensix_bfp`) |

Detalle de las dos carpetas publicadas:

| Carpeta | Precisión | Tamano (GB) | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | MLP gate/up `bfloat4_b`; atención, MLP down y LM head `bfloat8_b`; resto `bf16` | 7,163 | 0,02282 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,535 | 0,00085 |

El KL se mide sobre 16.056 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano).

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct: un transformer decoder-only denso con atención por grupos (GQA), RoPE, normalización RMSNorm y activaciones SwiGLU en el MLP. Meta lo entrenó con un corpus muy amplio (la model card original de Llama 3.1 reporta del orden de 15 billones de tokens) y lo alineó con SFT, RLHF y DPO. Esta exportación no añade entrenamiento: es una transformación de los pesos para el formato de bloque flotante de Tenstorrent, generada con el pipeline `tensix-bfp-gptq` de Xylolabs.

La innovación técnica está en el empaquetado: los pesos se almacenan en tiles con exponente compartido por bloque (`bfloat8_b` = 8 bits con exponente común, `bfloat4_b` = 4 bits con exponente común), en lugar de cuantización entera tipo GPTQ/AWQ. La cuantización es selectiva: en `bfp4-packed` solo el gate y el up del MLP bajan a 4 bits, mientras que atención, down-projection y LM head se quedan en 8 bits y el resto en `bf16`. El KL medio de 0,02282 frente a 0,00085 de la variante de 8 bits cuantifica el coste de esa agresividad. Los pesos se pueden desempaquetar a `bf16` para usarlos con Transformers mediante `python -m tensix_bfp.packed unpack`.

## Capacidades

- Generación de texto en ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Razonamiento y respuesta a instrucciones heredados de Llama 3.1 8B Instruct.
- Generación de código y matemáticas a nivel de un modelo de 8B.
- Tool calling y function calling, con plantilla de chat de Llama 3.1.
- Uso en agentes y razonamiento multi-paso, limitado por el tamaño del modelo.
- Ventana de contexto larga (hasta 128.000 tokens en el modelo base).
- No tiene visión ni audio: es un modelo exclusivamente de texto.
- Ejecución específica sobre NPU Tenstorrent mediante `tensix-runner`; no se distribuye como GGUF ni como safetensors estándar listo para `transformers` sin desempaquetar.

## Casos de uso

- Inferencia en NPU Tenstorrent en entornos de borde o centros de datos con Blackhole o Wormhole: el export permite servir un 8B Instruct en una o varias tarjetas con `tensix-runner`, con throughput medido de 60,67 tok/s en una Blackhole p300c y 114,31 tok/s en configuración TP4 con `bfp4-packed`.
- Asistentes conversacionales multilingües: la ventana de 128.000 tokens del modelo base y el soporte de ocho idiomas permiten mantener conversaciones largas con contexto documental en español, alemán, francés, etc.
- Generación de código asistida en pipelines internos: el soporte de tool calling y la plantilla de chat de Llama 3.1 permiten integrarlo en flujos de revisión o autocompletado donde el hardware disponible sea Tenstorrent.
- Resumen y extracción de información sobre documentos largos: aprovechando el contexto extendido para procesar contratos, informes o artículos completos en una sola pasada.
- Clasificación y enrutado de consultas en un sistema multi-modelo: por su tamaño (7,16 GB en `bfp4-packed`), cabe en una única tarjeta y sirve como primera etapa antes de derivar a modelos mayores.
- Evaluación de cuantización en producción: las dos carpetas publicadas y sus valores de KL permiten comparar el impacto de `bfloat4_b` frente a `bfloat8_b` en una carga real antes de decidir el despliegue.
- Prototipado de aplicaciones de agentes en hardware Tenstorrent: útil para equipos que quieran validar flujos de tool calling y multi-step reasoning sin depender de GPU NVIDIA.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad tipo MMLU, HumanEval o GSM8K. Sí publica métricas de fidelidad de cuantización (KL medio) y de rendimiento en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.689 | 60,67 | 57,86 | 91,2 | 1,325 |
| `bfp4-packed/` | 2 (TP2) | 3.630 | 83,80 | 80,26 | 148,3 | 1,420 |
| `bfp4-packed/` | 4 (TP4) | 8.335 | 114,31 | 102,41 | 245,8 | 2,019 |
| `bfp8-packed/` | 1 | 3.153 | 49,35 | 49,31 | 88,7 | 1,568 |
| `bfp8-packed/` | 2 (TP2) | 3.848 | 77,30 | 66,96 | 150,6 | 1,710 |
| `bfp8-packed/` | 4 (TP4) | 7.035 | 104,48 | 94,34 | 246,9 | 2,242 |

Métricas de fidelidad de la cuantización:

| Carpeta | KL medio | Posiciones evaluadas |
|---|---:|---:|
| `bfp4-packed/` | 0,02282 | 16.056 (WikiText-2 y Wikipedia coreana) |
| `bfp8-packed/` | 0,00085 | 16.056 (WikiText-2 y Wikipedia coreana) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/tamaño en memoria: 7,163 GB de pesos para `bfp4-packed` y 9,535 GB para `bfp8-packed`, más el overhead de activaciones y KV cache (no cuantificado en la model card).
- Hardware objetivo: NPU Tenstorrent Tensix. Los benchmarks se han medido en Blackhole p300c (TT-QuietBox 2); el stack `tt-metal`/`ttnn` también cubre Wormhole, aunque no hay cifras publicadas para este export en Wormhole.
- Configuraciones validadas: 1 chip, 2 chips con tensor parallelism (TP2) y 4 chips con TP4. En `bfp4-packed` se usa 31+1/32 en 1 y 2 chips y 32/32 en 4 chips; en `bfp8-packed`, 32/32.
- No está pensado para GPU consumer: el formato empaquetado no es compatible con `llama.cpp`, Ollama, vLLM ni TGI sin desempaquetar a `bf16` y perder la ventaja de memoria.
- Despliegue: `tensix-runner` (versión `e4361257` o posterior) y `ttnn 0.83.0`. Para usar con Transformers hay que desempaquetar con `tensix_bfp.packed unpack` a `bf16`, lo que devuelve el modelo a ~16 GB en memoria.
- Rendimiento: entre 49 y 114 tokens/s en decodificación según carpeta y número de chips; prefill de 3.153 a 8.335 tokens/s en pp512; consumo de 88,7 a 246,9 W y entre 1,325 y 2,242 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-Tenstorrent-Tensix (`bfp4`/`bfp8`) | 8B | 128.000 (base) | safetensors empaquetados para Tensix | Llama 3.1 Community | Hugging Face, 78 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | safetensors `bf16` | Llama 3.1 Community | Hugging Face, oficial |
| Llama 3.1 8B Instruct en GGUF (p. ej. Q4_K_M) | 8B | 128.000 | GGUF | Llama 3.1 Community | Amplia disponibilidad, ecosistema llama.cpp/Ollama |

La diferencia frente al modelo original y a las cuantizaciones GGUF es el destino: este export solo es útil si el hardware es Tenstorrent. Frente a GGUF, la ventaja es la integración nativa con `ttnn` y las métricas de KL publicadas; la desventaja es la falta de portabilidad a GPU y CPU.

## Limitaciones y advertencias

- Hereda los sesgos y riesgos de alucinación de Llama 3.1 8B Instruct; la cuantización `bfloat4_b` en gate/up del MLP puede ampliar ligeramente esos errores (KL medio 0,02282).
- El formato empaquetado no es estándar: requiere `tensix-runner` `e4361257` o posterior, o desempaquetar a `bf16` con `tensix_bfp`. No hay soporte documentado en vLLM, TGI, llama.cpp ni Ollama.
- La licencia Llama 3.1 Community impone restricciones de uso comercial (política de uso aceptable, umbral de usuarios activos mensuales, obligación de atribución "Built with Llama").
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) específicos de este export; solo KL y rendimiento.
- El proyecto es una iniciativa comunitaria de Xylolabs, sin afiliación ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- El modelo es solo de texto; no soporta visión ni audio.
- No hay datos publicados de rendimiento en Wormhole ni de latencia bajo cargas concurrentes (los benchmarks son batch 1).
- El repo ocupa 15,6 GB porque incluye las dos carpetas; conviene descargar solo la variante necesaria con `--include`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
