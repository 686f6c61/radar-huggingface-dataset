# T0MANnn/sci-llm-jp-4-8b-thinking-imatrix-GGUF

## Resumen

`T0MANnn/sci-llm-jp-4-8b-thinking-imatrix-GGUF` es un repositorio de cuantizaciones GGUF de la familia `imatrix`, generado por el usuario T0MANnn a partir del modelo base `llm-jp/sci-llm-jp-4-8b-thinking` de LLM-jp. Ofrece una suite completa de ficheros en precisiones de 2 a 8 bits (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_S, IQ3_XXS, IQ2_S e IQ2_XS), calibrada con un corpus bilingue japones-ingles-codigo y evaluada frente al checkpoint BF16 original mediante la herramienta `llama-perplexity --kl-divergence`.

El modelo base es un LLM de 8.590.200.832 parametros (aproximadamente 8,6 mil millones) orientado a razonamiento cientifico con modo de pensamiento, entrenado por LLM-jp para japones e ingles. El valor principal de este repositorio es que permite ejecutar ese modelo en hardware modesto: las cuantizaciones de 4 bits ocupan entre 4,49 y 4,94 GB, lo que las hace viables en GPUs de consumo, mientras que las de 5 a 8 bits (5,73-8,51 GB) conservan una fidelidad muy alta frente al BF16 de 16,01 GB.

Es relevante ahora por su combinacion de licencia Apache 2.0, soporte nativo en `llama.cpp` y una tabla de benchmarks KLD publicada fichero por fichero que permite elegir la cuantizacion segun el compromiso entre VRAM disponible y perdida de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de atencion y capas no disponibles) |
| Parametros totales | 8.590.200.832 (~8,6 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion del repositorio; el ejemplo de uso de `llama-server` emplea `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS (todo `imatrix`, calibrado bilingue ja+en+codigo) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gguf`, libreria `llama.cpp`, build b13747) |
| Tamano del repositorio | 46,0 GB (incluye los nueve ficheros GGUF) |

## Arquitectura y entrenamiento

La informacion disponible corresponde al proceso de cuantizacion, no al entrenamiento del modelo base. El checkpoint `llm-jp/sci-llm-jp-4-8b-thinking` se convirtio primero a GGUF en precision BF16 (16,01 GB) y despues se cuantizo con la herramienta de `llama.cpp` (build `b13747`) en nueve variantes de 2 a 8 bits. Las cuantizaciones `imatrix` emplean una matriz de importancia calculada sobre un corpus de calibracion bilingue de japones, ingles y codigo, lo que permite degradar menos los pesos relevantes que una cuantizacion uniforme.

La evaluacion se realizo con `llama-perplexity --kl-divergence` sobre un corpus de validacion bilingue (japones + ingles + codigo) disjunto del texto de calibracion, con `n_ctx=512` y 20 chunks, aproximadamente 10.240 tokens. El modelo BF16 de referencia obtuvo una perplexidad media de 11,0408. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base, el uso de RLHF o DPO ni sobre innovaciones tecnicas de inferencia del modelo original.

## Capacidades

- Generacion de texto en japones e ingles, con etiquetas think para modo de razonamiento (segun la nomenclatura `thinking` del modelo base).
- Orientado a tareas de ciencia y razonamiento cientifico, segun los tags `science` y `reasoning`.
- Uso conversacional compatible con plantillas de chat (`--jinja` en `llama-server`).
- Compatible con endpoints (`endpoints_compatible`) y con el pipeline `text-generation`.
- Ejecucion en todos los runtimes GGUF: `llama.cpp`, `llama-cpp-python`, LM Studio, Ollama.
- No se ha documentado soporte de tool calling, vision, audio ni agentes multicacion en la informacion disponible.

## Casos de uso

- **Resolucion de problemas cientificos en japones en local**: el modelo puede ejecutarse en una GPU de consumo con `Q4_K_M` (4,94 GB) para responder preguntas de fisica, quimica o matematicas en japones sin enviar datos a la nube; la fidelidad del Top-1 frente a BF16 es del 93,90 %.
- **Asistente de investigacion bilingue ja/en**: con `Q6_K` (6,57 GB) se obtiene un Top-1 del 96,88 % y un delta de perplexidad de +0,51 % frente al BF16, adecuado para resumir articulos cientificos en ambas lenguas dentro de un flujo de escritura tecnica.
- **Despliegue en portatiles y equipos sin GPU dedicada**: las variantes `IQ3_S` (3,75 GB) e `IQ3_XXS` (3,34 GB) permiten inferencia en CPU con `llama.cpp` o LM Studio, a costa de un delta de perplexidad de +1,69 % y +3,78 % respectivamente.
- **Entornos con VRAM muy limitada (6-8 GB)**: `IQ2_S` (2,86 GB) e `IQ2_XS` (2,69 GB) sirven para prototipado rapido o demos, aunque con Top-1 del 77,72-79,63 % frente al BF16.
- **Evaluacion comparativa de cuantizaciones**: el repositorio publica la tabla completa de KLD, delta de perplexidad y Top-1 match, util para decidir el compromiso calidad/VRAM antes de integrar el modelo en un pipeline propio.
- **Generacion y depuracion de codigo en japones**: al haberse calibrado las matrices de importancia con codigo ademas de ja/en, las cuantizaciones 4-5 bits son razonables para completar o explicar fragmentos de codigo con comentarios en japones, mediante `llama-server` con `--jinja`.
- **Servidor de chat local**: `llama-server -m <gguf> -ngl 99 -fa on --jinja -c 8192 --temp 0.6 --top-p 0.95` expone una API compatible con clientes conversacionales en un equipo de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de cuantizacion: KLD media, KLD del percentil 99, delta de perplexidad y coincidencia Top-1 frente al GGUF BF16 de referencia (perplexidad media 11,0408) sobre un corpus bilingue ja+en+codigo.

