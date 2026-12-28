# superbolt-labs/Swift-Qwen4-35B-A3B-GGUF

## Resumen

Swift-Qwen4 35B-A3B (SuperBolt Dynamic GGUF) es una coleccion de cuantizaciones GGUF producidas por superbolt-labs a partir del modelo base `ukisai/Swift-Qwen4-35B-A3B`. El modelo original es un transformer de mezcla dispersa de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para generacion de texto con soporte de vision, tool calling y decodificacion especulativa nativa mediante MTP (multi-token prediction). Incluye ademas una tabla Engram independiente en BF16 que se carga de forma perezosa mediante el flag `--ple` de llama.cpp sin consumir VRAM.

La relevancia de esta publicacion reside en el proceso de cuantizacion: superbolt-labs emplea una matriz de importancia (importance matrix) calibrada sobre cinco dominios disjuntos y verifica la divergencia KL en FP64 exacta contra la referencia BF16, publicando los recibos de verificacion (`gguf_5domain_kld.json`, `SHA256SUMS.txt`). La escalera de cuantizacion cubre desde Q8_0 (34,81 GiB, KLD medio 0,0153) hasta Q2_K_XL (13,35 GiB, KLD medio 0,3782), lo que permite elegir el compromiso entre fidelidad y huella de memoria en funcion del hardware disponible.

El paquete incluye archivos auxiliares para un despliegue completo en llama.cpp: proyector multimodal BF16 (`mmproj`), modelo borrador MTP para decodificacion especulativa (`mtp-Swift-Qwen4-35B-A3B-BF16.gguf`, 3,6 GiB) y la tabla Engram BF16 (39 GiB). Con la variante IQ4_XS y MTP se miden 40,2 tok/s en una DGX Spark GB10, frente a 31,4 tok/s en modo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con Engram (`--ple`) y MTP especulativo |
| Parametros totales | 35B (segun la model card; el recuento de parametros de la ficha HF no esta verificado) |
| Parametros activos | 3B |
| Longitud de contexto | 131.072 tokens (configuracion de ejemplo con `-c 131072`) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL (esquema SuperBolt Dynamic) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); archivos auxiliares BF16 en GGUF (`mmproj`, `mtp`, `engram`) |

## Arquitectura y entrenamiento

El modelo base `ukisai/Swift-Qwen4-35B-A3B` es un transformer de mezcla de expertos dispersa con 35B parametros totales y 3B activos, lo que reduce el coste computacional por token a aproximadamente una decima parte del de un modelo denso de 35B. Incorpora dos componentes diferenciados en la arquitectura: una tabla Engram (acceso a memoria asociada) que en esta publicacion se distribuye en BF16 sin cuantizar y se carga mediante `--ple` de llama.cpp, y un modulo MTP (multi-token prediction) que actua como borrador para decodificacion especulativa. La model card tambien menciona vision mediante un proyector multimodal (`mmproj` en BF16).

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, si se aplico RLHF o DPO) no se especifican en la informacion disponible. Lo que si documenta la model card es el proceso de cuantizacion posterior: calibracion con una matriz de importancia de cinco dominios disjuntos, cuantizacion guiada por sensibilidad ("SuperBolt Dynamic") y verificacion con divergencia KL calculada en FP64 contra la referencia BF16, con porcentaje de coincidencia Top-1% publicado para cada variante.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto configurable hasta 131.072 tokens.
- Soporte multimodal con vision a traves del proyector BF16 `mmproj`.
- Tool calling y function calling: la model card reporta verificacion con BFCL Hard Live (104 casos, 0 errores).
- Razonamiento en multiples pasos y agentes, evaluado en el conjunto de benchmarks agenticos publicado en el repositorio `superbolt-labs/evals`.
- Decodificacion especulativa nativa mediante MTP, con aceleracion de hasta 1,28x en decodificacion.
- Carga de memoria Engram fuera de la VRAM (streaming desde NVMe o RAM mediante `--ple`).
- Compatibilidad con llama.cpp, llama-server y cuantizacion de cache KV (`-ctk q8_0`, `-ctv q8_0`).

## Casos de uso

- Despliegue de agentes con tool calling en produccion: el modelo combina 3B parametros activos con soporte de function calling verificado en BFCL Hard Live, lo que permite ejecutar bucles de herramientas en servidores con recursos limitados manteniendo la calidad de un modelo de 35B.
- Inferencia multimodal en local: con el proyector `mmproj-Swift-Qwen4-35B-A3B-BF16.gguf` se puede procesar imagen y texto en un unico servicio llama-server, util para tareas de extraccion de informacion de documentos escaneados.
- Atencion al cliente con contexto largo: la ventana de 131.072 tokens permite mantener historiales extensos y politicas de negocio en el prompt sin recortes.
- Generacion de codigo asistida en IDE o pipeline: la cuantizacion Q4_K_XL (21,03 GiB) ofrece KLD medio de 0,0333 con decodificacion especulativa de 38,5 tok/s en GB10, adecuada para autocompletado interactivo.
- Evaluacion comparativa de cuantizaciones: el paquete incluye matriz de importancia y recibos KL para reproducir el analisis de fidelidad de cuantizacion en investigacion sobre compresion de modelos.
- Servicio de inferencia en GPU de gama profesional con cache KV cuantizada: la combinacion de Q4_K_XL, `-ctk q8_0` y `-ctv q8_0` permite servir contexto de 128k en configuraciones de memoria reducida.
- Investigacion en decodificacion especulativa: el modelo MTP BF16 incluido sirve como caso de estudio reproducible para medir aceleracion frente a decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

