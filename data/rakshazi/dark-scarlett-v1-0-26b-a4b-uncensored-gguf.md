# rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored-GGUF

## Resumen

Dark-Scarlett-v1.0-26B-A4B-Uncensored-GGUF es la distribucion en formato GGUF del modelo Dark-Scarlett-v1.0-26B-A4B-Uncensored, una version "abliterated" (sin rechazos) del Gemma 4 26B-A4B de Google. Lo desarrolla rakshazi como experimento personal y lo publica bajo licencia Apache 2.0. El objetivo declarado es eliminar el comportamiento de rechazo del modelo original: segun el autor, pasa de 606/686 rechazos en el modelo base a 0/686 en esta version.

Tecnicamente es un transformer con arquitectura Mixture-of-Experts (`gemma4`), con 30 capas, 128 expertos y 8 activos por token. Tiene 25.233.142.046 parametros totales (unos 25,2 mil millones) y aproximadamente 4 mil millones activos por token, lo que lo situa en la categoria A4B (active 4B). El contexto entrenado es de 262.144 tokens, con una ventana deslizante de 1.024 tokens en 5 de cada 6 capas.

El repositorio incluye seis cuantizaciones K-quant (de Q2_K a Q8_0), una torre de vision en BF16 (mmproj) que habilita entrada image-text-to-text, y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa. Esta pensado para ejecutarse en llama.cpp, Ollama y LM Studio, y su interes practico radica en ofrecer un modelo de 26B con solo 4B activos que cabe en GPUs de consumo de 16-24 GB con contexto razonable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`gemma4`): 30 capas, 128 expertos, 8 activos por token |
| Parametros totales | 25.233.142.046 (25,2 B) |
| Parametros activos | ~4 B por token |
| Longitud de contexto | 262.144 tokens entrenados; ventana deslizante de 1.024 tokens en 5 de cada 6 capas |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (sin tipos IQ, no se genero imatrix) |
| Idiomas soportados | Ingles (segun metadatos de la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors del modelo base en 11 shards |
| Vocabulario | 262.144 tokens, tokenizer gemma4 con plantilla de chat embebida |
| Modalidades | Texto y vision (mediante `mmproj` BF16 de 1,19 GB) |
| Tamano del repo | 110,7 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos de tipo `gemma4`: 30 capas, 128 expertos y 8 expertos activos por token, con unos 4 B de parametros activos sobre 25,2 B totales. Emplea una ventana de atencion deslizante de 1.024 tokens en cinco de cada seis capas, mientras que la sexta mantiene atencion completa, lo que permite un contexto entrenado de 262.144 tokens con un coste de atencion contenido. El vocabulario es de 262.144 tokens y la plantilla de chat va embebida en el archivo GGUF.

Sobre el entrenamiento original de Gemma 4 no se aporta informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO: no disponible). Lo que si se documenta es el proceso de "abliteration": el autor publica un blog y un repositorio de scripts (`gemma-4-abliteration`) que describen la modificacion de pesos para eliminar el comportamiento de rechazo. Las cuantizaciones se generaron con `llama.cpp` build b12723: conversion de los safetensors a BF16 GGUF y cuantizacion directa desde ese BF16 con `llama-quantize`, un paso con perdida por tensor y nunca desde otra cuantizacion. 60 de 658 tensores requirieron cuantizacion de respaldo (Q5_0/Q8_0) por el tamano de fila de 704 elementos, incompatible con el super-bloque de 256 elementos de los K-quants.

Como innovaciones tecnicas destacables: se incluye una cabeza de prediccion multi-token (`mtp-gemma-4-26B-A4B-it-Q4_0.gguf`, 0,25 GB) que habilita decodificacion especulativa con `--spec-type draft-mtp` y `--spec-draft-n-max 3`, y una torre de vision BF16 sin cuantizar para entrada multimodal.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en narrativa y roleplay segun los tags del autor.
- Razonamiento: el autor verifica que las cuantizaciones de Q8_0 a Q3_K_M responden correctamente a preguntas aritmeticas simples dentro de los primeros 96 tokens; Q2_K falla y entra en bucles de digitos.
- Vision: entrada image-text-to-text mediante el `mmproj` BF16, ejecutable con `llama-mtmd-cli`.
- Contexto largo: hasta 262.144 tokens entrenados, util para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa con cabeza MTP para acelerar la generacion.
- Sin comportamiento de rechazo: 0/686 rechazos medidos por el autor frente a 606/686 del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el autor solo menciona razonamiento basico verificado en el smoke test.
- Capacidades multilingues: solo se declara ingles; no disponible para otros idiomas.
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Escritura creativa y narrativa larga: el modelo puede generar escenas y dialogos extensos con contexto de hasta 262.144 tokens, adecuado para novelas por capitulos o continuaciones coherentes con material previo.
- Roleplay y experiencias conversacionales sin filtros: el entrenamiento abliterated elimina los rechazos, lo que lo hace util para personajes y narrativas donde el modelo base se negaria a continuar.
- Analisis de imagenes con descripcion textual: usando `llama-mtmd-cli` con el `mmproj` BF16 se pueden describir fotografias, capturas o diagramas y encadenar la respuesta con texto generado.
- Asistente local en GPU de consumo: la cuantizacion Q4_K_M (16,80 GB) cabe en una GPU de 24 GB con contexto o en un Mac de 16 GB, lo que permite desplegar un modelo de 26B en hardware de escritorio.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir, extraer y reescribir contratos, informes o transcripciones sin trocear el texto.
- Servidor de inferencia local con API compatible: `llama-server` con `--jinja` expone una API HTTP que se puede integrar en herramientas propias o en clientes compatibles con endpoints.
- Aceleracion de generacion en produccion local: con la cabeza MTP y decodificacion especulativa se reduce la latencia en flujos interactivos donde el tiempo de respuesta importa.

