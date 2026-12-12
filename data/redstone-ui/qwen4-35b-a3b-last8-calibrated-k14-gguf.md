# redstone-ui/Qwen4-35B-A3B-Last8-Calibrated-k14-GGUF

## Resumen

Qwen4-35B-A3B-Last8-Calibrated-k14-GGUF es una cuantizacion GGUF de la comunidad del modelo Qwen4-35B-A3B de Qwen / Alibaba Cloud, publicada por el usuario redstone-ui. No es un modelo nuevo entrenado desde cero, sino una recombinaion de tres cuantizaciones de Unsloth (UD-IQ3_XXS, UD-IQ4_XS y UD-Q5_K_M) que aplica mayor precision a las proyecciones de expertos de las ocho ultimas capas del transformer y fija el numero de expertos activos en 14 de 256 mediante un override de clave-valor en tiempo de carga.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 55.518.065.792 parametros totales (unos 55,5 mil millones) y, segun la nomenclatura del nombre, 3 mil millones de parametros activos por token. Esta pensado para inferencia en CPU con llama.cpp: el autor reporta 12,85 tokens/s en un AMD Ryzen 7 H 260 con 32 GB de RAM, usando dos ficheros GGUF que suman 30,496 GiB y una ventana de contexto de 65.536 tokens en la configuracion de ejemplo.

Su relevancia es practica: demuestra que es posible mejorar la perplejidad bilingue (chino/ingles) de una cuantizacion agresiva de un MoE grande sin cambiar el numero de bytes en disco, simplemente calibrando la tabla de embeddings por capas, ajustando el head de salida y elevando la precision de los expertos en las capas finales. El resultado reportado es una mejora del 8,29 % en perplejidad geometrica bilingue frente a la configuracion local previa de 8 expertos sin calibrar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), decodificacion autorregresiva estandar |
| Parametros totales | 55.518.065.792 (55,5 mil millones) |
| Parametros activos | 3 mil millones (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | 65.536 tokens en la configuracion de ejemplo de llama.cpp; maximo del modelo base no disponible |
| Tipos de cuantizacion | Mixta: UD-IQ3_XXS (785 tensores), UD-IQ4_XS (72 tensores), UD-Q5_K_M (24 tensores en capas 32-39), head de salida en Q6_K, tabla de embeddings por capas en IQ4_NL |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: transformer principal + tabla de embeddings por capas) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos por capa y enrutamiento por token. Esta publicacion no entrena el modelo: parte de tres cuantizaciones GGUF de Unsloth y las recombina tensor a tensor. De los 881 tensores del fichero principal, 785 provienen de UD-IQ3_XXS, 72 de UD-IQ4_XS y 24 de UD-Q5_K_M; este ultimo grupo incluye las proyecciones gate, up y down de los expertos en las capas 32 a 39, es decir, las ocho ultimas capas del transformer, de ahi el sufijo "Last8".

La innovacion tecnica principal es la calibracion de la tabla de embeddings por capas (PLE) en IQ4_NL, que se distribuye como segundo fichero GGUF y se pasa a llama.cpp con el flag `--ple`. Ademas, el head de salida usa Q6_K con sus multiplicadores de bloque escalados por un factor beta = 0,912, ajustado sobre 1.530 objetivos de entrenamiento en chino y 1.530 en ingles, escala ya incorporada en los pesos. El build elimina los 30 tensores MTP del bloque `blk.40` y soporta decodificacion autorregresiva ordinaria. El numero de expertos activos se fija en 14 mediante `--override-kv qwen4exp.expert_used_count=int:14`, ya que la cabecera del fichero conserva el valor por defecto de 8 expertos del modelo original.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con soporte de plantilla de chat (tag conversational).
- Razonamiento de un solo paso autorregresivo; el autor desactiva el modo de razonamiento con `--reasoning off` en la configuracion de ejemplo.
- Inferencia en CPU pura mediante llama.cpp, sin necesidad de GPU (flag `--gpu-layers 0`).
- Compatibilidad con endpoints estilo OpenAI a traves de `llama-server`.
- Soporte de contexto largo: 65.536 tokens configurados en el ejemplo de despliegue.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Despliegue en CPU sin GPU: el modelo permite servir un MoE de 55,5 mil millones de parametros en un portatil o servidor sin acelerador, con 30,496 GiB de pesos y unos 15,7 GiB de memoria de proceso maxima muestreada, gracias a la cuantizacion mixta y al mapeo de memoria (`--load-mode mmap`).
- Procesamiento de documentos largos en chino e ingles: con 65.536 tokens de contexto se pueden resumir o extraer informacion de articulos, informes o transcripciones extensas en una sola pasada.
- Traduccion y generacion bilingue zh/en: el modelo esta calibrado especificamente sobre corpus chino (CMRC2018) e ingles (WikiText-2), lo que lo hace adecuado para tareas que alternan ambos idiomas.
- Prototipado y evaluacion de tecnicas de cuantizacion: el repositorio incluye `recipe/rebuild.py`, `recipe/inputs.json` y sumas SHA-256, lo que permite reproducir el build y experimentar con el numero de expertos activos (8, 13 o 14) sin descargar pesos adicionales.
- Servicio local de chat o asistente: `llama-server` expone una API compatible con endpoints OpenAI en `127.0.0.1:8080`, util para integrar el modelo en herramientas internas o entornos de desarrollo sin salida a internet.
- Investigacion sobre ajuste de escalas en heads de salida: el factor beta = 0,912 y la metodologia de calibracion descrita sirven como referencia para quien quiera replicar el ajuste en otras cuantizaciones.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de perplejidad y velocidad del propio autor, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion.

