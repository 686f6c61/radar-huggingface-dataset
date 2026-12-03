# Ternii/Qwen3.6-35B-A3B-TR2.25-G-GGUF

## Resumen

Qwen3.6-35B-A3B-TR2.25-G-GGUF es una cuantización ternaria (promedio de 2,25 trits por peso) del modelo Qwen3.6-35B-A3B del equipo Qwen, publicada por el usuario Ternii (Wai Chung) bajo licencia Apache-2.0. Se trata de una traducción de pesos sin reentrenamiento que empaqueta los códigos y escalas de la variante TR2.25-G original en un único archivo GGUF, pensado específicamente para ejecutar el modelo en llama.cpp sobre Apple Silicon (Metal) y, desde la revisión r4, también sobre CUDA.

El modelo base es un transformer con arquitectura MoE (mezcla de expertos) de 34.660.610.688 parámetros totales (aproximadamente 35B) con 3B de parámetros activos por token, lo que permite una inferencia notablemente más ligera que un modelo denso equivalente. La cuantización ternaria reduce drásticamente los requisitos de memoria: el repositorio completo ocupa 19 GB y el autor documenta despliegues funcionales en Macs de 16 GB mediante caché de expertos en SSD.

Su relevancia actual radica en que demuestra que un MoE de 35B puede ejecutarse en hardware de consumo (MacBook Air de 16 GB, DGX Spark) con un rendimiento de decodificación de entre 91,7 y 166,1 tokens/s según la plataforma y las optimizaciones activadas. No obstante, requiere una bifurcación parcheada de llama.cpp: los tipos de tensor TQ9_128, TQ27_128 y TQ81_128 no existen en el llama.cpp upstream, por lo que las compilaciones estándar, LM Studio y Ollama no pueden cargarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen3.6-35B-A3B |
| Parámetros totales | 34.660.610.688 (aproximadamente 35B) |
| Parámetros activos | 3B (según el nombre del modelo base A3B) |
| Longitud de contexto | no disponible (los ejemplos de ejecución usan `-c 4096`) |
| Tipos de cuantización | Ternaria TR2.25 (2,25 trits por peso de media); tipos de tensor TQ9_128, TQ27_128, TQ81_128; cabezal MTP opcional en Q8_0 y Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un único archivo principal más archivos MTP opcionales) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, desarrollado por el equipo Qwen. La cuantización TR2.25-G no implica reentrenamiento: es una traducción de pesos que representa cada peso con un promedio de 2,25 trits, manteniendo los mismos códigos y escalas que la variante TR2.25-G original. El autor indica que los datasets de referencia asociados al modelo incluyen nvidia/OpenCodeInstruct, EleutherAI/hendrycks_math y openai/gsm8k, aunque no se detalla la composición exacta del corpus de entrenamiento del modelo base ni el número de tokens.

La innovación técnica principal es el esquema de cuantización ternaria con tipos de tensor propios (TQ9_128, TQ27_128, TQ81_128) implementados en una serie de parches sobre ggml-org/llama.cpp. El autor documenta optimizaciones adicionales: decodificación especulativa mediante n-gram drafting y un cabezal MTP (multi-token-prediction) opcional como archivo separado, un bucle de decodificación opcional (`LLAMA_DECLOOP=1 GGML_METAL_DECLOOP=1`) que mejora el rendimiento sin alterar la salida, y una ruta de prompt con tensor cores en CUDA que modifica ligeramente las salidas (se puede desactivar con `GGML_CUDA_TQ_MM=0`). También existe un modo de caché de expertos en SSD para equipos con poca memoria.

## Capacidades

- Generación de texto conversacional y razonamiento general, heredadas del modelo base Qwen3.6-35B-A3B.
- Generación de código: los benchmarks reportados incluyen HumanEval+ y MBPP+, y los datasets de referencia incluyen OpenCodeInstruct.
- Razonamiento matemático: se reportan resultados en GSM8K y el dataset de referencia es hendrycks_math.
- Decodificación especulativa con cabezal MTP opcional y n-gram drafting.
- Soporte de plantilla de chat mediante `--jinja` en llama-server.
- Modelo exclusivamente de texto: no incluye codificador de visión.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Ejecución local de un MoE de 35B en un MacBook Air de 16 GB: mediante el modo experimental de caché de expertos en SSD (`LLAMA_MOE_SSD=1`, caché de 8.400 MiB), el modelo puede ejecutarse con contexto de 4.096 tokens, lo que permite disponer de un modelo grande en hardware muy limitado.
- Asistente de código en local para desarrolladores con Apple Silicon: el modelo soporta generación de código y se sirve con llama-server y plantilla Jinja, integrándose en un flujo de trabajo local sin dependencia de la nube.
- Razonamiento matemático asistido: los resultados en GSM8K (90,83 en la ruta CUDA nueva) lo hacen adecuado para resolver problemas aritméticos de varios pasos en un entorno local.
- Despliegue en estación de trabajo con DGX Spark (GB10): el autor reporta 91,7 tokens/s de decodificación y 2.132 tokens/s de prompt a 512 tokens, lo que permite uso interactivo intensivo sobre CUDA.
- Servicio de chat local con contexto de 4.096 tokens: mediante `llama-server -c 4096 -fa on --jinja -np 1`, adecuado para conversaciones multi-turno de longitud moderada en una máquina de escritorio.
- Experimentación con cuantización ternaria: investigadores que evalúen el impacto de la cuantización TR2.25 frente a la variante de mayor fidelidad TR2.27-GK pueden comparar ambas con los mismos comandos y hardware.
- Pruebas de decodificación especulativa: el cabezal MTP y el n-gram drafting permiten medir aceleraciones de decodificación (por ejemplo, ×1,31 en un M5 Max) en entornos de investigación de optimización de inferencia.

