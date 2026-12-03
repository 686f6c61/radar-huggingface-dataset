# Xylolabs/Qwen3.8-27B-GGUF

## Resumen

Xylolabs/Qwen3.8-27B-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer multimodal de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) desarrollado por el equipo Qwen, orientado a tareas image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. Esta publicacion no es un modelo nuevo, sino una distribucion de pesos cuantizados que permite ejecutar el modelo en hardware mas modesto.

La relevancia de esta ficha radica en que el repositorio incluye un conjunto amplio de cuantizaciones (desde Q8_0 de 29,047 GB hasta Q2_K de 9,949 GB), ademas de proyectores multimodales (mmproj) en F16 y Q8_0 para el procesamiento de imagenes. El autor aplica tecnicas de GPTQ por bloques con matrices de importancia (imatrix) en algunas variantes (Q3_K_M, Q2_K, Q4_K_M), lo que permite reducir el tamano manteniendo una fidelidad razonable respecto a BF16.

El modelo se distribuye bajo licencia Apache-2.0 y declara soporte para ingles y coreano. Con 45.480 descargas y actualizado en diciembre de 2026, es una opcion practica para desarrolladores que necesitan un modelo multimodal de ~27B en entornos con recursos limitados de VRAM, aunque la informacion publica sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base es escasa en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; pipeline image-text-to-text) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los ejemplos de ejecucion usan `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, Q2_K; proyectores mmproj en F16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card de esta publicacion no describe la arquitectura interna del modelo base Qwen/Qwen3.8-27B; solo se indica que es un modelo image-text-to-text con un proyector multimodal separado (mmproj) que se carga junto al fichero de lenguaje en llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion. Para Q3_K_M, Q2_K y Q4_K_M se emplea GPTQ por bloques con una matriz de importancia (imatrix) propia, calculada sobre un corpus de calibracion de 600 secuencias de 4096 tokens compuesto por texto web crudo, Wikipedia, codigo, matematicas, coreano y chat, disjunto de los textos de evaluacion. En Q4_K_M, el proceso fija la rejilla con cuantizadores ggml sobre cada bloque de matriz del decodificador, redondea cada columna y propaga el error a columnas posteriores mediante la covarianza inversa de entrada. Los tipos por tensor siguen las cabeceras de Unsloth (UD-Q4_K_M, UD-Q3_K_XL, UD-Q2_K_XL). Los ficheros resultantes funcionan en llama.cpp estandar a partir del commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8`.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), mediante el proyector mmproj.
- Modo de razonamiento (thinking) activable por defecto y desactivable con `--chat-template-kwargs '{"enable_thinking":false}'` para respuestas directas.
- Soporte de plantilla de chat Jinja (`--jinja`), lo que habilita el formato de conversacion del modelo base.
- Capacidades multilingues limitadas a ingles y coreano segun la model card.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documentan capacidades de audio.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en ingles o coreano ejecutandose en llama.cpp con `llama-server`, adecuado para prototipos y despliegues en entornos sin GPU de gran capacidad.
- Analisis de imagenes con descripcion textual: cargando `mmproj-Qwen3.8-27B-F16.gguf` junto al fichero de lenguaje, se pueden enviar imagenes al servidor y obtener descripciones o respuestas sobre su contenido, util para clasificacion o accesibilidad.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante Q4_K_M (16,564 GB) o IQ4_XS-imat (15,309 GB) permite ejecutar el modelo en GPUs con 16-24 GB de VRAM, algo inviable con los pesos BF16 originales.
- Inferencia en CPU: las cuantizaciones Q2_K (9,949 GB) e IQ3_S (12,041 GB) permiten ejecucion en CPU con llama.cpp, adecuadas para entornos sin GPU dedicada.
- Procesamiento de documentos en coreano e ingles: el corpus de calibracion incluye texto coreano, lo que sugiere un rendimiento conservado en ese idioma para tareas de resumen o extraccion.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y top-1 frente a BF16 sobre WikiText-2, chat y un conjunto held-out, lo que permite seleccionar la cuantizacion optima segun el compromiso tamano/fidelidad.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) del modelo base. Si incluye metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,000867 | 98,672% | 0,002304 | 99,059% | 0,001067 | 98,794% |
| Q6_K | 22,431 GB | 0,002161 | 97,951% | 0,004358 | 98,245% | 0,003333 | 97,824% |
| Q5_K_M | 19,536 GB | 0,004578 | 96,902% | 0,008445 | 97,598% | 0,008101 | 96,794% |
| Q4_K_M | 16,564 GB | 0,007451 | 96,123% | 0,014151 | 96,510% | 0,018714 | 95,804% |
| Q4_K_S | 15,358 GB | 0,015845 | 94,549% | 0,030877 | 94,990% | 0,030020 | 94,324% |
| IQ4_XS-imat | 15,309 GB | 0,017617 | 94,157% | 0,032862 | 94,598% | 0,032699 | 93,775% |
| Q2_K | 9,949 GB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La tabla completa incluye tambien comparaciones con cuantizaciones de Unsloth (UD-Q8_K_XL, UD-Q6_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, etc.), que en varios casos superan en fidelidad a las variantes estandar del mismo tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el proyector mmproj (0,629-0,928 GB) y el contexto. Q8_0 requiere ~29 GB; Q4_K_M ~16,6 GB; IQ4_XS-imat ~15,3 GB; Q2_K ~10 GB.
- GPU recomendadas: A100 o H100 para Q8_0 y Q6_K; RTX 4090 (24 GB) para Q5_K_M, Q4_K_M o IQ4_XS-imat; GPUs de 16 GB para Q4_K_S o IQ4_XS-imat con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q4_K_S o IQ4_XS-imat y contexto moderado.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) con soporte CUDA, Metal o CPU. No se mencionan vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-GGUF (este) | ~27,3B | no disponible | Apache-2.0 | GGUF | Cuantizaciones con imatrix y GPTQ por bloques; multimodal |
| Qwen/Qwen3.8-27B (base) | ~27,3B | no disponible | Apache-2.0 | safetensors | Pesos originales BF16; referencia de fidelidad |
| Cuantizaciones Unsloth del mismo base | ~27,3B | no disponible | Apache-2.0 | GGUF | Variantes UD-* comparadas en la tabla de fidelidad |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Idiomas soportados limitados a ingles y coreano; el rendimiento en castellano no esta documentado.
- No se publican benchmarks estandar del modelo base, por lo que el rendimiento en tareas como MMLU o HumanEval es desconocido.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La cuantizacion introduce perdida de fidelidad: Q4_K_S e IQ4_XS-imat muestran un top-1 en WikiText-2 de ~94,5% y ~94,2% respectivamente, frente al 98,7% de Q8_0.
- Q2_K no incluye metricas de fidelidad en la tabla publicada, por lo que su degradacion es incierta.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen/Qwen3.8-27B.
- Requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; versiones anteriores pueden no cargar los ficheros correctamente.
- El modo thinking esta activado por defecto y debe desactivarse explicitamente para respuestas directas, lo que afecta a la latencia.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF/blob/main/LICENSE
- llama.cpp (commit referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
