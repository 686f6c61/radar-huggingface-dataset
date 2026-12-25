# realmistaking/Muse-Glimmer-1.5-30B-DFlash2-794-563-309-200MiB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DFlash2 es un conjunto de borradores (assistant/draft models) en formato GGUF para decodificación especulativa sobre el modelo objetivo Muse Glimmer 1.5 30B. Lo publica el usuario realmistaking en Hugging Face, y se deriva del asistente oficial meta-models/Muse-Glimmer-1.5-30B-assistant, con licencia Apache 2.0. No es un modelo conversacional autonomo: propone tokens que el modelo objetivo verifica, de modo que el usuario debe descargar por separado el modelo objetivo (por ejemplo, la variante Ora GGUF).

La aportacion principal es la reduccion agresiva del tamano del borrador: frente a los 1.784,23 MiB del asistente Q4_K original de Meta, se ofrecen cuatro variantes de 794, 563, 309 y 200 MiB (reducciones del 55,5 %, 68,5 %, 82,7 % y 88,8 %). Segun la model card, el borrador de 563 MiB con decodificacion adaptativa Zero Entropy (ZE) decodifico un 21,2 % mas rapido que el DFlash2 original de Meta con los valores por defecto de llama.cpp a 128K de contexto, medido en una RTX 4080 SUPER de 16 GiB.

El interes practico esta en habilitar decodificacion especulativa en contextos muy largos (128K y 512K) con presupuestos de VRAM de 12 y 16 GB, donde el borrador original de 1,7 GiB resulta prohibitivo. Los archivos de 563, 309 y 200 MiB requieren un parche del cargador de llama.cpp; solo el de 794 MiB funciona con llama.cpp upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (assistant) para decodificacion especulativa DFlash2 sobre Muse Glimmer 1.5 30B; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 877.740.800 (metadatos del Hub, pesos completos) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 512K en las pruebas publicadas (128K y 512K evaluados) |
| Tipos de cuantizacion | GGUF cuantizado; variantes etiquetadas por tamano (794, 563, 309 y 200 MiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tokenizer y metadatos incluidos en el archivo) |

Tamano del repositorio: 2,0 GB. Tamano de descarga de cada variante: 806,81 MiB (794), 575,04 MiB (563), 321,11 MiB (309) y 211,98 MiB (200).

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa DFlash2: genera candidatos de tokens que el modelo objetivo Muse Glimmer 1.5 30B verifica en una sola pasada. La innovacion descrita es la reduccion del layout de selectores del asistente, que exige un parche en el cargador de llama.cpp para las variantes de 563, 309 y 200 MiB, mientras que la de 794 MiB conserva un layout compatible con llama.cpp upstream. El parche no modifica el verificador.

