# Xylolabs/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una versión cuantizada para llama.cpp del modelo Qwen/Qwen3.8-27B, un transformer multimodal de 27.320.697.856 parámetros (27,3 mil millones) desarrollado originalmente por el equipo Qwen de Alibaba. La modificación, publicada por Xylolabs, aplica una técnica de "abliteration": elimina la dirección de rechazo (refusal direction) de los pesos, de modo que el modelo responde a peticiones que el original declina. El resultado se distribuye en cinco niveles de cuantización GGUF con un proyector multimodal separado.

El modelo resuelve un problema concreto: desplegar un modelo de 27B con capacidad de visión en hardware de consumo o en una sola GPU profesional, manteniendo una fidelidad alta respecto a los pesos BF16 originales. Los cuantizados van desde Q8_0 (29,047 GB) hasta Q3_K_M (13,501 GB), con métricas de divergencia KL y acuerdo top-1 publicadas para cada nivel. La ventana de contexto efectiva depende del hardware: 32K con 24 GB de VRAM y hasta 256K con GPUs de 80 GB o más.

Es relevante ahora porque combina tres factores poco habituales en un mismo artefacto: tamaño medio-grande (27B), entrada de imagen (pipeline image-text-to-text con proyectores mmproj) y un formato GGUF listo para llama.cpp con soporte de plantilla jinja y modo thinking desactivable. La licencia Apache 2.0 facilita el uso comercial, aunque la modificación de pesos y la eliminación de rechazos introducen consideraciones de seguridad importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K segun hardware; 32K con 24 GB de VRAM, 128K con 48 GB |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M (con importance matrix propia) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores mmproj en F16 y Q8_0 |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repo | 98,4 GB |
| Descargas | 2249 |
| Fecha de creacion | 2026-11-23 |

## Arquitectura y entrenamiento

El modelo base es un transformer de Qwen con 27,3 mil millones de parámetros y capacidad multimodal de entrada de imagen, según el pipeline declarado (image-text-to-text). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original; esos datos no están disponibles en la información proporcionada.

La innovación técnica de esta ficha es la modificación de pesos: se elimina la dirección de rechazo del espacio de activaciones, una técnica de abliteration que reduce la probabilidad de respuestas de negativa. Posteriormente se convirtieron los pesos a GGUF y se cuantizaron con una importance matrix (imatrix) propia de 27,30 MB, publicada el 2026-11-29, que mejora la fidelidad de los niveles bajos. El modelo conserva el modo thinking del original, que puede desactivarse mediante el argumento de plantilla `enable_thinking:false` para obtener respuestas directas sin la pasada de razonamiento. La decodificación se realiza con llama.cpp a partir del commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat jinja.
- Entrada de imagen mediante proyectores mmproj (F16 o Q8_0), con pipeline image-text-to-text.
- Modo thinking activable o desactivable: razonamiento explícito por defecto, respuesta directa con `enable_thinking:false`.
- Capacidad multilingüe limitada a inglés y coreano según la model card.
- Respuestas a peticiones que el modelo base rechaza, gracias a la eliminación de la dirección de rechazo.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o multi-step reasoning más allá del modo thinking.
- No se documentan capacidades de audio.

## Casos de uso

