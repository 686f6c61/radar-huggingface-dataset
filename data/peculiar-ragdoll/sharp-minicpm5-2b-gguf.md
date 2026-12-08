# peculiar-ragdoll/Sharp-MiniCPM5-2B-GGUF

## Resumen

Sharp-MiniCPM5-2B-GGUF es una familia de cuantizaciones dinámicas del modelo denso openbmb/MiniCPM5-2B, publicada por el usuario peculiar-ragdoll. El modelo base es un transformer denso de 2.516.756.480 parámetros (2,5B) con una ventana de contexto nativa de 131.072 tokens, orientado a generación de texto, código y razonamiento de contexto largo. Esta publicación no entrena pesos nuevos: aplica una matriz de importancia (imatrix) ponderada hacia código y ciberseguridad, una política de cuantización por tensor al estilo unsloth-dynamic y una plantilla de chat propia (Sharp-MiniCPM) con correcciones y un system prompt reescrito.

La relevancia de esta ficha está en dos puntos concretos. Primero, la escalera de cuantizaciones se documenta con métricas de divergencia KL frente a BF16 sobre un conjunto de código reservado, lo que permite elegir el nivel de compresión con criterio cuantitativo y no por intuición. Segundo, el autor reporta que el modelo pierde entre 3 y 7 veces menos precisión por cuantización que un modelo comparable más grande (Sharp-Spark-X2.5-4B) en cada nivel, algo que atribuye a detalles de arquitectura como embeddings no atados y proyecciones q/k/v separadas.

