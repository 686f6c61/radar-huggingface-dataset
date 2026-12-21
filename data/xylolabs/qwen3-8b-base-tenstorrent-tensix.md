# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-8B-Base-Tenstorrent-Tensix es una version cuantizada y empaquetada del modelo base Qwen/Qwen3-8B-Base, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole) mediante el stack tt-metal/ttnn. No es un modelo nuevo: conserva la arquitectura y los pesos del Qwen3-8B-Base original (8.200 millones de parametros, 36 capas, contexto de 32.768 tokens) y aplica cuantizacion de bloque en punto flotante (block-floating-point, BFP) con formatos `bfloat4_b` y `bfloat8_b` sobre las capas de atencion y MLP.

El modelo resuelve un problema de despliegue: llevar un LLM denso de 8B a hardware Tenstorrent con pesos empaquetados en formatos nativos de Tensix, reduciendo el espacio en disco a 6,4 GB (BFP4) o 9,9 GB (BFP8) frente a los ~16 GB en BF16. Se distribuye en dos carpetas (`bfp4-packed/` y `bfp8-packed/`) con degradacion de calidad medida en KL sobre 8.184 posiciones de texto en ingles y coreano.

Es relevante ahora porque Tenstorrent Blackhole es una alternativa de aceleracion abierta y este repositorio demuestra un pipeline completo de cuantizacion, empaquetado y ejecucion (tensix-runner) con datos de rendimiento reales sobre 1, 2 y 4 chips, incluyendo throughput, potencia y energia por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV, qk layernorm |
| Parametros totales | 8.200 millones (6.950 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (atencion y MLP) y `bfloat8_b` (atencion y MLP); resto en BF16 |
| Idiomas soportados | No disponible en la ficha; el modelo base se preentreno sobre 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` (6,404 GB) y `bfp8-packed/` (9,877 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-8B-Base: transformer causal denso con 36 capas, atencion por grupos de consulta (GQA) con 32 cabezas de consulta y 8 de clave/valor, y qk layernorm para estabilizar el entrenamiento. El preentrenamiento del modelo base se realizo en tres fases sobre 36 billones de tokens y 119 idiomas: la primera fase cubre modelado de lenguaje general, la segunda refuerza razonamiento STEM, codigo y logica, y la tercera extiende las secuencias de entrenamiento hasta 32k tokens para mejorar la comprension de contexto largo.

La contribucion de Xylolabs es la cuantizacion y el empaquetado para Tensix. Las capas de atencion y MLP se convierten a formatos de punto flotante por bloques (`bfloat4_b` y `bfloat8_b`), mientras que el resto de pesos permanece en BF16. La calidad se evalua con divergencia KL media frente al modelo original: 0,04163 para BFP4 y 0,00161 para BFP8 sobre 8.184 posiciones de texto plano en ingles y coreano. Los pesos empaquetados se descomprimen a BF16 con la herramienta `tensix_bfp.packed unpack` del proyecto tensix-bfp-gptq. No se documenta en la informacion disponible si hubo tecnicas de calibracion adicionales, RLHF o DPO; el modelo base es un checkpoint de preentrenamiento, no instruct.

## Capacidades

- Generacion de texto autoregresiva en modo base (continuacion de texto, no instrucciones).
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3-8B-Base.
- Capacidad de codigo, STEM y razonamiento logico reforzada en la segunda fase de preentrenamiento del modelo base.
- Contexto largo de hasta 32.768 tokens, extendido en la tercera fase de preentrenamiento.
- Multilinguismo amplio: el modelo base cubre 119 idiomas (la ficha del derivado no restringe idiomas).
- Inferencia en hardware Tenstorrent Blackhole mediante tensix-runner y ttnn.
- Decodificacion trazada (traced decode) y soporte de tensor paralelismo TP2 y TP4 con `FABRIC_1D_RING`.
- No incluye tool calling, function calling ni modo de razonamiento explicito: al ser un checkpoint base, esas capacidades requieren ajuste posterior o el uso de la variante instruct de Qwen3.

## Casos de uso

- Investigacion de cuantizacion en hardware: permite reproducir y medir el impacto de BFP4 y BFP8 sobre un modelo de 8B con metricas KL y PCC por capa, usando `tensix-bfp-gptq` para generar y validar nuevos formatos.
- Despliegue en aceleradores Tenstorrent: ejecucion de inferencia de un LLM de 8B en TT-QuietBox 2 (Blackhole p300c) con 1, 2 o 4 chips, aprovechando tensor paralelismo para escalar throughput de generacion.
- Evaluacion de eficiencia energetica: el repositorio publica vatios y julios por token (1,034 J/tok en BFP4 con 1 chip), lo que permite comparar coste energetico por token frente a GPUs en entornos con restricciones de potencia.
- Base para fine-tuning especifico: al ser un checkpoint base con licencia Apache 2.0, se puede adaptar a dominios concretos (legal, medico, soporte) y despues recuantizar para Tensix.
- Generacion de texto en lote con contexto de 32k: procesamiento de documentos largos, resumen o extraccion de informacion en pipelines offline donde el throughput de prefill (hasta 5.619 tokens/s con 4 chips) es el cuello de botella.
- Prototipado de sistemas de agentes: servir el modelo base como componente de generacion en un agente con logica externa, aprovechando la ventana de 32.768 tokens para mantener historial de conversacion y documentos de referencia.
- Banco de pruebas de portabilidad: comparar el mismo modelo en BF16 (Transformers) y en BFP4/BFP8 (Tensix) para validar que la decodificacion greedy coincide (32/32 en las pruebas del autor).

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, relojes de stock, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.960,52 | 75,26 | 64,97 | 81,09 | 83,9 | 1,034 |
| `bfp4-packed/` | 2 | 4.742,52 | 106,51 | 89,02 | 117,57 | 141,9 | 1,207 |
| `bfp4-packed/` | 4 | 5.598,44 | 102,73 | 89,45 | 116,89 | 226,4 | 1,937 |
| `bfp8-packed/` | 1 | 3.303,14 | 50,73 | 45,23 | 53,71 | 87,4 | 1,628 |
| `bfp8-packed/` | 2 | 5.063,12 | 87,17 | 77,55 | 91,16 | 156,4 | 1,715 |
| `bfp8-packed/` | 4 | 5.619,20 | 95,39 | 86,39 | 103,49 | 246,0 | 2,377 |

Calidad de cuantizacion:

| Carpeta | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 6,404 | 0,04163 |
| `bfp8-packed/` | 9,877 | 0,00161 |

La decodificacion greedy coincide con Transformers en 32 de 32 casos en todas las configuraciones, con un PCC minimo por capa de 0,999956 o superior. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para este derivado.

## Requisitos de hardware

- VRAM equivalente: no aplica directamente; el modelo se ejecuta en memoria de los chips Tenstorrent. El peso empaquetado ocupa 6,404 GB (BFP4) o 9,877 GB (BFP8), y al descomprimir a BF16 se aproxima a los ~16 GB del modelo original.
- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2), con configuraciones validadas de 1, 2 y 4 chips.
- No cabe en GPU de consumo con el stack tensix-runner; para ejecutarlo en GPU seria necesario usar el modelo base Qwen3-8B-Base en BF16 (requiere ~16 GB de VRAM, por ejemplo una RTX 4090 de 24 GB) o cuantizaciones GGUF/AWQ generadas por separado, que no forman parte de este repositorio.
- Opciones de despliegue: `tensix-runner` (>= ce67aea) para ejecucion en Tensix; `tensix_bfp.packed unpack` (tensix-bfp-gptq) para desempaquetar a BF16 y usar con Transformers.
- Latencia y throughput: segun la tabla anterior, entre 50,73 y 106,51 tok/s en decodificacion (tg128 d0) segun formato y numero de chips; prefill de 3.303 a 5.619 tok/s (pp512). Consumo entre 83,9 W y 246,0 W y entre 1,034 y 2,377 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix (BFP4/BFP8) | 8,2B | 32.768 | BFP empaquetado para Tenstorrent Blackhole | Apache 2.0 | Hugging Face, 52 descargas |
| Qwen/Qwen3-8B-Base (original) | 8,2B | 32.768 | BF16 safetensors, GPU/CPU | Apache 2.0 | Hugging Face |
| Qwen3-8B (instruct) | 8,2B | 32.768 | BF16 safetensors, GPU/CPU | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF/AWQ de Qwen3-8B (terceros) | 8,2B | 32.768 | GGUF (llama.cpp), AWQ/GPTQ | Apache 2.0 | Hugging Face |

Frente al Qwen3-8B-Base original, este derivado reduce el tamano en disco un 60 % (BFP4) o un 38 % (BFP8) a cambio de una degradacion medible en KL, y sustituye la ejecucion en GPU por Tenstorrent. Frente a las cuantizaciones GGUF o AWQ, la diferencia clave es el backend: tensix-runner y ttnn en lugar de llama.cpp o vLLM, con tensor paralelismo nativo en Blackhole. No se dispone de datos de benchmarks comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base de preentrenamiento: no sigue instrucciones ni esta alineado; para uso conversacional o de tareas hay que usar la variante instruct o hacer fine-tuning.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,04163, notablemente superior a la de BFP8 (0,00161); para tareas sensibles a la precision conviene BFP8 o BF16.
- Dependencia fuerte del ecosistema Tenstorrent: requiere tensix-runner (>= ce67aea), ttnn 0.83.0 y hardware Blackhole; no es ejecutable directamente con vLLM, TGI, Ollama o llama.cpp.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Los datos de rendimiento corresponden a batch 1 y decodificacion trazada con MTP desactivado; el throughput con lotes mayores o MTP activado no esta documentado.
- La evaluacion de calidad KL se limita a 8.184 posiciones de texto plano en ingles y coreano; no hay evaluacion publicada en otros idiomas ni en tareas de codigo o matematicas para este derivado.
- Riesgo de alucinacion inherente a un modelo base de 8B sin alineacion; no debe desplegarse en produccion sin validacion y filtros adicionales.
- La licencia Apache 2.0 permite uso comercial, pero el cumplimiento debe verificar el NOTICE y la licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- README del modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base/blob/49e3418fbbbca6ecbdf9608b4d22e5a407081db4/README.md
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-8b-base-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Informe tecnico (arXiv): https://arxiv.org/abs/2505.09388
