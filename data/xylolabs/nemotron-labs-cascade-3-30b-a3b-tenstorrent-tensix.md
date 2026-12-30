# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix es un empaquetado de pesos cuantizados del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B (revision 69f8b672dd15), desarrollado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent de la arquitectura Tensix, en concreto Blackhole. No es un modelo nuevo, sino una conversion orientada a hardware: traduce los pesos originales a formatos bfloat8_b y bfloat4_b propietarios del stack ttnn de Tenstorrent, e incluye metadatos y layouts listos para el runtime tensix-runner.

El modelo base es un hibrido de 52 capas que combina 23 capas Mamba-2, 23 capas MoE con 128 expertos y 6 capas de atencion GQA, con un total de 30.000 millones de parametros de los que 3.000 millones estan activos por token. Esta arquitectura nemotron_h reduce el coste de inferencia frente a un transformer denso del mismo tamano, y el empaquetado de Xylolabs permite desplegarlo en una o varias tarjetas Blackhole p300c con cuantizacion de 8 o 4 bits.

Su relevancia ahora es acotada pero practica: ofrece una via reproducible para ejecutar un modelo MoE hibrido grande en hardware no NVIDIA, con metricas de calidad (KL frente a BF16), rendimiento (tok/s) y consumo energetico publicadas, algo poco frecuente en cuantizaciones para aceleradores alternativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida nemotron_h: 52 capas (23 Mamba-2, 23 MoE de 128 expertos, 6 GQA) |
| Parametros totales | 30.000 millones (denominacion 30B-A3B) |
| Parametros activos | 3.000 millones (MoE, 128 expertos) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat8_b (todas las proyecciones, GPTQ) y bfloat4_b (expertos enrutados, GPTQ + busqueda de exponente); lm_head, embeddings y norms en bf16 |
| Idiomas soportados | No disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | OpenMDW-1.1 (pesos y arquitectura upstream); layout y metadatos: Copyright 2026 Jiyong Youn (hletrd) y Xylolabs Inc. |
| Formato de pesos | Safetensors empaquetados en carpetas bfp8-packed/ y bfp4-packed/ para Tenstorrent Tensix |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura nemotron_h de NVIDIA: una mezcla de estado espacial (Mamba-2) para secuencias largas y bajo coste de atencion, capas MoE con 128 expertos para escalar capacidad sin multiplicar los parametros activos, y unas pocas capas de atencion GQA para recuperacion precisa de informacion. Del modelo original no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni si hubo fases de RLHF o DPO.

Lo que si esta documentado es el proceso de cuantizacion realizado por Xylolabs. En la variante BFP8 todas las proyecciones se convierten a bfloat8_b mediante GPTQ, manteniendo lm_head, embeddings y normalizaciones en bf16. En la variante BFP4 los expertos enrutados del MoE se cuantizan a bfloat4_b con GPTQ y una busqueda de exponente (exp search), mientras que las capas densas y los expertos compartidos permanecen en bfloat8_b y la cabeza de salida en bf16. La calidad se reporta como divergencia KL frente a una referencia BF16 sobre 8.188 tokens de WikiText-2 (ingles) y Wikipedia en coreano, con un checksum de respuesta BF16 de 27/33 en modo normal y 7/7 en modo thinking. Una nota del changelog (2026-12-22) advierte de que los primeros valores de KL se recalcularon porque usaban una referencia BF16 con el paso temporal de Mamba incorrecto.

## Capacidades

- Generacion de texto autoregresiva en modo base (pipeline text-generation).
- Razonamiento en modo thinking: la model card cita la existencia de etiquetas think en el modelo base, verificadas en las comprobaciones de respuesta.
- Capacidad multilingue: se han evaluado ingles y coreano, aunque no se publica la lista completa de idiomas.
- Escalado de inferencia por tensor parallel: el empaquetado admite configuraciones de 1, 2 y 4 chips Blackhole.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni uso como agente. Tampoco se especifica soporte de decodificacion especulativa; las mediciones se hicieron con decodificacion trazada sin MTP.
- Precision mixta por componente: cabeza y embeddings en bf16, proyecciones en 8 bits, expertos enrutados en 4 bits en la variante BFP4.

## Casos de uso

- Inferencia en hardware no NVIDIA: equipos con tarjetas Tenstorrent Blackhole p300c (TT-QuietBox 2) pueden ejecutar el modelo con tensix-runner y tensix-kernels v0.4.0 sin depender de CUDA, usando bfp8-packed en 2 o 4 chips o bfp4-packed en un solo chip de 32 GB GDDR6.
- Despliegue con restriccion de memoria: la variante BFP4 ocupa 19,554 GB de pesos, lo que permite cargar el modelo completo en un unico chip Blackhole de 32 GB con un throughput medido de 109,15 tok/s en decodificacion (tg128 d0).
- Razonamiento en servidor con presupuesto de energia: en 2 chips con BFP8 el consumo medido es de 128,9 W con 0,830 J/tok, un dato util para dimensionar racks con limite energetico.
- Evaluacion comparativa de cuantizacion: los valores KL (0,01299 medio en BFP8; 0,05907 en BFP4) sirven para decidir el compromiso entre calidad y memoria antes de fijar una configuracion de produccion.
- Procesamiento de texto en lote con memoria corta a media: el modelo procesa 960,39 tok/s de prompt (pp512) en 2 chips con BFP8, adecuado para tareas de prefill masivo como resumen o clasificacion por lotes.
- Integracion en pipelines de investigacion sobre aceleradores alternativos: el proyecto permite comparar el comportamiento de un MoE hibrido Mamba-2/GQA ejecutado en Tensix frente a las mismas cargas en GPU, con trazas de ejecucion disponibles mediante la opcion --trace.

