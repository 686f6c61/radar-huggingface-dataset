# Xylolabs/GLM-4.6V-Flash-Text-GGUF

## Resumen

GLM-4.6V-Flash-Text-GGUF es una cuantización en formato GGUF del modelo de lenguaje zai-org/GLM-4.6V-Flash, publicada por Xylolabs. El autor ha convertido los pesos originales a GGUF y ha generado una única variante de cuantización (IQ4_XS con importance matrix) orientada a inferencia de solo texto mediante llama.cpp. El resultado es un fichero de 5,262 GB que permite ejecutar un modelo de aproximadamente 9.400 millones de parámetros en GPU de consumo con 24 GB de VRAM a contexto completo de 128K.

La relevancia de esta ficha no reside en el modelo base (propiedad de zai-org, la organización detrás de la familia GLM), sino en el trabajo de cuantización: Xylolabs documenta de forma exhaustiva la pérdida de fidelidad frente a BF16 mediante divergencia KL y precisión top-1 sobre WikiText-2 y un conjunto held-out, lo que permite decidir con datos si IQ4_XS es aceptable para un caso de uso concreto. Es, por tanto, una ficha de despliegue más que de investigación.

El modelo base es multimodal (GLM-4.6V), pero esta conversión elimina la torre de visión y expone únicamente la generación de texto. Los idiomas declarados en la model card son inglés y coreano, y la licencia es MIT tanto en el modelo base como en la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia GLM-4.6V, base zai-org/GLM-4.6V-Flash); en esta conversión, solo ruta de texto |
| Parametros totales | 9.400.279.040 (9,4 B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 128K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | IQ4_XS con importance matrix (imat); el autor publica tablas comparativas de Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K, UD-Q6_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ3_XXS, UD-Q2_K_XL e IQ4_XS, pero solo distribuye el fichero IQ4_XS-imat |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero único `GLM-4.6V-Flash-Text-IQ4_XS-imat.gguf`, 5,262 GB) más `GLM-4.6V-Flash-Text.imatrix` (11,02 MB) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia GLM-4.6V de zai-org, descrita en el paper GLM-V (arXiv:2507.01006), que cubre GLM-4.5V y GLM-4.1V-Thinking y su entrenamiento con aprendizaje por refuerzo escalable para razonamiento multimodal. La model card de esta conversión no aporta detalles sobre la arquitectura interna del transformer (número de capas, dimensión oculta, mecanismo de atención), el volumen de tokens de entrenamiento ni la composición del dataset; esos datos deben consultarse en la model card original de zai-org/GLM-4.6V-Flash.

La aportación técnica de esta ficha es el proceso de cuantización. Xylolabs ha generado una importance matrix propia (11,02 MB) y la ha aplicado sobre IQ4_XS, una cuantización de 4 bits con mezcla de tipos. La model card compara el resultado con cuantizaciones de Unsloth y de llama.cpp sobre el mismo modelo, midiendo divergencia KL y precisión top-1 frente a BF16 en WikiText-2 y en un conjunto held-out. La conversión elimina la capacidad de visión del modelo original: es explícitamente text-only.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Razonamiento de un solo turno y multi-turno dentro de la ventana de 128K tokens.
- Ejecución mediante llama.cpp con soporte de plantillas Jinja (`--jinja`), lo que habilita el formateo de chat del modelo base.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), pensada para servir el modelo detrás de una API compatible con OpenAI.
- Capacidad de visión: no disponible en esta conversión (el autor la ha eliminado deliberadamente).
- Soporte de tool calling / function calling: no documentado en la model card de esta conversión.
- Modo thinking explícito: no documentado en esta conversión.

## Casos de uso

