# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

`gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP` es una exportación cuantizada de `google/gemma-4-E2B` preparada por Xylolabs para ejecutarse sobre NPUs Tenstorrent Tensix (arquitectura Blackhole/Wormhole) mediante el runtime `tensix-runner` y la pila `tt-metal`/`ttnn`/`tt-forge`. No es un modelo nuevo: es un artefacto de despliegue que reempaqueta los pesos en tiles Tensix con formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`), manteniendo el resto de capas en `bf16`.

El repositorio publica dos variantes: `bfp4-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`, 8,585 GB) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en `bf16`, 9,364 GB). La variante `bfp4-packed` reduce el peso del repositorio a costa de una divergencia KL media frente a BF16 de 0,03708, mientras que `bfp8-packed` baja a 0,00151 sobre 8.176 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano).

Su relevancia es práctica: permite servir un modelo Gemma 4 de la familia E2B en hardware de inferencia Tenstorrent con throughput medido en un Blackhole p300c (hasta 8.024 tok/s de prefill y ~88 tok/s de decodificación en modo traced con kernels), con consumo de 48–61 W y una energía por token de 0,556–1,27 J/tok. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `google/gemma-4-E2B`); exportación en tiles Tensix para NPU |
| Parametros totales | no disponible (el recuento de parámetros del repo está sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark reporta evaluación a 4096 tokens de contexto: `tg128 d4096`) |
| Tipos de cuantizacion | `bfloat4_b` (MLP en `bfp4-packed`), `bfloat8_b` (atención y MLP en `bfp8-packed`), `bf16` para el resto; block floating point |
| Idiomas soportados | no disponible en la model card; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a `bf16` con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B`, un transformer de la familia Gemma 4 (variante E2B) con pipeline `any-to-any`, lo que implica soporte multimodal (texto y visión en el modelo base). Xylolabs no entrena el modelo: aplica una cuantización de bloque en coma flotante (block floating point, BFP) con empaquetado en tiles Tensix, orientada a los formatos nativos `bfloat4_b` y `bfloat8_b` de la NPU Tensix. El repositorio incluye el pipeline `tensix-bfp-gptq`, que permite desempaquetar de vuelta a `bf16`.

La innovación técnica del artefacto está en la cuantización selectiva por módulo: en `bfp4-packed` solo el MLP se baja a 4 bits de bloque, mientras la atención se mantiene en `bfloat8_b` y el resto en `bf16`, lo que limita la degradación (KL media 0,03708 frente a BF16). En `bfp8-packed` todo el bloque atención+MLP va en `bfloat8_b` con KL de 0,00151. No se documentan en la información disponible datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) ni detalles del proceso de calibración GPTQ más allá de la referencia al repositorio.

## Capacidades

- Generación de texto y razonamiento heredados de `google/gemma-4-E2B`.
- Pipeline `any-to-any` en el modelo base (multimodal texto/visión); en esta exportación la torre de visión **no se ejecuta en dispositivo todavía**, según la model card.
- Inferencia en NPU Tenstorrent Tensix mediante `tensix-runner` (requiere build `e4361257` o posterior).
- Modos de ejecución traced con kernels optimizados (`--kernels`, commit `fc5416c`) y modo stock (`5fd3503`).
- Coincidencia con `transformers`: 32/32 tokens greedy idénticos en las pruebas reportadas.
- Soporte multilingüe evaluado en inglés y coreano (medición de KL); no se declara lista oficial de idiomas.
- No se documenta tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Servicio de inferencia de texto en NPU Tenstorrent: desplegar `bfp4-packed/` o `bfp8-packed/` con `tensix-runner` sobre un Blackhole p300c para atender peticiones de generación con prefill de hasta 8.024 tok/s y decodificación de ~85–88 tok/s en modo traced con kernels.
- Evaluación de cuantización BFP en hardware: usar las dos variantes para medir el compromiso entre tamaño (8,585 GB frente a 9,364 GB) y fidelidad (KL 0,03708 frente a 0,00151) antes de fijar una configuración de producción.
- Despliegue con restricción energética: el consumo medido de 48,6–60,8 W y 0,556–1,27 J/tok hace viable servir el modelo en entornos con presupuesto térmico o eléctrico ajustado (edge, laboratorio, rack denso).
- Investigación en compiladores y kernels: el par de commits (`fc5416c` con kernels frente a `5fd3503` stock) permite comparar rendimiento de kernels Tensix (prefill 3.572–8.024 tok/s; decode 42,4–88,4 tok/s) sobre el mismo modelo.
- Procesamiento de texto en inglés y coreano: la evaluación KL sobre WikiText-2 y Wikipedia en coreano respalda su uso en tareas de generación y resumen en esos dos idiomas.
- Integración en pipelines `transformers`: al ser safetensors desempaquetables a `bf16` con `tensix_bfp.packed unpack`, el artefacto sirve como paso intermedio para validar el modelo en CPU/GPU antes de portarlo a NPU.
- Prototipado multimodal limitado a texto: aunque el pipeline base es `any-to-any`, en esta exportación solo debe asumirse la ruta de texto hasta que la torre de visión se ejecute en dispositivo.

