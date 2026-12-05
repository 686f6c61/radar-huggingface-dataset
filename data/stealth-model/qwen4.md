# stealth-model/Qwen4

## Resumen

Qwen4 es un repositorio de la organizacion Stealth Models que distribuye los pesos en formato GGUF del modelo Qwen4-35B-A3B, el primer modelo de la familia Qwen 4 con pesos abiertos publicado por Alibaba, junto con el modelo previo Qwen3.8-Flash-Next que sirvio de avance de la arquitectura Qwen 4. Se trata de una mezcla de expertos (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que permite ejecutarlo en hardware de consumo distribuyendo los expertos entre VRAM y RAM del sistema. El repositorio incluye ademas una tabla de n-gramas de 20.000 millones de parametros que llama.cpp lee bajo demanda desde el SSD.

La relevancia de esta publicacion radica en que ofrece cuantizaciones calibradas con imatrix para un espectro amplio de hardware, desde GPUs de 8 GB hasta Macs de 64 GB, con soporte de contexto nativo de 1 millon de tokens, entrada de imagen y video, y niveles de razonamiento configurables. El modelo base Qwen4-35B-A3B se publico el 4 de diciembre bajo licencia Apache 2.0, aunque este repositorio concreto declara la licencia qwen-community-1.0.

El repositorio acumula 7043 descargas y 10 likes desde su creacion el 31 de octubre de 2026, con ultima actualizacion el 5 de diciembre de 2026. El tamano total del repo es de 538,1 GB, coherente con la presencia de multiples cuantizaciones y el proyector multimodal. Los parametros totales declarados en safetensors son 176.943.899.520, cifra que no coincide con los 35B del modelo base y que probablemente refleje el total agregado del repositorio o de la tabla n-gram incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, con tabla n-gram de 20B leida desde SSD |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); 176.943.899.520 declarados en safetensors del repo |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1.000.000 de tokens nativo |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q8_K_XL (y Q2_K_XL, IQ1_S mencionados como referencia de perdida) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (el modelo base Qwen4-35B-A3B se publica bajo Apache 2.0) |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj en Q4_K, Q5_K, Q6_K, Q8_0 y F16 |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo de mezcla de expertos con 35.000 millones de parametros totales de los que solo unos 3.000 millones se activan por token, lo que reduce el coste computacional por inferencia y permite mantener la mayor parte de los pesos en RAM del sistema o en almacenamiento. Sobre el modelo se anade una tabla n-gram de 20.000 millones de parametros (11,5 GB en cuantizaciones habituales, 21,8 GB en Q8_K_XL) que llama.cpp lee bajo demanda desde el SSD mediante mmap, de modo que no consume VRAM y apenas RAM. El modelo incorpora un proyector multimodal independiente (mmproj) para entrada de imagen y video, disponible en precisiones desde Q4_K hasta F16.

El contexto nativo alcanza 1.000.000 de tokens y el modelo expone un control explicito del esfuerzo de razonamiento con cuatro niveles: xhigh, high, low y off. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base Qwen4-35B-A3B se publico el 4 de diciembre de 2026 bajo Apache 2.0, y Qwen3.8-Flash-Next fue un avance previo de la arquitectura Qwen 4. Las cuantizaciones se calibraron con imatrix y se evaluo su fidelidad al modelo BF16 mediante divergencia KL media sobre 11 conjuntos de texto: IQ3_XXS 0,076, IQ4_XS 0,053, Q4_K_XL 0,038, Q5_K_XL 0,028 y Q8_K_XL 0,017.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.000.000 de tokens.
- Razonamiento con esfuerzo configurable en cuatro niveles: xhigh, high, low y off.
- Entrada multimodal de imagen y video mediante proyector mmproj separado.
- Capacidades de codigo y matematicas heredadas del modelo base Qwen 4 (sin datos especificos en la informacion disponible).
- Soporte de plantillas Jinja en llama.cpp (`--jinja`), lo que habilita tool calling y function calling segun el formato del modelo base.
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo conversacional nativo (tag `conversational`).

## Casos de uso

- Asistente conversacional de contexto largo: con 1.000.000 de tokens nativos, puede mantener conversaciones sobre documentos extensos, bases de codigo completas o transcripciones largas sin truncar, usando cuantizaciones IQ4_XS o Q4_K_XL en GPUs de 24 GB.
- Analisis de documentos con imagenes y video: el proyector mmproj permite procesar capturas, escaneos o fotogramas de video junto con texto, util para extraccion de informacion en pipelines documentales.
- Despliegue en estaciones de trabajo con GPU de consumo: la combinacion de 3B parametros activos y offload de expertos a RAM (`--n-cpu-moe`) permite ejecutar el modelo en una RTX 4090 de 24 GB o una RTX 5090 de 32 GB con velocidades de decodificacion razonables.
- Ejecucion en Macs y hardware unificado: las cuantizaciones IQ3_XXS e IQ4_XS caben en Macs de 24 a 36 GB, lo que habilita asistentes locales de contexto largo en portatiles Apple Silicon.
- Razonamiento por etapas con control de coste: el nivel de esfuerzo (xhigh, high, low, off) permite ajustar la latencia y el consumo segun la tarea, usando niveles bajos para clasificacion o extraccion y altos para problemas complejos.
- Agentes y automatizacion con tool calling: la compatibilidad con plantillas Jinja en llama.cpp y el tag `endpoints_compatible` permiten integrarlo en frameworks de agentes que requieran function calling sobre una API local compatible con OpenAI.
- Prototipado e investigacion de cuantizaciones: el repositorio documenta divergencias KL por cuantizacion, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion en modelos MoE con tabla n-gram.

