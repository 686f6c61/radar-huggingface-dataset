# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.2-3B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo meta-llama/Llama-3.2-3B publicada por Xylolabs, empaquetada en formato de tiles Tensix para su ejecución sobre aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El objetivo no es ofrecer un checkpoint genérico para GPU, sino pesos ya preformateados para el stack tt-metal/ttnn, de modo que el modelo pueda cargarse directamente en hardware Tensix sin conversiones intermedias.

El modelo aplica block floating point (BFP) con formato `bfloat4_b` en las capas de atención y MLP, manteniendo el resto en `bf16`. El repositorio incluye dos variantes: `bfp4-packed/` (2,383 GB empaquetados, KL media de 0,0440 frente a BF16) y `bfp8-packed/` (3,792 GB, KL media de 0,0009), lo que permite elegir entre compresión y fidelidad numérica. Es relevante porque demuestra una vía práctica de cuantización de 4 bits por bloque para NPUs no-GPU, con métricas de calidad y rendimiento publicadas por el autor.

La ficha se centra en la variante BFP4, aunque se citan datos de BFP8 cuando el autor los proporciona.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, modelo base meta-llama/Llama-3.2-3B) |
| Parámetros totales | 3B (heredados del modelo base; recuento no verificado en esta ficha) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.2 3B soporta 128K, pero no se confirma aquí) |
| Tipos de cuantización | Block floating point: `bfloat4_b` (atención y MLP) + `bf16` (resto) en BFP4; `bfloat8_b` + `bf16` en BFP8 |
| Idiomas soportados | Inglés (en) y coreano (ko), según la model card |
| Licencia | Llama 3.2 Community License + Acceptable Use Policy |
| Formato de pesos | Tiles Tensix empaquetados (safetensors en el repo; carpetas `bfp4-packed/` y `bfp8-packed/`); unpack a BF16 mediante `tensix-bfp-gptq` |
| Tamaño del repo | 5,4 GB |
| Pipeline | text-generation |
| Librería declarada | transformers |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B, un transformer decoder-only denso de Meta con atención causal estándar y capas MLP SwiGLU. Xylolabs no reentrena el modelo: aplica una cuantización post-entrenamiento con block floating point (BFP) guiada por GPTQ, según indican los tags (`block-floating-point`, `bfloat4_b`, `bfloat8_b`) y el repositorio `tensix-bfp-gptq`. Las capas de atención y MLP se cuantizan a `bfloat4_b` o `bfloat8_b`, mientras que el resto de tensores permanecen en `bf16`.

La innovación técnica está en el empaquetado: los pesos se reorganizan como tiles Tensix con una precisión por carpeta, listos para el runtime `tensix-runner` sobre Wormhole y Blackhole. El autor publica métricas de fidelidad (KL media frente a BF16: 0,0440 en BFP4 y 0,0009 en BFP8) y verificaciones de coincidencia greedy-32 con transformers (32/32 en la mayoría de configuraciones; 31+1/32 en BFP8 con 4 chips, con PCC mínimo por capa >= 0,999961). No se detallan en la información disponible el número de tokens de calibración, la composición del dataset de calibración ni si hubo ajuste adicional tras la cuantización.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano.
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama 3.2 3B.
- Generación de código y matemáticas básicas, limitadas por el tamaño de 3B parámetros.
- Ejecución nativa sobre NPUs Tenstorrent Wormhole y Blackhole mediante tt-metal/ttnn.
- Dos niveles de precisión seleccionables (BFP4 y BFP8) con distinto compromiso entre tamaño, latencia y fidelidad.
- Desempaquetado a BF16 para inspección o conversión mediante `tensix-bfp-gptq`.
- No se documenta soporte de tool calling, function calling, modo thinking, visión ni audio en la información proporcionada.

## Casos de uso

- Inferencia de bajo consumo en NPUs Tenstorrent: el modelo está preempaquetado para Wormhole y Blackhole, de modo que se puede desplegar en TT-QuietBox 2 sin conversiones adicionales, con consumo medido de 81,0 W y 0,503 J/token en BFP4 con un chip.
- Evaluación de cuantización BFP4 frente a BFP8: las métricas de KL media (0,0440 vs 0,0009) y de coincidencia greedy permiten comparar el impacto de bajar de 8 a 4 bits por bloque en un caso real.
- Servicio de generación de texto en inglés y coreano: el modelo declara soporte para ambos idiomas y puede usarse en asistentes o resúmenes en esos idiomas, aunque con las limitaciones de un modelo de 3B.
- Prototipado de pipelines de inferencia en hardware no-GPU: útil para equipos que quieran validar cargas de trabajo LLM sobre tt-metal/ttnn antes de escalar a modelos mayores.
- Benchmarking de rendimiento en clúster Tensix: el autor publica pp512, tg128, d4096 y throughput sostenido para 1, 2 y 4 chips, lo que permite dimensionar despliegues multi-chip (por ejemplo, 10.316,53 tok/s en pp512 con 2 chips en BFP4).
- Investigación en cuantización block floating point: el repositorio `tensix-bfp-gptq` y el formato empaquetado sirven como referencia reproducible para estudiar BFP en transformers.

