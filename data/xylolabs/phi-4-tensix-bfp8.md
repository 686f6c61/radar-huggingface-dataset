# Xylolabs/phi-4-Tensix-BFP8

## Resumen

phi-4-Tensix-BFP8 es una cuantización en bloque (block floating point, BFP) del modelo microsoft/phi-4, empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc. El objetivo es ejecutar un modelo de 14.700 millones de parámetros en hardware de inferencia de bajo consumo (Blackhole p300c con límite de placa de 180 W) usando formatos bfloat8_b y bfloat4_b propios de la arquitectura Tensix.

La relevancia de esta ficha radica en que no es un checkpoint estándar de transformers: los pesos están empaquetados para el stack tt-metal/ttnn/tt-forge y se ejecutan con `tensix-runner`, no con vLLM o llama.cpp. El repositorio ocupa 26,0 GB e incluye dos variantes: `bfp8-packed/` (16,544 GB, atención y MLP en bfloat8_b, resto en bf16) y `bfp4-packed/` (11,563 GB, gate/up del MLP en bfloat4_b, down en bfloat8_b, resto en bf16). La ficha se centra en la variante BFP8, que es la que da nombre al repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base microsoft/phi-4); pesos empaquetados en formatos Tensix BFP |
| Parametros totales | No disponible en la información proporcionada (el recuento de parámetros del hub está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat8_b` y `bfloat4_b` (empaquetado), con capas residuales en `bf16`; desempaquetado a BF16 mediante `tensix-bfp-gptq` |
| Idiomas soportados | Inglés (`en`); la evaluación KL del autor incluye también texto en coreano |
| Licencia | MIT (coincide con la del modelo base; modificaciones anotadas en `NOTICE`) |
| Formato de pesos | Pesos empaquetados Tensix (`bfp8-packed/`, `bfp4-packed/`); etiqueta del hub `safetensors`; conversión a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/phi-4, un transformer decoder-only. Esta publicación no reentrena el modelo: aplica una cuantización post-entrenamiento en formato block floating point adaptada a los bloques de cómputo Tensix. En la variante BFP8, las capas de atención y de MLP se almacenan en `bfloat8_b` y el resto de tensores permanece en `bf16`; en la variante BFP4, las proyecciones gate y up del MLP bajan a `bfloat4_b`, la proyección down del MLP queda en `bfloat8_b` y el resto en `bf16`.

La calidad de la cuantización se mide con divergencia KL frente al modelo original sobre 16.280 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat. La variante BFP8 obtiene una KL media de 0,00071, mientras que BFP4 sube a 0,02224. El autor reporta además coincidencia de decodificación greedy-32 con transformers en 1 y 2 chips (32/32 en BFP8, 31+1/32 en BFP4) y una PCC por capa de al menos 0,999992. No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés con el comportamiento heredado de phi-4 (razonamiento, matemáticas y código), sujeto a la degradación introducida por la cuantización.
- Ejecución en NPU Tensix (Wormhole y Blackhole) mediante el stack tt-metal/ttnn/tt-forge y el runner `tensix-runner`.
- Decodificación trazada en modo plano con MTP desactivado en las mediciones publicadas.
- Desempaquetado a BF16 para inspección o ejecución fuera del hardware Tensix con `tensix-bfp-gptq`.
- Soporte de plantilla de chat en la evaluación de calidad (texto plano y chat-templated).
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia de bajo consumo en Blackhole: desplegar phi-4 en una TT-QuietBox 2 con límite de placa de 180 W, donde la variante BFP8 rinde 1.916,99 tokens/s en prefill de 512 tokens y 30,12 tokens/s en generación de 128 tokens con un solo chip, consumiendo 88,8 W (3,007 J/token).
- Servicio multichip con tensor parallelism: escalar a 2 o 4 chips Blackhole para aumentar el throughput de generación (hasta 65,25 tokens/s en tg128 con 4 chips en BFP4), útil en entornos de laboratorio con varias NPU disponibles.
- Evaluación de cuantización en hardware emergente: usar las métricas KL y la coincidencia greedy frente a transformers para validar que una cuantización BFP es aceptable antes de llevarla a producción en NPU.
- Investigación en formatos block floating point: comparar BFP8 (KL 0,00071, 16,544 GB) frente a BFP4 (KL 0,02224, 11,563 GB) para estudiar el compromiso entre huella de memoria y fidelidad.
- Prototipado de asistentes de texto en inglés sobre hardware Tenstorrent: aprovechar las capacidades de razonamiento y código de phi-4 en un entorno de desarrollo con `tensix-runner` y kernels personalizados.
- Conversión y auditoría de pesos: desempaquetar a BF16 con `tensix-bfp-gptq` para inspeccionar tensores, verificar la PCC por capa o reempaquetar con otros parámetros de cuantización.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de 180 W, batch 1, decodificación trazada plana con MTP desactivado, TT-NN 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.484,35 | 40,36 | 37,10 | 41,12 | 87,0 | 2,115 |
| `bfp8-packed/` | 1 | 1.916,99 | 30,12 | 27,82 | 29,52 | 88,8 | 3,007 |
| `bfp4-packed/` | 2 | 3.433,64 | 61,64 | 58,84 | 67,15 | 159,2 | 2,371 |
| `bfp4-packed/` | 4 | 4.381,77 | 65,25 | 54,18 | 64,36 | 234,2 | 3,639 |

Calidad de cuantización (KL media sobre 16.280 posiciones en inglés y coreano):

| Variante | Tamaño empaquetado (GB) | KL media |
|---|---:|---:|
| BFP4 | 11,563 | 0,02224 |
| BFP8 | 16,544 | 0,00071 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (mediciones en Blackhole p300c, TT-QuietBox 2).
- VRAM: no aplica en el sentido convencional; el modelo se ejecuta en memoria de la NPU. El tamaño empaquetado es de 16,544 GB en BFP8 y 11,563 GB en BFP4, y el repositorio completo ocupa 26,0 GB.
- No está pensado para GPU consumer (RTX 4090 u otras); requiere el stack Tensix.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download`; desempaquetado a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: según la tabla anterior, entre 30,12 y 65,25 tokens/s en tg128 según variante y número de chips, con consumo de 87,0 a 234,2 W y entre 2,115 y 3,639 J/token.
- Compatibilidad de versiones: las mediciones se hicieron con commits concretos de `tensix-runner` (`ce67aea`, `f80b900`, `c8ea506`) y `tensix-kernels` (`02d7470`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/phi-4-Tensix-BFP8 (BFP8) | No disponible (base phi-4) | No disponible | Tensix BFP empaquetado, 16,544 GB | MIT | NPU Tensix (Wormhole/Blackhole) |
| Xylolabs/phi-4-Tensix-BFP4 | No disponible (base phi-4) | No disponible | Tensix BFP empaquetado, 11,563 GB | MIT | NPU Tensix (Wormhole/Blackhole) |
| microsoft/phi-4 | No disponible en la información proporcionada | No disponible | Safetensors BF16 | MIT | GPU/CPU estándar |
| Cuantizaciones GGUF/AWQ de phi-4 | No disponible en la información proporcionada | No disponible | GGUF, AWQ, etc. | MIT (heredada) | GPU consumer y CPU |

La comparativa se limita a lo documentado en esta ficha; no se dispone de datos de rendimiento de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo se ejecuta de forma nativa en NPU Tenstorrent Tensix; no es un checkpoint utilizable directamente con transformers, vLLM, llama.cpp u Ollama sin desempaquetar a BF16.
- La cuantización BFP8 introduce una divergencia KL media de 0,00071 y BFP4 de 0,02224 frente al modelo original; en BFP4 la coincidencia greedy-32 cae a 31+1/32.
- El modelo está etiquetado únicamente para inglés; aunque la evaluación KL incluye coreano, no se garantiza calidad multilingüe.
- Riesgo de alucinación heredado de phi-4, no cuantificado en la información disponible.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las mediciones de rendimiento dependen de commits concretos de `tensix-runner`, `tensix-kernels` y de la versión TT-NN 0.83.0; otras versiones pueden variar.
- El recuento de parámetros del hub está sin verificar y no debe usarse para estimar VRAM ni tamaño de pesos.
- La licencia MIT permite uso comercial, pero las modificaciones deben reflejarse en `NOTICE` y se debe citar microsoft/phi-4.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tensix-BFP8
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
