# SajayR/gnani-evon-v3.3-30B-A3B-GGUF

## Resumen

`SajayR/gnani-evon-v3.3-30B-A3B-GGUF` es una coleccion de cuantizaciones GGUF de 3 bits del modelo base `gnani/gnani-evon-v3.3-30B-A3B`, un modelo de lenguaje de arquitectura hibrida Mamba-MoE orientado a texto y con soporte para once idiomas (ingles y diez idiomas de la India). Lo publica el usuario SajayR como adaptacion cuantizada del modelo original, con licencia Apache-2.0 heredada.

El problema que resuelve es de empaquetado: las dimensiones internas del modelo (`2688`, `1856`, `3712`) no son multiplos de 256, por lo que `llama-quantize` en versiones estandar de `llama.cpp` no puede generar cuantizaciones de 3 bits reales y cae a `Q4_0`/`IQ4_NL`, dejando los ficheros en torno a 16,8 GiB. Esta publicacion aplica un relleno exacto del flujo residual hasta 2816 con reescalado RMSNorm (`alpha = sqrt(2816/2688)`), lo que permite obtener GGUF de 3 bits genuinos de 14,24 GiB y 13,19 GiB que caben en GPUs de 16 GB y cargan en `llama.cpp` sin parches.

El repo ocupa 29,6 GB e incluye una matriz de importancia (imatrix) de 144 fragmentos en ingles e indico (`hi/ta/bn/te/mr/kn/gu` mas Hinglish). Los metadatos del Hub declaran 36.461.894.592 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba + MoE (segun etiquetas `mamba`, `moe`, `nemotron`) |
| Parametros totales | 36.461.894.592 (metadatos del Hub); el nombre comercial indica 30B-A3B |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | `IQ3_XS` (14,24 GiB, recomendada), `IQ3_XXS` (13,19 GiB); referencia `unpadded-BF16` y `unpadded-Q4_0` |
| Idiomas soportados | en, hi, bn, te, ta, mr, gu, kn, ml, pa, or |
| Licencia | Apache-2.0 (incluye `LICENSE-NVIDIA` y `NOTICE` heredados) |
| Formato de pesos | GGUF (llama.cpp, Ollama) |
| Tamano del repositorio | 29,6 GB |
| Imatrix | 144 fragmentos, ingles + indico + Hinglish |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base combina capas Mamba (modelo de espacio de estados) con mezcla de expertos (MoE), segun las etiquetas declaradas `mamba`, `moe` y `nemotron`. Las anchuras internas relevantes para la cuantizacion son 2688, 1856 y 3712, y el flujo residual se rellena hasta 2816 mediante un reescalado exacto de RMSNorm con factor `alpha = sqrt(2816/2688)` aplicado en la conversion. Esta modificacion no requiere un runtime bifurcado: los ficheros cargan en `llama.cpp` estandar.

La cuantizacion se realizo con una imatrix de 144 fragmentos que cubre ingles e indico (`hi/ta/bn/te/mr/kn/gu` y Hinglish). La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se detalla si el modelo base incorpora decodificacion especulativa u otras optimizaciones de inferencia. Se descartaron las cuantizaciones de 2 bits (`IQ2_M`, `IQ2_S`, `IQ2_XXS`) porque el KLD en indico se dispara mas de 3x por debajo de 3 bits y aparecen bucles de repeticion.

## Capacidades

- Generacion de texto conversacional en once idiomas: ingles y diez idiomas de la India (hindi, bengali, telugu, tamil, marati, gujarati, kannada, malayo, punyabi y oriya).
- Razonamiento y generacion de codigo: no hay documentacion especifica en la model card; se asume capacidad generica de un LLM de su tamano.
- Soporte multilingue nativo, con cuantizacion calibrada especificamente para hindi, tamil, bengali, telugu, marati, kannada y gujarati.
- Compatibilidad con `llama.cpp` y Ollama mediante la plantilla Jinja (`--jinja`) para chat.
- Endpoints compatibles segun la etiqueta `endpoints_compatible` del Hub.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente en idiomas de la India: el modelo cubre diez idiomas indicos con cuantizacion calibrada para ellos, lo que permite desplegar un asistente conversacional multilingue en una unica GPU de 16 GB con `llama.cpp` u Ollama.
- Generacion de texto en ingles en entornos con VRAM limitada: la variante `IQ3_XS` de 14,24 GiB cabe en GPUs consumer de 16 GB (por ejemplo RTX 4080/4090) y mantiene una perplejidad en ingles de 6,34 frente a 5,93 del BF16 de referencia.
- Despliegue en servidores con GPUs de 16 GB (T4, L4, A10): la cuantizacion de 3 bits permite ejecutar un modelo MoE de 30B con 3B activos en hardware de gama media sin necesidad de runtime parcheado.
- Aplicaciones de chat multi-turno: el ejemplo oficial usa una ventana de 32768 tokens con `--jinja`, adecuada para conversaciones largas con historial extenso.
- Procesamiento de texto en hindi, tamil, bengali y telugu: la imatrix incluye estos idiomas, por lo que la degradacion respecto al BF16 es menor que con cuantizaciones genericas (KLD en indico de 0,123 para `IQ3_XS` frente a 0,096 de `Q4_0`).
- Prototipado y evaluacion de modelos MoE hibridos Mamba: al cargar en `llama.cpp` estandar, sirve para probar la arquitectura sin infraestructura especializada.
- Inferencia en local con Ollama: el comando `ollama run hf.co/SajayR/gnani-evon-v3.3-30B-A3B-3bit-GGUF:IQ3_XS` permite ejecutar el modelo en un equipo con 16 GB de VRAM.