## Benchmarks y rendimiento

Resultados publicados por Stealth Models en StealthMark 1.9.2 (benchmark propio del autor, no estandar de la industria):

| Metrica | Qwen4-35B-A3B | Qwen3.8-27B | Qwen3.6-35B-A3B |
|---|---|---|---|
| StealthMark global | 45,7 | 49,0 | 18,4 |
| Inteligencia general | 41,6 | no disponible | no disponible |
| Inteligencia visual | 55,6 | no disponible | no disponible |

Fidelidad de cuantizacion frente a BF16 (divergencia KL media sobre 11 conjuntos de texto, menor es mejor):

| Cuantizacion | Divergencia KL |
|---|---|
| Q8_K_XL | 0,017 |
| Q5_K_XL | 0,028 |
| Q4_K_XL | 0,038 |
| IQ4_XS | 0,053 |
| IQ3_XXS | 0,076 |
| Q2_K_XL | 0,096 |
| IQ1_S | 0,301 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (modelo en memoria): IQ3_XXS 17,2 GB; IQ4_XS 20,5 GB; Q4_K_XL 24,7 GB; Q5_K_XL 27,8 GB; Q8_K_XL 40,5 GB. La tabla n-gram no consume VRAM.
- Proyector multimodal: entre 0,46 GB (Q4_K) y 0,90 GB (F16), mas 0,61 GB en Q8_0.
- GPU de 8 GB con 32 GB de RAM: Q4_K_XL con `--n-cpu-moe 38` a 128k de contexto (20,2 GB de RAM para expertos).
- GPU de 12 GB con 32 GB de RAM: Q4_K_XL con `--n-cpu-moe 31` a 128k (16,1 GB de RAM para expertos).
- GPU de 16 GB con 32 GB de RAM: Q4_K_XL con `--n-cpu-moe 23` a 128k (11,4 GB de RAM para expertos).
- GPU de 24 GB (RTX 3090, 4090, RX 7900 XTX): IQ4_XS con `--n-cpu-moe 0` a 128k, sin RAM adicional para expertos.
- GPU de 32 GB (RTX 5090): Q5_K_XL con `--n-cpu-moe 0`.
- 48 GB de VRAM o mas: Q8_K_XL completo en GPU.
- Mac de 24 GB: IQ3_XXS; Mac de 32 o 36 GB: IQ4_XS; Mac de 48 GB: Q5_K_XL; Mac de 64 GB o mas, AMD Strix Halo y NVIDIA DGX Spark: Q8_K_XL.
- Opciones de despliegue: llama.cpp (version del 3 de diciembre de 2026 o posterior, PR #33626), llama-server; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Parametros recomendados de muestreo: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`, cache KV en q8_0.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | StealthMark 1.9.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B | ~3B | 1.000.000 | 45,7 | Apache 2.0 (base); qwen-community-1.0 (este repo) | GGUF en este repositorio |
| Qwen3.8-27B | 27B | no disponible | no disponible | 49,0 | no disponible | local, medido por Stealth Models |
| Qwen3.6-35B-A3B | 35B | no disponible | no disponible | 18,4 | no disponible | local, medido por Stealth Models |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible | incluido en este repositorio como avance de arquitectura |

Los datos de comparacion provienen exclusivamente de las mediciones de Stealth Models con su benchmark propietario; no hay resultados de benchmarks independientes en la informacion disponible.

## Limitaciones y advertencias

- El benchmark principal (StealthMark) es propiedad del autor del repositorio; no equivale a evaluaciones independientes como MMLU o HumanEval.
- La licencia declarada en el repositorio es qwen-community-1.0, distinta de la Apache 2.0 del modelo base; conviene verificar las condiciones de uso comercial en el enlace de licencia antes de desplegar en produccion.
- Los parametros totales declarados en safetensors (176.943.899.520) no coinciden con los 35B del modelo base; la discrepancia no se explica en la model card y debe tratarse con cautela.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni idiomas soportados.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Requiere llama.cpp del 3 de diciembre de 2026 o posterior; versiones anteriores no soportan Qwen 4.
- El contexto de 1.000.000 de tokens solo es viable con configuraciones de memoria amplias; a 128k y 256k la model card documenta distintos valores de `--n-cpu-moe` y consumo de RAM.
- Las cuantizaciones por debajo de IQ3_XXS degradan notablemente la fidelidad (Q2_K_XL 0,096; IQ1_S 0,301 de divergencia KL).
- El rendimiento real depende del ancho de banda de RAM y SSD al leer expertos y la tabla n-gram bajo demanda.
- No se publican datos de latencia ni throughput, lo que dificulta estimar costes en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/Qwen4
- Licencia: https://huggingface.co/stealth-model/Qwen4/blob/main/Qwen3.8-Flash-Next/LICENSE
- Resultados de benchmark del autor: https://stealthmodels.com/benchmarks/models/qwen4-35b-a3b
- Sitio de Stealth Models: https://stealthmodels.com
- PR de soporte Qwen 4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
