# SKIS-AI-Research/ODIN-G1X-GGUF

## Resumen

ODIN-G1X-GGUF es la distribucion cuantizada en formato GGUF del modelo ODIN-G1X, publicado por SKIS-AI-Research. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) con 55.518.065.792 parametros totales segun los metadatos del Hub, derivado del checkpoint ODIN-G1X en su paso 426. La propuesta tecnica destaca por un esquema de cuantizacion binaria agresiva: las proyecciones enrutadas (gate, up y down) se almacenan con Q1_0, un bloque de 128 bits de signo mas una escala FP16, lo que equivale a 1,125 bits por peso enrutado.

El resto de tensores (matrices de expertos compartidos en Q8_0, tensores de enrutamiento en F32 y tabla de embeddings IQ4_NL) provienen de la plantilla GGUF Qwen4-35B-A3B Q8_0 de ggml-org, lo que vincula la arquitectura base a la familia Qwen4. El archivo principal ocupa 19.308.293.216 bytes (aproximadamente 17,98 GiB), una reduccion notable frente a los 55.500 millones de parametros nominales.

Su relevancia actual reside en explorar los limites de la cuantizacion binaria en modelos MoE de gran escala y en habilitar inferencia local de un modelo de decenas de miles de millones de parametros en hardware de consumo. No obstante, el propio autor advierte de que la calidad del modelo no ha sido evaluada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en Qwen4, con expertos enrutados binarios |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 2048) |
| Tipos de cuantizacion | Q1_0 en proyecciones enrutadas (gate, up, down); Q8_0 en expertos compartidos; F32 en tensores de enrutamiento; IQ4_NL en embeddings por capa |
| Idiomas soportados | no disponible |
| Licencia | no disponible (los pesos originales de Qwen4 conservan Apache 2.0) |
| Formato de pesos | GGUF (archivo ODIN-G1X-35B-A3B-Q1_0.gguf) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de tipo transformer con expertos enrutados y expertos compartidos. La innovacion principal es el uso de pesos binarios aprendidos en las proyecciones enrutadas: cada bloque Q1_0 almacena 128 bits de signo extraidos del checkpoint entrenado junto con una escala redondeada de FP32 a FP16, logrando 1,125 bits por peso enrutado. Solo las proyecciones gate, up y down de los expertos enrutados usan esta representacion; el resto de tensores mantiene cuantizaciones convencionales (Q8_0, F32, IQ4_NL).

Los tensores no enrutados y el tokenizador proceden de la plantilla Qwen4-35B-A3B Q8_0 de ggml-org, mientras que las proyecciones enrutadas serializadas han sido sustituidas por las versiones binarias de ODIN-G1X. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El proyector de vision y el modelo MTP son componentes separados que no se incluyen en este repositorio.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational" en el Hub).
- Razonamiento y generacion de codigo presumibles por su base Qwen4, aunque no documentados explicitamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales: no se incluye proyector de vision ni modelo MTP; no se documenta modo thinking ni audio.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").

## Casos de uso

- Inferencia local en equipos de consumo: con aproximadamente 17,98 GiB en disco y cuantizacion Q1_0, el modelo puede ejecutarse en GPUs con 24 GB de VRAM o en configuraciones con offload a RAM, algo inviable con pesos en precision completa.
- Experimentacion en investigacion sobre cuantizacion binaria: sirve como banco de pruebas para estudiar el impacto de Q1_0 en expertos enrutados frente a cuantizaciones de mayor precision.
- Despliegue con llama.cpp: el autor proporciona el comando `llama-cli -m ODIN-G1X-35B-A3B-Q1_0.gguf -c 2048`, adecuado para prototipos y pruebas de concepto en entornos con builds que soporten `qwen4exp` y Q1_0.
- Evaluacion comparativa de arquitecturas MoE: util para medir como se comporta un MoE de 55.500 millones de parametros con expertos binarios frente a variantes Q8_0 o Q4.
- Chat conversacional de contexto corto: con ventanas de 2048 tokens, encaja en asistentes de proposito general de baja latencia en hardware limitado.
- Integracion en pipelines de investigacion reproducibles: el hash SHA-256 publicado permite verificar integridad en entornos de CI o replicacion de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calidad del modelo no ha sido evaluada de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa aproximadamente 17,98 GiB; el consumo real depende de la longitud de contexto, las caches y el backend.
- GPU recomendadas: no disponible (no se especifican modelos concretos).
- Cabe en GPU de consumo: si, en GPUs con 24 GB de VRAM o mas (por ejemplo, RTX 3090/4090) siempre que el backend y la cache lo permitan; en GPUs con menos VRAM requerira offload a RAM.
- Opciones de despliegue: llama.cpp con soporte para `qwen4exp` y expertos enrutados Q1_0. No se documenta compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible; el autor senala que la disponibilidad y el rendimiento dependen del backend.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ODIN-G1X-GGUF | 55.518.065.792 | no disponible | Q1_0 en expertos enrutados | no disponible (base Apache 2.0) | Hugging Face (SKIS-AI-Research) |
| Qwen4-35B-A3B (plantilla ggml-org) | no disponible | no disponible | Q8_0 | Apache 2.0 | Hugging Face (ggml-org) |
| ODIN-G1X (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (SKIS-AI-Research) |

La comparativa se limita a las variantes directamente relacionadas en la informacion disponible; no se han proporcionado datos de otros modelos MoE de tamano similar para contrastar parametros activos, contexto o rendimiento.

## Limitaciones y advertencias

- Calidad no verificada: el autor advierte de que el modelo no ha sido evaluado de forma independiente; no hay benchmarks publicados.
- Riesgo de alucinacion: inherente a modelos de lenguaje; agravado por la cuantizacion binaria agresiva de los expertos enrutados, que puede degradar la precision.
- Contexto limitado en el ejemplo de uso (2048 tokens); no se documenta la longitud maxima real.
- Idiomas no declarados: no se garantiza soporte multilingue.
- Licencia no disponible en el Hub: aunque los pesos originales de Qwen4 conservan Apache 2.0, la licencia de ODIN-G1X-GGUF no esta explicitada, lo que supone un riesgo para uso comercial.
- Dependencia de backend: requiere una build de llama.cpp con soporte para `qwen4exp` y Q1_0; el rendimiento y la disponibilidad varian segun el backend.
- Componentes ausentes: no incluye proyector de vision ni modelo MTP, por lo que no hay capacidades multimodales ni de decodificacion especulativa con MTP.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/SKIS-AI-Research/ODIN-G1X-GGUF
- Modelo base ODIN-G1X: https://huggingface.co/SKIS-AI-Research/ODIN-G1X
- Checkpoint ODIN-G1X step 426: https://huggingface.co/SKIS-AI-Research/ODIN-G1X/tree/91b8050da0cfcc0131617162039b60498a341d61
- Plantilla Qwen4-35B-A3B Q8_0 GGUF (ggml-org): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/3491e7cd686ae33d406931faf76db98fc6cb9c06