La model card proporciona la escalera de cuantizaciones con KLD medio, coincidencia Top-1% y rendimiento medido en una DGX Spark GB10. No se publican resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante GGUF | Tamano | KLD medio | Top-1% | GB10 base (`tg128`) | GB10 especulativo (MTP) |
|---|---:|---:|---:|---:|---:|
| SB-Q8_0 | 34,81 GiB | 0,0153 | 96,01% | no disponible | no disponible |
| SB-Q6_K_XL | 27,51 GiB | 0,0182 | 95,38% | no disponible | no disponible |
| SB-Q5_K_XL | 24,17 GiB | 0,0225 | 95,20% | 31,1 tok/s | no disponible |
| SB-Q4_K_XL | 21,03 GiB | 0,0333 | 93,80% | 31,6 tok/s | 38,5 tok/s |
| SB-IQ4_XS | 18,79 GiB | 0,0391 | 93,60% | 31,4 tok/s | 40,2 tok/s |
| SB-Q3_K_XL | 16,79 GiB | 0,0809 | 90,86% | 32,0 tok/s | 36,2 tok/s |
| SB-IQ3_XXS | 13,98 GiB | 0,1186 | 89,12% | 28,5 tok/s | no disponible |
| SB-Q2_K_XL | 13,35 GiB | 0,3782 | 80,92% | 31,6 tok/s | no disponible |

Evaluacion agentica (BFCL Hard Live, 104 casos, 0 errores): SB-Q4_K_XL obtiene 77,9% (81/104) frente al 76,0% (79/104) de la referencia BF16, lo que supone +1,9 puntos porcentuales y una retencion del 102,5%.

## Requisitos de hardware

- Tamanos de archivo de la escalera: 13,35 GiB (Q2_K_XL) hasta 34,81 GiB (Q8_0), solo para los pesos del modelo principal.
- Archivos auxiliares: tabla Engram BF16 de 39 GiB (streaming via `--ple`, 0 GiB de VRAM adicional), MTP BF16 de 3,6 GiB y proyector `mmproj` BF16 de tamano no especificado.
- Con la carga de Engram activada se recomienda almacenamiento NVMe con ancho de banda suficiente para el streaming; la model card indica `--load-mode mmap` en el ejemplo de despliegue.
- La model card no especifica que GPU concretas se recomiendan. Los rendimientos publicados se midieron en una DGX Spark GB10.
- Cabe en GPU de consumo con las variantes Q3_K_XL (16,79 GiB) o inferiores; la model card no aporta pruebas en GPU de consumo concretas.
- Opciones de despliegue: llama.cpp / llama-server con los flags `--ple`, `--mmproj`, `-md`, `-ngl 99`, `-fa 1`, `-ctk q8_0`, `-ctv q8_0`, `--jinja`.
- Rendimiento medido: 28,5-32,0 tok/s en modo base y hasta 40,2 tok/s con MTP en GB10; no se publican datos de prefill (`pp2048` figura sin valor en la tabla).

## Comparativa con modelos similares

No se conocen modelos comparables documentados en la informacion proporcionada. La model card identifica como ancestro directo al modelo base `ukisai/Swift-Qwen4-35B-A3B` y no referencia alternativas de cuantizacion de terceros.

| Aspecto | Swift-Qwen4 35B-A3B (SB-Q4_K_XL) | Base BF16 |
|---|---|---|
| Parametros | 35B totales / 3B activos | 35B totales / 3B activos |
| Tamano en disco | 21,03 GiB | no disponible |
| Calidad BFCL Hard Live | 77,9% | 76,0% |
| Decodificacion (GB10) | 31,6 tok/s base / 38,5 tok/s con MTP | no disponible |
| Licencia | apache-2.0 | apache-2.0 |

## Limitaciones y advertencias

- El recuento de parametros de la ficha de Hugging Face no esta verificado; los datos de 35B/3B provienen de la model card del autor.
- El modelo es una cuantizacion: la calidad degrada de forma medible al bajar de Q4_K_XL. Q2_K_XL presenta KLD medio de 0,3782 y Top-1% de 80,92%, insuficiente para tareas exigentes.
- La cuantizacion Q3_K_XL (KLD 0,0809) o inferior introduce perdida apreciable y debe validarse por tarea antes de usarla en produccion.
- La tabla Engram BF16 ocupa 39 GiB en disco y requiere streaming por NVMe; en entornos sin ese almacenamiento la latencia puede degradarse.
- La model card no documenta sesgos conocidos, riesgo de alucinacion, composicion del dataset de entrenamiento ni idiomas soportados.
- El modelo base no tiene informacion publicada sobre proceso de alineacion (RLHF/DPO), lo que impide conocer su comportamiento en dominios sensibles.
- La licencia es Apache 2.0, sin restricciones conocidas para uso comercial, aunque conviene verificar la licencia del modelo base `ukisai/Swift-Qwen4-35B-A3B`.
- No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K); la evaluacion disponible se limita a KLD y a BFCL Hard Live.
- El identificador del modelo menciona "Qwen4"; la ficha no aclara la relacion tecnica con la familia Qwen de Alibaba, por lo que no debe asumirse compatibilidad de ecosistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbolt-labs/Swift-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Coleccion SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/swift-qwen4-35b-a3b-6b31be8fc9173d0a8b9b5928
- Repositorio de evaluaciones: https://github.com/superbolt-labs/evals
- Repositorio de recetas: https://github.com/superbolt-labs/recipes
