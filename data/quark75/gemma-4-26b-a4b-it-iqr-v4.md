# quark75/gemma-4-26B-A4B-it-iqr-v4

## Resumen

`quark75/gemma-4-26B-A4B-it-iqr-v4` es una conversión cuantizada e independiente del modelo Gemma 4 26B-A4B-it de Google (release QAT), publicada por el usuario quark75 en un contenedor `.rad` de la librería Radiance. Incorpora el drafter MTP (multi-token prediction) del modelo base para decodificación especulativa y emplea una mezcla de cuantización IQR-V4 calibrada específicamente sobre código (Rust, C++, Mojo) y tool calling. No es una publicación oficial de Google.

El artefacto ocupa 17,2 GiB (unos 18,5 GB en disco según cada variante del head del drafter) y está pensado para ejecutarse en una única GPU AMD de 32 GB con contexto de 72K tokens y caché KV en int8. La ficha resulta relevante porque documenta una metodología de cuantización medible (KLD y acuerdo top-1 frente al modelo bf16) y porque habilita inferencia multimodal (texto e imagen) con tool calling estilo OpenAI en hardware AMD consumer/workstation (gfx1030).

La información disponible es limitada: no se publican idiomas soportados, ni benchmarks estándar (MMLU, HumanEval, GSM8K), ni el número exacto de parámetros activos. Todo dato no presente en la model card se indica como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según la nomenclatura A4B del modelo base; detalles finos no disponibles |
| Parametros totales | 26B (según el nombre del modelo base) |
| Parametros activos | 4B (según la nomenclatura A4B; cifra no confirmada explícitamente en la model card) |
| Longitud de contexto | 72K tokens (configuración de servicio `radiance.yaml`) |
| Tipos de cuantizacion | Mezcla IQR-V4: atención int8 GPTQ (grupo 128, rotación FWHT-128); FFN densa gate/up 5-bit trellis (capas 5-29) y 4-bit trellis (capas 0-4); FFN densa down int8 GPTQ; expertos 4-bit trellis GPTQ; output head int8 RTN grupo 128; bloques MTP int8 RTN; head del drafter u2/u4/int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.rad` (librería Radiance); tres variantes: `mtp2.rad`, `mtp4.rad`, `mtp8.rad` |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized` y su variante `-assistant`, ambos modelos QAT (quantization-aware training) de Google. La arquitectura base combina atención estándar con capas FFN densas y capas de expertos (MoE), con anchuras de 2112 (FFN densa) y 704 (expertos); como no son múltiplos de 128 filas, el proceso de conversión rellenó con pesos cero hasta 2176 y 768 mediante `tools/pad_tp.py`, una operación exacta que no altera las salidas. La conversión se realizó con `rad-convert` de Radiance.

La calibración GPTQ usó matrices Hessianas registradas sobre el modelo bf16 con 2.600 documentos (unos 2,3 millones de tokens), todos de fuentes públicas: UltraChat 200k (chat), C4 validation (texto web), hermes-function-calling-v1 (tool calls), preguntas de código sobre Python, Rust, C++, Mojo y bartowski `calibration_datav3`. Las respuestas de chat y código se generaron con conversiones 4-bit previas del mismo Gemma por limitaciones de velocidad del bf16 en una GPU de 32 GB. La innovación destacable es el drafter MTP integrado para decodificación especulativa, que no modifica las salidas del modelo pero mejora el rendimiento (hasta 143,3 tok/s en contexto corto).

## Capacidades

- Generación de texto en modo conversacional (chat), con plantilla de chat propia de Gemma.
- Razonamiento con modo "thinking" activado por defecto; puede desactivarse por petición con `"reasoning_effort": "none"` o `"chat_template_kwargs": {"enable_thinking": false}`.
- Comprensión de imágenes: el pipeline declarado es `image-text-to-text`, por lo que acepta entradas multimodal texto+imagen.
- Tool calling / function calling en formato estilo OpenAI.
- Decodificación especulativa mediante drafter MTP integrado (2 tokens especulativos en la configuración de servicio).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas explícitamente, aunque el soporte de tool calling las habilita.

## Casos de uso