- Despliegue local en estación de trabajo con RTX 4090 o RTX 3090: el fichero IQ4_XS-imat ocupa 5,3 GB y la model card indica que cabe con contexto de 128K en 24 GB de VRAM, lo que permite usar el modelo como asistente de código o de redacción sin conexión.
- Servicio de chat de bajo coste en una sola GPU: con una H100 o una RTX 6000 Ada se puede servir el modelo con la ventana completa de 128K y atender conversaciones largas sin truncar el historial.
- Procesamiento de documentos extensos en inglés o coreano: la ventana de 128K permite resumir contratos, informes o hilos de correo completos en una sola pasada, siempre que el contenido esté en uno de los dos idiomas soportados.
- Inferencia en Apple Silicon: la model card valida Mac Studio M5 Max y M5 Ultra con memoria unificada de 128 a 512 GB, útil para prototipado y demos en portátil o sobremesa sin GPU dedicada.
- Evaluación de cuantizaciones: las tablas de KL y top-1 permiten comparar IQ4_XS-imat con Q4_K_M o Q5_K_M antes de fijar un formato para producción, algo poco habitual en repositorios GGUF de terceros.
- Integración en pipelines de CI/CD como generador de texto auxiliar: al ser un GGUF de llama.cpp con licencia MIT, se puede empaquetar en contenedores ligeros y ejecutar en runners con GPU para tareas de generación de changelogs, resúmenes de issues o clasificación de texto.
- Base para fine-tuning ligero o LoRA sobre el modelo cuantizado: no recomendado directamente sobre GGUF, pero el modelo base en safetensors (zai-org/GLM-4.6V-Flash) sirve como punto de partida si se necesita adaptar el dominio.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K). Lo que sí publica es la fidelidad de la cuantización frente a BF16, medida como divergencia KL y precisión top-1:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 (Unsloth / llama.cpp) | 10,000 GB | 0,000656 | 98,676% | 0,002286 | 98,402% |
| UD-Q6_K_XL (Unsloth) | 8,886 GB | 0,001228 | 98,368% | 0,003733 | 97,833% |
| Q6_K (Unsloth) | 8,267 GB | 0,001939 | 97,652% | 0,009151 | 97,069% |
| Q5_K_M (Unsloth) | 7,051 GB | 0,005044 | 96,368% | 0,026171 | 95,137% |
| Q4_K_M (Unsloth) | 6,167 GB | 0,015350 | 94,279% | 0,041618 | 92,873% |
| IQ4_XS (Unsloth) | 5,282 GB | 0,023587 | 93,039% | 0,058819 | 91,392% |
| **IQ4_XS-imat (esta ficha)** | **5,262 GB** | **0,023699** | **92,951%** | **0,072904** | **90,843%** |
| Q3_K_M (Unsloth) | 4,975 GB | 0,053432 | 89,324% | 0,089136 | 87,725% |
| Q2_K (Unsloth) | 4,006 GB | 0,178891 | 80,941% | 0,256926 | 78,069% |

Lectura: IQ4_XS-imat queda prácticamente empatado con IQ4_XS de Unsloth en WikiText-2 (0,023699 frente a 0,023587 de KL) pero pierde algo más en el conjunto held-out (0,072904 frente a 0,058819), lo que sugiere un ligero sobreajuste de la importance matrix al corpus de calibración. Aun así, supera con claridad a Q3_K_M en ambos conjuntos y se queda a medio camino entre Q4_K_M y Q3_K_M en tamaño.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,3 GB de pesos en IQ4_XS-imat; con caché KV para 128K de contexto, la model card asume que cabe en 24 GB de VRAM.
- GPU recomendadas según la model card: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 con 24 GB a contexto completo de 128K según el autor; en GPUs de 16 GB probablemente requiera reducir el contexto, aunque la model card no lo confirma.
- Memoria unificada: validado en DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 y 512 GB).
- Opciones de despliegue: llama.cpp (build concreto enlazado en la model card, commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), `llama-cli` con `--jinja`; la etiqueta `endpoints_compatible` sugiere compatibilidad con servidores de endpoints, pero no se detalla cuáles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---:|---|---|---|
| GLM-4.6V-Flash-Text (esta ficha, IQ4_XS-imat) | 9,4 B | 128K | GGUF, 5,262 GB | MIT | Solo texto; fidelidad medida frente a BF16 |
| GLM-4.6V-Flash (base, zai-org) | 9,4 B | no disponible en esta ficha | safetensors (BF16) | MIT | Multimodal; referencia de calidad |
| IQ4_XS de Unsloth sobre el mismo base | 9,4 B | 128K | GGUF, 5,282 GB | MIT | KL held-out 0,058819, algo mejor que la versión imat |
| Q4_K_M de Unsloth sobre el mismo base | 9,4 B | 128K | GGUF, 6,167 GB | MIT | Mayor tamaño, mejor top-1 (94,279% en WikiText-2) |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros autores (Llama, Qwen, Mistral) de tamaño similar; la comparación se limita a variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias

- Solo texto: la torre de visión del GLM-4.6V original se ha eliminado; no se pueden procesar imágenes.
- Idiomas limitados: la model card declara únicamente inglés y coreano; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Fidelidad de cuantización: IQ4_XS-imat pierde aproximadamente 1,7 puntos de top-1 en WikiText-2 y 1,6 en held-out frente a Q8_0; para tareas sensibles a la precisión (matemáticas, código) conviene subir a Q5_K_M o Q6_K.
- Riesgo de alucinación: no cuantificado en la model card; es una limitación heredada del modelo base y no se mitiga con la cuantización.
- Sesgos: no documentados en esta conversión; deben consultarse en la model card original de zai-org.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar los términos del modelo base y del paper GLM-V por si imponen condiciones adicionales sobre los datos de entrenamiento.
- La model card no documenta soporte de tool calling, modo thinking ni plantilla de chat concreta más allá de `--jinja`; verificar el comportamiento del template antes de usarlo en producción.
- El repositorio solo distribuye un fichero (IQ4_XS-imat) pese a listar muchas otras cuantizaciones en las tablas; no están disponibles para descarga en este repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Paper GLM-V (arXiv:2507.01006): https://arxiv.org/abs/2507.01006
- Build de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia MIT del repo: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF/blob/main/LICENSE