## Benchmarks y rendimiento

Calidad de cuantizacion (KL frente a referencia BF16, calculado sobre 8.188 tokens):

| Carpeta | Precision | Tamano (GB) | KL EN | KL KO | KL medio |
|---|---|---:|---:|---:|---:|
| bfp8-packed/ | Proyecciones bfloat8_b (GPTQ); lm_head, embed y norms en bf16 | 34,241 | 0,00975 | 0,01622 | 0,01299 |
| bfp4-packed/ | MoE enrutado en bfloat4_b (GPTQ + exp search); densas y compartidos en bfloat8_b; cabeza en bf16 | 19,554 | 0,05596 | 0,06219 | 0,05907 |

Rendimiento en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion trazada sin MTP, ttnn 0.83.0, tensix-runner del 20 y 21 de diciembre de 2026; 32/32 de coincidencia eager frente a trazado en las 5 configuraciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|---:|
| bfp8-packed/ | 2 (TP2) | 960,39 | 139,90 | 141,47 | 155,35 | 128,9 | 0,830 |
| bfp8-packed/ | 4 (TP4) | 1.004,92 | 145,18 | 142,17 | no disponible | no disponible | no disponible |
| bfp4-packed/ | 1 | 795,63 | 109,15 | 107,76 | no disponible | no disponible | no disponible |
| bfp4-packed/ | 2 (TP2) | 967,07 | 153,52 | 150,68 | no disponible | no disponible | no disponible |
| bfp4-packed/ | 4 (TP4) | 1.026,60 | 157,67 | 154,32 | no disponible | no disponible | no disponible |

No se publican en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas para el modelo base ni para el empaquetado.

## Requisitos de hardware

- Memoria: bfp8-packed ocupa 34,241 GB de pesos, por lo que requiere 2 o 4 chips Blackhole p300c; bfp4-packed ocupa 19,554 GB y cabe en un unico chip de 32 GB GDDR6.
- GPU y aceleradores recomendados: Tenstorrent Blackhole p300c en configuraciones de 1, 2 o 4 chips (el repo menciona tambien TT-QuietBox 2 y, en las etiquetas, Wormhole como marca de Tenstorrent, aunque las metricas son de Blackhole). No hay soporte documentado para A100, H100 ni RTX 4090; el formato de pesos es especifico de Tensix.
- Cabe en GPU de consumo: no aplica en el estado actual, dado que los ficheros no estan en safetensors estandar ni en GGUF y el runtime es tensix-runner.
- Despliegue: tensix-runner v0.4.0 o superior junto a tensix-kernels v0.4.0 o superior, o la imagen oTensix (otensix run nemotron-cascade3:30b). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill pp512 entre 795,63 y 1.026,60 tok/s segun configuracion; decodificacion tg128 entre 107,76 y 157,67 tok/s segun configuracion y distancia de contexto. La primera ejecucion compila los kernels y tarda mas.
- Trazas de ejecucion disponibles con la opcion --trace, util para depurar cuellos de botella en el stack ttnn.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | Hibrida Mamba-2 + MoE 128 expertos + GQA | No disponible | OpenMDW-1.1 | Tenstorrent Blackhole | Hugging Face, 0 descargas |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos | Hibrida nemotron_h | No disponible | OpenMDW-1.1 | GPU (formato original) | Modelo base enlazado en la ficha |
| Variante BF16 del mismo modelo | 30B totales / 3B activos | Hibrida nemotron_h | No disponible | OpenMDW-1.1 | Mayores requisitos de memoria | Referencia de calidad KL |
| Alternativas en formato GGUF o AWQ de modelos MoE de 30B | No disponible | No disponible | No disponible | No disponible | GPU de consumo | No disponible |

No se han identificado en la informacion proporcionada modelos comparables cuantizados especificamente para Tenstorrent Tensix. El unico punto de comparacion directo es el modelo base de NVIDIA y sus propias variantes de precision.

## Limitaciones y advertencias

- Idoneidad de hardware muy restringida: los pesos solo funcionan con el stack tensix-runner y tensix-kernels v0.4.0 o superior en Blackhole; no se pueden cargar en CUDA, ROCm ni con frameworks genericos.
- La primera ejecucion compila kernels, con una latencia inicial sensiblemente mayor.
- La variante BFP4 incrementa la divergencia KL de 0,01299 a 0,05907 de media (unas 4,5 veces), con impacto medible en la fidelidad frente a BF16.
- Los valores KL publicados se recalcularon el 22 de diciembre de 2026 al detectarse un error en la referencia BF16 (paso temporal de Mamba); conviene confirmar que se usan las cifras actualizadas.
- No se publica la lista de idiomas soportados, solo evaluaciones en ingles y coreano.
- Riesgo de alucinacion no cuantificado: la model card no aporta evaluaciones de facticidad, seguridad o sesgo.
- La licencia OpenMDW-1.1 impone condiciones de uso; es obligatorio revisar LICENSE y NOTICE antes de uso comercial. El layout y los metadatos tienen copyright de los autores del empaquetado.
- Proyecto comunitario independiente, no afiliado, avalado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.
- Los benchmarks de rendimiento estan medidos por los propios autores del empaquetado, con batch 1 y sin MTP; el throughput con concurrencia superior no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Guia del model zoo: https://modelzoo.xylolabs.com/m/nemotron-labs-cascade-3-30b-a3b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Tablas completas de benchmarks: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