- Asistente conversacional local con contexto largo: con Q4_K_M (16,6 GB) cabe en una RTX 4090 o 3090 y permite 32K de contexto, suficiente para mantener conversaciones multi-turno extensas sin salir de la máquina del usuario.
- Análisis de documentos e imágenes en local: el proyector mmproj permite pasar capturas, diagramas o páginas escaneadas junto con instrucciones de texto, útil para extracción de información en entornos con requisitos de privacidad.
- Generación de texto creativo sin restricciones de contenido: la abliteration reduce las negativas, lo que encaja en flujos de escritura de ficción o guiones donde el modelo base declinaría ciertos temas.
- Investigación sobre alineación y seguridad: comparar las respuestas de esta versión con las del Qwen3.8-27B original permite estudiar el efecto de la eliminación de la dirección de rechazo en dominios controlados.
- Despliegue en estaciones de trabajo con una sola GPU: con Q8_0 (29,0 GB) en una H100 de 80 GB se alcanzan 256K de contexto, adecuado para procesar corpus largos o conversaciones de muchas horas.
- Servicio de inferencia en Mac Studio o DGX Spark: con memoria unificada de 128 GB o más, el Q8_0 corre con 256K de contexto sin necesidad de GPUs dedicadas, útil para prototipos y equipos de investigación.
- Traducción y asistencia en inglés-coreano: el modelo declara soporte de ambos idiomas, por lo que puede emplearse en tareas bilingües entre esas dos lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización frente a los pesos BF16 del propio modelo:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,001064 | 98,593% | 0,000521 | 99,091% | 0,001092 | 98,725% |
| Q6_K | 22,431 GB | 0,002484 | 97,652% | 0,001347 | 98,737% | 0,003059 | 97,931% |
| Q4_K_M | 16,564 GB | 0,011575 | 95,127% | 0,010301 | 97,379% | 0,019801 | 94,529% |
| IQ4_XS | 15,309 GB | 0,019903 | 93,534% | 0,014817 | 96,595% | 0,031508 | 93,441% |
| Q3_K_M | 13,501 GB | 0,055710 | 89,775% | 0,031113 | 94,672% | 0,088113 | 89,088% |

## Requisitos de hardware

- VRAM estimada para inferencia: 13,5 GB (Q3_K_M) hasta 29,0 GB (Q8_0) solo para los pesos; hay que sumar el proyector mmproj (0,629 GB en Q8_0 o 0,928 GB en F16) si se usa visión, más el espacio para la caché KV según el contexto.
- GPUs recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q4_K_M con 32K de contexto; RTX 5090 (32 GB) para Q6_K con 32K; RTX 6000 Ada o dos GPUs de 24 GB (48 GB) para Q8_0 con 128K; H100, H200, B200 o B300 (80-288 GB) para Q8_0 con 256K.
- Cabe en GPU de consumo: sí, con Q4_K_M o IQ4_XS en tarjetas de 24 GB, y con Q3_K_M en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Uncensored-GGUF | 27,3B | Hasta 256K segun hardware | Texto + imagen | Apache 2.0 | GGUF | Abliterated, cuantizado, imatrix propia |
| Qwen/Qwen3.8-27B (base) | 27,3B | No disponible en la informacion | Texto + imagen | Apache 2.0 | Safetensors (original) | Modelo de referencia sin modificar; mantiene rechazos |
| Alternativas de 27B abliterated GGUF | No disponible | No disponible | No disponible | No disponible | GGUF | No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada |

No se dispone de resultados de benchmarks de tareas para comparar rendimiento real frente a alternativas; la única comparación objetiva posible es la fidelidad de cuantización publicada frente a los pesos BF16 del propio modelo.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo reduce las negativas del modelo base; esto puede producir contenido inapropiado, inseguro o dañino en dominios sensibles y debe gestionarse con filtros externos en producción.
- Riesgo de alucinación inherente a modelos de 27B; no se han publicado evaluaciones de veracidad en la información disponible.
- Idiomas declarados limitados a inglés y coreano; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Los cuantizados de menor tamaño pierden fidelidad: Q3_K_M baja a 89,775% de acuerdo top-1 en WikiText-2 y Q4_K_M a 95,127%, lo que puede afectar tareas de razonamiento fino.
- La licencia Apache 2.0 permite uso comercial, pero el autor modificó los pesos y publica un NOTICE; conviene revisar las obligaciones de atribución del modelo base Qwen.
- El contexto máximo de 256K solo es alcanzable con GPUs de 80 GB o más; en hardware de consumo el límite práctico es 32K.
- No se documenta soporte de tool calling ni de agentes; quien necesite esas capacidades debe verificarlas empíricamente antes de integrarlas.
- El repositorio tiene 0 likes y 2249 descargas, con lo que la validación comunitaria es escasa; conviene evaluar el modelo en el dominio concreto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Licencia Apache 2.0: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/LICENSE