## Benchmarks y rendimiento

La model card publica mediciones de perplejidad (PPL) y divergencia KL (KLD) frente al BF16 sin relleno, sobre `wikitext-2` en ingles y Wikipedia en `hi/ta/bn/te`, ademas de velocidad de generacion en H100 (`tg128`):

| Fichero / referencia | Tamano | EN PPL (KLD) | Indic PPL (KLD) | H100 tg128 |
|---|---:|---:|---:|---:|
| `unpadded-BF16` (referencia) | 59,17 GiB | 5,93 (0,000) | 7,61 (0,000) | 232 tok/s |
| `unpadded-Q4_0` (suelo stock) | 16,88 GiB | 6,22 (0,063) | 8,25 (0,096) | 376 tok/s |
| `padded-IQ3_XS` (recomendada) | 14,24 GiB | 6,34 (0,071) | 8,39 (0,123) | 307 tok/s |
| `padded-IQ3_XXS` (mas margen de contexto) | 13,19 GiB | 6,54 (0,103) | 8,75 (0,175) | 326 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,24 GiB para `IQ3_XS` y 13,19 GiB para `IQ3_XXS`, mas el espacio para el contexto KV; con 32768 tokens de contexto conviene dejar margen adicional.
- GPUs recomendadas: H100 para las mediciones publicadas (307 tok/s con `IQ3_XS`, 326 tok/s con `IQ3_XXS`); GPUs de 16 GB como RTX 4080, RTX 4090, T4, L4 o A10 son el objetivo declarado del autor.
- Cabe en GPU consumer de 16 GB con `IQ3_XS` (14,24 GiB) y con `IQ3_XXS` (13,19 GiB); no cabe en GPUs de 8 o 12 GB.
- Opciones de despliegue: `llama.cpp` estandar (sin parches) y Ollama; la model card muestra comandos con `llama-cli -hf ... -ngl 99 -c 32768 --jinja`.
- Latencia y throughput: 307 tok/s (`IQ3_XS`) y 326 tok/s (`IQ3_XXS`) en H100 con `tg128`; no hay datos para otras GPUs en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SajayR/gnani-evon-v3.3-30B-A3B-GGUF` (IQ3_XS) | 36,46B (3B activos segun nombre) | 32768 en el ejemplo de ejecucion | EN PPL 6,34 / Indic PPL 8,39 / 307 tok/s en H100 | Apache-2.0 | GGUF en Hugging Face, llama.cpp, Ollama |
| `gnani/gnani-evon-v3.3-30B-A3B` (base) | 36,46B | no disponible | BF16 de referencia: EN PPL 5,93 / Indic PPL 7,61 | Apache-2.0 | Pesos BF16 en Hugging Face |
| `unpadded-Q4_0` (suelo stock del mismo base) | 36,46B | no disponible | EN PPL 6,22 / Indic PPL 8,25 / 376 tok/s en H100 | Apache-2.0 | GGUF generado con llama-quantize estandar |

No se dispone de datos de benchmarks ni de especificaciones de contexto para otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de 2 bits (`IQ2_M`, `IQ2_S`, `IQ2_XXS`) se descartaron porque el KLD en indico se dispara mas de 3x y aparecen bucles de repeticion; no deben usarse para produccion en esos idiomas.
- La cuantizacion de 3 bits introduce degradacion medible: el KLD en indico pasa de 0,096 (`Q4_0`) a 0,123 (`IQ3_XS`) y 0,175 (`IQ3_XXS`), y la perplejidad en indico sube de 8,25 a 8,39 y 8,75 respectivamente.
- El relleno del flujo residual a 2816 modifica los pesos respecto al modelo original; aunque el autor reporta comprobaciones de paridad, conviene validar en la tarea concreta antes de desplegar.
- No hay documentacion sobre sesgos conocidos, riesgo de alucinacion, capacidades de tool calling ni modo de razonamiento en la informacion disponible.
- El contexto maximo real del modelo base no esta documentado; los 32768 tokens del ejemplo son una configuracion de ejecucion, no una garantia de ventana nativa.
- La licencia Apache-2.0 permite uso comercial, pero el repo arrastra `LICENSE-NVIDIA` y `NOTICE` del modelo base; deben revisarse antes de redistribuir o usar comercialmente.
- El repositorio tiene 0 likes y 567 descargas en el momento de la consulta, y fue creado el 2026-12-18; es una publicacion reciente y poco validada por la comunidad.
- Los metadatos declaran 36,46B parametros mientras el nombre indica 30B-A3B; la discrepancia no se explica en la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SajayR/gnani-evon-v3.3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/gnani/gnani-evon-v3.3-30B-A3B
- Metodo de relleno exacto y comprobaciones de paridad: https://github.com/SajayR/nemotron-exact-pad
