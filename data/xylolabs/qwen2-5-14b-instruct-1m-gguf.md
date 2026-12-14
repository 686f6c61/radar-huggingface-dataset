# Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF

## Resumen

Qwen2.5-14B-Instruct-1M-GGUF es una familia de cuantizaciones en formato GGUF del modelo Qwen2.5-14B-Instruct-1M, publicado por el usuario Xylolabs para su uso con llama.cpp y otros motores compatibles con este formato. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer decoder-only de 14.770.033.664 parámetros (aproximadamente 14,7B) con una ventana de contexto nativa de 1 millón de tokens, lo que lo sitúa entre los modelos densos de tamaño medio con contexto más largo disponibles en abierto.

El problema que resuelve esta publicación no es el modelado en sí, sino la distribución eficiente del modelo original: ofrece una escalera de cuantizaciones que va desde Q2_K (5,77 GB) hasta Q8_0 (15,70 GB), pasando por variantes K-quants e I-quants, calibradas con imatrix y evaluadas contra la referencia BF16 en términos de divergencia KL y acuerdo top-1. Esto permite ejecutar un modelo de 14,7B con contexto largo en hardware de consumo, algo inviable con los pesos originales en BF16.

La relevancia actual radica en la combinación de tres factores: el contexto de 1M tokens del modelo base, la licencia Apache 2.0 (permisiva para uso comercial) y la disponibilidad de cuantizaciones de baja huella de memoria (hasta IQ1_S con 3,61 GB). Las variantes por debajo de 4,5 bits por peso se marcan explícitamente como destinadas a entornos con memoria limitada, asumiendo la pérdida de fidelidad correspondiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-14B-Instruct-1M) |
| Parámetros totales | 14.770.033.664 (14,77B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (modelo base); en las tablas de hardware del autor se documenta uso a 32K |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible en la información proporcionada (el modelo base Qwen2.5 soporta múltiples idiomas, pero la model card de esta cuantización no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de Qwen2.5, la familia de modelos de Alibaba, en su variante Instruct-1M con ventana de contexto extendida a 1 millón de tokens. Esta publicación no entrena ni afina el modelo: aplica cuantización post-entrenamiento con calibración imatrix sobre el checkpoint `620fad32` del modelo base. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens vistos ni si hubo etapas de RLHF o DPO; esos datos corresponden a la documentación del modelo base, no a esta ficha de cuantización.

La innovación técnica de esta publicación es la escalera de cuantizaciones con evaluación de fidelidad. El autor reporta divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out). Las variantes marcadas como "pending" (todas las I-quants de la tabla, desde IQ4_NL hasta IQ1_S) tienen los tipos de tensor ajustados al tamaño de una cuantización pública del mismo nombre, pero su evaluación aún no se ha publicado. Las variantes por debajo de 4,5 bits por peso (IQ3_XXS, IQ2_*, IQ1_*) se etiquetan explícitamente para uso con memoria limitada.

## Capacidades

- Generación de texto conversacional: el modelo base es una variante Instruct, por lo que está ajustado para seguir instrucciones y mantener diálogos multi-turno.
- Contexto largo: ventana nativa de 1M tokens en el modelo base, adecuada para documentos extensos, repositorios de código o historiales de conversación muy largos.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen2.5-14B-Instruct, sin datos específicos en esta model card.
- Generación de código: el modelo base Qwen2.5 incluye entrenamiento en código; esta cuantización preserva esas capacidades en la medida en que la cuantización lo permita.
- Tool calling / function calling: no documentado en esta model card; depende de las capacidades del modelo base.
- Modo agente y razonamiento multi-paso: no documentado específicamente en esta publicación.
- Capacidades multilingües: no detalladas en la model card de la cuantización.
- Capacidades especiales (visión, audio, thinking mode): no disponibles en esta variante; el modelo base es solo texto.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto en el modelo base, se puede procesar un libro completo, un expediente legal o un conjunto de informes en una sola pasada, usando la cuantización Q4_K_M (8,99 GB) para mantener el contexto largo dentro de 24 GB de VRAM.
- Asistente de código en local: la variante Q5_K_M (10,51 GB) o Q6_K (12,12 GB) permite ejecutar un modelo de 14,7B con buena fidelidad en una RTX 4090, integrándolo en editores o pipelines de revisión de código sin depender de la nube.
- Atención al cliente automatizada: el contexto largo permite mantener historiales de conversación y base de conocimiento en la misma ventana; la licencia Apache 2.0 facilita su despliegue comercial.
- Resumen y extracción de información de corpus largos: útil para procesar actas, transcripciones o documentación técnica por lotes con llama.cpp, eligiendo Q4_K_S (8,57 GB) para maximizar throughput en GPU de 24 GB.
- Despliegue en hardware de consumo: las variantes IQ2/IQ3 (3,6-7,3 GB) permiten ejecutar el modelo en equipos con 8-12 GB de VRAM o en CPU con llama.cpp, a costa de menor fidelidad (KL más alta).
- Prototipado e investigación en local: la escalera de cuantizaciones permite estudiar el efecto de la compresión en la calidad de salida con métricas KL y top-1 publicadas, útil para experimentos de cuantización.
- Inferencia en estaciones de trabajo Apple Silicon: la tabla de hardware del autor documenta Q8_0 a 32K de contexto en un Mac Studio M5 Max con 128 GB, lo que habilita flujos de trabajo sin GPU dedicada.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantización | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 5,77 GB | 0,310999 | 77,70% | 0,173807 | 82,22% |
| Q3_K_M | 7,34 GB | 0,112328 | 87,08% | 0,049788 | 90,09% |
| IQ4_XS | 8,12 GB | 0,050306 | 91,30% | 0,019878 | 93,46% |
| Q4_K_S | 8,57 GB | 0,047955 | 91,59% | 0,019115 | 93,75% |
| Q4_K_M | 8,99 GB | 0,039923 | 92,10% | 0,015616 | 94,27% |
| Q5_K_M | 10,51 GB | 0,014438 | 95,09% | 0,006158 | 96,40% |
| Q6_K | 12,12 GB | 0,005507 | 96,55% | 0,002529 | 97,35% |
| Q8_0 | 15,70 GB | 0,001555 | 98,14% | 0,000883 | 98,77% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~3,6 GB (IQ1_S) hasta ~15,7 GB (Q8_0) solo para los pesos; hay que añadir memoria para el contexto KV, que crece con la longitud de contexto.
- GPU recomendadas según el autor: RTX 4090 / 3090 (24 GB) y RTX 5090 (32 GB) con Q8_0 a 32K de contexto; RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB) con Q8_0 a 32K.
- Cabe en GPU de consumo: sí. Q4_K_M (8,99 GB) o Q5_K_M (10,51 GB) caben en GPUs de 12-16 GB; Q8_0 (15,70 GB) requiere 24 GB o más para contexto moderado.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extensión frontends compatibles con GGUF como Ollama o LM Studio; la model card solo documenta llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF | 14,77B | 1M (base) | Apache 2.0 | GGUF | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14,77B | 1M | Apache 2.0 | safetensors | Hugging Face |
| Otras cuantizaciones GGUF de Qwen2.5-14B-Instruct-1M | 14,77B | 1M | Apache 2.0 | GGUF | Hugging Face (múltiples autores) |

No se dispone de datos de benchmarks de tarea que permitan comparar el rendimiento frente a modelos de la misma categoría (por ejemplo, Mistral o Llama de tamaño similar); la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- Las variantes por debajo de 4,5 bits por peso (IQ3_XXS, IQ2_*, IQ1_*) degradan la fidelidad de forma notable: Q2_K baja al 77,70% de acuerdo top-1 en WikiText-2 frente a la referencia BF16.
- Las cuantizaciones marcadas como "pending" (todas las I-quants de la tabla) no tienen evaluación publicada de KL ni top-1; su calidad real no está verificada por el autor.
- Riesgo de alucinación: inherente al modelo base; no se documenta mitigación específica en esta publicación.
- Sesgos conocidos: no documentados en la model card de esta cuantización; deben consultarse en la documentación del modelo base Qwen2.5.
- Idiomas soportados: no detallados en esta model card; la cobertura multilingüe depende del modelo base.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-14B-Instruct-1M.
- El contexto de 1M tokens del modelo base no implica que todas las cuantizaciones lo soporten en la práctica: la memoria del KV cache crece linealmente con el contexto y las tablas de hardware del autor solo documentan 32K.
- El repositorio ocupa 132,1 GB por incluir todas las variantes; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