| Configuracion | Pesos (GiB) | PPL validacion (geo.) | PPL held-out zh | PPL held-out en | PPL held-out (geo.) | Tokens/s | Memoria pico (GiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Last8 previo, 8 expertos, sin calibrar | 31,049 | 9,6743 | 15,6429 | 5,8007 | 9,5257 | 15,01 | 13,59 |
| Este GGUF, 8 expertos | 30,496 | 9,3263 | 14,9845 | 5,6273 | 9,1827 | 14,97 | 13,59 |
| Este GGUF, 13 expertos | 30,496 | 8,7517 | 13,8959 | 5,4968 | 8,7397 | 13,39 | 15,64 |
| Este GGUF, 14 expertos | 30,496 | 8,7430 | 13,8532 | 5,5093 | 8,7362 | 12,85 | 15,73 |

Mediciones en CPU AMD Ryzen 7 H 260, 32 GB de RAM, ocho hilos de generacion y una ranura de inferencia. La mejora del 8,29 % en PPL geometrica bilingue frente al baseline previo tiene un intervalo bootstrap descriptivo del 95 % de 7,13 % a 9,35 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en la configuracion de referencia, que usa CPU pura (`--gpu-layers 0`). Para descarga completa en GPU se necesitarian al menos unos 31 GiB de VRAM solo para pesos, mas overhead de contexto.
- Memoria RAM: 32 GB probados por el autor; memoria pico de proceso muestreada de 15,73 GiB con 14 expertos y 13,59 GiB con 8 expertos.
- GPU recomendadas: no documentadas. Por tamano, una A100 40 GB o H100 80 GB podrian alojar los pesos completos; en consumer GPU (RTX 4090 24 GB) no caben los 30,496 GiB sin offload parcial.
- Cabe en consumer GPU: no en su totalidad; si mediante offload parcial de capas o ejecucion hibrida CPU/GPU.
- Opciones de despliegue: llama.cpp (build 12986 probado, commit 78ab1ed), `llama-server` con API compatible OpenAI. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: 12,85 tokens/s con 14 expertos, 13,39 con 13 y 14,97 con 8, en el hardware de prueba descrito.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Qwen4-35B-A3B (base) | 55,5 mil millones | no disponible | Apache 2.0 | safetensors | Modelo original de Qwen / Alibaba Cloud |
| Qwen4-35B-A3B-GGUF (Unsloth) | 55,5 mil millones | no disponible | Apache 2.0 | GGUF | Cuantizaciones upstream UD-* usadas como entrada |
| Este modelo (redstone-ui, k14) | 55,5 mil millones | 65.536 configurado | Apache 2.0 | GGUF | Calibrado, 14 expertos, Last8 en mayor precision |

No se dispone de datos de benchmarks estandar para comparar rendimiento de tareas con alternativas; la comparacion disponible se limita a perplejidad y velocidad dentro de la propia familia de cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- Solo se evalua y declara soporte para chino e ingles; el rendimiento en castellano u otros idiomas no esta medido y puede degradarse.
- La evaluacion se basa en perplejidad sobre CMRC2018 y WikiText-2, no en tareas generativas; la perplejidad no garantiza calidad en razonamiento, codigo o matemáticas.
- El intervalo de confianza del 8,29 % de mejora usa pocos bloques y no ajusta por seleccion de modelo, por lo que debe interpretarse como descriptivo.
- El numero de expertos activos (14) no esta grabado en la cabecera: si se omite `--override-kv qwen4exp.expert_used_count=int:14`, el modelo carga con 8 expertos y no reproduce los resultados publicados.
- Requiere pasar el segundo fichero con `--ple`; omitirlo impide cargar la tabla de embeddings por capas calibrada.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos: no documentados por el autor; al derivar de un modelo entrenado principalmente en chino e ingles, es esperable un sesgo cultural y linguistico hacia esos idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validacion comunitaria.
- El build elimina los tensores MTP, de modo que no se puede usar decodificacion especulativa multi-token propia del modelo base.
- La version de llama.cpp probada es una concreta (build 12986); versiones distintas pueden no soportar las claves `qwen4exp.*` o el flag `--ple`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/redstone-ui/Qwen4-35B-A3B-Last8-Calibrated-k14-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones upstream de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Commit de llama.cpp probado: https://github.com/ggml-org/llama.cpp/commit/78ab1ed222410777bc1431254de47f2fae04428f
- Dataset CMRC2018: https://huggingface.co/datasets/hfl/cmrc2018/tree/137f2c45a24275fb68f6961c4d357f46288886aa
- Dataset WikiText-2 raw: https://huggingface.co/datasets/Salesforce/wikitext/tree/b08601e04326c79dfdd32d625aee71d232d685c3/wikitext-2-raw-v1
- Datos de evaluacion: ./evaluation.json (en el repositorio)
- Sumas de verificacion: ./SHA256SUMS (en el repositorio)
- Receta de reconstruccion: ./recipe/rebuild.py y ./recipe/inputs.json (en el repositorio)
- Licencia: ./LICENSE (en el repositorio)
