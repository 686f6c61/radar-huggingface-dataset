# zephel01/Qwen4-35B-A3B-ja-clean-GGUF

## Resumen

Qwen4-35B-A3B-ja-clean-GGUF es una coleccion de cuantizaciones GGUF de baja precision del modelo satost112/Qwen4-35B-A3B-ja-clean, un ajuste fino en japones del Qwen4-35B-A3B de Alibaba Cloud (Qwen Team). El trabajo lo publica zephel01, autor de la herramienta Abyss, con el objetivo de hacer viable el modelo en equipos con memoria limitada: Macs de 16 a 32 GB y GPUs consumer con 16 a 32 GB de VRAM. El modelo base es un transformer de tipo MoE con 35.000 millones de parametros totales y 3.000 millones activos por token.

El problema que resuelve es doble. Por un lado, el ajuste ja-clean corrige la tendencia del Qwen4 original a mezclar caracteres chinos simplificados, hangul y fragmentos de palabras en ingles dentro de respuestas en japones. Por otro, esta publicacion ofrece cuantizaciones de 11 a 21 GB que caben en hardware de consumo, algo imposible con los pesos completos. La tecnica empleada es un "overlay" selectivo: se sobreescriben 17 tensores del ajuste ja-clean en Q8_0 sobre las cuantizaciones de unsloth, dejando el resto de tensores (incluidos los expertos) intactos.

