# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix

## Resumen

Gemma 4 E2B es un modelo multimodal any-to-any desarrollado por el equipo Gemma de Google, publicado en 2026 junto con el informe técnico arXiv:2607.02770. Esta ficha concreta, Xylolabs/gemma-4-E2B-Tenstorrent-Tensix, no es el modelo original, sino una cuantización del mismo realizada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). El repositorio contiene los pesos empaquetados en formato de tiles Tensix, listos para cargarse con la herramienta tensix-runner.

La relevancia de esta variante radica en que demuestra la viabilidad de ejecutar un modelo multimodal de Google en hardware no-GPU, con un consumo medido de 48,6 W en decodificación sobre un chip Blackhole. Se ofrecen dos formatos de cuantización de bloque en coma flotante (BFP4 y BFP8), con métricas de divergencia KL frente al modelo BF16 de referencia, lo que permite evaluar la pérdida de calidad de forma cuantitativa antes de desplegar.

El repositorio ocupa 10,6 GB e incluye únicamente las carpetas empaquetadas (`bfp4-packed/` y `bfp8-packed/`); las versiones sin empaquetar se retiraron el 12 de diciembre de 2026. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (base: google/gemma-4-E2B); pesos cuantizados para NPU Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido decodificaciones a profundidad 4096 tokens) |
| Tipos de cuantizacion | BFP4 (MLP en bfloat4_b, atención en bfloat8_b, resto bf16); BFP8 (atención y MLP en bfloat8_b, resto bf16) |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tile bytes (`tensix_pack.json`, `quant4.json`); convertible a bf16 safetensors mediante `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B, un transformer multimodal any-to-any de Google cuyo informe técnico es arXiv:2607.02770. La información proporcionada no detalla el número de parámetros, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica la arquitectura interna (atención, capas MoE, torre de visión) más allá de que existe una torre de visión que todavía no se ejecuta en el dispositivo Tensix.

La contribución de Xylolabs es una cuantización de bloque en coma flotante (block floating point, BFP) aplicada por capas: en BFP4 las capas MLP usan bfloat4_b y la atención bfloat8_b; en BFP8 ambas usan bfloat8_b. El resto de pesos permanece en bf16. Los pesos se almacenan como tiles Tensix empaquetados, y la calidad se valida con la divergencia KL media frente al checkpoint BF16 sobre 8.176 posiciones de texto en inglés (WikiText-2 test) y coreano (Wikipedia en coreano), con un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto y conversación multimodal any-to-any (entrada y salida en múltiples modalidades según el pipeline declarado).
- Procesamiento de texto en inglés y coreano validado en la evaluación de cuantización.
- Inferencia en dispositivo Tensix con resultados idénticos a transformers: 32 tokens greedy coinciden y las capas 0, 17 y 34 alcanzan un PCC de al menos 0,99996.
- Decodificación trazada (traced decode) soportada por tensix-runner.
- La torre de visión no está operativa en el dispositivo: solo se admiten prompts de texto.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de bajo consumo en el borde: el formato BFP4 decodifica a 45,1 tok/s con 48,6 W en un chip Blackhole, adecuado para despliegues donde la eficiencia energética es crítica.
- Servicio de chat de texto en inglés o coreano: el modelo mantiene una KL media de 0,03708 (BFP4) frente a BF16, suficiente para conversación general con pérdida de calidad controlada.
- Prototipado en hardware Tenstorrent: permite validar pipelines con tensix-runner antes de invertir en GPUs, usando los mismos pesos que el modelo de Google.
- Evaluación de cuantización: los datos de KL y los benchmarks de prefill/decode permiten comparar BFP4 y BFP8 y elegir el equilibrio entre tamaño (8,585 GB frente a 9,364 GB) y fidelidad.
- Investigación en aceleradores NPU: sirve como referencia reproducible para estudiar el rendimiento de transformers multimodales en Tensix con decodificación trazada.
- Despliegue en clústeres de bajo consumo: con 8.024 tok/s de prefill (pp512) y 63,8 ms hasta el primer token, es viable para cargas por lotes pequeñas en entornos con restricciones térmicas o eléctricas.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de una placa p300c, batch 1, decodificación simple sin MTP, relojes de fábrica, media de 3 ejecuciones:

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BFP4 (`bfp4-packed/`) | 8.024 | 63,8 | 45,1 | 43,9 | 48,6 | 8,585 | 0,03708 |
| BFP8 (`bfp8-packed/`) | 7.747 | 66,1 | 42,4 | 41,4 | 54,0 | 9,364 | 0,00151 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole (probado en TT-QuietBox 2 con placa p300c).
- No está pensado para GPU convencional; para ejecutarlo en Transformers hay que desempaquetar a bf16 con `tensix_bfp.packed`, lo que requiere memoria suficiente para el checkpoint bf16 completo.
- Software: tensix-runner e4361257 o posterior, TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0.
- VRAM estimada: no aplica (no es un formato GPU); el tamaño empaquetado es de 8,585 GB (BFP4) y 9,364 GB (BFP8).
- Opciones de despliegue: tensix-runner sobre TT-NN; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia medidos: ver tabla de benchmarks (45,1 tok/s en decode BFP4, 63,8 ms de primer token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-Tenstorrent-Tensix (BFP4) | no disponible | no disponible | Tensix tiles BFP4/BFP8 | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B (base) | no disponible | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M (citada en la model card) | no disponible | no disponible | cuantización de 4 bits | no disponible | no disponible |

La información proporcionada no incluye otros modelos comparables con parámetros o contexto detallados.

## Limitaciones y advertencias

- La torre de visión no funciona en el dispositivo: solo se admiten prompts de texto, pese a que el pipeline declarado es any-to-any.
- La cuantización introduce pérdida de calidad: KL media de 0,03708 en BFP4 frente a 0,00151 en BFP8; el límite aceptado es 1,5 veces la referencia Q4_K_M.
- Los pesos están empaquetados como tiles Tensix y requieren tensix-runner e4361257 o posterior; no son cargables directamente por transformers sin desempaquetar.
- Los benchmarks se han medido en un único chip Blackhole con batch 1 y sin MTP; el rendimiento en otros entornos puede diferir.
- Idiomas soportados no documentados; la validación se limita a inglés y coreano.
- Sesgos y riesgo de alucinación del modelo base no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo `NOTICE` con los cambios realizados.
- Las carpetas sin empaquetar (`bfp4/`, `bfp8/`) se eliminaron el 12 de diciembre de 2026; solo existen las versiones empaquetadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Informe técnico Gemma 4: https://arxiv.org/abs/2607.02770
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
