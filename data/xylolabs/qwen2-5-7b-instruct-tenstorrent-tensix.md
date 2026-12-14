# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix

## Resumen

`Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix` es una redistribución cuantizada del modelo `Qwen/Qwen2.5-7B-Instruct` (7.610 millones de parámetros, transformer denso) preparada por Xylolabs específicamente para aceleradores Tenstorrent Tensix. El objetivo no es mejorar la calidad del modelo base, sino ofrecer pesos empaquetados en el formato nativo de tiles de TT-NN (block floating point, `bfloat4_b` y `bfloat8_b`) que puedan cargarse directamente sobre hardware Tenstorrent sin pasar por el flujo habitual de conversión.

El repositorio agrupa dos variantes de cuantización en carpetas separadas: `bfp4-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en bf16; 6,269 GB empaquetados, KL media de 0,0470 frente a BF16) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en bf16; 9,121 GB, KL media de 0,00158). La variante BFP4 reduce el peso del checkpoint aproximadamente a la mitad respecto a BFP8, a costa de una divergencia medible pero contenida respecto al modelo original.

Su relevancia es acotada pero concreta: permite ejecutar un modelo instructivo de 7B en NPUs Tenstorrent (por ejemplo, TT-QuietBox 2 con Blackhole) mediante `tensix-runner`, y también descomprimir los tiles a un checkpoint bf16 utilizable con Transformers. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, decoder-only) |
| Parametros totales | 7.610 millones (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat4_b` y `bfloat8_b` (empaquetado en tiles TT-NN) |
| Idiomas soportados | Inglés (según la model card); el modelo base Qwen2.5 soporta multilingüe amplio, pero esta ficha declara solo `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); convertible a bf16 para Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-7B-Instruct original: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y tokenizador BPE multilingüe. Xylolabs no reentrena el modelo; aplica cuantización GPTQ con block floating point adaptada al formato de tiles de Tenstorrent y reorganiza los pesos para que `tensix-runner` los cargue sin conversión en tiempo de ejecución.

La cuantización se aplica de forma selectiva: en BFP4, las capas MLP usan `bfloat4_b` mientras que la atención mantiene `bfloat8_b` y el resto de tensores permanece en bf16; en BFP8, tanto atención como MLP usan `bfloat8_b`. La métrica de fidelidad publicada es la divergencia KL media frente al checkpoint BF16, calculada sobre 16.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,0470 para BFP4 y 0,00158 para BFP8. El empaquetado es reversible: los valores de los tiles coinciden con la rejilla descomprimida salvo el signo del cero (-0,0 se carga como +0,0).

## Capacidades

- Generación de texto instructiva en inglés, heredada del modelo base.
- Razonamiento y matemáticas de nivel 7B (capacidades del Qwen2.5-7B-Instruct original).
- Generación y comprensión de código.
- Soporte de tool calling / function calling (capacidad del modelo base).
- Capacidad de seguir instrucciones multi-turno y razonamiento en varios pasos.
- Capacidades multilingües del modelo base, aunque la model card de esta redistribución declara únicamente inglés.
- Ejecución nativa en NPUs Tenstorrent Tensix mediante `tensix-runner` (requiere versión `e4361257` o posterior).
- Desempaquetado a bf16 para uso con Transformers mediante `tensix_bfp.packed`.

## Casos de uso

- Inferencia sobre hardware Tenstorrent: desplegar un instructivo de 7B en TT-QuietBox 2 (Blackhole) cargando directamente `bfp4-packed/` o `bfp8-packed/` con `tensix-runner`, evitando el coste de conversión de formatos en cada arranque.
- Servicio de chat y asistencia técnica en inglés: el modelo conserva la ventana de 32.768 tokens del Qwen2.5-7B-Instruct, suficiente para conversaciones multi-turno con contexto largo en un despliegue sobre NPU.
- Generación de código en entornos con restricciones de GPU: al ejecutarse en Tensix, libera GPUs para otras cargas y mantiene calidad de código del modelo base con la variante BFP8 (KL 0,00158).
- Prototipado de pipelines de agentes con tool calling: el modelo base soporta function calling, y en BFP8 la degradación frente a BF16 es mínima, lo que lo hace apto para orquestación de herramientas.
- Evaluación de cuantización BFP: usar las dos variantes publicadas para medir en producción el compromiso tamaño/calidad (6,269 GB con KL 0,0470 frente a 9,121 GB con KL 0,00158) antes de fijar un formato.
- Despliegue en entornos con memoria limitada: la variante `bfp4-packed/` reduce el checkpoint a 6,269 GB, útil cuando la memoria del dispositivo o el ancho de banda de carga son la restricción principal.
- Investigación sobre formato de tiles: extraer los pesos empaquetados y descomprimirlos a bf16 con `tensix_bfp.packed` para analizar el efecto del block floating point sobre capas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de cuantización (divergencia KL media frente a BF16), no resultados de tareas (MMLU, HumanEval, GSM8K, etc.):

| Variante | Tamaño empaquetado (GB) | KL media frente a BF16 | Posiciones evaluadas |
|---|---|---|---|
| BFP4 (`bfp4-packed/`) | 6,269 | 0,0470 | 16.104 (WikiText-2 test, Wikipedia coreana) |
| BFP8 (`bfp8-packed/`) | 9,121 | 0,00158 | 16.104 (WikiText-2 test, Wikipedia coreana) |

La model card indica además que ninguna carpeta tiene todavía un resultado destacado publicado en Blackhole (TT-QuietBox 2) y remite a `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM equivalente: no aplica en sentido estricto; el modelo está pensado para NPUs Tenstorrent Tensix. Como referencia de tamaño, el checkpoint empaquetado ocupa 6,269 GB (BFP4) o 9,121 GB (BFP8), y el repo completo pesa 13,2 GB.
- GPU recomendadas: no procede; el destino es hardware Tenstorrent (Tensix), con mención explícita a Blackhole / TT-QuietBox 2, aunque la model card señala que todavía no hay resultado destacado en esa plataforma.
- Compatibilidad con GPU de consumo: no está soportada de forma nativa; para usar en GPU hay que descomprimir a bf16 con `tensix_bfp.packed` y cargar con Transformers, lo que requiere aproximadamente 15-16 GB en bf16 (no cabe en GPUs de 8-12 GB sin cuantización adicional).
- Opciones de despliegue: `tensix-runner` (versión `e4361257` o posterior) para ejecución nativa en Tensix; `tensix_bfp.packed` de `tensix-bfp-gptq` para descomprimir a bf16 y usar con Transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix | 7,61B | 32.768 | BFP4 / BFP8 (tiles Tensix) | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen2.5-7B-Instruct | 7,61B | 32.768 | bf16 (original) | Apache 2.0 | GPU / CPU |
| Qwen2.5-7B-Instruct en GGUF (p. ej. Q4_K_M) | 7,61B | 32.768 | GGUF 4-8 bits | Apache 2.0 | CPU / GPU / Apple Silicon |

