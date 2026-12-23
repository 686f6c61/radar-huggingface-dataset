# yss-tazawa/qwen4-ja-clean-strata

## Resumen

`yss-tazawa/qwen4-ja-clean-strata` es un paquete de conversión no oficial que adapta los pesos GGUF de Qwen4-35B-A3B ja-clean (una variante afinada para japonés del modelo base `Qwen/Qwen4-35B-A3B`) al formato propietario de Strata, un motor de inferencia con control propio. El autor, yss-tazawa, no ha realizado la cuantización: parte de los GGUF públicos de `satost112/Qwen4-35B-A3B-ja-clean-GGUF` (Apache-2.0) y los convierte con las herramientas `qwen4_split_gguf.py` e `iq_pack.py` que acompañan a Strata control 0.1.82, generando un `trunk40.gguf` y un directorio `pack/` con los expertos y pesos densos.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, según la nomenclatura A3B. El paquete incluye dos cuantizaciones: IQ4_XS (4 bits, recomendada como principal) e IQ3_M (3 bits, para entornos con poca memoria). El contexto configurado en el perfil de ejemplo alcanza 1.048.576 tokens (1M), con KV cache cuantizado en int8 y decodificación especulativa por prompt-lookup.

Su relevancia radica en que permite ejecutar un MoE de 35B con contexto de 1M en GPU de consumo (12 GB de VRAM, o incluso 8 GB con degradación) mediante el motor Strata, con benchmarks medidos en RTX 3060 12GB y RTX 2070 SUPER 8GB. Es un artefacto de nicho: solo útil si se dispone de Strata en Windows 11 (o Linux con el motor Qwen4) y se necesita un modelo japonés de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), motor Strata `arch: qwen4exp` |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | 1.048.576 tokens (perfil de ejemplo `config-example-1m.json`) |
| Tipos de cuantizacion | IQ4_XS (4 bits) e IQ3_M (3 bits) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`trunk40.gguf`) + `pack/` (dense.bin, experts), `ple.gguf`, `expert-profile.bin` |

Tamaños de los artefactos:

| Cuantizacion | trunk40.gguf | pack (dense + experts) |
|---|---:|---:|
| IQ4_XS | 18,18 GiB (19.518.127.776 B) | 16,66 GiB (dense 0,72 GiB + experts 15,94 GiB) |
| IQ3_M | 15,17 GiB (16.285.974.176 B) | 13,81 GiB (dense 0,75 GiB + experts 13,06 GiB) |

El repositorio ocupa 48,9 GB en total e incluye `SHA256SUMS.txt` para verificación de integridad.

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token. La variante `ja-clean` (de Skillbridge / satost112) es un ajuste orientado a japonés que, según la model card, reduce la contaminación de inglés y chino en el razonamiento (se mencionan casos residuales como `sees` o `以 structure` en reasoning). No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de este repositorio no está en el entrenamiento sino en el formato de ejecución: los pesos se separan en un `trunk40.gguf` y un `pack/` con `dense.bin` y los expertos, de modo que el motor Strata puede cachear expertos bajo demanda (`--expert-cache auto`) y mantener en RAM fija el KV cache (`--kv-resident 16384`) y la tabla PLE (`ple.gguf`). El perfil de 1M activa decodificación especulativa por prompt-lookup (`--spec 2`), que según el autor incrementa la velocidad de generación entre un 20% y un 24% sin alterar la calidad. Los bytes de expertos y PLE son invariantes respecto al GGUF de origen: el repositorio no recuantiza.

## Capacidades

- Generación de texto en japonés con modo de razonamiento activado (`thinking: on`, `effort: high`) y etiquetas think.
- Razonamiento multi-paso y cadenas de pensamiento largas, con contexto de hasta 1M tokens.
- Capacidad de visión (entrada de imágenes) si se activa `--vision` con el mmproj oficial `mmproj-Qwen4-35B-A3B-BF16.gguf` y `strata-vision.exe`; el codificador visual se ejecuta en CPU.
- Conversaciones multi-turno con caché de conversación configurable (`--conversation-cache-mib 8192`).
- Ajuste fino de muestreo recomendado por el autor: `temperature 0.7 / top_p 0.8 / top_k 20 / presence_penalty 0.7`, para evitar la inserción de espacios en identificadores y la variación tipográfica en torno a paréntesis y puntuación de ancho completo.
- No se documenta soporte de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso

