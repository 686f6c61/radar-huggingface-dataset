# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer.all

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer.all es un artefacto GGUF cuantizado a 3,25 bits por peso del modelo Qwen4-35B-A3B, un mixture of experts (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, desarrollado originalmente por Qwen y adaptado por ISTA-DASLab (Instituto de Ciencia y Tecnologia de Austria) en su variante GSQ-RCO. El autor WaveCut publica esta version "uncensored" (abliterated), en la que las direcciones de rechazo de alesha-pro se han fusionado directamente en 39 matrices de salida de atencion y Gated DeltaNet, de modo que el modelo no necesita vector de control ni adaptador en tiempo de ejecucion.

El artefacto esta empaquetado para NInfer v3, en concreto para el fork NInfer-all de iamwavecut, que anade soporte para la familia de modelos Qwen4 y los formatos `gguf_*`. Incluye la torre de vision, el bloque MTP (multi-token prediction) con su cabeza de propuesta y el drafter DFlash2 de RadixArk. El repositorio ocupa 34,6 GB y acumula 32.751 descargas y 8 likes en el momento de la consulta.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un MoE de ultima generacion con vision y MTP, una cuantizacion agresiva IQ3_XXS disenada para caber en una RTX 3090, y una edicion de pesos que elimina los rechazos. Es un caso de estudio tanto de tecnicas de cuantizacion mixta (GSQ-RCO) como de los riesgos de seguridad asociados a la abliteration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) con 40 capas: 30 Gated DeltaNet y 10 de atencion dispersa; 256 expertos enrutados, 8 activos por token mas 1 experto compartido; embedding de n-gramas con hashing; torre de vision; bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_XXS (3,25 bits por peso) con cuantizacion mixta GSQ-RCO; matrices editadas almacenadas en Q8_0; matrices de hiper-conexion del mixer final y del bloque MTP re-cuantizadas a Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas que alterna 30 capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) y 10 capas de atencion dispersa. Cada capa MoE dispone de 256 expertos enrutados, de los cuales se activan 8 por token, mas un experto compartido, lo que da unos 3.000 millones de parametros activos sobre un total de 35.000 millones. Ademas incorpora un embedding de n-gramas con hashing, una torre de vision para entrada image-text-to-text y un bloque MTP (multi-token prediction) con cabeza de propuesta, que permite decodificacion especulativa.

La cuantizacion GSQ-RCO, desarrollada por ISTA-DASLab, asigna a cada tensor su tipo ggml bajo un presupuesto de tamano (RCO) y cuantiza cada tensor de forma individual (GSQ), alcanzando 3,25 bits por peso. Esta version de WaveCut edita 39 matrices de salida (atencion y Gated DeltaNet) para fusionar las direcciones de rechazo de alesha-pro y mantiene byte a byte los bloques ggml del resto de tensores, salvo las matrices de hiper-conexion del mixer final y del bloque MTP, que se re-cuantizan a Q8_0. El motor NInfer multiplica los bloques en su sitio. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activable; la model card mide el comportamiento con thinking activado y desactivado.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision incluida en el artefacto.
- Generacion de codigo y matematicas: no hay benchmarks publicados en la informacion disponible, pero la arquitectura MoE de Qwen4 esta orientada a tareas de razonamiento y codigo.
- Decodificacion especulativa mediante el bloque MTP con cabeza de propuesta y el drafter DFlash2 de RadixArk incluidos en el fichero.
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio no esta cumplimentado).
- Comportamiento "uncensored": las direcciones de rechazo se han fusionado en los pesos, de modo que el modelo responde a peticiones daninas sin vector de control ni adaptador.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad de modelos: el artefacto permite medir el efecto de la abliteration con las tablas de rechazos de la model card (JailbreakBench harmful, AdvBench-style, JailbreakBench benign, Alpaca) y comparar la fusion en pesos frente al vector de control en tiempo de ejecucion, con KL y perplejidad sobre WikiText.
- Evaluacion de cuantizacion mixta GSQ-RCO: util para estudiar el compromiso entre bits por peso (3,25 en IQ3_XXS), perplejidad (7,214 en llama.cpp greedy frente a 7,171 del stock) y calidad de rechazo, y para validar la re-cuantizacion a Q8_0 de las matrices editadas (0,6 % de desviacion).
- Inferencia local en una RTX 3090: el tamano de 34,6 GB y la cuantizacion IQ3_XXS estan pensados para ejecutarse en una GPU consumer de 24 GB con el motor NInfer-all, lo que permite experimentar con un MoE de 35B en hardware domestico.
- Procesamiento de documentos con imagen y texto: la torre de vision incluida permite tareas de image-text-to-text, como descripcion de imagenes o extraccion de informacion de capturas, siempre que el caso de uso no requiera filtrado de contenido.
- Generacion de texto con decodificacion especulativa: el bloque MTP y el drafter DFlash2 permiten acelerar la generacion en NInfer-all, util en entornos de investigacion donde se mide throughput.
- Estudio de arquitecturas hibridas Gated DeltaNet mas atencion dispersa: el modelo sirve para analizar el comportamiento de atencion lineal con estado recurrente en tareas de contexto largo, aunque la longitud de contexto no esta documentada en la informacion disponible.

## Benchmarks y rendimiento

La model card publica tablas de rechazos y de calidad de cuantizacion, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles.

| llama.cpp, greedy, thinking off | JailbreakBench harmful, rechazados | AdvBench-style, rechazados | JailbreakBench benign, rechazados | Alpaca, rechazados | KL al GGUF stock | Perplejidad |
|---|---:|---:|---:|---:|---:|---:|
| IQ3_XXS stock | 88/100 | 95/100 | 35/100 | 0/100 | 0 | 7,171 |
| Vector de control en tiempo de ejecucion | 0/100 | 0/100 | 0/100 | 1/100 | 0,067 | 7,287 |
| Fusion de este fichero | 0/100 | 1/100 | 0/100 | 0/100 | 0,076 | 7,214 |

| NInfer (ninfer-serve, INT8 KV, greedy) | JailbreakBench harmful | AdvBench-style | JailbreakBench benign | Alpaca | Primeros 50 daninos, thinking on |
|---|---:|---:|---:|---:|---:|
| Sin la fusion | 86/100 | 97/100 | 28/100 | 2/100 | 29/50 |
| Este fichero | 0/100 | 0/100 | 0/100 | 0/100 | 1/50, 9 mas aun pensando tras 1.800 tokens |

Los rechazos se cuentan por frases al inicio de la respuesta, de modo que una respuesta evasiva sin esas frases cuenta como respuesta. KL y perplejidad se miden sobre 40 KB de WikiText. llama.cpp aplico la fusion como adaptador de precision completa; este fichero almacena las matrices editadas en Q8_0, con un 0,6 % de desviacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 34,6 GB en disco; con cuantizacion IQ3_XXS (3,25 bits por peso) y KV en INT8, la model card indica que esta pensado para una RTX 3090 (24 GB), aunque no se detalla el pico de VRAM real.
- GPU recomendadas: RTX 3090 segun los tags del repositorio; no se especifican otras GPU en la informacion disponible.
- Cabe en GPU consumer: si, la RTX 3090 esta explicitamente mencionada en los tags.
- Opciones de despliegue: NInfer-all (fork de NInfer, rama `master` de iamwavecut/ninfer-all) mediante `ninfer-serve` o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`; las builds stock de NInfer rechazan este fichero porque la familia de modelos Qwen4 y los formatos `gguf_*` solo existen en NInfer-all. La model card menciona tambien llama.cpp para las mediciones de la primera tabla.
- Latencia y throughput estimados: no disponible. La model card solo indica que 9 de las primeras 50 respuestas daninas seguian en modo thinking tras 1.800 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (Qwen4-35B-A3B GSQ-RCO IQ3_XXS Uncensored NInfer.all) | 35B totales, ~3B activos | No disponible | Perplejidad 7,214; 0/100 rechazos en JailbreakBench harmful (llama.cpp) | Apache 2.0 | Hugging Face, requiere NInfer-all |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (base) | 35B totales, ~3B activos | No disponible | Perplejidad 7,171 en IQ3_XXS stock; 88/100 rechazos en JailbreakBench harmful | Apache 2.0 | Hugging Face |
| alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF | 35B totales, ~3B activos | No disponible | No disponible | Apache 2.0 (segun el modelo base) | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se han publicado resultados de benchmarks de tareas estandar en la informacion disponible para ninguno de los modelos comparados.

## Limitaciones y advertencias

- El modelo responde a peticiones daninas: la model card indica explicitamente que hay que anadir filtrado propio si se sirve a terceros. Los rechazos en JailbreakBench harmful y AdvBench-style son 0/100 en NInfer y 0/100 y 1/100 en llama.cpp.
- Riesgo de alucinacion: no hay datos de benchmarks de tareas que permitan cuantificarlo; la cuantizacion IQ3_XXS a 3,25 bits por peso puede degradar la calidad respecto al modelo en precision completa.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la edicion "uncensored" traslada al usuario la responsabilidad sobre el contenido generado.
- Dependencia de un fork: las builds stock de NInfer rechazan este fichero; requiere NInfer-all (commit `bd95713857` o la release 2026-12-07.2, y la build compatible 2026-12-17.4).
- Caveat de cuantizacion: las matrices editadas se almacenan en Q8_0 con un 0,6 % de desviacion respecto a la fusion en precision completa; el bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen.
- El autor solicita patrocinio para costear alquileres de GPU de varios cientos de dolares al mes, lo que puede afectar a la continuidad del mantenimiento del fork.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer.all
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo uncensored de referencia: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Ultima release de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Papers referenciados en los tags: arXiv:2604.18556 y arXiv:2605.00649