La comparativa se limita a variantes del mismo modelo base: esta redistribución no cambia parámetros ni contexto, solo el formato de pesos y la plataforma de ejecución. No se dispone de datos de benchmarks que permitan comparar calidad frente a las variantes GGUF o bf16 más allá de la KL publicada.

## Limitaciones y advertencias

- La model card declara únicamente inglés como idioma soportado, aunque el modelo base Qwen2.5-7B-Instruct es multilingüe; el uso en otros idiomas no está validado en esta redistribución.
- La variante BFP4 introduce una divergencia medible frente a BF16 (KL media 0,0470, unas 30 veces mayor que BFP8); para tareas sensibles a la precisión conviene BFP8 o descomprimir a bf16.
- Riesgo de alucinación inherente a un modelo de 7B; no se han publicado evaluaciones de fiabilidad específicas para esta cuantización.
- Requiere `tensix-runner` `e4361257` o posterior; versiones anteriores no cargan los tiles empaquetados.
- No hay resultado destacado publicado en Blackhole (TT-QuietBox 2), por lo que el rendimiento en esa plataforma no está validado.
- El repositorio eliminó las carpetas de rejilla desempaquetada (`bfp4/`, `bfp8/`); solo quedan las empaquetadas, lo que obliga a descomprimir si se quiere usar con Transformers.
- Licencia Apache 2.0 heredada del modelo base; los cambios de Xylolabs se documentan en `NOTICE`. No se identifican restricciones adicionales para uso comercial, pero conviene revisar `NOTICE` y `LICENSE` del repo.
- El tamaño del repo (13,2 GB) incluye ambas variantes; descargar solo la carpeta necesaria con `--include`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Benchmarks del repo: `BENCHMARKS.md` en el propio repositorio de Hugging Face