- Procesamiento de documentos largos en japonés: con 1M tokens de contexto y prefill medido de 1.667,9 tok/s en una entrada de 159.913 tokens (RTX 3060 12GB), el modelo puede analizar contratos, informes o expedientes completos sin troceado previo.
- Asistente conversacional de contexto extenso: la caché de conversación de 8.192 MiB y el KV residente de 16.384 tokens permiten mantener diálogos multi-turno con historial largo en una máquina de escritorio.
- Análisis de imágenes con texto en japonés: activando `--vision` con el mmproj BF16, el modelo describe figuras y lee números (el autor reporta una prueba con una imagen de figura y el número 42 resuelta correctamente).
- Generación de texto con razonamiento explícito: el modo `thinking: on` con `effort: high` es adecuado para tareas que requieren cadena de pensamiento, como resolución de problemas o explicación de código.
- Inferencia local en GPU de consumo: con 12 GB de VRAM (RTX 3060) o 8 GB (RTX 2070 SUPER), el modelo es desplegable en equipos de escritorio sin servidor dedicado, útil para prototipado y evaluación offline.
- Evaluación comparativa de cuantizaciones: el repositorio incluye dos cuantizaciones y benchmarks medidos, lo que permite decidir entre IQ4_XS (mejor prefill en 12 GB) e IQ3_M (mejor prefill en 8 GB, donde es un 35% más rápido en prefill según el autor).
- Reproducción de pipelines de conversión: los scripts `qwen4_split_gguf.py` e `iq_pack.py` y el `scripts/convert.ps1` documentado permiten replicar el proceso sobre otros GGUF del mismo modelo base.

## Benchmarks y rendimiento

Mediciones del autor con perfil de 1M, sampling 0.7 / 0.8 / 20 y motor 0.1.79. La primera tabla corresponde a RTX 3060 12GB, RAM 64GB, i9-9900K (medidas previas a introducir `presence_penalty 0.7`):

| Escenario | IQ4_XS prefill / decode | IQ3_M prefill / decode |
|---|---:|---:|
| 11.743 tok entrada / 512 salida | 1.931,7 tok/s / 78,3 tok/s | 1.916,9 tok/s / 84,9 tok/s |
| 159.913 tok entrada / 4.000 salida | 1.667,9 tok/s / 81,3 tok/s | 1.491,6 tok/s / 82,5 tok/s |
| 357.658 tok entrada (147.926 en caché + 209.732 leídos) / 4.000 salida | 1.224,8 tok/s (nuevo) / 98,3 tok/s | 1.127,3 tok/s (nuevo) / 78,7 tok/s |

Segunda tabla, RTX 2070 SUPER 8GB, mismas condiciones, salida de 512 tokens, mediana de 3 ejecuciones, VRAM usada 6.690–6.696 MiB de 8.192 MiB:

| Escenario | IQ4_XS prefill / decode | IQ3_M prefill / decode |
|---|---:|---:|
| short (41 tok entrada) | 61,8 tok/s (referencia) / 60,8 tok/s | 67,4 tok/s (referencia) / 55,4 tok/s |
| 11.743 tok entrada / 512 salida | 735,3 tok/s / 59,2 tok/s | 996,8 tok/s / 55,7 tok/s |

