# Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tensix-BFP4-MLP es una versión cuantizada de Qwen/Qwen2.5-7B-Instruct empaquetada en formato de tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y su objetivo es permitir la ejecución del modelo de 7B parámetros sobre hardware Tensix con pesos en block floating point (bfloat4_b y bfloat8_b) en lugar de los formatos habituales de GPU.

El repositorio contiene dos variantes empaquetadas: `bfp4-packed/` (MLP en bfloat4_b, atención en bfloat8_b, resto en bf16, 6,269 GB) y `bfp8-packed/` (atención y MLP en bfloat8_b, resto en bf16, 9,121 GB). La variante BFP4 reduce el tamaño a menos de la mitad respecto a los pesos BF16 originales, con una divergencia media de KL de 0,0470 frente a BF16 medida sobre 16.104 posiciones de texto en inglés y coreano; la BFP8 baja esa divergencia a 0,00158.

Su relevancia es práctica: ofrece un camino reproducible para servir un modelo instructivo de 7B en NPUs Tensix con métricas de rendimiento y consumo energético publicadas, algo poco frecuente en el ecosistema de cuantización para hardware no GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen2.5-7B-Instruct), cuantizada en block floating point para Tensix |
| Parametros totales | No disponible en la información proporcionada (el recuento del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | bfloat4_b (MLP en BFP4), bfloat8_b (atención en BFP4; atención y MLP en BFP8), bf16 para el resto |
| Idiomas soportados | Inglés (etiqueta `language: [en]`); la evaluación de KL incluye también coreano |
| Licencia | Apache 2.0 (igual que el modelo base) |
| Formato de pesos | Tiles Tensix empaquetados (safetensors, carpetas `bfp4-packed/` y `bfp8-packed/`); desempaquetado a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del Qwen2.5-7B-Instruct original, no un entrenamiento nuevo. Los pesos se convierten a block floating point con precisión diferenciada por bloque: en la variante BFP4 las capas MLP usan bfloat4_b, la atención usa bfloat8_b y el resto de parámetros permanecen en bf16; en la variante BFP8 tanto atención como MLP usan bfloat8_b. Los pesos se empaquetan como tiles Tensix, con una precisión por carpeta, para su ejecución directa en NPUs Wormhole y Blackhole mediante tt-metal, TT-NN y el runner tensix-runner.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones de decodificación especulativa; la model card indica que las mediciones de Blackhole se hicieron con decodificación trazada simple y MTP desactivado. La validación de fidelidad se realiza comparando la salida greedy con transformers: coincidencia de 31+1/32 en BFP4 (1, 2 y 4 chips) y 32/32 en BFP8, con un PCC mínimo por capa de 0,999813.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y matemáticas básicas propias de un modelo instructivo de 7B (no se documentan evaluaciones específicas en la información disponible).
- Generación de código y soporte de tool calling / function calling, según las capacidades del modelo base.
- Conversación multi-turno con formato instructivo de Qwen2.5.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner y tensix-kernels.
- Desempaquetado a BF16 para inspección o uso fuera de Tensix con tensix-bfp-gptq.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en esta ficha.

## Casos de uso

- Inferencia de bajo consumo en NPUs Tensix: desplegar el modelo en TT-QuietBox 2 (Blackhole) con la variante BFP4 para obtener hasta 102,11 tok/s sostenidos en 4 chips con 214,9 W, útil en entornos con restricciones energéticas.
- Servicio de chat en inglés en hardware no GPU: usar `bfp4-packed/` como backend de un asistente conversacional en inglés cuando no hay GPU disponible pero sí aceleradores Tenstorrent.
- Evaluación de cuantización BFP: comparar BFP4 y BFP8 frente a BF16 con las métricas de KL publicadas (0,0470 y 0,00158) para decidir el compromiso precisión/tamaño en un pipeline propio.
- Prototipado de pipelines de agentes y tool calling: aprovechar el formato instructivo del modelo base para probar flujos de function calling en un entorno Tensix antes de escalar a modelos mayores.
- Investigación en hardware abierto: reproducir los benchmarks de prefill (hasta 9.213,78 tok/s en 4 chips BFP4) y decode para estudiar escalado multi-chip en Blackhole.
- Desempaquetado y reutilización: convertir los tiles a BF16 con tensix-bfp-gptq para inspeccionar pesos, hacer fine-tuning ligero o servir el modelo en infraestructura estándar.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c 180 W TDP, batch 1, decodificación trazada simple, MTP desactivado):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| `bfp4-packed/` | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| `bfp4-packed/` | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| `bfp8-packed/` | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| `bfp8-packed/` | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

Fidelidad frente a BF16: divergencia media de KL de 0,0470 (BFP4) y 0,00158 (BFP8) sobre 16.104 posiciones de WikiText-2 test y Wikipedia en coreano. Coincidencia greedy con transformers: 31+1/32 en BFP4 (1, 2 y 4 chips) y 32/32 en BFP8, con PCC mínimo por capa de 0,999813. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole), no GPUs convencionales.
- Tamaño empaquetado: 6,269 GB para `bfp4-packed/` y 9,121 GB para `bfp8-packed/`; el repositorio completo ocupa 13,2 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c en TT-QuietBox 2, con potencias de 68,0 W a 225,2 W según variante y número de chips.
- VRAM en GPU: no disponible; el formato de tiles Tensix no está pensado para ejecución directa en GPU. Para GPU sería necesario desempaquetar a BF16 con tensix-bfp-gptq y usar el modelo base.
- Despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0 y tt-metal; descarga con `hf download` incluyendo `bfp4-packed/*`.
- Latencia y throughput: ver tabla de benchmarks (prefill hasta 9.213,78 tok/s y decode sostenido hasta 102,11 tok/s en 4 chips BFP4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Tensix-BFP4-MLP | No disponible (base 7B) | No disponible | Tensix Wormhole/Blackhole | Apache 2.0 | Hugging Face (22 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en esta ficha | GPU/CPU estándar | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct-Tensix-BFP8 (misma familia) | No disponible (base 7B) | No disponible | Tensix Wormhole/Blackhole | Apache 2.0 | Misma ficha, carpeta `bfp8-packed/` |

Frente al modelo base, esta versión reduce el tamaño de pesos de BF16 a 6,269 GB (BFP4) o 9,121 GB (BFP8) a costa de una divergencia de KL de 0,0470 o 0,00158 respectivamente, y cambia el hardware objetivo de GPU a NPU Tensix. No se dispone de comparativas con otras cuantizaciones (GPTQ, AWQ, GGUF) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia media de KL de 0,0470 frente a BF16 y una coincidencia greedy de 31+1/32; puede degradar tareas sensibles a precisión.
- El modelo está etiquetado solo para inglés (`language: [en]`), aunque la evaluación de KL incluyó coreano; no se garantiza calidad multilingüe.
- Los pesos están empaquetados como tiles Tensix y no son directamente utilizables en GPU o CPU sin desempaquetar a BF16 con tensix-bfp-gptq.
- Requiere toolchain específico (tt-metal, TT-NN 0.83.0, tensix-runner, tensix-kernels) y hardware Tenstorrent; no funciona con vLLM, llama.cpp u Ollama en su forma empaquetada.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parámetros del repo no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen2.5-7B-Instruct; no se documentan mitigaciones adicionales.
- Licencia Apache 2.0 con modificaciones anotadas en `NOTICE`; uso comercial permitido según los términos de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
