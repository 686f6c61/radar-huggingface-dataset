# omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje conversacional de arquitectura mixture-of-experts (MoE) desarrollado por OpenBMB, con 15.002.556.640 parámetros totales y 2,5 mil millones de parámetros activos por token. Este repositorio, publicado por omko-ai, no contiene el modelo original en BF16 sino una colección de cuantizaciones GGUF optimizadas para su uso con llama.cpp, en variantes de 2, 3 y 4 bits (IQ2_S, IQ3_XS e IQ4_XS) que van de 5,3 a 8,6 GB.

El problema que resuelve este repositorio es doble: por un lado, permite ejecutar un modelo MoE de 15B en hardware de consumo, y por otro, ofrece builds cuantizados con una fidelidad numérica medida frente al modelo original (porcentaje de "same top token" y divergencia KL media sobre 1.163.438 tokens). Según los datos del autor, Omko IQ4_XS alcanza un 94,3 % de coincidencia en el siguiente token y un KLD medio de 0,027, frente al 93,4 % y 0,036 de bartowski IQ4_XS del mismo tamaño.

La relevancia actual reside en que las cuantizaciones están preparadas para servir una API compatible con OpenAI a través de llama-server, con 32.768 tokens de contexto por defecto, y el modelo base admite hasta 524.288 tokens de contexto. El repositorio acumula 5.043 descargas y 2 likes desde su creación el 14 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer; modelo base MiniCPM5-15B-A2.5B |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2,5 B por token |
| Longitud de contexto | Modelo base: hasta 524.288 tokens; configuracion recomendada en el README: 32.768 tokens |
| Tipos de cuantizacion | GGUF IQ2_S (5,3 GB), IQ3_XS (7,0 GB), IQ4_XS (8,6 GB) |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | OOML (campo `license_name` de la model card; `license: other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |
| Runtime requerido | llama.cpp build b12969 o superior |
| Entrada | Solo texto |
| Soporte de vision | No (builds sin vision segun el README) |
| Soporte MTP | No (builds sin MTP segun el README) |
| Tamaño del repositorio | 20,9 GB |
| Pipeline | text-generation |
| Plataforma verificada | Linux con CUDA |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un MoE de 15B parámetros con 2,5B activos por token, orientado a generación de texto conversacional. Los detalles concretos de arquitectura interna (número de expertos, capas, mecanismo de atención) no están disponibles en la información proporcionada; la model card solo indica la naturaleza MoE y el tamaño.

Las cuantizaciones de omko-ai se han generado con una receta denominada "Omko Fit v1". La evaluación compara cada build con el modelo original BF16 sobre 1.163.438 tokens: las propias respuestas del modelo original a 600 prompts de datasets públicos de chat, código, uso de herramientas, matemáticas y multilingüismo, sin que esos prompts se usaran para construir los builds. Las métricas son el porcentaje de "same top token" (frecuencia con la que el build elige el mismo siguiente token que el original) y el KLD medio sobre los 1.024 tokens más probables del original. Todos los builds comparados se ejecutaron con el mismo binario de llama.cpp y los mismos ajustes. No se dispone de información sobre dataset de entrenamiento del modelo base, uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline text-generation, tag conversational).
- Razonamiento, matemáticas, código y uso de herramientas citados implícitamente como dominios de los 600 prompts de evaluación.
- Capacidades multilingües: los prompts de evaluación incluyen datos multilingües, aunque la lista concreta de idiomas no está disponible.
- Compatible con API OpenAI (`/v1`) mediante llama-server, lo que permite integración con agentes y aplicaciones existentes.
- Contexto configurable; el modelo base admite hasta 524.288 tokens.
- Sin soporte de visión ni MTP en estos builds.
- Parámetros de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --min-p 0`.

## Casos de uso

- Asistente conversacional local: el modelo se sirve con llama-server y responde en un endpoint compatible con OpenAI en `http://localhost:8080/v1`, con 32.768 tokens de contexto por defecto, suficiente para conversaciones multi-turno largas en un portátil con GPU dedicada.
- Chat sobre documentos extensos: con hasta 524.288 tokens de contexto en el modelo base (aunque limitado en la práctica por la VRAM disponible), puede emplearse para resumir o razonar sobre informes, expedientes o bases de código completas.
- Agentes basados en tool calling: los prompts de evaluación incluyen uso de herramientas, lo que respalda su uso en agentes que invocan funciones mediante la API compatible con OpenAI.
- Asistencia de programación en local: al cuantizar a IQ4_XS (8,6 GB) se obtiene fidelidad cercana al BF16 (94,3 % same top token, KLD 0,027) y puede usarse para autocompletado, revisión y generación de código sin enviar datos a la nube.
- Resolución de problemas matemáticos y razonamiento paso a paso: el modelo base se evaluó con prompts matemáticos y de razonamiento; las variantes de mayor bit depth conservan mejor la calidad del original.
- Despliegue en hardware con poca VRAM: la variante IQ2_S (5,3 GB) permite ejecutar un MoE de 15B en GPUs de 8 GB o incluso en CPU, a costa de un 89,6 % de same top token y un KLD de 0,096.
- Filtrado y clasificación de texto en lote: al ser solo texto y ejecutarse en llama.cpp, puede integrarse en pipelines de procesamiento de documentos para etiquetado o extracción de información mediante prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye una comparativa de fidelidad de cuantización frente al modelo original BF16 y frente a build de otros autores sobre 1.163.438 tokens:

| Tamaño aprox. | Build | Same top token | Mean KLD |
|---|---|---|---|
| ~5,3 GB | Omko IQ2_S | 89,6 % | 0,096 |
| ~5,3 GB | bartowski IQ2_S | 84,3 % | 0,205 |
| ~5,3 GB | maternion IQ2_S-2.84bpw | 83,8 % | 0,217 |
| ~5,3 GB | mudler APEX-I-Nano | 76,7 % | 0,430 |
| ~7,0 GB | Omko IQ3_XS | 92,2 % | 0,054 |
| ~7,0 GB | bartowski Q3_K_S | 91,1 % | 0,063 |
| ~7,0 GB | bartowski IQ3_XS | 88,2 % | 0,141 |
| ~7,0 GB | maternion IQ3_S-3.75bpw | 90,1 % | 0,080 |
| ~7,0 GB | mudler APEX-I-Compact | 88,5 % | 0,106 |
| ~8,6 GB | Omko IQ4_XS | 94,3 % | 0,027 |
| ~8,6 GB | bartowski IQ4_XS | 93,4 % | 0,036 |
| ~8,6 GB | maternion IQ4_XS-4.60bpw | 94,3 % | 0,026 |

La métrica KLD depende del texto de evaluación, por lo que el autor recomienda comparar builds dentro de la misma columna y no con números medidos sobre otros textos.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos ~5,3 GB para IQ2_S, ~7,0 GB para IQ3_XS y ~8,6 GB para IQ4_XS, más la memoria extra para el contexto KV (con 32.768 tokens la huella total es notablemente mayor).
- GPUs recomendadas: se ha verificado en Linux con CUDA; el README propone binarios ubuntu-vulkan-x64 y win-vulkan-x64 para GPUs Intel o AMD, por lo que funciona en tarjetas NVIDIA, AMD e Intel.
- Cabe en GPUs de consumo: sí, las tres variantes caben en GPUs de gaming modernas (por ejemplo, la gama de 8 GB con la variante IQ2_S; la de 12-16 GB con IQ3_XS o IQ4_XS), aunque el contexto largo reducirá la capacidad de encaje.
- Opciones de despliegue: llama-server de llama.cpp (build b12969 o superior), con API compatible OpenAI; Ollama 0.40.22 (mencionado al final del README, aunque el texto está truncado); cualquier runtime de llama.cpp soportado por el sistema.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF (este repo) | 15B totales / 2,5B activos | Hasta 524.288 tokens en base; 32.768 en config. recomendada | OOML | Hugging Face, llama.cpp | Cuantizaciones IQ2_S, IQ3_XS, IQ4_XS con mejor same top token y KLD que los builds comparados |
| openbmb/MiniCPM5-15B-A2.5B (modelo base) | 15B totales / 2,5B activos | Hasta 524.288 tokens | No disponible en la información | Hugging Face | Pesos originales BF16; fuente de referencia para la evaluación de fidelidad |
| bartowski IQ2_S / Q3_K_S / IQ4_XS (mismo modelo base) | 15B totales / 2,5B activos | Igual que el base | OOML | Hugging Face | Builds GGUF alternativos; en 4 bits, KLD 0,036 frente a 0,027 de Omko |
| maternion IQ2_S-2.84bpw / IQ3_S-3.75bpw / IQ4_XS-4.60bpw | 15B totales / 2,5B activos | Igual que el base | OOML | Hugging Face | En IQ4_XS obtiene un KLD de 0,026, ligeramente mejor que Omko (0,027) |
| mudler APEX-I-Nano / APEX-I-Compact | 15B totales / 2,5B activos | Igual que el base | OOML | Hugging Face | Builds de menor fidelidad (same top token 76,7 % y 88,5 %) |

No se dispone de comparativa con modelos de otros autores o arquitecturas distintas en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: no hay soporte de visión ni de MTP en estos builds, por lo que no se debe esperar análisis de imágenes.
- Sesgos conocidos: no disponibles en la información proporcionada; el modelo base no documenta análisis de sesgos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos específicos de evaluación anti-alucinación.
- Limitaciones de contexto e idioma: aunque el modelo base admite 524.288 tokens, en la práctica el contexto está limitado por la VRAM; la lista de idiomas no está documentada.
- Restricciones de licencia: la licencia OOML (campo `license_name`, con `license: other` en el Hub) requiere revisar el archivo LICENSE del repositorio antes de uso comercial; no se detallan sus términos en la información disponible.
- Fidelidad de cuantización: las variantes de 2 y 3 bits degradan la calidad frente al BF16; para producción sensible a calidad se recomienda IQ4_XS o el modelo original.
- La comparativa de fidelidad se midió sobre un conjunto específico de 1.163.438 tokens; los valores absolutos de KLD no son comparables con mediciones sobre otros textos.
- Plataforma verificada: el autor indica soporte en Linux con CUDA; otras combinaciones dependen de los binarios oficiales de llama.cpp.
- Build de llama.cpp mínimo: b12969 o superior; versiones anteriores pueden no cargar correctamente el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Página de releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF/blob/main/LICENSE