## Benchmarks y rendimiento

| Benchmark | TR2.25-G (ruta CUDA nueva) | TR2.25-G (ruta CUDA anterior) |
|---|---|---|
| GSM8K | 90,83 | 90,37 |
| HumanEval+ | 92,07 | 92,07 |
| MBPP+ | 91,01 | 91,27 |

Métricas de fidelidad frente al modelo original reportadas por el autor:

| Métrica | TR2.25-G | TR2.27-GK |
|---|---|---|
| KLD medio | 0,176 | 0,087 |
| Coincidencia del token superior | 80 % | 88 % |
| Perplejidad | 8,12 | 7,38 |

Rendimiento de decodificación reportado: 91,7 tokens/s en DGX Spark (CUDA, frente a 85,5 en r5) y 166,1 tokens/s en M5 Max con decodificación especulativa y bucle de decodificación (frente a 159,7 en r9). En el MacBook Air M5 de 16 GB, la mejora de r10 frente a r9 es de ×1,01.

## Requisitos de hardware

- Repositorio completo: 19 GB. El archivo GGUF principal más el cabezal MTP Q8_0 (1,34 GiB) o Q4_K_M (1,02 GiB).
- Mac con 24 GB o más: expertos completamente en memoria; se recomienda el cabezal MTP Q8_0 con n-gram drafting y bucle de decodificación.
- Mac con 16 GB: modo experimental con expertos en SSD detrás de una caché de 8.400 MiB, cabezal MTP Q4_K_M y 1 token de borrador; se recomienda `caffeinate` para evitar que la GPU baje de frecuencia.
- DGX Spark (GB10): soporte CUDA desde la revisión r4 del runtime, con 91,7 tokens/s de decodificación.
- GPU de consumo: no se documentan pruebas en RTX 4090 u otras GPU consumer; el soporte CUDA se ha probado únicamente en DGX Spark (GB10).
- Opciones de despliegue: exclusivamente llama.cpp parcheado (serie de parches sobre ggml-org/llama.cpp @ff5a233). Las compilaciones estándar de llama.cpp, LM Studio y Ollama no pueden cargar el modelo por los tipos de tensor propios.
- Binarios listos: llama.cpp-tr-b11721-r11 para macOS arm64 (Metal) y Linux arm64 (CPU y CUDA para DGX Spark).
- Apple Silicon requiere macOS 13.3 o superior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-TR2.25-G-GGUF | 35B totales, 3B activos | no disponible | Apache-2.0 | GGUF ternario | Este modelo; menor fidelidad, menor tamaño |
| Qwen3.6-35B-A3B-TR2.27-GK-GGUF | 35B totales, 3B activos | no disponible | Apache-2.0 | GGUF ternario | Misma familia; KLD 0,087, perplejidad 7,38, 0,15 GB más y 3-7 % más lento |
| Qwen/Qwen3.6-35B-A3B | 35B totales, 3B activos | no disponible | Apache-2.0 | safetensors | Modelo base sin cuantizar; requiere mucho más hardware |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Requiere una bifurcación parcheada de llama.cpp: los tipos de tensor TQ9_128, TQ27_128 y TQ81_128 no existen en upstream, por lo que las herramientas estándar (LM Studio, Ollama, llama.cpp oficial) no pueden cargarlo.
- Pérdida de fidelidad respecto al modelo original: KLD medio de 0,176, coincidencia del token superior del 80 % y perplejidad de 8,12, peores que la variante TR2.27-GK.
- Solo texto: no incluye codificador de visión.
- Idioma: únicamente inglés según la etiqueta declarada; no se documenta soporte de otros idiomas.
- En CUDA, la ruta de prompt con tensor cores cambia las salidas; si se necesita reproducibilidad con versiones anteriores, debe desactivarse con `GGML_CUDA_TQ_MM=0`.
- El modo de 16 GB con caché de expertos en SSD es experimental y depende de la velocidad del almacenamiento.
- El soporte CUDA solo se ha probado en DGX Spark (GB10); no hay garantías en otras GPU.
- Riesgo de alucinación y sesgos: no documentados específicamente para esta cuantización; se heredan los del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero la obligación de usar un runtime parcheado puede complicar el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.25-G-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante de mayor fidelidad: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.27-GK-GGUF
- Runtime parcheado (llama.cpp): https://github.com/ternii-ai/tritq-vllm/tree/main/runtime/llama.cpp
- Binarios r11: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r11
- Instalador para Mac: https://raw.githubusercontent.com/ternii-ai/tritq-vllm/main/mac/qwen36-35b.sh