| Fichero | Tamano (% BF16) | Mean KLD | KLD p99 | Delta PPL | Top-1 match |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 16,01 GB (100,0 %) | 0,00000 | 0,00000 | 0,00 % | 100,00 % |
| Q8_0 | 8,51 GB (53,1 %) | 0,00152 ±0,00025 | 0,00650 | +0,05 % | 98,18 % |
| Q6_K | 6,57 GB (41,0 %) | 0,00386 ±0,00019 | 0,02176 | +0,51 % | 96,88 % |
| Q5_K_M | 5,73 GB (35,8 %) | 0,00576 ±0,00037 | 0,03215 | -0,58 % | 96,20 % |
| Q4_K_M | 4,94 GB (30,9 %) | 0,01375 ±0,00037 | 0,09910 | +0,80 % | 93,90 % |
| IQ4_XS | 4,49 GB (28,1 %) | 0,02067 ±0,00099 | 0,14363 | +0,43 % | 93,51 % |
| IQ3_S | 3,75 GB (23,4 %) | 0,05623 ±0,00122 | 0,35498 | +1,69 % | 88,78 % |
| IQ3_XXS | 3,34 GB (20,9 %) | 0,10053 ±0,00250 | 0,69901 | +3,78 % | 85,18 % |
| IQ2_S | 2,86 GB (17,9 %) | 0,22386 ±0,00495 | 1,60861 | +15,55 % | 79,63 % |
| IQ2_XS | 2,69 GB (16,8 %) | 0,26886 ±0,00549 | 1,82801 | +20,11 % | 77,72 % |

## Requisitos de hardware

- **VRAM estimada**: aproximadamente 4,5-5,5 GB para `IQ4_XS` y `Q4_K_M` (incluye margen para KV cache con contexto moderado), 5,7-7 GB para `Q5_K_M` y `Q6_K`, y 8,5-9 GB para `Q8_0`.
- **GPU recomendadas**: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) funciona bien con cuantizaciones de 4-5 bits. Para `Q8_0` se recomienda una GPU de 12 GB o mas. A100 u H100 son innecesarias para un modelo de 8,6 B, aunque permitirian servirlo con contexto largo y mas concurrencia.
- **Cabe en GPU de consumo**: si. `IQ2_S`/`IQ2_XS` entran en tarjetas de 4-6 GB; `Q4_K_M` e `IQ4_XS` en tarjetas de 8 GB; `Q5_K_M`/`Q6_K` en tarjetas de 8-12 GB.
- **Opciones de despliegue**: `llama.cpp` (`llama-server`, `llama-cli`), `llama-cpp-python`, LM Studio, Ollama y cualquier runtime compatible con GGUF. El ejemplo del autor usa `-ngl 99 -fa on --jinja -c 8192`.
- **Latencia y throughput**: no disponibles. No se han publicado mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sci-llm-jp-4-8b-thinking` (GGUF imatrix, este repo) | ~8,6 B | No disponible (ejemplo con 8192) | KLD 0,01375 y Top-1 93,90 % en Q4_K_M | Apache 2.0 | Hugging Face |
| `llm-jp/sci-llm-jp-4-8b-thinking` (base BF16) | ~8,6 B | No disponible | Referencia 100 % Top-1, 16,01 GB | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de la misma familia (no listadas) | ~8,6 B | No disponible | No disponible | Apache 2.0 | No disponible |

No se dispone de datos de benchmarks de capacidades para comparar con modelos alternativos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- **No es una publicacion oficial de LLM-jp**: el autor declara explicitamente que LLM-jp no creo, reviso ni respalda estos ficheros.
- **Riesgo de alucinacion**: las cuantizaciones de 2-3 bits (IQ2_S, IQ2_XS, IQ3_XXS) muestran un delta de perplexidad del +3,78 % al +20,11 % y una coincidencia Top-1 de entre el 77 % y el 85 %, por lo que degradan de forma notable la calidad de generacion. Para produccion se recomienda Q4_K_M o superior.
- **Idiomas**: solo soporta japones e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- **Contexto**: la longitud de contexto oficial del modelo base no consta en la informacion del repositorio; el valor `-c 8192` es una configuracion de ejemplo, no una garantia de contexto nativo.
- **Licencia**: Apache 2.0 permite uso comercial, pero debe conservarse la atribucion y el aviso de licencia.
- **Integridad de los ficheros**: los SHA-256 de cada quantizacion estan publicados en la model card y en `SHA256SUMS.txt`; conviene verificarlos antes del despliegue.
- **Sesgos**: no se ha documentado informacion sobre sesgos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/T0MANnn/sci-llm-jp-4-8b-thinking-imatrix-GGUF
- Modelo base: https://huggingface.co/llm-jp/sci-llm-jp-4-8b-thinking
- Checksums: https://huggingface.co/T0MANnn/sci-llm-jp-4-8b-thinking-imatrix-GGUF/blob/main/SHA256SUMS.txt
- README en japones: https://huggingface.co/T0MANnn/sci-llm-jp-4-8b-thinking-imatrix-GGUF/blob/main/README_ja.md