Es relevante ahora porque demuestra un patron de publicacion eficiente para modelos MoE grandes: reutilizar cuantizaciones existentes y sustituir solo las capas criticas, reduciendo el coste de generar nuevas variantes. Ademas incluye una evaluacion cuantitativa del efecto de limpieza linguistica por cada nivel de cuantizacion, con datos medidos en llama.cpp sobre una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 16384`) |
| Tipos de cuantizacion | UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-IQ4_XS |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en 2 archivos por cuantizacion; requiere ademas una tabla n-gram "engram" de 11,52 GB en formato GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos. La model card menciona capas de atencion en los niveles 35 y 39 y capas "delta-net" en los niveles 34, 36, 37 y 38, lo que sugiere una arquitectura hibrida con componentes de estado recurrente o delta, aunque no se detalla su funcionamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

El ajuste ja-clean, realizado por Skill Bridge Co. (satost112), reduce la contaminacion linguistica en respuestas japonesas. La publicacion de zephel01 no reentrena el modelo: toma las cuantizaciones de unsloth/Qwen4-35B-A3B-GGUF y sobreescribe 17 tensores del ajuste ja-clean (revision `9f4c8d2c`) en Q8_0, entre ellos la capa de salida, las atenciones de los niveles 35 y 39 y las capas delta-net de los niveles 34, 36, 37 y 38. El resto de tensores, incluidos los expertos, se mantienen byte a byte. La herramienta usada es `tools/q4_overlay.py` de Abyss.

Una innovacion destacable es el uso de una tabla n-gram externa llamada "engram" (11,52 GB, en `unsloth/Qwen4-35B-A3B-GGUF`), necesaria para todos los archivos y no incluida en este repositorio. Se carga con la opcion `--ple` de llama.cpp y puede colocarse en CPU con `-ot per_layer_token_embd=CPU` en Mac. Se requiere una version reciente de llama.cpp compatible con `qwen4exp` y `--ple`.

## Capacidades

- Generacion de texto en japones e ingles, con el ajuste ja-clean orientado a evitar mezcla de caracteres chinos simplificados, hangul y fragmentos de ingles.
- Razonamiento con modo "thinking" opcional; se desactiva por peticion con `"chat_template_kwargs": {"enable_thinking": false}`.
- Soporte de plantilla de chat Jinja (`--jinja` en llama.cpp).
- Capacidades de codigo, matematicas y tool calling: no confirmadas en la informacion disponible para esta variante.
- Capacidades de vision o audio: no disponibles.
- Multilingue limitado a japones e ingles segun los metadatos; el ajuste ja-clean penaliza activamente la produccion de caracteres chinos.
- Ejecucion en CPU y GPU mediante llama.cpp, con reparto de capas configurable.

## Casos de uso

- Asistencia conversacional en japones en equipos de sobremesa: con la cuantizacion UD-IQ2_XXS (12,14 GB) el modelo cabe en una GPU de 16 GB o en un Mac de 16 GB, permitiendo un chatbot local en japones sin fugas de caracteres chinos ni hangul.
- Despliegue en Macs de 24 o 32 GB: las variantes UD-Q2_K_XL (16,32 GB) y UD-IQ3_XXS (17,36 GB) encajan en el limite de memoria grafica unificada, ampliable con `sudo sysctl iogpu.wired_limit_mb`. Util para prototipado y demos sin GPU dedicada.
- Generacion de contenido en japones con requisitos de pureza linguistica: el ajuste reduce la contaminacion de caracteres del 35,0% al 0,3-1,7% segun cuantizacion, lo que lo hace adecuado para publicacion de textos donde el mezclado de escrituras es inaceptable.
- Servicio de inferencia local con llama-server: el ejemplo oficial levanta un servidor con contexto de 16.384 tokens, plantilla Jinja y muestreo recomendado (temperature 0,7, top_p 0,8, top_k 20), apto para integrarse en aplicaciones internas.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas por nivel de cuantizacion, lo que permite elegir el compromiso tamano/calidad con datos, util en laboratorios que ajustan presupuesto de VRAM.
- Traduccion o generacion bilingue japones-ingles: el modelo conserva la capacidad de responder en ingles (27 de 27 peticiones en idioma extranjero en la mayoria de cuantizaciones), aunque el ajuste muestra una ligera perdida en peticiones de chino simplificado.
- Integracion en pipelines de Abyss: la herramienta reproduce el ajuste con `--model qwen4-35b-ja` y `--quant UD-IQ2_XXS`, sin necesidad de descargar estos archivos, lo que facilita entornos automatizados de Windows y Linux.

## Benchmarks y rendimiento

Evaluacion propia del autor en llama.cpp (commit `0bc838c`, 2026-12-10) sobre una RTX 5090, con 300 preguntas en japones y 27 peticiones en idioma extranjero, modo sin thinking, temperature 0,7, top_p 0,8, top_k 20, presence penalty 1,5:

| Modelo / cuantizacion | Mezcla de chino simplificado | Hangul | Fragmentos en minuscula inglesa | Peticiones en idioma extranjero |
|---|---|---|---|---|
| Qwen4-35B-A3B original (unsloth UD-IQ2_XXS) | 105/300 (35,0%) | 7 (2,3%) | 51 (17,0%) | 27/27 |
| ja-clean UD-IQ1_M | 2 (0,7%) | 0 | 5 (1,7%) | 26/27 |
| ja-clean UD-IQ2_XXS | 1 (0,3%) | 1 (0,3%) | 9 (3,0%) | 27/27 |
| ja-clean UD-IQ2_M | 2 (0,7%) | 1 (0,3%) | 6 (2,0%) | 26/27 |
| ja-clean UD-Q2_K_XL | 5 (1,7%) | 1 (0,3%) | 6 (2,0%) | 27/27 |
| ja-clean UD-IQ3_XXS | 3 (1,0%) | 1 (0,3%) | 7 (2,3%) | 27/27 |
| ja-clean UD-Q3_K_XL | 1 (0,3%) | 0 | 9 (3,0%) | 27/27 |
| ja-clean UD-IQ4_XS | 2 (0,7%) | 0 | 9 (3,0%) | 26/27 |

Notas del autor: las diferencias entre cuantizaciones (1 a 5 preguntas) tienen intervalos de confianza del 95% solapados, por lo que no son significativas. El unico fallo en las 27 peticiones extranjeras corresponde a solicitudes de chino simplificado respondidas en caracteres tradicionales o japoneses. La evaluacion mide solo mezcla de escrituras, no calidad del texto. Rendimiento: unos 90 tok/s con IQ2_XXS en RTX 5090, una peticion, japones corto. No hay datos de velocidad en Mac.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo, sin engram): de 11,17 GB (UD-IQ1_M) a 20,68 GB (UD-IQ4_XS). Hay que anadir la tabla engram de 11,52 GB, que puede residir en RAM del sistema.
- Mac: el modelo cabe desde 16 GB de RAM (IQ1_M, IQ2_XXS), con 24 GB para IQ2_M, Q2_K_XL e IQ3_XXS, y 32 GB para Q3_K_XL e IQ4_XS. En Mac la GPU usa por defecto unos dos tercios de la RAM; se puede ampliar con `sudo sysctl iogpu.wired_limit_mb`.
- Windows/Linux con GPU: el cuerpo va a VRAM y la tabla engram a RAM del sistema (unos 16 GB libres). La cuantizacion se elige segun la VRAM: 16 GB para IQ2_XXS, 24 GB para Q2_K_XL, IQ3_XXS y Q3_K_XL, 24-32 GB para IQ4_XS.
- GPUs recomendadas: RTX 5090 (medicion oficial, 90 tok/s con IQ2_XXS), RTX 4090 y GPUs de 24 GB para las variantes Q3; GPUs de 16 GB para IQ2.
- Cabe en GPU consumer: si, desde 16 GB (IQ2_XXS) hasta 24-32 GB (IQ4_XS). No se recomienda IQ1_M salvo como ultimo recurso por perdida notable de calidad.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de `qwen4exp` y `--ple`; es el unico runtime documentado. No se mencionan vLLM, Ollama ni TGI.
- Throughput: aproximadamente 90 tok/s en RTX 5090 con IQ2_XXS, una peticion, texto japones corto. Latencia y velocidad en Mac no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original, Alibaba) | 35B totales / 3B activos | no disponible | no disponible en la informacion | unsloth publica GGUF | Mezcla de escrituras en japones: 35,0% de respuestas con chino simplificado |
| satost112/Qwen4-35B-A3B-ja-clean | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, pesos completos | Ajuste japones que corrige la mezcla; requiere hardware de mayor capacidad |
| zephel01/Qwen4-35B-A3B-ja-clean-GGUF (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, 7 cuantizaciones GGUF | Mismo ajuste en 11-21 GB; requiere engram externo de 11,52 GB |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | Cuantizaciones sin ajuste japones; fuente de los tensores base y del engram |

## Limitaciones y advertencias

- La evaluacion publicada mide solo mezcla de escrituras, no calidad, coherencia ni fidelidad de las respuestas. No hay benchmarks estandar.
- La cuantizacion UD-IQ1_M degrada notablemente la calidad segun el propio autor; solo debe usarse si no cabe ninguna otra.
- El ajuste ja-clean empuja al modelo a evitar caracteres chinos, lo que provoca fallos en peticiones explicitas de chino simplificado (1 de 27 en varias cuantizaciones).
- Requiere una version reciente de llama.cpp con soporte de `qwen4exp` y `--ple`; versiones antiguas no cargaran el modelo.
- Necesita la tabla engram externa (11,52 GB) no incluida en el repositorio; sin ella el modelo no funciona.
- En Mac, si el cuerpo y el engram no caben en RAM, parte del engram se lee de disco, con impacto en velocidad no cuantificado por el autor.
- La velocidad en Mac no esta verificada; solo hay datos de una RTX 5090.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` y respetarse las atribuciones a Qwen Team, Skill Bridge Co. y unsloth.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zephel01/Qwen4-35B-A3B-ja-clean-GGUF
- Modelo base del ajuste: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Cuantizaciones de origen y tabla engram: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Herramienta Abyss: https://github.com/zephel01/Abyss
- Issues de Abyss (reporte de fallos): https://github.com/zephel01/Abyss/issues
