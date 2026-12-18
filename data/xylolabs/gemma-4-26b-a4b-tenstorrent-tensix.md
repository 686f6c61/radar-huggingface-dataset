# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix` es un paquete de pesos cuantizados del modelo multimodal `google/gemma-4-26B-A4B`, preparado específicamente para ejecutarse en aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo: mantiene la arquitectura, el tokenizador y las capacidades del modelo base de Google, pero redistribuye y comprime los pesos en formatos de bloque de coma flotante (`bfloat4_b` y `bfloat8_b`) compatibles con las pilas `tt-metal`, `ttnn` y `tt-forge`.

El paquete ofrece dos variantes empaquetadas: una BFP4 de 17,926 GB con una divergencia KL media de 0,04541, y una BFP8 de 30,168 GB con KL media de 0,00268, ambas medidas sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano. La relevancia actual radica en que permite desplegar un modelo de 26B parámetros totales con 4B activos (MoE) y entrada de imagen y texto en hardware alternativo a GPU, con cifras de rendimiento publicadas para Blackhole p300c (hasta 3.338 tokens/s de prefill y 105 tokens/s de generación en TP4).

La licencia declarada es Apache 2.0, coincidiendo con la del modelo base, y las modificaciones respecto al original se documentan en el fichero `NOTICE` del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el modelo base `google/gemma-4-26B-A4B`; pesos reempaquetados para Tensix |
| Parametros totales | 26B (según el nombre del modelo base) |
| Parametros activos | 4B (según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en atención, MLP y expertos enrutados; resto en `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; desempaquetables a BF16 |
| Tamano del repo | 44,0 GB |
| Tamano empaquetado | 17,926 GB (BFP4) / 30,168 GB (BFP8) |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-26B-A4B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `google/gemma-4-26B-A4B`: un transformer con mezcla de expertos de 26B parámetros totales y 4B activos por token, con capacidad de procesar entradas de imagen y texto. Xylolabs no ha entrenado el modelo desde cero ni ha aplicado un ajuste fino adicional documentado; su trabajo consiste en cuantizar y empaquetar los pesos para el formato de bloque de coma flotante que consumen los núcleos Tensix.

La cuantización aplicada es de tipo block floating point con dos precisiones: `bfloat4_b` para atención, MLP y expertos enrutados (con el resto de capas en `bf16`) y `bfloat8_b` para las mismas capas. La fidelidad de la cuantización se evalúa con divergencia KL sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano: 0,04541 para BFP4 y 0,00268 para BFP8. El autor reporta además coincidencia greedy-32 con `transformers` (32/32 en 1 chip, TP2 y TP4) y PCC por capa superior a 0,999977 en todos los casos. No se documentan detalles sobre datos de entrenamiento, RLHF o DPO, ya que corresponden al modelo base y no se reproducen en esta ficha.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Gemma 4.
- Procesamiento de imagen y texto (`image-text-to-text`), con soporte de entrada `--image` en `tensix-runner` a partir del commit `75a66da`.
- Ejecución en NPU Tensix de Tenstorrent (Wormhole y Blackhole), con soporte de paralelismo tensorial TP2 y TP4 en Blackhole.
- Decodificación trazada (traced decode) con MTP desactivado en las mediciones publicadas.
- Coincidencia determinista con `transformers` en generación greedy (32/32 tokens) verificada en 1, 2 y 4 chips.
- Capacidades de tool calling, agentes, multilingüismo o modo de razonamiento extendido: no disponibles en la información proporcionada (dependen del modelo base, no documentadas aquí).

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole: el paquete está pensado para ejecutarse en TT-QuietBox 2 con 1, 2 o 4 chips, usando `tensix-runner` y `tensix-kernels`. Es el escenario principal y el único con cifras de rendimiento publicadas.
- Despliegue con restricciones de memoria: la variante BFP4 ocupa 17,926 GB empaquetados frente a los 30,168 GB de BFP8, lo que permite encajar el modelo en configuraciones de un solo chip Blackhole p300c con límite de placa de 180 W.
- Evaluación de fidelidad de cuantización: la variante BFP8, con KL media de 0,00268, es adecuada para casos donde la fidelidad respecto al modelo original es prioritaria; la BFP4 (KL 0,04541) sirve para escenarios donde prima el ahorro de memoria.
- Procesamiento multimodal imagen-texto: el pipeline declarado `image-text-to-text` y el soporte `--image` en `tensix-runner` permiten tareas de descripción de imágenes o preguntas sobre imágenes en hardware Tensix.
- Investigación en formatos block floating point: el repositorio y las herramientas `tensix-bfp-gptq` permiten desempaquetar a BF16 y estudiar el impacto de BFP4/BFP8 frente a BF16 en un MoE de 26B.
- Integración en pipelines de inferencia con `tt-metal`/`ttnn`: los pesos están empaquetados para las pilas de Tenstorrent, por lo que se integran directamente en flujos que ya usen `tt-forge` o `ttnn` sin conversión adicional.
- Benchmarking de escalado tensorial: las métricas publicadas para TP1, TP2 y TP4 (por ejemplo, 89,28 / 103,71 / 105,24 tokens/s en tg128) permiten usar el paquete como referencia para estudiar el escalado en Blackhole.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificación trazada sin MTP, con `tensix-runner` `ce67aea`, `tensix-kernels` `02d7470` y TT-NN 0.83.0:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.519,67 | 89,28 | 80,54 | 101,85 | 62,4 | 0,612 |
| `bfp4-packed/` | 2 (TP2) | 3.098,96 | 103,71 | 98,58 | 122,14 | 112,5 | 0,921 |
| `bfp4-packed/` | 4 (TP4) | 3.338,33 | 105,24 | 99,80 | 123,21 | 199,6 | 1,620 |

Fidelidad de cuantización (KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atención, MLP y expertos enrutados en `bfloat4_b`; resto `bf16` | 17,926 | 0,04541 |
| `bfp8-packed/` | Atención, MLP y expertos enrutados en `bfloat8_b`; resto `bf16` | 30,168 | 0,00268 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; los datos anteriores son de rendimiento y fidelidad de cuantización.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (Tensix). Las mediciones publicadas corresponden a Blackhole p300c con límite de placa de 180 W.
- Memoria: la variante BFP4 empaquetada ocupa 17,926 GB y la BFP8 30,168 GB; el repositorio completo suma 44,0 GB. No se especifica VRAM ni memoria de dispositivo mínima en la información disponible.
- Configuraciones medidas: 1 chip, 2 chips (TP2) y 4 chips (TP4) en TT-QuietBox 2.
- GPU consumer: no aplica; el paquete está orientado a NPU Tensix y no se documenta ejecución en GPU NVIDIA o AMD.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download` y desempaquetado a BF16 con `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido (BFP4, batch 1): pp512 de 2.519,67 tokens/s en 1 chip y hasta 3.338,33 tokens/s en TP4; tg128 de 89,28 tokens/s en 1 chip y hasta 105,24 tokens/s en TP4.
- Consumo: 62,4 W en 1 chip, 112,5 W en TP2 y 199,6 W en TP4; eficiencia de 0,612, 0,921 y 1,620 J/tok respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix (este) | 26B totales / 4B activos | no disponible | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) | Hugging Face, 172 descargas |
| google/gemma-4-26B-A4B | 26B totales / 4B activos | no disponible | Apache 2.0 (según este repo) | GPU y otros aceleradores | Hugging Face (modelo base) |
| Variante BFP8 del mismo paquete | 26B totales / 4B activos | no disponible | Apache 2.0 | NPU Tensix | Incluida en este repo (30,168 GB, KL 0,00268) |

No se dispone de datos de benchmarks de calidad ni de modelos comparables de terceros en la información proporcionada, por lo que la comparativa se limita al modelo base y a las dos variantes de cuantización del propio paquete.

## Limitaciones y advertencias

- El paquete está orientado exclusivamente a NPU Tensix de Tenstorrent; no se documenta compatibilidad con GPU NVIDIA, AMD, Apple Silicon ni CPU.
- La variante BFP4 introduce una divergencia KL media de 0,04541 frente al modelo base, aproximadamente 17 veces mayor que la de BFP8 (0,00268); puede degradar la calidad en tareas sensibles.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para este paquete ni para el modelo base en la información disponible.
- La longitud de contexto y los idiomas soportados no están documentados en la ficha; deben consultarse en el modelo base `google/gemma-4-26B-A4B`.
- Las mediciones de rendimiento son para batch 1 y decodificación trazada sin MTP; no representan escenarios de alta concurrencia.
- El proyecto es independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse (el autor lo hace en `NOTICE`); conviene verificar los términos del modelo base antes de producción.
- El repositorio tiene un número muy bajo de descargas (172) y likes (1), lo que sugiere una validación comunitaria limitada.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son los inherentes al modelo base Gemma 4.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Licencia: `LICENSE` dentro del repositorio de Hugging Face
- Avisos de modificación: `NOTICE` dentro del repositorio de Hugging Face
