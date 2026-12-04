# tc3oliver/Qwen4-35B-A3B-oQ4h-hc8-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-hc8-mtp es una cuantización de 4 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario tc3oliver mediante el cuantizador oMLX oQ. El modelo base es un transformer con arquitectura MoE (mezcla de expertos) de 35B parámetros totales y 3B activos por token, con capacidad image-text-to-text, es decir, procesa tanto texto como imágenes. Esta versión concreta está pensada para ejecutarse en Apple Silicon mediante la librería MLX.

La relevancia de esta ficha radica en que se trata de una cuantización alternativa a oQ4e-mtp del mismo autor, con idéntico tamaño en disco (35,2 GB) pero con un compromiso distinto: prioriza la fidelidad al modelo BF16 sobre la velocidad de decodificación. Según las mediciones del autor, decodifica entre un 12 % y un 14 % más lento que oQ4e, pero se aproxima más al BF16 en la mayoría del corpus KL, especialmente en JSON de llamadas a herramientas. Es una opción para entornos donde la calidad de la salida estructurada importa más que el throughput.

El modelo conserva el encoder de visión, el cabezal de predicción multi-token (MTP) y el embedding n-gram, y requiere Trust Remote Code por sus ficheros de tokenización y procesamiento personalizados. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con encoder de visión y cabezal MTP; cuantización oQh con rotación de Hadamard |
| Parametros totales | 29.384.309.395 (según safetensors); 56,823B lógicos según la tabla de formatos de almacenamiento del autor |
| Parametros activos | 3B (A3B en el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits efectivos (4,953 bits/peso); mezcla de affine 4/6/8 bits, oQh Hadamard 4 y 5 bits, BF16 e I64 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B parámetros totales con 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. Incorpora un encoder de visión que habilita la pipeline image-text-to-text, un cabezal de predicción multi-token (MTP) para decodificación especulativa y un embedding n-gram que actúa como tabla de recuperación. Esta cuantización conserva todas esas componentes.

El proceso de cuantización lo realiza el cuantizador oMLX oQ en la variante oQ4h-hc8-mtp, que aplica rotación de Hadamard a los códigos (oQh) en bloques de 256 con grupos de 128. La distribución de formatos de almacenamiento es heterogénea: el 42,99 % de los pesos lógicos usa oQh Hadamard 4 bits, el 36,04 % usa affine 4 bits del embedding n-gram, el 13,70 % oQh Hadamard 5 bits, y el resto se reparte entre affine 6 y 8 bits y BF16. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa entradas de imagen y texto conjuntamente (pipeline image-text-to-text).
- Razonamiento matemático: puntuación de 0,970 en GSM8K según las evaluaciones del autor.
- Generación de código: puntuación de 0,915 en HumanEval+ según las evaluaciones del autor.
- Llamadas a herramientas (tool calling): puntuación de 0,950 en la evaluación de herramientas del autor, con especial buena fidelidad en JSON de llamadas.
- Decodificación multi-token (MTP): el cabezal MTP se conserva en esta cuantización, lo que permite decodificación especulativa.
- Embedding n-gram: tabla de recuperación n-gram incluida, con opción de offload a SSD.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Agentes con llamadas a herramientas en producción: la baja KL en JSON de tool-call (0,0120 frente a BF16) lo hace adecuado para pipelines donde la salida estructurada debe ser válida y fiel, como orquestación de APIs o automatización de flujos.
- Asistencia multimodal en local: al conservar el encoder de visión, puede procesar capturas de pantalla, diagramas o documentos escaneados junto con instrucciones de texto en un Mac, sin enviar datos a la nube.
- Generación de código asistida: con 0,915 en HumanEval+, es utilizable para autocompletado y revisión de código en entornos de desarrollo sobre Apple Silicon, integrado mediante oMLX.
- Resolución de problemas matemáticos: la puntuación de 0,970 en GSM8K permite usarlo en herramientas educativas o de verificación de cálculos paso a paso.
- Prototipado de investigación en cuantización: al publicar métricas detalladas de KL, perplejidad y acuerdo top-1 frente a BF16, sirve como referencia para estudiar el impacto de la cuantización oQh con Hadamard en modelos MoE.
- Despliegue en estaciones de trabajo Mac de 64 GB: con 35,2 GB de pesos residentes, cabe en un M4 Max de 64 GB y permite servir un modelo de 35B MoE con capacidades multimodales en hardware de sobremesa.
- Evaluación comparativa de cuantizaciones: útil para equipos que necesitan decidir entre oQ4h y oQ4e según el equilibrio fidelidad/velocidad en sus cargas de trabajo.

## Benchmarks y rendimiento

Métricas de calidad frente a BF16 y a oQ4e-mtp, según el autor:

| Métrica | oQ4h-hc8-mtp | oQ4e-mtp | BF16 |
|---|---|---|---|
| KL media vs BF16 | 0,02820 | 0,03075 | referencia |
| KL p99 vs BF16 | 0,3693 | 0,3693 | referencia |
| Acuerdo top-1 con BF16 | 0,8749 | 0,8785 | referencia |
| Perplejidad | 6,927 | 6,945 | 6,923 |
| GSM8K | 0,970 [0,936; 0,986] n=200 | 0,970 [0,936; 0,986] n=200 | no ejecutado |
| HumanEval | 0,915 [0,862; 0,948] n=164 | 0,921 [0,869; 0,953] n=164 | no ejecutado |
| Herramientas (tools) | 0,950 [0,910; 0,973] n=200 | 0,955 [0,917; 0,976] n=200 | no ejecutado |

Velocidad en Apple M4 Max de 64 GB, sin offload:

| Tokens de prompt | TTFT mediana (s) | TPOT mediana (ms) | Decodificación (tok/s) |
|---|---|---|---|
| 1.133 | 0,71 | 9,9 | 101,2 |
| 8.475 | 5,00 | 10,8 | 92,9 |
| 33.460 | 20,08 | 10,9 | 91,4 |

## Requisitos de hardware

- VRAM/RAM estimada: 35,2 GB de pesos con la tabla n-gram residente; 22,4 GB con `qwen4_ple_ssd_offload` activado. El RSS medido del proceso servidor fue de 32,5 GB con offload desactivado.
- Mac de 64 GB: cabe con la tabla residente (32,8 GiB de pesos).
- Mac de 48 GB: requiere SSD N-gram Offload; 22,4 GB residentes quedan por debajo del 75 % de 48 GB (36 GB).
- Mac de 32 GB: no recomendado; el autor sugiere usar oQ3.5h-hc8-mtp (19,0 GB residentes) en su lugar.
- GPU NVIDIA: no disponible; el modelo está empaquetado para MLX y no se han publicado mediciones en CUDA.
- Opciones de despliegue: oMLX (commit `46a31ded` o posterior) mediante `omlx serve`; requiere Trust Remote Code activado.
- Latencia y throughput: TTFT de 0,71 s para 1.133 tokens de prompt y 20,08 s para 33.460 tokens; decodificación de 91-101 tok/s en M4 Max de 64 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-hc8-mtp | 35B totales / 3B activos | no disponible | Apache-2.0 | MLX safetensors, 4,953 bits/peso | Mayor fidelidad, 12-14 % más lento que oQ4e |
| Qwen4-35B-A3B-oQ4e-mtp | 35B totales / 3B activos | no disponible | Apache-2.0 | MLX safetensors, 4,958 bits/peso | Más rápido, KL media ligeramente superior |
| Qwen4-35B-A3B-oQ3.5h-hc8-mtp | 35B totales / 3B activos | no disponible | Apache-2.0 | MLX safetensors, ~3,5 bits/peso | 19,0 GB residentes, para Mac de 32 GB |
| Qwen4-35B-A3B-BF16 | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors BF16 | Referencia de calidad; no cabe en el equipo de prueba |

## Limitaciones y advertencias

- Requiere Trust Remote Code: la tokenización y el renderizado de chat ejecutan ficheros Python incluidos en el repositorio (`tokenization_qwen4.py`, `processing_qwen4.py`, `encoding_qwen4.py`, `qwen4_detector.py`), lo que implica revisar el código antes de cargarlo en entornos sensibles.
- Dependencia de oMLX: los códigos oQh con rotación de Hadamard son específicos de oMLX; no es portable a llama.cpp, vLLM ni otras herramientas sin conversión.
- Sólo medido en Apple Silicon: todas las cifras de velocidad y memoria provienen de un M4 Max de 64 GB; los niveles de 48 y 32 GB no se probaron.
- No es más fiel en todo: el KL en código es ligeramente superior al de oQ4e (0,0073 frente a 0,0070) y el acuerdo top-1 es inferior (0,8749 frente a 0,8785).
- Diferencias dentro del ruido: las puntuaciones de tarea (GSM8K, HumanEval, herramientas) no se distinguen estadísticamente de oQ4e con los tamaños de muestra empleados (n=164-200).
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe en la model card.
- Longitud de contexto no disponible: no se especifica en la información proporcionada.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones específicas de factualidad.
- Sesgos: no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los ficheros de código remoto deben cumplir también sus propias condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ4h-hc8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ4e: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ4e-mtp
- Variante oQ3.5h: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ3.5h-hc8-mtp
- Repositorio de evaluaciones y herramientas: no disponible como URL directa en la información proporcionada (el autor menciona `tools/quant_kl` y `evals/` en el repositorio vinculado)
