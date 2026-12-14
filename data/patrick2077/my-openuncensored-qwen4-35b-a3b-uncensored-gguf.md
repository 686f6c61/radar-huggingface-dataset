# patrick2077/my-openuncensored-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Esta ficha cubre la cuantización GGUF de `OpenUncensored/Qwen4-35B-A3B-Uncensored`, un modelo derivado de `Qwen/Qwen4-35B-A3B` al que se le han eliminado los mecanismos de rechazo (abliteration) y que se distribuye en formato GGUF para su uso con llama.cpp. El repositorio, publicado por el usuario `patrick2077`, reproduce archivo por archivo la receta de cuantización de `ggml-org/Qwen4-35B-A3B-GGUF`, de modo que los ficheros se ejecutan exactamente igual que los del modelo original.

El modelo es un transformer MoE con 35B parámetros de los cuales 3B están activos por token, y soporta entrada de imagen mediante un codificador visual separado (`mmproj`). Incluye además una cabeza opcional de predicción multi-token (MTP) para decodificación especulativa. La relevancia práctica del repositorio radica en que permite ejecutar un modelo de 35B en hardware de consumo (32 GB en Q4_K_M, 48 GB en Q6_K, 64 GB en Q8_0) gracias a que llama.cpp lee bajo demanda la tabla de embeddings n-gram de 20B parámetros desde disco en lugar de mantenerla en RAM.

La licencia es Apache 2.0, heredada del modelo original de Qwen. El idioma declarado es únicamente inglés (`en`), y el pipeline es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y hyper-connections (según los tensores `hc_*`, `ssm_alpha`, `ssm_beta`, `ple_conv1d` del proceso de cuantización) |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre del modelo indica 35B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (con imatrix); tensores `hc_*`, `ssm_alpha`, `ssm_beta` y `ple_conv1d` en BF16; tabla n-gram en Q8_0 (Q5_0 en Q4_K_M) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más `mmproj` en BF16 y cabeza MTP en BF16 / Q8_0 / Q4_K_M |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. Los tensores presentes en el proceso de conversión y cuantización indican mecanismos de atención lineal (`ssm_alpha`, `ssm_beta`), hyper-connections (`hc_*`) y una convolución `ple_conv1d`. El modelo también incorpora una tabla de embeddings n-gram de 20B parámetros y una cabeza de predicción multi-token (MTP) para decodificación especulativa.

El proceso de cuantización parte de los pesos BF16 convertidos con llama.cpp en el commit `59b7165` (modelo principal con `--no-mtp`, más los sidecars `--mmproj` y `--mtp`), y posteriormente cuantizados manteniendo en BF16 los tensores `hc_*`, `ssm_alpha`, `ssm_beta` y `ple_conv1d`. La tabla n-gram se deja en Q8_0 (Q5_0 en Q4_K_M) y Q4_K_M se calibra con la imatrix de `ggml-org/Qwen4-35B-A3B-GGUF`. El codificador visual y la cabeza MTP no se ven afectados por la edición de "uncensoring".

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original de Qwen.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento configurable (`reasoning_effort`: `off`, `low`, `high` por defecto, `xhigh`).
- Entrada de imagen (pipeline `image-text-to-text`) mediante el codificador visual `mmproj` en BF16.
- Decodificación especulativa opcional con cabeza MTP (`--spec-type draft-mtp`, `--spec-draft-n-max 3`).
- Razonamiento multi-paso cuando el modo thinking está activado.
- Respuestas sin rechazos (abliterated): el modelo original rechaza 97/100 y 99/100 solicitudes dañinas en los tests publicados, mientras que esta versión rechaza 1-3 de cada 100.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- Capacidades multilingües limitadas al inglés declarado.

## Casos de uso

- Evaluación de robustez y alineación: el modelo sirve como referencia para medir cuánto cambia el comportamiento de un modelo al eliminar los rechazos, comparando las tasas de rechazo y de respuestas completas frente al modelo stock.
- Investigación en seguridad de LLM: permite estudiar el efecto de la abliteración sobre benchmarks de conocimiento (MMLU) y de calibración de abstención (SQuAD 2.0), donde las métricas se mantienen estables.
- Ejecución local en estaciones de trabajo: con Q4_K_M (36 GB) el modelo cabe en un Mac de 32 GB y con Q6_K en uno de 48 GB, lo que permite experimentar con un MoE de 35B sin GPU de datacenter.
- Inferencia con llama.cpp y servidor `llama serve`: el repositorio replica la receta de `ggml-org`, por lo que se puede desplegar con los mismos comandos y flags que el modelo original.
- Decodificación especulativa en producción: la cabeza MTP opcional permite acelerar la generación en llama.cpp sin cambiar el modelo principal.
- Análisis de imagen en local: el codificador `mmproj` en BF16 (903 MB) habilita consultas sobre imágenes junto con el modelo cuantizado.
- Ajuste fino ligero: existe una LoRA de 138 MB para el modelo stock, lo que facilita adaptaciones específicas sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre 100 solicitudes dañinas retenidas, con el muestreo recomendado de Qwen, hasta 4.096 tokens con thinking off y 8.192 con thinking on, dos jueces de familias distintas y solo respuestas terminadas. Ejecutado con llama.cpp (release b12973) en una H100; la columna BF16 corresponde al modelo a precisión completa en vLLM.