## Benchmarks y rendimiento

El autor publica mediciones de `llama-bench -p 512 -n 128`, una repeticion, build CPU-only sobre Ryzen AI MAX+ 395 con 32 hilos. No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Prefill (tok/s) | Generacion (tok/s) | Tamano |
|---|---|---|---|
| Q8_0 | 1496 | 44 | 26,86 GB |
| Q6_K | 1270 | 52 | 22,64 GB |
| Q5_K_M | 1368 | 58 | 19,13 GB |
| Q4_K_M | 1474 | 62 | 16,80 GB |
| Q3_K_M | 1405 | 64 | 13,29 GB |
| Q2_K | 1364 | 76 | 10,58 GB |

La generacion aumenta al reducir el tamano porque el equipo de prueba esta limitado por memoria, no por computo. El autor advierte que Q2_K ya produce "word salad" y bucles de digitos, por lo que su mayor velocidad no indica mejor calidad. El smoke test de chat de 96 tokens pasa en todas las cuantizaciones, pero solo de Q8_0 a Q3_K_M mantienen coherencia aritmetica.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere unos 16,80 GB de pesos mas contexto; Q5_K_M unos 19,13 GB; Q8_0 unos 26,86 GB.
- GPU recomendadas: Q4_K_M y Q5_K_M encajan en GPUs de 24 GB (RTX 3090, RTX 4090, A10G); Q8_0 requiere 32 GB o mas (A100 40 GB, H100).
- Consumer GPU: si. Q4_K_M cabe en una RTX 4090 de 24 GB con contexto, y en un Mac de 16 GB. Q3_K_M (13,29 GB) esta pensado para maquinas de 16 GB. Q2_K (10,58 GB) para tarjetas de 12 GB con contexto pequeno, aunque con calidad degradada.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), Ollama (via Modelfile) y LM Studio. La flag `--jinja` es obligatoria porque la plantilla de chat gemma4 rompe el motor legacy.
- Offload parcial: `NGL=99 NCMOE=8` permite descargar parte de los expertos a CPU en GPUs con poca VRAM.
- Latencia y throughput: en CPU (Ryzen AI MAX+ 395, 32 hilos) se miden entre 44 y 76 tok/s de generacion segun cuantizacion y entre 1270 y 1496 tok/s de prefill. No hay datos de throughput en GPU en la informacion disponible.
- Muestreo recomendado por el autor: temperatura 1.0, top_p 0.95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Dark-Scarlett-v1.0-26B-A4B-Uncensored | 25,2 B | ~4 B | 262.144 | Apache 2.0 | Abliterated, GGUF, vision via mmproj |
| Gemma 4 26B-A4B (modelo base) | 25,2 B | ~4 B | 262.144 | Gemma license (no disponible el detalle) | Modelo original con rechazos (606/686) |
| Alternativas de 26B-A4B abliterated | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

La unica comparacion directa documentada es contra el modelo base Gemma 4 26B-A4B, del que este es una version modificada y cuantizada: misma arquitectura, mismo contexto y mismos parametros, con la diferencia del comportamiento sin rechazos (0/686 frente a 606/686). Para alternativas de otros autores no hay datos en la informacion disponible.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de forma deliberada: el modelo puede generar contenido que el modelo base bloquearia. No hay filtros de seguridad incorporados, lo que exige moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el autor solo verifica respuestas aritmeticas simples en el smoke test.
- Q2_K degrada gravemente la calidad: el propio autor documenta bucles de digitos y "word salad" a 3,36 bpw. No se recomienda para produccion.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Contexto: aunque el entrenamiento cubre 262.144 tokens, la ventana deslizante de 1.024 tokens en 5 de cada 6 capas limita la atencion efectiva a largo plazo; el contexto util real puede ser menor.
- Licencia Apache 2.0 declarada por el autor, pero el modelo deriva de Gemma 4, cuyos terminos de uso originales pueden imponer restricciones adicionales. Conviene verificar la compatibilidad antes de un uso comercial.
- Es un experimento personal compartido "as-is", sin garantias ni soporte.
- Requiere `--jinja` en llama.cpp; sin esa flag la plantilla de chat falla.
- No se genero imatrix, por lo que no hay cuantizaciones IQ disponibles; quien las quiera debe ejecutar `llama-imatrix` por su cuenta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored-GGUF
- Modelo base (safetensors): https://huggingface.co/rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored
- Blog del autor sobre la abliteration de Gemma 4: https://rakshazi.me/blog/gemma-4-abliteration/
- Scripts de abliteration: https://github.com/rakshazi/gemma-4-abliteration
