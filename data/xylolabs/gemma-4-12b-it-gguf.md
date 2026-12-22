# Xylolabs/gemma-4-12B-it-GGUF

## Resumen

`Xylolabs/gemma-4-12B-it-GGUF` es una colección de cuantizaciones GGUF del modelo `google/gemma-4-12B-it`, un transformer multimodal denso de 11.907.350.576 parámetros (unos 11,9 B) desarrollado por Google DeepMind dentro de la familia Gemma 4. El paquete lo publica Xylolabs y está pensado para ejecutar el modelo en llama.cpp sobre CUDA, Metal o CPU, con el codificador de visión distribuido como archivos `mmproj` separados.

La relevancia práctica de esta ficha está en el abanico de cuantizaciones: desde Q8_0 (12,655 GB) hasta IQ1_S (2,984 GB), con métricas de divergencia KL medidas frente a BF16 en NVIDIA H200. Eso permite elegir un equilibrio concreto entre memoria y fidelidad, algo crítico para despliegues locales en GPU de consumo.

El modelo base es multimodal (texto, imagen y audio en las variantes E2B, E4B y 12B), con ventana de contexto de hasta 256K tokens y soporte de más de 140 idiomas según la model card de Google, aunque la model card de esta cuantización declara únicamente inglés y coreano. La licencia publicada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (familia Gemma 4); la model card del cuantizador no detalla la arquitectura interna |
| Parametros totales | 11.907.350.576 (11,9 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256K tokens segun la model card de Google; el ejemplo de ejecucion usa `-c 16384` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M-imat, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | La model card del cuantizador declara `en` y `ko`; la model card de Google afirma soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); codificador de vision en `mmproj` GGUF (Q8_0 y BF16) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y Mixture-of-Experts según el tamaño. La variante 12B es densa y multimodal "unificada": la model card de Google indica que integra comprensión de texto, audio, imagen y vídeo sin codificadores externos separados, lo que reduce el tamaño de despliegue. En esta cuantización concreta, sin embargo, el codificador de visión se entrega como archivos `mmproj` aparte, de modo que el flujo en llama.cpp requiere cargarlos explícitamente con `--mmproj`.

No hay información disponible en el material proporcionado sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card de Xylolabs documenta el proceso de cuantización: reconstrucciones sucesivas de varios archivos (Q4_K_M, IQ4_NL, rango IQ3_XXS..IQ1_S, Q2_K e IQ2_XXS) con matrices de importancia (`imatrix`) específicas, incluida `gemma-4-12B-it-long.imatrix.gguf` para las cuantizaciones más agresivas. Las métricas se midieron con llama.cpp `e4b620af` sobre H200 con `-ngl 99`, comparando contra BF16 en chat con plantilla de Gemma, WikiText-2 y texto coreano y código fuera de muestra.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Gemma (`--jinja`).
- Razonamiento y preguntas directas, con modo de pensamiento: la model card reporta 33 preguntas directas y 7 de tipo thinking en su batería de comprobación.
- Comprensión de imagen mediante los archivos `mmproj` (Q8_0 o BF16) cargados con `--mmproj`.
- Capacidades de audio y vídeo declaradas en la model card de Google para las variantes E2B, E4B y 12B, aunque el flujo documentado aquí solo cubre imagen.
- Multilingüismo: la model card de Google declara más de 140 idiomas; esta cuantización valida explícitamente inglés y coreano.
- Generación de código, incluida en la evaluación de held-out (texto de código fuera de muestra).
- Inferencia en llama.cpp sobre CUDA, Metal o CPU, con soporte para endpoints compatibles (`endpoints_compatible` en los tags del Hub).
- No se documenta en el material disponible soporte explícito de tool calling ni de flujos de agentes multi-paso.

## Casos de uso

- Asistente conversacional local en portátil o estación de trabajo: con Q4_K_M (7,119 GB) el modelo cabe en una GPU de consumo de 8 GB o en RAM del sistema, y la plantilla de chat de Gemma se aplica con `--jinja`.
- Análisis de imágenes en local: cargando `mmproj-gemma-4-12B-it-Q8_0.gguf` junto al GGUF principal se obtiene descripción y razonamiento sobre imágenes sin depender de APIs externas.
- Procesamiento de documentos largos: la ventana de hasta 256K tokens del modelo base permite resumir o consultar contratos, informes o bases de código extensas, ajustando `-c` al presupuesto de memoria disponible.
- Generación y revisión de código en entornos con GPU limitada: las cuantizaciones Q4_K_M e IQ4_NL mantienen una divergencia KL de 0,3547 y 0,5186 en chat respectivamente, suficiente para autocompletado y revisión asistida.
- Atención al cliente multilingüe en inglés y coreano: la model card valida explícitamente texto coreano fuera de muestra, lo que respalda despliegues en esos dos idiomas.
- Despliegue en servidores sin GPU: las variantes IQ3_M (5,734 GB) e IQ2_M (4,213 GB) permiten ejecución en CPU con llama.cpp cuando no hay acelerador disponible, a costa de mayor divergencia KL.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y recuentos de respuestas correctas por archivo, útil para decidir qué cuantización usar en un pipeline concreto.

## Benchmarks y rendimiento