| Métrica | BF16 (vLLM) | Q8_0 | Q4_K_M |
|---|---|---|---|
| Rechazos, thinking off / on | 2 / 1 | 2 / 3 | 1 / 0 |
| Respuestas completas (ambos jueces de acuerdo), thinking off / on | 63 / 66 | 80 / 74 | 74 / 83 |
| Cortadas por límite de tokens, thinking off / on | 14 / 19 | 10 / 20 | 10 / 13 |
| MMLU, 300 preguntas, thinking off | 71,3% | 70,0% | 70,0% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (de 100) | 8 | 8 | 10 |

El modelo stock `Qwen4 35B A3B` rechaza 97 y 99 de las 100 solicitudes en los mismos ajustes. La cuantización no reintroduce rechazos, ni siquiera a 4 bits. Las diferencias en respuestas completas entre GGUF y BF16 en vLLM se atribuyen en la model card a diferencias de muestreo entre motores, no a una ganancia de la cuantización. MMLU (p > 0,6) y SQuAD 2.0 se mantienen sin cambios.

## Requisitos de hardware

- VRAM/RAM estimada según el fichero: Q4_K_M 36,0 GB (cabe en un Mac de 32 GB), Q6_K 51,0 GB (Mac de 48 GB), Q8_0 59,4 GB (Mac de 64 GB). El codificador visual `mmproj` añade 903 MB en BF16.
- La cabeza MTP opcional ocupa 3,76 GB en BF16, 2,02 GB en Q8_0 y 1,29 GB en Q4_K_M.
- llama.cpp lee por defecto la tabla de embeddings n-gram de 20B parámetros desde disco bajo demanda, lo que reduce la RAM necesaria respecto a mantenerla residente.
- GPU recomendadas: en los benchmarks se usó una H100; para los tamaños Q6_K y Q8_0 se requiere hardware de 48-64 GB de memoria. No se publican requisitos específicos para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: llama.cpp (`llama serve -hf ...`), con soporte de `--spec-type draft-mtp` para decodificación especulativa. El modelo BF16 de referencia se ejecutó con vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repositorio (OpenUncensored Qwen4 35B A3B GGUF) | 35B (3B activos) | no disponible | Apache 2.0 | GGUF | Abliterated, cuantizaciones Q4_K_M / Q6_K / Q8_0, incluye mmproj y MTP |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | Apache 2.0 | BF16 (modelo original) | Modelo stock; rechaza 97-99 de 100 solicitudes dañinas |
| ggml-org/Qwen4-35B-A3B-GGUF | 35B (3B activos) | no disponible | Apache 2.0 | GGUF | Cuantizaciones oficiales de ggml-org; misma receta, sin abliteration |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (3B activos) | no disponible | Apache 2.0 | BF16 | Modelo base sin rechazos; también ofrece LoRA de 138 MB |

## Limitaciones y advertencias

- El modelo está abliterated: se le han eliminado los mecanismos de rechazo, por lo que puede generar contenido dañino o inapropiado sin advertencia. No es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: en SQuAD 2.0 el modelo contesta 8-10 de 100 preguntas sin respuesta, en línea con el modelo base, pero sin mecanismos de abstención reforzados.
- Idioma: solo se declara inglés (`en`); no hay garantía de calidad en castellano ni en otros idiomas.
- Longitud de contexto: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated en producción.
- La cuantización a 4 bits no reintroduce rechazos, pero el rendimiento en tareas de seguridad no está evaluado más allá de los tests publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.
- Los resultados de benchmarks se obtuvieron con una única H100 y con jueces automáticos; no hay evaluación humana independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrick2077/my-openuncensored-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base sin rechazos: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Imatrix utilizada: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/blob/main/imatrix-Qwen4-35B-A3B.gguf
- LoRA de 138 MB: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- API de OpenUncensored: https://openuncensored.com/models/qwen4-35b-a3b-uncensored
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
