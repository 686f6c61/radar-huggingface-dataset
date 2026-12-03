# Xylolabs/Raon-1-nano-GGUF

## Resumen

Raon-1-nano GGUF es la distribución cuantizada en formato GGUF del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs. Se trata de una conversión de pesos orientada a inferencia local y despliegue ligero mediante llama.cpp, con un total de 3.130.811.440 parámetros (aproximadamente 3,13 mil millones). El paquete incluye ocho niveles de cuantización (desde Q8_0 hasta Q2_K) más una importance matrix (imatrix) empleada para generar los niveles de cuantización con menor pérdida de precisión.

El modelo base es un modelo conversacional y de generación de texto con soporte declarado de coreano e inglés, licencia Apache 2.0 y una ventana de contexto que, según la tabla de hardware de la model card, alcanza los 256K tokens con caché KV en f16. La relevancia de esta ficha radica en que permite ejecutar un modelo de 3B con contexto muy largo en GPUs de consumo, algo poco habitual en esta franja de tamaño, y en que la model card publica métricas de fidelidad de cuantización (KL y top-1 frente a BF16) por cada fichero, lo que facilita la elección del quant según el compromiso precisión/memoria.

Un detalle crítico: estos GGUF no funcionan con llama.cpp upstream. Requieren el fork de KRAFTON (rama `raon-1-nano`, commit `b6626358828007d0140d42399705b73bb7a6444b` o posterior) compilado con CUDA, ya que la build solo-CPU aborta con una aserción al cargar los ficheros. Además, los quants se han generado sin el bloque MTP (multi-token prediction) del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base KRAFTON/Raon-1-nano; los GGUF omiten el bloque MTP) |
| Parámetros totales | 3.130.811.440 (3,13B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (según tabla de hardware de la model card, con caché KV en f16); el ejemplo de ejecución usa `-c 32768` |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye fichero `.imatrix` |

Tamaños de fichero por quant:

| Fichero | Tamaño |
|---|---:|
| Raon-1-nano-Q8_0.gguf | 3,39 GB |
| Raon-1-nano-Q6_K.gguf | 2,65 GB |
| Raon-1-nano-Q5_K_M.gguf | 2,36 GB |
| Raon-1-nano-Q4_K_M.gguf | 2,08 GB |
| Raon-1-nano-Q4_K_S.gguf | 2,06 GB |
| Raon-1-nano-IQ4_XS.gguf | 1,88 GB |
| Raon-1-nano-Q3_K_M.gguf | 1,69 GB |
| Raon-1-nano-Q2_K.gguf | 1,58 GB |
| Raon-1-nano.imatrix | 5,49 MB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base KRAFTON/Raon-1-nano: no se especifica si es un transformer denso, un híbrido o si incorpora capas de atención lineal, ni se documentan el número de tokens de entrenamiento, la composición del dataset o las etapas de alineación (RLHF/DPO). Lo único que se deduce de la model card es la existencia de un bloque MTP (multi-token prediction) en el modelo original, que ha sido eliminado en esta conversión a GGUF, y un contexto declarado de 256K tokens.

En lo que respecta a esta publicación, el trabajo técnico consiste en la conversión de pesos a GGUF y la cuantización con importance matrix (`Raon-1-nano.imatrix`, añadida el 2026-11-29), que guía la asignación de bits por tensor para reducir el error en los niveles bajos. La model card reporta métricas de fidelidad frente a BF16 en tres conjuntos (WikiText-2, Chat y held-out), lo que permite comparar cada quant con el equivalente publicado por KRAFTON. En varios niveles el resultado de Xylolabs mejora al de KRAFTON: por ejemplo, en Q4_K_M el KL de WikiText-2 es 0,021528 frente a 0,028225, y en Q6_K el KL es 0,004322 frente a 0,004891.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado `text-generation` y etiqueta `conversational`.
- Soporte de plantilla de chat vía `--jinja` en llama-server, lo que habilita el formato de conversación del modelo base.
- Contexto largo: la model card documenta 256K tokens con caché KV en f16 en todos los perfiles de hardware listados.
- Multilingüe limitado a coreano e inglés según los metadatos del modelo.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que sugiere integración con despliegues tipo API compatible con OpenAI a través de llama-server.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking explícito.

## Casos de uso

- Asistente conversacional en coreano e inglés: el modelo está etiquetado como conversacional y soporta plantilla de chat vía `--jinja`, por lo que puede desplegarse como servicio de atención al usuario en ambos idiomas con llama-server exponiendo una API compatible.
- Procesamiento de documentos largos en local: con 256K tokens de contexto y un fichero de 3,4 GB (Q8_0), es viable resumir o extraer información de contratos, informes o expedientes completos en una estación de trabajo con una RTX 4090.
- Despliegue en hardware de consumo: el quant Q4_K_M (2,08 GB) mantiene un 91,47% de top-1 frente a BF16 en WikiText-2, suficiente para prototipos y aplicaciones internas en GPUs de 8-12 GB junto con la caché KV.
- Generación de texto en entornos con memoria unificada: la model card valida Mac Studio M5 Max/Ultra y DGX Spark con Q8_0 y contexto completo, lo que permite usar el modelo en equipos Apple Silicon sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas por fichero permiten seleccionar el quant adecuado para un pipeline de evaluación o para estudiar el impacto de la cuantización en un modelo de 3B.
- Filtrado y clasificación de texto a gran escala: al ser un modelo pequeño con licencia Apache 2.0, puede ejecutarse en paralelo sobre varias instancias para tareas de etiquetado, moderación o extracción de entidades en coreano e inglés.
- Base para ajuste fino o destilación: los pesos en GGUF no son el formato ideal para entrenamiento, pero el modelo base KRAFTON/Raon-1-nano (Apache 2.0) sí puede servir como punto de partida para fine-tuning y posterior cuantización con esta misma receta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de cuantización frente a BF16:

| Quant | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,39 GB | 0,001190 | 97,98% | 0,001486 | 98,29% | 0,001247 | 97,53% |
| KRAFTON Q8_0 | 3,39 GB | 0,001187 | 98,08% | 0,001546 | 98,14% | 0,001246 | 97,39% |
| Q6_K | 2,65 GB | 0,004322 | 95,72% | 0,005693 | 96,55% | 0,004300 | 95,41% |
| KRAFTON Q6_K | 2,65 GB | 0,004891 | 95,50% | 0,006117 | 96,28% | 0,004853 | 95,35% |
| Q5_K_M | 2,36 GB | 0,008291 | 94,22% | 0,011795 | 94,72% | 0,007685 | 94,08% |
| Q4_K_M | 2,08 GB | 0,021528 | 91,47% | 0,030931 | 92,49% | 0,018727 | 91,61% |
| KRAFTON Q4_K_M | 2,08 GB | 0,028225 | 90,67% | 0,040656 | 90,47% | 0,026767 | 89,77% |
| Q4_K_S | 2,06 GB | 0,025219 | 90,99% | 0,034254 | 91,86% | 0,021622 | 91,47% |
| IQ4_XS | 1,88 GB | 0,034674 | 89,72% | 0,046046 | 90,35% | 0,030148 | 89,59% |
| Q3_K_M | 1,69 GB | 0,083391 | 84,37% | 0,112255 | 85,00% | 0,075470 | 84,18% |
| Q2_K | 1,58 GB | 0,281645 | 73,55% | 0,348756 | 73,55% | 0,259067 | 72,45% |

Lectura de los datos: Q8_0 y Q6_K son prácticamente indistinguibles de BF16 (top-1 superior al 95%). Q4_K_M supone un compromiso razonable (top-1 en torno al 91-92%), mientras que Q3_K_M y especialmente Q2_K degradan de forma severa la fidelidad (top-1 del 84% y del 73% respectivamente) y no deberían usarse en producción.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa entre 1,58 GB (Q2_K) y 3,39 GB (Q8_0). A ello hay que sumar la caché KV, que con contexto completo de 256K en f16 es el factor dominante; la model card asigna 256K de contexto a todos los perfiles listados, desde 24 GB hasta 288 GB.
- GPU recomendadas según la model card: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 GB y 512 GB) validados con Q8_0 y 256K de contexto.
- GPU de consumo: sí cabe en GPUs consumer. Con Q4_K_M (2,08 GB) o IQ4_XS (1,88 GB) el modelo entra en tarjetas de 8-12 GB si se reduce el contexto; para contexto completo se recomienda Q8_0 en 24 GB o más.
- Opciones de despliegue: exclusivamente llama.cpp mediante el fork de KRAFTON (rama `raon-1-nano`, commit `b6626358828007d0140d42399705b73bb7a6444b` o posterior), compilado con `-DGGML_CUDA=ON`. La build solo-CPU falla con una aserción al cargar los ficheros. El binario recomendado es `llama-server` con `--jinja -ngl 99`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas del modelo base, por lo que la comparación se limita a parámetros, contexto, licencia y formato. Los equivalentes directos son las cuantizaciones oficiales de KRAFTON del mismo modelo, cuyas métricas de fidelidad sí aparecen en la model card y se recogen en la tabla de benchmarks.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Raon-1-nano-GGUF | 3,13B | 256K | Apache 2.0 | GGUF (llama.cpp fork KRAFTON) | Quantización con imatrix; sin bloque MTP |
| KRAFTON/Raon-1-nano (quants oficiales) | 3,13B | 256K | Apache 2.0 | GGUF | Referencia de comparación en KL y top-1 |
| KRAFTON/Raon-1-nano (BF16) | 3,13B | 256K | Apache 2.0 | safetensors | Modelo original con bloque MTP |

No se han identificado en la información disponible otros modelos de 3B comparables con contexto de 256K y licencia Apache 2.0.

## Limitaciones y advertencias

- Dependencia de un fork: los ficheros no cargan en llama.cpp upstream ni en la build solo-CPU de KRAFTON; es obligatorio compilar la rama `raon-1-nano` con CUDA en el commit indicado o posterior. Esto complica el despliegue en entornos gestionados y en contenedores estándar.
- Bloque MTP eliminado: los quants se han generado sin el bloque de multi-token prediction del modelo original, por lo que cualquier capacidad asociada a él (por ejemplo, decodificación especulativa nativa) no está disponible en estos ficheros.
- Idiomas limitados: solo coreano e inglés según los metadatos; no hay soporte declarado de castellano, lo que desaconseja su uso en aplicaciones en español sin evaluación previa.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de sesgos; al ser un modelo de 3B, la fiabilidad en razonamiento complejo y matemáticas es previsiblemente limitada, aunque no se aportan datos que lo cuantifiquen.
- Degradación severa en cuantizaciones bajas: Q3_K_M y Q2_K pierden más del 15% y el 26% de top-1 respectivamente frente a BF16; no son aptos para producción.
- Consumo de memoria por contexto: aunque los pesos son pequeños, la caché KV a 256K en f16 es el factor limitante; en GPUs de 24 GB o menos habrá que reducir el contexto o usar cuantización de caché no documentada en la model card.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y verificar las condiciones del modelo base KRAFTON/Raon-1-nano.
- Fecha de creación futura en los metadatos (2026-11-26): conviene verificar la vigencia y el estado de mantenimiento del repositorio antes de adoptarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp requerido: https://github.com/krafton-ai/llama.cpp (rama `raon-1-nano`)
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfica de KL medio por tamaño: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de top-1 por tamaño: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF/resolve/main/accuracy-top1-dark.png