- Asistente de código en local: el modelo está calibrado específicamente sobre Rust, C++, Mojo y Python, con KLD de 0,0168 y 97,0 % de acuerdo top-1 frente al bf16 en chats de código, lo que lo hace adecuado para autocompletado, explicación y refactorización en un entorno de desarrollo sin conexión a la nube.
- Automatización de tool calling en agentes: con KLD de 0,0084 y 99,2 % de acuerdo top-1 en tool calls, puede integrarse en pipelines de agentes que invocan funciones externas en formato OpenAI, con baja degradación respecto al modelo bf16.
- Atención al cliente multimodal: el pipeline `image-text-to-text` y la ventana de 72K tokens permiten gestionar conversaciones multi-turno con imágenes adjuntas (capturas, documentos escaneados) y contexto largo.
- Análisis de documentos técnicos extensos: los 72K tokens de contexto con caché KV int8 y prefix cache de 768 MiB permiten procesar ficheros de código o documentación completos en una sola pasada.
- Despliegue en hardware AMD: la cuantización está medida y optimizada para gfx1030 (Radeon Pro V620, 32 GB), lo que ofrece una alternativa para entornos con GPUs AMD en lugar de NVIDIA.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y el bajo KLD en código lo hacen viable para tareas automatizadas de revisión, generación de tests o migración (el propio dataset de calibración incluye portado de C++ a Rust).
- Prototipado de agentes con razonamiento controlable: el modo thinking activado por defecto puede desactivarse por petición, permitiendo equilibrar latencia y calidad según la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card aporta métricas de fidelidad frente al modelo bf16 (KLD y acuerdo top-1 sobre tokens de respuesta) y de rendimiento de decodificación:

| Conjunto de prueba | KLD de respuesta | Acuerdo top-1 |
|---|---|---|
| Chat general (UltraChat `test_sft`) | 0,0289 | 94,6 % |
| Chat de código (rayon, leveldb, tests de Mojo stdlib) | 0,0168 | 97,0 % |
| Tool calls (hermes `func_calling_singleturn`) | 0,0084 | 99,2 % |

Rendimiento de decodificación en una Radeon Pro V620 (gfx1030, límite de 180 W):

| Variante | Head del drafter | Bytes | tok/s a 0 / 16K / 60K de contexto |
|---|---|---|---|
| `mtp2.rad` | 2-bit (u2) | 18.495.123.456 | 143,3 / 126,0 / 93,1 |
| `mtp4.rad` | 4-bit (u4) | 18.562.232.320 | 135,3 / 119,9 / 90,0 |
| `mtp8.rad` | 8-bit (int8) | 18.421.723.136 | 136,5 / 120,8 / 90,6 |

La caché KV en int8 añade aproximadamente 0,002 al KLD de respuesta en chat general respecto a bf16; se recomienda `kv-cache-dtype: bf16` si hay memoria suficiente.

## Requisitos de hardware

- VRAM estimada: 17,2 GiB para los pesos (18,5 GB en disco), más caché KV para 72K tokens en int8 y 768 MiB de prefix cache; el total encaja en una GPU de 32 GB.
- GPU recomendadas: Radeon Pro V620 (gfx1030, 32 GB), la única tarjeta en la que el autor ha probado el modelo. Otras tarjetas no están verificadas.
- GPU consumer: no se documenta compatibilidad con GPUs consumer; el requisito de 32 GB de VRAM excluye la mayoría de tarjetas consumer actuales.
- Opciones de despliegue: exclusivamente Radiance (`opengfx1030/radiance`, rama `gfx1030`, commit `1b0653e9a`, build Release), mediante `radiance --config radiance.yaml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 143,3 tok/s en contexto corto, 126,0 tok/s a 16K y 93,1 tok/s a 60K con la variante `mtp2.rad` en Radeon Pro V620 con límite de 180 W.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| `quark75/gemma-4-26B-A4B-it-iqr-v4` | 26B totales / 4B activos | 72K | Apache-2.0 | `.rad` (Radiance), solo AMD gfx1030 probado | 143,3 tok/s en V620; KLD 0,0289 en chat general |
| `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized` (modelo base) | 26B totales / 4B activos | No disponible | Apache-2.0 (según licencia de Gemma 4) | Safetensors (presumible, no confirmado) | Referencia bf16; muy lento en una GPU de 32 GB según el autor |
| `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant` (modelo base) | 26B totales / 4B activos | No disponible | Apache-2.0 (según licencia de Gemma 4) | Safetensors (presumible, no confirmado) | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión independiente, no una publicación oficial de Google; el soporte y la validación corren a cargo del autor.
- Solo está probado con un build concreto de Radiance (rama `gfx1030`, commit `1b0653e9a`) en una Radeon Pro V620; otros builds y otras tarjetas no están verificados.
- El formato `.rad` es específico de Radiance, lo que limita la portabilidad a otros runtimes (vLLM, llama.cpp, Ollama, TGI no están soportados según la información disponible).
- La calibración y las métricas de calidad se midieron con respuestas generadas por conversiones 4-bit previas (chat y código) debido a la lentitud del bf16 en una GPU de 32 GB; esto puede introducir sesgo en la evaluación.
- La caché KV en int8 añade unos 0,002 de KLD en chat general; para máxima fidelidad se recomienda bf16 si hay VRAM suficiente.
- El modo thinking está activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explícitamente.
- No se documentan sesgos conocidos, riesgo de alucinación ni idiomas soportados; deben evaluarse por cuenta propia antes de usar en producción.
- La licencia declarada es Apache-2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar los términos aplicables al modelo base antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/quark75/gemma-4-26B-A4B-it-iqr-v4
- Repositorio Radiance: https://github.com/opengfx1030/radiance
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Modelo base (assistant): https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant
