# Ternii/Qwen3.8-Flash-Next-TR3-G-GGUF

## Resumen

Qwen3.8-Flash-Next TR3-G es una cuantización experimental del modelo Qwen3.8-Flash-Next de Qwen, publicada por el usuario Ternii (Wai Chung). Se trata de una traducción de los pesos BF16 originales a una representación ternaria de 3 trits por peso (27 niveles, con una escala de 16 bits por grupo de 128 pesos), empaquetada en formato GGUF para su uso con llama.cpp en Apple Silicon. El modelo base es un transformer de tipo Mixture-of-Experts de aproximadamente 180.000 millones de parámetros totales, de los cuales unos 6.000 millones se activan por token, más una tabla de embeddings de n-gramas de 51.000 millones y una cabeza MTP de 4.000 millones.

La relevancia de esta ficha radica en que demuestra una vía para ejecutar un modelo MoE de gran tamaño en hardware de consumo Apple, manteniendo los expertos menos usados en el SSD detrás de una caché fija. Sin embargo, es una publicación marcadamente experimental: requiere un fork parcheado de llama.cpp (el tipo de tensor `TQ27_128` no existe en upstream), no funciona con LM Studio ni Ollama, y las velocidades publicadas se midieron emulando tamaños de memoria menores en un único Apple M5 Max de 128 GB, sin que ningún Mac real de 16, 24, 32, 48 o 64 GB lo haya ejecutado.

El modelo es solo de texto (sin codificador de visión ni cabeza MTP en el GGUF), está pensado para inglés y se distribuye bajo la licencia Qwen Community License 1.0. No debe confundirse con el archivo `Ternii/Qwen3.8-Flash-Next-TR2.57-G`, orientado a vLLM y con expertos a 2 trits, cuyos resultados no son transferibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tabla de embeddings de n-gramas y cabeza MTP en el modelo base; cuantización ternaria TR3-G |
| Parámetros totales | 176.943.899.520 (~180B) |
| Parámetros activos | ~6B activados (125B con 6B activos, más 51B de embeddings n-gram y 4B de MTP según el desglose de Qwen) |
| Longitud de contexto | 4096 tokens en la configuración de referencia (`-c 4096`) |
| Tipos de cuantización | TR3-G: 3 trits por peso (27 niveles), escala de 16 bits por grupo de 128 pesos; embeddings n-gram redondeados a 3 trits en contenedor Q5_0; pesos de hiperconexión a 8 bits |
| Idiomas soportados | Inglés (`en`) |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | GGUF (10 shards, `Qwen3.8-Flash-Next-TR3-G-00001-of-00010.gguf` a `...-00010`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next (revisión `de4b8e4d`) es un transformer MoE de aproximadamente 180B parámetros totales con unos 6B activos por token, complementado por una tabla de embeddings de n-gramas de 51B parámetros y una cabeza MTP (multi-token prediction) de 4B. La cuantización TR3-G no implica reentrenamiento: parte de los pesos BF16 de Qwen y aplica una traducción a 3 trits por peso en las capas lineales y los expertos enrutados, con códigos calibrados mediante GPTQ (de ahí el sufijo `-G`). La tabla de embeddings de n-gramas se redondea a valores de 3 trits y se almacena exactamente en un contenedor Q5_0, mientras que los pesos de hiperconexión se mantienen a 8 bits.

La innovación técnica principal es el esquema de ejecución: los expertos menos utilizados residen en el SSD y se sirven a través de una caché fija configurable (`LLAMA_MOE_CACHE_MIB`), lo que permite que el modelo quepa en Macs desde 16 GB. El runtime es un fork parcheado de ggml-org/llama.cpp (commit `ff5a233`) que añade el tipo de tensor `TQ27_128`, dos fusiones de decodificación para Metal (`GGML_METAL_OPT_GDNPREP` y `GGML_METAL_OPT_NGATED`) y el modo de caché de expertos en SSD (`LLAMA_MOE_SSD`). Solo se soporta Metal en Apple Silicon; CUDA no está soportado. El GGUF incluye la tabla n-gram, que se lee del SSD a través del page cache.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento (thinking mode) activado por defecto bajo `--jinja`.
- Razonamiento multi-paso y respuestas extensas, con control mediante `--reasoning off`, `chat_template_kwargs.enable_thinking` o `max_tokens`.
- Capacidad de seguir instrucciones y responder preguntas de matemáticas y razonamiento (evaluado con GSM8K en la model card).
- No incluye codificador de visión ni capacidades multimodales (modelo solo de texto).
- No incluye cabeza MTP en el GGUF, por lo que no se aprovecha la predicción multi-token del modelo base.
- Soporte de tool calling y function calling: no documentado en la información disponible para esta cuantización.
- Soporte de agentes y razonamiento multi-paso autónomo: no documentado específicamente; el modo thinking está disponible.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Experimentación en Apple Silicon: ejecutar un MoE de ~180B en un Mac de 16 GB o más usando el fork parcheado de llama.cpp y la caché de expertos en SSD, como banco de pruebas de cuantización ternaria.
- Investigación en cuantización extrema: estudiar el impacto de 3 trits por peso con calibración GPTQ sobre un MoE grande, comparando con el archivo TR2.57-G orientado a vLLM.
- Evaluación de decodificación especulativa y fusiones Metal: medir el efecto de `GGML_METAL_OPT_GDNPREP` y `GGML_METAL_OPT_NGATED` en el throughput de decodificación en M5 Max.
- Pruebas de razonamiento matemático offline: responder preguntas de GSM8K con thinking desactivado, como en el benchmark de velocidad de la model card.
- Desarrollo de runtimes alternativos: servir como caso de prueba para implementaciones que deban soportar el tipo de tensor `TQ27_128` o esquemas de offload de expertos a SSD.
- Docencia y demostraciones de MoE: ilustrar el desglose 125B/6B activos más 51B de embeddings n-gram y 4B de MTP en un entorno de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K como métrica de precisión) en la información disponible. La model card solo reporta mediciones de velocidad de decodificación (tokens/s) en un Apple M5 Max de 128 GB emulando tamaños de memoria menores, con contexto de 4k y un solo usuario:

| Configuración de caché | Contexto | Notas |
|---|---|---|
| 35000 MiB | 4096 | Recomendada para Mac de 64 GB o más |
| 13501 MiB | 4096 | Recomendada para Mac de 32-48 GB |
| 6750 MiB | 4096 | Recomendada para Mac de 24 GB |
| 5900 MiB | 4096 | Recomendada para Mac de 16 GB |

Las cifras concretas de tokens/s no se detallan en la información proporcionada; la model card indica que las velocidades se midieron con `enable_thinking: false` y que un Mac real de menor tamaño será más lento por leer más el SSD y tener chip y SSD más lentos.

## Requisitos de hardware

- VRAM/memoria unificada: no aplica VRAM dedicada; se usa memoria unificada de Apple Silicon. La caché de expertos debe dimensionarse según la RAM: 5900 MiB (16 GB), 6750 MiB (24 GB), 13501 MiB (32-48 GB), 35000 MiB (64 GB o más).
- GPU recomendadas: Apple Silicon con Metal (macOS 13.3+). Medido en Apple M5 Max de 128 GB. No hay soporte CUDA.
- ¿Cabe en GPU de consumo? Sí, en Macs desde 16 GB, pero con rendimiento lento en los tamaños pequeños y sin verificación en hardware real de 16, 24, 32, 48 o 64 GB.
- Opciones de despliegue: únicamente el fork `ternii-ai/tritq-vllm` de llama.cpp (binarios `llama.cpp-tr-b11721` para macOS arm64, o compilación desde fuente). No funciona con llama.cpp upstream, LM Studio ni Ollama.
- Latencia y throughput: no se detallan cifras numéricas en la información disponible; se advierte que es lento en Macs pequeños. El servidor debe arrancarse con `-np 1` y `--cache-ram 0` para evitar crecimiento de memoria (~235 MiB por petición hasta llenar 8 GiB de caché de prompt).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next TR3-G (este) | ~180B totales, ~6B activos | 4096 (config. referencia) | GGUF ternario (TR3-G) | qwen-community-1.0 | Requiere fork de llama.cpp; solo Metal |
| Qwen3.8-Flash-Next TR2.57-G | ~180B totales, ~6B activos | no disponible | Formato para vLLM (2 trits en expertos) | qwen-community-1.0 | vLLM; resultados no transferibles |
| Qwen3.8-Flash-Next (base BF16) | ~180B totales, ~6B activos | no disponible | safetensors BF16 | qwen-community-1.0 | Requiere hardware de datacenter |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Experimental: no ha sido ejecutado en ningún Mac real de 16, 24, 32, 48 o 64 GB; las velocidades se emularon limitando la caché en un M5 Max de 128 GB.
- Requiere un fork parcheado de llama.cpp; el tipo `TQ27_128` no existe en upstream, por lo que stock builds, LM Studio y Ollama no pueden cargarlo.
- Solo Metal (Apple Silicon); sin soporte CUDA.
- Solo texto: sin codificador de visión ni cabeza MTP.
- Solo inglés según la model card.
- La cuantización ternaria de 3 trits puede degradar la calidad respecto al BF16 original; no se han publicado métricas de calidad en la información disponible.
- Riesgo de alucinación inherente al modelo base; no cuantificado para esta variante.
- El servidor con `--cache-ram` por defecto crece ~235 MiB por petición hasta llenar 8 GiB; se recomienda `--cache-ram 0`, a costa de reprocesar prefijos repetidos.
- La caché de expertos exige `LLAMA_MOE_CACHE_MAX_BATCH=512`; sin ello, aborta al arrancar.
- Licencia Qwen Community License 1.0: revisar condiciones para uso comercial antes de producción.
- No confundir con `Ternii/Qwen3.8-Flash-Next-TR2.57-G`; los resultados no son transferibles entre ambos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternii/Qwen3.8-Flash-Next-TR3-G-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del runtime parcheado: https://github.com/ternii-ai/tritq-vllm/tree/main/runtime/llama.cpp
- Binarios precompilados: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721
- Variante para vLLM: https://huggingface.co/Ternii/Qwen3.8-Flash-Next-TR2.57-G