El resultado práctico es que la variante Q6_K_XL ocupa 2,20 GB y alcanza un 98,1% de coincidencia top-1 con BF16, lo que la convierte en una opción viable para GPUs de consumo con contexto muy largo. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, arquitectura `llama` estándar (42 capas, atención completa sin sliding window) |
| Parametros totales | 2.516.756.480 (2,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens nativos |
| Tipos de cuantizacion | Q4_K_S, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_M (GGUF con imatrix dinámica) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Detalles adicionales de arquitectura: GQA con ratio 8:1 (16 cabezas de atención, 2 cabezas KV, head_dim 128), embeddings de entrada y salida no atados, y caché KV de 42 KB/token en f16 y 22,3 KB/token en q8_0.

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B es un transformer denso de tipo `llama` con 42 capas de atención completa; no emplea sliding-window attention, de modo que cada capa mantiene una caché KV de longitud completa. Las proyecciones q, k y v están separadas (no fusionadas en un único tensor `attn_qkv`), y los embeddings de entrada (`token_embd.weight`) y la proyección de salida (`output.weight`) son tensores independientes, cada uno con el 10,6% de los parámetros totales. Las proyecciones `attn_k` y `attn_v` representan solo el 0,9% de los parámetros cada una.

Esta publicación no incluye entrenamiento propio: es una cuantización del checkpoint openbmb/MiniCPM5-2B. El proceso aplica una imatrix ponderada hacia código y ciberseguridad, calculada sobre un corpus de referencia, y una política por tensor que fija `output.weight` en precisión alta en todos los niveles, reduce `token_embd` en los niveles bajos y eleva `attn_k` y `attn_v` en todos los niveles (coste aproximado de 11 MB en las 42 capas). La model card no detalla el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la documentación de openbmb y no están disponibles en la información proporcionada.

La plantilla Sharp-MiniCPM es propia: parte de la plantilla original de MiniCPM5, corrige nueve defectos, incorpora un system prompt de concisión e integra la convención de etiquetas think y el formato XML de llamadas a herramientas con `<function>` y `<param>`.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 131.072 tokens.
- Generación y razonamiento sobre código, con énfasis declarado en tareas de ingeniería de software (la model card referencia SWE-bench-Live).
- Razonamiento de varios pasos mediante etiquetas think en la plantilla de chat.
- Tool calling / function calling en formato XML `<function>`/`<param>`, expuesto como `tool_calls` estándar de OpenAI al usar `--jinja` en llama.cpp.
- Soporte de plantilla Jinja embebida en cada archivo GGUF, lo que permite su uso directo en servidores compatibles con la API de OpenAI.
- Capacidades multilingües: no disponibles como lista explícita en la información proporcionada.
- No se declaran capacidades de visión ni de audio en esta publicación.

## Casos de uso

- Asistente de código en local: con Q6_K_XL (2,20 GB) el modelo cabe en una GPU de 4-8 GB y puede integrarse en un servidor llama.cpp con `--jinja` para devolver `tool_calls` compatibles con OpenAI, lo que facilita conectarlo a editores o agentes de parcheo sin infraestructura en la nube.
- Revisión de repositorios completos: la ventana de 131.072 tokens permite cargar varios archivos o un diff extenso en una sola pasada; en una GPU de 6 GB el límite práctico lo marca el contexto nativo del modelo, no la VRAM, según la tabla de memoria del autor.
- Agente de atención al cliente con contexto largo: la caché KV en q8_0 (22,3 KB/token) permite mantener conversaciones de decenas de miles de tokens en tarjetas de 6-8 GB, con un coste de memoria por token relativamente alto pero acotado por el tamaño reducido de los pesos.
- Automatización de tareas de terminal y CI: el formato de tool calling XML y la plantilla corregida permiten generar llamadas estructuradas a comandos o APIs dentro de pipelines, con un modelo de 2,5B que se puede ejecutar en el mismo runner que el resto del pipeline.
- Extracción y resumen de documentación técnica extensa: para documentos de más de 50.000 tokens, las variantes Q4_K_S (97K de contexto en 4 GB) o Q5_K_XL ofrecen un equilibrio razonable entre fidelidad y memoria en hardware modesto.
- Despliegue en portátiles y equipos sin GPU dedicada: Q4_K_S ocupa 1,52 GB y mantiene un 92,3% de coincidencia top-1 con BF16, suficiente para tareas de clasificación, resumen o generación asistida donde la latencia no es crítica.
- Prototipado de agentes multi-paso: el modo de razonamiento con etiquetas think y el soporte de tool calling permiten construir bucles de razonamiento-acción sin depender de APIs externas, útil para investigación y evaluación de pipelines de agentes.

## Benchmarks y rendimiento

La model card incluye una comparación en SWE-bench-Live (SharpMiniCPM Q6_K_XL frente a MiniCPM5-2B Q8_0 de serie, SharpSpark y Haiku 4.5) presentada como imagen, sin cifras numéricas en el texto. No se han publicado resultados numéricos de benchmarks en la información disponible; los únicos datos cuantitativos son las métricas de fidelidad de cuantización:

| Nivel | Tamano | KL percentil 99 | Top-1 vs BF16 | Contexto max. en 4 GB | Contexto max. en 6 GB | Contexto max. en 8 GB |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_S | 1,52 GB | 0,333 | 92,3% | 97K | 131K | 131K |
| Q4_K_XL | 1,60 GB | 0,274 | 93,0% | 94K | 131K | 131K |
| Q5_K_XL | 1,89 GB | 0,086 | 96,3% | 81K | 131K | 131K |
| Q6_K_XL | 2,20 GB | 0,024 | 98,1% | 68K | 131K | 131K |
| Q8_K_M | 2,93 GB | 0,004 | 99,2% | 36K | 130K | 131K |

Las cifras de contexto suponen caché KV en q8_0, todas las capas en GPU y 0,5 GiB reservados para buffers; con caché f16 se reducen aproximadamente a la mitad.

Comparación de robustez a cuantización frente a Sharp-Spark-X2.5-4B (KL percentil 99, mismo corpus y método):

| Nivel | MiniCPM5-2B | Spark-X2.5-4B |
|---|---:|---:|
| Q4_K_S | 0,333 | 1,156 |
| Q4_K_XL | 0,274 | 0,873 |
| Q5_K_XL | 0,086 | 0,363 |
| Q6_K_XL | 0,024 | 0,178 |
| Q8_K_M | 0,004 | 0,023 |

Estas cifras miden el daño de la cuantización respecto al BF16 del propio modelo, no la calidad del modelo frente a otros.

## Requisitos de hardware

- VRAM para pesos: 1,52 GB (Q4_K_S), 1,60 GB (Q4_K_XL), 1,89 GB (Q5_K_XL), 2,20 GB (Q6_K_XL), 2,93 GB (Q8_K_M).
- VRAM total recomendada: añadir 0,5 GiB para buffers de cómputo y runtime, más la caché KV (42 KB/token en f16, 22,3 KB/token en q8_0).
- GPUs de consumo: cabe en tarjetas de 4 GB (Q4_K_S con hasta 97K de contexto), 6 GB y 8 GB (todas las variantes hasta el contexto nativo de 131K). La model card no nombra modelos concretos de GPU; RTX 4090, A100 o H100 ejecutan cualquier variante con holgura, pero no se aportan datos de latencia ni throughput.
- Despliegue: llama.cpp mediante `llama-server` con `--jinja -ngl 99 -c 131072 -ctk q8_0 -ctv q8_0 -fa on`. Al ser arquitectura `llama` estándar, es compatible con cualquier build reciente de llama.cpp; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Muestreo recomendado: temperatura 1.0, top-p 0.95, top-k 20, min-p 0.0 (mantener min-p en 0 para evitar bucles de repetición).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Sharp-MiniCPM5-2B-GGUF | 2,5B denso | 131.072 | Apache 2.0 | GGUF | Cuantización con imatrix propia y plantilla corregida; KL 0,024 en Q6_K_XL |
| openbmb/MiniCPM5-2B | 2,5B denso | 131.072 | Apache 2.0 (según modelo base) | safetensors / GGUF de serie | Modelo original; la comparación SWE-bench-Live de la model card lo sitúa por debajo de SharpMiniCPM Q6_K_XL |
| Sharp-Spark-X2.5-4B-GGUF | 4B | No disponible | No disponible | GGUF | Misma metodología de cuantización; pierde 3-7 veces más precisión por cuantización que MiniCPM5-2B |

No se dispone de datos de benchmarks numéricos para comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Las métricas KL y top-1 miden fidelidad de cuantización respecto al BF16 del propio modelo, no calidad absoluta ni superioridad frente a otros modelos.
- La model card no declara lista de idiomas soportados; el rendimiento fuera del inglés no está documentado.
- Riesgo de bucles de repetición si se usa min-p 0.05 (valor por defecto de llama.cpp); el autor recomienda explícitamente min-p 0.0.
- La caché KV es relativamente grande por token (42 KB/token en f16) porque las 42 capas son de atención completa; en contextos muy largos la memoria crece de forma lineal y puede superar a la de modelos con atención ventaneada.
- La plantilla Sharp-MiniCPM es una modificación propia de la plantilla original; su comportamiento con herramientas y con el modo think debe validarse en el caso de uso concreto antes de producción.
- No hay datos publicados de sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base openbmb/MiniCPM5-2B y de los datos de entrenamiento originales.
- El repositorio ocupa 30,4 GB porque incluye todas las variantes; descargar solo el archivo del nivel elegido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peculiar-ragdoll/Sharp-MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Cuantizaciones comparables del mismo autor: https://huggingface.co/peculiar-ragdoll/Sharp-Spark-X2.5-4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