La model card menciona ademas la decodificacion adaptativa Zero Entropy (ZE), que puede probar varias ramas en una misma pasada del objetivo, comparte su historial y actualiza solo las entradas nuevas de cache, lo que reduce el trabajo de CPU en prefijos largos. La configuracion nativa de llama.cpp verifica una cadena de hasta tres tokens de borrador; el control ajustado permite 15 con un umbral de corte de 0,35. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Muse Glimmer 1.5 30B (no es un modelo de chat autonomo).
- Aceleracion de la decodificacion en contextos largos: 128K y 512K.
- Compatibilidad con el runtime llama.cpp-glimmer (binario para Linux x86-64 con AVX2, Ada SM89, CUDA 13, cuBLAS y libgomp).
- Soporte de decodificacion especulativa con verificador nativo (hasta 3 tokens de borrador) y con verificador ajustado (hasta 15 tokens, corte 0,35).
- Modo adaptativo Zero Entropy (ZE) para explorar varias ramas por pasada del objetivo.
- Capacidades multilingues: solo ingles.
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Inferencia local de contexto largo en GPU de 12 GB: usar el borrador de 309 MiB con el objetivo Ora 2.5 a 128K. El estudio adjunto registra un pico de uso de dispositivo de 11.447 MiB en 27 ejecuciones, por debajo de 12.288 MiB, lo que permite mantener el contexto completo en tarjetas de gama media.
- Inferencia en GPU de 16 GB con 512K de contexto: el borrador de 563 MiB con ZE adaptativa alcanzo 61,2 tok/s con historial restaurado sobre Ora 3.1, y el de 309 MiB alcanzo 50,5 tok/s ahorrando 270 MiB de memoria de proceso.
- Despliegues con llama.cpp upstream sin recompilar: la variante de 794 MiB funciona con el cargador sin parchear y obtuvo 92,8 tok/s a 128K con el parche de cargador y 88,5 tok/s con verificador nativo.
- Servicios de chat de largo alcance con presupuesto de memoria ajustado: el borrador de 309 MiB conserva el 99,0 % de la velocidad nativa del de 563 MiB segun la model card, y libera 1.408 MiB de memoria de proceso pico, util para convivir con aplicaciones de escritorio.
- Evaluacion comparativa de verificadores: la matriz runtime-matrix.csv y el manifest.json permiten reproducir comparaciones emparejadas entre verificador nativo y ZE para un mismo presupuesto de GPU y cuantizacion del objetivo.
- Integracion en pipelines automatizados: el manifest.json expone selecciones por cuantizacion del objetivo y presupuesto de GPU, con release_file y release_sha256, lo que facilita descargas verificadas por checksum en scripts de aprovisionamiento.
- Experimentacion con contextos extremos: la variante de 200 MiB, marcada como experimental, permite probar 128K con un pico de proceso de 9.362 MiB a 56,2 tok/s en verificador nativo, aunque no esta cualificada para GPU de 8 GB.

## Benchmarks y rendimiento

Las mediciones corresponden a programas de benchmark independientes (el rendimiento en servidor puede diferir), con 15 preguntas y una semilla por pregunta, sobre una RTX 4080 SUPER de 16 GiB. A 128K con Ora 2.5:

| Borrador (MiB) | Nativo (tok/s) | ZE (tok/s) | ZE / nativo | Memoria pico de proceso (MiB) | Aciertos de 15 |
|---|---:|---:|---:|---:|---:|
| Original 1.784 | 93,5 | 111,8 | 1,20x | 10.982 a 11.062 | 15 a 13 |
| 794 | 88,5 | 115,4 | 1,30x | 9.992 a 10.076 | 15 a 14 |
| 563 | 92,8 | 105,5 | 1,14x | 9.762 a 9.842 | 15 a 14 |
| 309 | 82,8 | 85,8 | 1,04x | 9.494 a 9.574 | 15 a 13 |
| 200 | 56,2 | 60,3 | 1,07x | 9.362 a 9.444 | 15 a 13 |