## Benchmarks y rendimiento

Rendimiento publicado por el autor en Tenstorrent Blackhole (TT-QuietBox 2, p300c a 180 W TDP, batch 1, decodificación trazada sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.354,96 | 136,73 | 113,53 | 161,29 | 81,0 | 0,503 |
| `bfp4-packed/` | 2 | 10.316,53 | 197,30 | 163,06 | 220,50 | 129,1 | 0,585 |
| `bfp4-packed/` | 4 | 10.880,26 | 181,65 | 155,59 | 201,38 | 200,3 | 0,994 |
| `bfp8-packed/` | 1 | 3.437,27 | 90,25 | 81,56 | 112,12 | 74,7 | 0,667 |
| `bfp8-packed/` | 2 | 8.596,69 | 164,77 | 139,00 | 176,90 | 139,0 | 0,786 |
| `bfp8-packed/` | 4 | 11.718,49 | 165,49 | 143,26 | 179,63 | 223,5 | 1,244 |

Métricas de calidad de cuantización:

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto `bf16` | 2,383 | 0,0440 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 3,792 | 0,0009 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (probado en TT-QuietBox 2 con Blackhole p300c a 180 W TDP).
- VRAM: no aplica en el sentido habitual; el modelo se ejecuta sobre memoria Tensix. El tamaño empaquetado es de 2,383 GB en BFP4 y 3,792 GB en BFP8.
- No está pensado para GPU consumer (RTX 4090, etc.); el formato de pesos son tiles Tensix, no tensores estándar de PyTorch.
- Despliegue: `tensix-runner` (runtime) y `tensix-kernels` (kernels), con TT-NN 0.83.0. El autor cita los commits `ce67aea`/`61c7a31` de tensix-runner y `02d7470`/`2dae43e` de tensix-kernels.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`, útil si se quiere inspeccionar o reconvertir.
- Latencia y throughput: ver tabla de benchmarks; en BFP4 con 1 chip se alcanzan 136,73 tok/s en tg128 y 161,29 tok/s sostenidos con 81,0 W.
- Escalado multi-chip: 2 chips mejoran el throughput (197,30 tok/s en tg128), pero 4 chips no escalan linealmente (181,65 tok/s) y empeoran la eficiencia energética (0,994 J/tok frente a 0,503 J/tok con 1 chip).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4 | 3B | No disponible | BFP4 (`bfloat4_b`) y BFP8 (`bfloat8_b`) | Llama 3.2 Community License | Hugging Face, formato Tensix |
| meta-llama/Llama-3.2-3B | 3B | 128K (según Meta) | BF16 original | Llama 3.2 Community License | Hugging Face, safetensors estándar |
| Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP8 | 3B | No disponible | BFP8 (`bfloat8_b`) | Llama 3.2 Community License | Hugging Face, formato Tensix |

La comparativa con cuantizaciones GGUF o AWQ de Llama 3.2 3B no está disponible en la información proporcionada; la diferencia clave frente al modelo base es el formato Tensix y la cuantización BFP, no la arquitectura ni el entrenamiento.

## Limitaciones y advertencias

- El formato de pesos es específico de Tenstorrent Tensix; no es cargable directamente en GPU ni en runtimes estándar sin desempaquetar a BF16.
- La cuantización BFP4 introduce una degradación medible (KL media de 0,0440 frente a BF16, aproximadamente 49 veces mayor que BFP8); para tareas sensibles a la fidelidad numérica conviene usar BFP8.
- El modelo base es de 3B parámetros, por lo que el razonamiento complejo, las matemáticas avanzadas y el código de larga longitud están limitados en comparación con modelos mayores.
- Idiomas declarados: inglés y coreano; el rendimiento en castellano no está documentado.
- Licencia Llama 3.2 Community License con Acceptable Use Policy: hay restricciones de uso comercial y de redistribución que deben revisarse antes de producción.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El escalado a 4 chips no mejora el throughput respecto a 2 chips y empeora la eficiencia energética según los datos del autor.
- No se documentan mecanismos de tool calling, agentes ni modo thinking; no deben asumirse.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de seguridad o sesgo para esta cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `./BENCHMARKS.md` en el repositorio del modelo
- Licencia y política de uso: `LICENSE` y `USE_POLICY.md` en el repositorio del modelo