## Benchmarks y rendimiento

Mediciones en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decode plano, traced, `ttnn 0.83.0`). Todas las filas coinciden con `transformers` en 32/32 tokens greedy.

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced (`--kernels`, `fc5416c`) | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 |
| `bfp8-packed/` | 1c traced (`--kernels`, `fc5416c`) | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 |
| `bfp4-packed/` | 1c traced (stock, `5fd3503`) | 8.024 | 45,1 | 43,9 | 48,6 | 1,08 |
| `bfp8-packed/` | 1c traced (stock, `5fd3503`) | 7.747 | 42,4 | 41,4 | 54,0 | 1,27 |

Fidelidad de cuantización (KL media frente a BF16 sobre 8.176 posiciones de texto en inglés y coreano):

| Carpeta | Formatos | Tamaño (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atención `bfloat8_b`; resto `bf16` | 8,585 | 0,03708 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,364 | 0,00151 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c medido; la model card menciona Blackhole y Wormhole como marcas de Tenstorrent Inc.).
- Runtime: `tensix-runner` build `e4361257` o posterior; pila `tt-metal`/`ttnn` 0.83.0 y `tt-forge`.
- Tamaño en disco: 8,585 GB (`bfp4-packed/`) y 9,364 GB (`bfp8-packed/`); el repositorio completo ocupa 10,6 GB.
- VRAM estimada: no disponible; no es un artefacto pensado para GPU convencional, sino para memoria de la NPU Tensix.
- GPU consumer: no aplica como destino principal. La variante se puede desempaquetar a `bf16` con `tensix_bfp.packed unpack` para inspección o ejecución en `transformers`, pero no se publican requisitos de VRAM para ese caso.
- Despliegue: `tensix-runner run <carpeta> "<prompt>"`; descarga con `hf download Xylolabs/gemma-4-E2B-Tenstorrent-Tensix --include "bfp4-packed/*"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento y latencia: prefill 3.572–8.024 tok/s; decode 42,4–88,4 tok/s según variante y modo; 48,6–60,8 W; 0,556–1,27 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP` | no disponible | no disponible | KL 0,03708 / 0,00151 a BF16; 86,74–88,40 tok/s decode en Blackhole p300c | Apache 2.0 | Hugging Face, 111 descargas |
| `google/gemma-4-E2B` (modelo base) | no disponible | no disponible | referencia BF16 del export | no disponible en la información | Hugging Face |
| Exportaciones Tensix de otros modelos Gemma | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de especificaciones del modelo base en la información proporcionada, por lo que la comparativa se limita a las variantes del propio artefacto y a su modelo de origen.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en dispositivo todavía: pese al pipeline `any-to-any`, en esta exportación solo está validada la ruta de texto.
- `bfp4-packed` degrada la fidelidad (KL 0,03708 frente a BF16) de forma notable respecto a `bfp8-packed` (0,00151); para tareas sensibles conviene la variante de 8 bits de bloque.
- Dependencia estricta de versión: requiere `tensix-runner` `e4361257`+ y `ttnn 0.83.0`; los números de rendimiento varían mucho entre modo con kernels y modo stock (decode 86,74 frente a 45,1 tok/s en `bfp4-packed`).
- Los benchmarks se midieron con batch 1, decode plano y prompts de solo texto; no hay datos de batch mayor, concurrencia ni latencias p95.
- Evaluación de cuantización limitada a 8.176 posiciones de inglés y coreano; no hay cobertura de otros idiomas ni de dominios técnicos.
- El recuento de parámetros del repositorio está sin verificar; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Licencia Apache 2.0 con cambios listados en `NOTICE`; el proyecto es comunitario e independiente, sin afiliación ni respaldo de Tenstorrent Inc.
- Riesgo de alucinación y sesgos del modelo base: no se documentan en la información disponible y deben evaluarse antes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Pipeline de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