A 512K con Ora 3.1, la model card indica 47,5 tok/s para el borrador de 563 MiB y 41,8 tok/s para el de 309 MiB con el parche de cargador y verificador nativo; el borrador de 794 MiB paso 9 de 15 comprobaciones y el de 563 MiB paso 10 de 15 con ZE y 12 de 15 con verificador nativo. La tabla completa de 512K no esta disponible en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el borrador ocupa entre 200 y 794 MiB de pesos; el presupuesto total incluye el modelo objetivo, la cache KV y los espacios de trabajo. Pico de dispositivo registrado de 11.447 MiB (borrador de 309 MiB) y 11.778 MiB (borrador de 563 MiB) a 128K en 27 ejecuciones.
- GPU recomendadas: RTX 4080 SUPER de 16 GiB para las mediciones publicadas; el estudio de ajuste de 12 GB cubre tarjetas de 12 GB a 128K con Ora 2.5, aunque una tarjeta fisica de 12 GB puede tener menos memoria utilizable y su ajuste y velocidad no estan verificados.
- GPU de consumo: si cabe en tarjetas de 12 y 16 GB con las configuraciones indicadas; ninguna configuracion esta cualificada para 8 GB (la etiqueta de 200 MiB solo cubre el asistente).
- Opciones de despliegue: llama.cpp-glimmer (binario glimmer-v0.1.0 para Linux x86-64 con AVX2, Ada SM89, glibc 2.43, GLIBCXX_3.4.32, libgomp, CUDA 13 libcudart y cuBLAS); llama.cpp upstream solo para el borrador de 794 MiB. No se declara soporte de Ollama, vLLM ni chat autonomo.
- Latencia y throughput: 92,8 a 115,4 tok/s a 128K segun borrador y verificador; 41,8 a 47,5 tok/s a 512K; 61,2 tok/s (563 MiB con ZE) y 50,5 tok/s (309 MiB con ZE) en el piloto de 16 GB a 512K con historial restaurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento a 128K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2 794 MiB (este repo) | 877,7 M | 128K / 512K | 88,5 tok/s nativo; 115,4 tok/s ZE | Apache 2.0 | GGUF en Hugging Face |
| DFlash2 563 MiB (este repo) | No disponible | 128K / 512K | 92,8 tok/s nativo; 105,5 tok/s ZE | Apache 2.0 | GGUF en Hugging Face |
| DFlash2 309 MiB (este repo) | No disponible | 128K / 512K | 82,8 tok/s nativo; 85,8 tok/s ZE | Apache 2.0 | GGUF en Hugging Face |
| Asistente Q4_K original de Meta | No disponible | No disponible | 93,5 tok/s nativo; 111,8 tok/s ZE | No disponible | GGUF en Hugging Face (1.784,23 MiB de tensor payload) |

Todas las cifras proceden de la misma medicion de 15 preguntas con una semilla por pregunta en una RTX 4080 SUPER de 16 GiB, por lo que son comparables entre si. No se dispone de datos de otros borradores de terceros.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Muse Glimmer 1.5 30B descargado por separado; no se declara soporte de chat independiente, Ollama ni vLLM.
- Las variantes de 563, 309 y 200 MiB necesitan el parche del cargador de llama.cpp; sin el, solo es utilizable la de 794 MiB.
- Las mediciones de precision se basan en 15 preguntas, lo que deja una incertidumbre sustancial sobre la exactitud; a 512K el borrador de 794 MiB solo paso 9 de 15 comprobaciones.
- El rendimiento en servidor puede diferir de los benchmarks independientes publicados.
- Solo soporta ingles.
- No hay configuracion cualificada para GPU de 8 GB; en tarjetas de 12 GB el ajuste fisico y la velocidad no estan verificados.
- En el piloto de 16 GB a 512K la preparacion inicial dejo solo 132 MiB libres en la muestra mas ajustada, por lo que conviene reservar memoria para aplicaciones de escritorio.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios, sin restricciones adicionales conocidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-794-563-309-200MiB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo Ora GGUF: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF/tree/58f7004c2a7fec4c466aa8ea4522209f01e1b626
- Asistente Q4_K original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Runtime llama.cpp-glimmer: https://github.com/evanking12/llama.cpp-glimmer
- Release glimmer-v0.1.0: https://github.com/evanking12/llama.cpp-glimmer/releases/tag/glimmer-v0.1.0
- Fuente y compilacion: https://github.com/evanking12/llama.cpp-glimmer/tree/glimmer/glimmer
- Estudio de ajuste 12 GB, 128K, Ora 2.5: https://huggingface.co/datasets/realmistaking/Glimmer-1.5-30B-12GB-DFlash2-128K-Ora-2.5-Fit-Study
- Piloto 16 GB, 512K, Ora 3.1: https://huggingface.co/datasets/realmistaking/Glimmer-1.5-30B-16GB-DFlash2-512K-Ora-3.1-Pilot
- Archivos del repositorio: manifest.json, RUN.md, compact-dflash2.patch, runtime-matrix.csv, runtimes.png, SHA256SUMS (en la raiz del repositorio de Hugging Face)
