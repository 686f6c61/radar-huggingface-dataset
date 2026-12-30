# OneNexus/GLM-5.4-MXFP4

## Resumen

GLM-5.4-MXFP4 es una cuantizacion en formato MXFP4 (microscaling FP4) del checkpoint oficial GLM-5.4-BF16, desarrollada por el usuario OneNexus y optimizada especificamente para GPU AMD Instinct MI350X bajo el stack ROCm y SGLang. El modelo conserva la arquitectura y las capacidades del GLM-5.4 original (generacion de texto conversacional, razonamiento con modo thinking, tool calling y contexto extenso de hasta 1M de tokens) pero reduce el peso del checkpoint de 780 GB a 443,5 GB, lo que permite servir el modelo en 2 GPU MI350X en lugar de las 4 que exige la version oficial MXFP8.

La relevancia de esta ficha radica en que demuestra que una cuantizacion agresiva a 4 bits no degrada la precision medida: en las pruebas publicadas por el autor, el modelo iguala o supera ligeramente al checkpoint oficial MXFP8 en GSM8K, HumanEval, MMLU-Pro, AIME 2025 y C-Eval, mientras multiplica por 1,8 la velocidad de salida con un usuario y por 2,4 la capacidad de cache KV en el mismo hardware. El modelo base tiene 391.597.995.010 parametros segun los metadatos del Hub y esta disponible bajo la licencia glm-5.4 con soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_loop (transformer con bucle, heredada de GLM-5.4; no se detalla en la informacion disponible) |
| Parametros totales | 391.597.995.010 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (probado con NIAH a ~1M); configuracion de servidor por defecto a 131.072 |
| Tipos de cuantizacion | MXFP4 (microscaling FP4) con GPTQ y Quark; KV cache en fp8_e4m3 |
| Idiomas soportados | en, zh |
| Licencia | other (glm-5.4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint zai-org/GLM-5.4-BF16, cuyo tag de arquitectura en el Hub es `glm_loop`. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, tipo de atencion, datos de entrenamiento, numero de tokens vistos ni si hubo fases de RLHF o DPO. Lo que si consta es que el modelo base incorpora un modo de razonamiento (thinking) configurable por esfuerzo, una capa MTP (multi-token prediction) propia que se usa para decodificacion especulativa tipo EAGLE, y soporte de atencion dispersa (DSA) con backends Triton para prefill y decode.

La innovacion tecnica de esta ficha es la cuantizacion MXFP4 realizada con GPTQ y Quark sobre el checkpoint BF16, orientada a las unidades de matriz de las MI350X bajo ROCm. El autor reporta que el checkpoint pesa 443,5 GB frente a los 780 GB del MXFP8 oficial, con 103 GB de pesos por GPU en TP4 frente a 182 GB. El despliegue se hace con SGLang (imagen lmsysorg/sglang-rocm:glm-5.4, sglang 1.0.1.dev20261223) y flags de decodificacion especulativa (`--speculative-algorithm EAGLE`, 3 pasos, topk 1, 4 draft tokens).

## Capacidades

- Generacion de texto conversacional en ingles y chino con plantilla de chat propia.
- Razonamiento en modo thinking con niveles de esfuerzo configurables (el minimo es Low; la plantilla no tiene modo thinking-off).
- Resolucion de problemas matematicos complejos (GSM8K, AIME 2025).
- Generacion y evaluacion de codigo (HumanEval pass@1).
- Tool calling y function calling en modo single-turn y multi-turn, con parser `glm47`.
- Razonamiento multi-paso y comportamiento de agente.
- Contexto extenso verificado con NIAH en 16K, 64K, 128K, 256K, 512K y ~1M tokens (todos los needles encontrados).
- Decodificacion especulativa mediante la capa MTP nativa del modelo.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles y chino con hasta 131.072 tokens de contexto por defecto (ampliable a ~1M), lo que permite mantener historiales extensos y documentacion de producto en la misma ventana.
- Generacion de codigo en produccion: soporta tool calling con 30/30 llamadas validas en pruebas single y multi-turn, y HumanEval pass@1 de 98,78%, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE que invoquen herramientas externas.
- Razonamiento matematico asistido: AIME 2025 avg@4 de 93,33% y GSM8K de 97,80% permiten usarlo como tutor o verificador de soluciones en entornos educativos o de analisis financiero.
- Analisis de documentos largos: la capacidad verificada de NIAH hasta ~1M tokens lo hace adecuado para revision de contratos, expedientes o codigos extensos, siempre que se configure `--context-length 1048576` y se desactiven las flags especulativas.
- Evaluacion y benchmark interno de modelos: al estar cuantizado en MXFP4 y medido frente al MXFP8 oficial, sirve como referencia para comparar el impacto de cuantizaciones a 4 bits en tareas de razonamiento y codigo.
- Despliegue en infraestructura AMD: encaja en entornos con 2 o 4 GPU MI350X donde el checkpoint oficial de 780 GB no cabe, ofreciendo 110 tok/s con un usuario en TP2 y 625 tok/s con 16 usuarios.
- Copilot de analisis de datos: combinando tool calling con contexto largo puede consultar esquemas, ejecutar llamadas a herramientas y redactar informes sobre conjuntos de datos en chino o ingles.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en 4x MI350X con SGLang, plantilla de chat, thinking activo a esfuerzo Max, MTP activado y sampling indicado en cada fila:

| Benchmark | Ajuste | Official MXFP8 | GLM-5.4-MXFP4 | Delta |
|---|---|---:|---:|---:|
| GSM8K | 1.319 problemas, T=1.0, top_p=0.95 | 97,57% (1.287/1.319) | 97,80% (1.290/1.319) | +0,23 |
| HumanEval | 164 problemas, pass@1, T=0.6 | 98,78% (162/164) | 98,78% (162/164) | 0 |
| MMLU-Pro | 1.000 preguntas, T=0.6 | 87,60% (876/1.000) | 88,40% (884/1.000) | +0,80 |
| AIME 2025 | 30 problemas x 4 muestras, avg@4, max_tokens=120K, T=0.6 | 92,50% (111/120) | 93,33% (112/120) | +0,83 |
| C-Eval | 1.346 preguntas, 0-shot, T=1.0, top_p=0.95 | 94,35% (1.270/1.346) | 94,21% (1.268/1.346) | -0,15 |
| Long-context NIAH | 16K / 64K / 128K / 256K / 512K | 20/20, 20/20, 100/100, 100/100, 20/20 | 20/20, 20/20, 100/100, 100/100, 20/20 | igual |
| 1M-context NIAH | ~1M tokens | no cabe (limite 963.770) | 20/20 | solo este checkpoint |
| Tool calling | single y multi-turn, tool_calls validos | 30/30 | 30/30 | 0 |

| Metrica (4x MI350X, TP4, MTP on) | Official MXFP8 | GLM-5.4-MXFP4 | Ratio |
|---|---:|---:|---:|
| Velocidad de salida, 1 usuario (tok/s) | 83,0 | 146,6 | 1,8x |
| Velocidad de salida, 16 usuarios (tok/s) | 578 | 882 | 1,5x |
| Capacidad de cache KV (tokens) | 1,16M | 2,82M | 2,4x |
| Pesos por GPU | 182 GB | 103 GB | -43% |
| Tamano del checkpoint | 780 GB | 443,5 GB | -43% |

## Requisitos de hardware

- 4 GPU AMD Instinct MI350X en TP4: 103 GB de pesos por GPU, 2,82M tokens de cache KV, 146,6 tok/s con un usuario y 882 tok/s con 16.
- 2 GPU AMD Instinct MI350X en TP2: sirve el checkpoint completo con unos 110 tok/s con un usuario, 625 tok/s con 16 usuarios y 595K tokens de cache KV.
- No se reporta soporte para GPU NVIDIA ni CUDA en la informacion disponible; los tags del repo apuntan a AMD, ROCm y SGLang.
- No cabe en GPU de consumo: los pesos ocupan 103 GB por GPU en TP4.
- Despliegue recomendado: SGLang sobre imagen lmsysorg/sglang-rocm:glm-5.4 con `--tp-size 4` (o 2), `--reasoning-parser glm45`, `--tool-call-parser glm47`, `--kv-cache-dtype fp8_e4m3`, `--mem-fraction-static 0.85`.
- Contexto por defecto de 131.072 tokens; para 1M hay que subir `--context-length 1048576` y quitar las flags `--speculative-*`.
- Requisitos de contenedor: `--device /dev/kfd`, `--device /dev/dri`, `--group-add video`, `--security-opt seccomp=unconfined`, `--ipc host`, `--shm-size 32g`.
- Si el contenedor se limita a un subconjunto de CPUs del host, hay que anadir `-e SGLANG_SET_CPU_AFFINITY=0` para evitar el error `ValueError: CPU number N is not eligible`.
- Latencia: no disponible mas alla de las cifras de throughput anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware de referencia | Licencia |
|---|---|---|---|---|---|
| GLM-5.4-MXFP4 (este) | 391,6B | hasta ~1M (1.048.576) | MXFP4 + safetensors | 2 o 4x MI350X | glm-5.4 |
| GLM-5.4 MXFP8 oficial (zai-org/GLM-5.4) | 391,6B | hasta 963.770 tokens en servidor | MXFP8 | 4x MI350X (no cabe en 2) | glm-5.4 |
| GLM-5.4-BF16 (zai-org/GLM-5.4-BF16) | 391,6B | no disponible | BF16 + safetensors | no disponible | glm-5.4 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo cubre ingles y chino; el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- La plantilla de chat de GLM-5.4 no tiene modo thinking-off: el minimo es esfuerzo Low, por lo que las respuestas pueden incluir razonamiento extenso, con coste de longitud y latencia.
- Riesgo de alucinacion no cuantificado en la informacion disponible; ninguna metrica publicada se refiere a factuality.
- Sesgos conocidos del checkpoint base GLM-5.4 no aparecen documentados en los materiales proporcionados.
- La cuantizacion MXFP4 esta optimizada para AMD MI350X y ROCm; no se garantiza su funcionamiento en NVIDIA ni en otros aceleradores.
- Licencia `other` (glm-5.4): hay que revisar el archivo LICENSE antes de un uso comercial o de redistribucion.
- Emisor del checkpoint: OneNexus, no zai-org; se trata de una cuantizacion comunitaria de un modelo base, no de una version oficial soportada por el fabricante.
- En logs de servidor pueden aparecer avisos `HIPBLAS_STATUS_INTERNAL_ERROR` por fallos de `hipblasLtMatmul` con recuperacion por `cublas`; el autor documenta 36 avisos similares durante su evaluacion.
- El autor reporta que, en la evaluacion de las cinco filas de precision, 23 respuestas del checkpoint MXFP4 (y 28 del oficial) superaron el limite de tokens y se contabilizaron como incorrectas; conviene usar margenes de tokens generosos en produccion.
- Algunas preguntas de MMLU-Pro requirieron un segundo intento con limite de 120.000 tokens en lugar de 32.768.

## Enlaces

- Hugging Face: https://huggingface.co/OneNexus/GLM-5.4-MXFP4
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Version oficial MXFP8: https://huggingface.co/zai-org/GLM-5.4
- Imagen de despliegue SGLang ROCm: lmsysorg/sglang-rocm:glm-5.4
- Paper, blog, repo o demo adicionales: no disponibles en la informacion proporcionada.