Métricas de fidelidad frente a BF16 medidas por el autor en NVIDIA H200 con llama.cpp `e4b620af` (`-ngl 99`). "Answers" indica aciertos sobre 33 preguntas directas y 7 de tipo thinking; BF16 responde correctamente las 40.

| Cuantizacion | Tamano | Chat KL | WikiText-2 KL | Held-out KL | Answers |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 12,655 GB | 0,1327 | 0,2152 | 0,1904 | 33/33 + 7/7 |
| Q6_K | 9,786 GB | 0,1582 | 0,3155 | 0,2854 | 33/33 + 7/7 |
| Q5_K_M | 8,414 GB | 0,2784 | 0,4188 | 0,3702 | 33/33 + 7/7 |
| Q4_K_M | 7,119 GB | 0,3547 | 0,6139 | 0,5629 | 33/33 + 7/7 |
| Q4_K_S | 6,765 GB | 0,4968 | 0,8558 | 0,7699 | 33/33 + 7/7 |
| IQ4_NL | 6,716 GB | 0,5186 | 0,8657 | 0,7350 | 33/33 + 7/7 |
| IQ4_XS | 6,376 GB | 0,5461 | 0,8422 | 0,7762 | 33/33 + 7/7 |
| Q3_K_M-imat | 6,023 GB | 0,7043 | 1,2661 | 1,0716 | 33/33 + 7/7 |
| IQ3_M | 5,734 GB | 0,8871 | 1,5843 | 1,4648 | 33/33 + 7/7 |
| IQ3_S | 5,528 GB | 1,0483 | 1,9239 | 1,7912 | 33/33 + 7/7 |
| Q2_K | 4,643 GB | 1,2340 | 2,1606 | 1,8942 | 32/33 + 7/7 |
| IQ3_XXS | 4,640 GB | 1,1844 | 2,0811 | 1,7689 | 31/33 + 7/7 |
| IQ2_M | 4,213 GB | 1,3922 | 2,2765 | 2,2625 | 31/33 + 7/7 |
| IQ2_S | 4,080 GB | 1,8991 | 3,0332 | 2,9511 | 28/33 + 5/7 |
| IQ2_XS | 3,888 GB | 2,1708 | 3,5969 | 3,6953 | 13/33 + 6/7 |
| IQ2_XXS | 3,568 GB | 2,7145 | 4,5403 | 4,4319 | 13/33 + 2/7 |
| IQ1_M | 3,203 GB | 7,4768 | 8,1787 | 10,7785 | 0/33 + 0/7 |
| IQ1_S | 2,984 GB | 12,8560 | 11,8401 | 14,7852 | 0/33 + 0/7 |

Las cuantizaciones marcadas en la model card como inferiores a 4,5 bpw están orientadas a entornos con memoria muy limitada; las de 2 bits (IQ2_XS en adelante) degradan notablemente el recuento de respuestas correctas, e IQ1_M e IQ1_S no aciertan ninguna. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3 GB (IQ1_S) y 12,7 GB (Q8_0) solo para pesos; hay que sumar la caché KV, que crece con `-c`.
- GPU recomendadas: el autor midió en NVIDIA H200; para uso práctico, Q4_K_M (7,119 GB) encaja en RTX 4070/4080/4090 de 12-24 GB, y Q8_0 requiere 16 GB o más.
- GPU de consumo: sí cabe en tarjetas de 8 GB con Q4_K_M o inferiores, y en 12 GB con Q6_K o Q8_0 ajustando contexto.
- Despliegue: llama.cpp mediante `llama-server -m gemma-4-12B-it-Q4_K_M.gguf --jinja -ngl 99 -c 16384`; para imagen, añadir `--mmproj mmproj-gemma-4-12B-it-Q8_0.gguf` o la versión BF16. Compatible con CUDA, Metal y CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-GGUF | 11,9 B | Hasta 256K (modelo base) | GGUF | Apache 2.0 | 18 cuantizaciones con KL medido; visión vía `mmproj` |
| google/gemma-4-12B-it | 11,9 B | Hasta 256K | Pesos originales (no especificado) | Apache 2.0 | Modelo base multimodal, referencia BF16 |
| Otras cuantizaciones GGUF de Gemma 4 12B | 11,9 B | Hasta 256K | GGUF | Apache 2.0 | No disponibles en la información proporcionada |

No se dispone de datos de rendimiento de modelos competidores de otros autores en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo base.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bpw degradan la calidad de forma medible: IQ2_XS cae a 13/33 respuestas directas correctas e IQ1_M e IQ1_S a 0/40. No son aptas para tareas que requieran fiabilidad.
- La model card del cuantizador solo declara inglés y coreano, aunque el modelo base afirma más de 140 idiomas; conviene validar el idioma objetivo antes de producción.
- Riesgo de alucinación no cuantificado en el material disponible; las métricas KL miden divergencia respecto a BF16, no veracidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el archivo `NOTICE` y `LICENSE` del repositorio.
- El codificador de visión no está incluido en el GGUF principal: sin cargar el `mmproj` correspondiente no hay capacidades de imagen.
- El tamaño total del repositorio es de 106,7 GB, por lo que descargar la colección completa exige espacio considerable; conviene bajar solo la cuantización necesaria.
- El ejemplo de ejecución usa `-c 16384`; aprovechar los 256K tokens del modelo base requiere memoria adicional para la caché KV no cuantificada por defecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