Conclusiones reportadas por el autor: en 12 GB, IQ4_XS es más rápido en prefill en todas las condiciones (un 11,8% más a 160k); en 8 GB, IQ3_M es un 35% más rápido en prefill (996,8 frente a 735,3 tok/s), mientras que IQ4_XS mantiene mejor decode (59,2 frente a 55,7 tok/s). En 8 GB, el prefill cae al 38–52% y el decode al 66–76% respecto a la 3060 12GB, porque los expertos no caben en VRAM y se sirven por RAM/PCIe.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 12 GB recomendados (medido en RTX 3060 12GB); 8 GB funcionan con degradación (RTX 2070 SUPER 8GB, uso de VRAM ~6,7 GB).
- RAM: 64 GB recomendados; el perfil de 1M reserva ~10,3 GiB de RAM fijada para KV cache, más la tabla PLE.
- GPU recomendadas: RTX 3060 12GB como referencia; RTX 2070 SUPER 8GB como mínimo probado. No hay datos de A100, H100 ni otras GPU en la información disponible.
- Despliegue: exclusivamente mediante el motor Strata (control 0.1.82 y motor Qwen4 0.1.79). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Sistema operativo: Windows 11 (entorno medido); Linux posible si el motor Qwen4 de Strata está disponible.
- Latencia y throughput: ver la sección de benchmarks; el perfil de 1M incluye `--spec 2` (prompt-lookup), que según el autor añade un 20–24% de velocidad de generación sin cambios de calidad.
- Para visión: `strata-vision.exe` y `mmproj-Qwen4-35B-A3B-BF16.gguf`; el codificador visual se ejecuta en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La única referencia directa es el modelo base y su variante GGUF de origen:

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `yss-tazawa/qwen4-ja-clean-strata` | 35B totales / ~3B activos | 1.048.576 | Apache-2.0 | GGUF + pack Strata | Requiere Strata |
| `satost112/Qwen4-35B-A3B-ja-clean-GGUF` | 35B totales / ~3B activos | no disponible | Apache-2.0 | GGUF estándar | Motor GGUF compatible |
| `Qwen/Qwen4-35B-A3B` | 35B totales / ~3B activos | no disponible | Apache-2.0 | no disponible | Hugging Face |

El resto de alternativas de la misma categoría (MoE de ~35B con contexto largo) no está documentado en la información disponible.

## Limitaciones y advertencias

- Es un paquete no oficial: no está respaldado por Skillbridge, satost112, Qwen ni Strata. El autor lo indica explícitamente.
- Dependencia de un motor propietario: solo funciona con Strata (control 0.1.82 y motor Qwen4 0.1.79); no es portable a llama.cpp, vLLM u otros runtimes.
- El repositorio no recuantiza: los expertos y la tabla PLE son idénticos al GGUF de origen, por lo que la calidad hereda la de la cuantización IQ4_XS o IQ3_M de `satost112`.
- Idioma: la model card declara solo japonés (`ja`); no hay garantía de calidad en castellano ni en otros idiomas.
- Contaminación lingüística residual: el autor reporta casos de inglés y chino en el razonamiento (`sees`, `以 structure`), aunque la variante ja-clean los reduce.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual; el uso en producción debe acompañarse de verificación.
- Ajuste de muestreo necesario: con `temperature 1.0` aparecen espacios espurios en identificadores; se recomienda `0.7 / 0.8 / 20` con `presence_penalty 0.7`. Incluso así, el autor señala que pueden quedar espacios en torno a paréntesis y puntuación de ancho completo.
- Visión: el mmproj no está incluido en el repositorio; hay que descargarlo aparte. Si `--vision` se pasa con un argumento adicional, el arranque falla con `unknown argument`.
- En GPU de 8 GB, el rendimiento de prefill cae de forma significativa (38–52% del de una 3060 12GB) por falta de espacio para los expertos.
- Licencia Apache-2.0: permite uso comercial, pero la licencia del modelo base y de la variante ja-clean debe verificarse por separado; ambos se declaran Apache-2.0 en la información disponible.
- El recuento de parámetros del repositorio no está verificado; los tamaños citados son los de los artefactos publicados, no una inferencia a partir del nombre.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yss-tazawa/qwen4-ja-clean-strata
- GGUF de origen: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Heretic: https://huggingface.co/yss-tazawa/qwen4-ja-clean-heretic-strata
- Procedimiento y evaluación (GitHub): https://github.com/yss-tazawa/qwen4-ja-clean-strata
