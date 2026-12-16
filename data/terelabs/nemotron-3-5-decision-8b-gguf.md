# terelabs/Nemotron-3.5-Decision-8B-GGUF

## Resumen

Nemotron-3.5-Decision-8B-GGUF es la versión cuantizada en formato GGUF del modelo NVIDIA Nemotron-3.5 Decision 8B en BF16, publicada por Tere Labs. Se trata de un modelo especializado en toma de decisiones estructuradas: recibe un estado (un ticket, un documento o cualquier evidencia textual) y una serie de preguntas tipadas (elección entre opciones, sí/no con probabilidad o puntuación en escala ordenada) y devuelve respuestas estructuradas y calibradas.

El modelo está pensado para ejecutarse localmente con llama.cpp y expone una API específica en `/v1/systemone` que devuelve las respuestas en campos tipados (`choice`, `noul`, `score`). Tere Labs ha generado cuatro archivos GGUF (Q4_K_M y Q5_K_M, cada uno en dos variantes de calibración v1 y v2) usando cuantización de precisión mixta con matriz de importancia (imatrix).

La relevancia de esta ficha radica en que permite ejecutar un modelo de decisión de 8B parámetros en hardware de consumo con tamaños de archivo de 5,20 GB (Q4_K_M) y 6,06 GB (Q5_K_M), manteniendo una concordancia del 100 % con el modelo BF16 original en las pruebas sintéticas realizadas por el cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: NVIDIA-Nemotron-3.5-Decision-8B-BF16) |
| Parametros totales | 8B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,20 GB) y Q5_K_M (6,06 GB), con dos calibraciones (v1 y v2); referencia BF16 GGUF de 16,99 GB |
| Idiomas soportados | no disponibles |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, mecanismo de atención, etc.) ni sobre los datos de entrenamiento, el número de tokens o si se aplicó RLHF o DPO. La model card solo indica que el modelo base es `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` y que Tere Labs lo convirtió a GGUF aplicando cuantización de precisión mixta con matriz de importancia (imatrix).

La innovación técnica destacable de esta publicación es el proceso de cuantización y calibración: Tere Labs generó dos conjuntos de calibración distintos (v1 y v2). La variante v1 usó 64 fragmentos de 512 tokens de un corpus separado de prosa y código, con el manejo por defecto del cuantizador para los embeddings de tokens. La variante v2 se calibró con un conjunto diferente que redujo la deriva de probabilidades en Q5_K_M en un 35 % respecto a v1. El modelo expone una API específica (`/v1/systemone`) con tipos de pregunta `choice`, `noul` (sí/no con probabilidad) y `score` (escala ordenada).

## Capacidades

- Toma de decisiones estructuradas: elección entre opciones (`choice`), estimación de probabilidad sí/no (`noul`) y asignación de puntuación en escala ordenada (`score`).
- Clasificación y enrutamiento: asignación de tickets o documentos a categorías predefinidas con probabilidades asociadas.
- Salida estructurada y tipada a través de la API `/v1/systemone` de llama.cpp.
- Procesamiento de evidencia textual: tickets, documentos y otros materiales de entrada.
- Ejecución local con llama.cpp (se requiere una build que incluya el soporte de Nemotron Decision, PR #33620).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad conversacional (tag `conversational`).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto de un ticket y una pregunta de tipo `choice` con las categorías disponibles (por ejemplo, `accounts` o `billing`) y devuelve la opción seleccionada junto con la probabilidad. Es adecuado porque la API `/v1/systemone` está diseñada específicamente para este tipo de clasificación con salida tipada.
- Detección de urgencia en atención al cliente: usando una pregunta de tipo `noul`, el modelo estima la probabilidad de que un ticket sea urgente (por ejemplo, "¿está todo el equipo bloqueado?"). La probabilidad devuelta permite fijar umbrales automatizados tras validarlos con datos propios.
- Triaje de documentos legales o administrativos: el modelo puede recibir un documento y responder preguntas de elección sobre su categoría o de puntuación sobre su riesgo, integrándose en pipelines de revisión documental.
- Moderación de contenido con escala graduada: mediante preguntas de tipo `score`, el modelo asigna una puntuación ordenada a un texto, útil para clasificar la gravedad de una incidencia o el nivel de riesgo de una publicación.
- Automatización de decisiones binarias en producción: con preguntas `noul`, el modelo puede estimar la probabilidad de que una transacción sea fraudulenta o de que un cliente vaya a cancelar, siempre que se calibre el umbral con datos propios.
- Ejecución local en entornos con requisitos de privacidad: al ser un GGUF de 5,20 GB ejecutable con llama.cpp, el modelo puede desplegarse en una estación de trabajo o servidor local sin enviar datos sensibles a servicios externos.
- Clasificación de correos o formularios: el modelo puede asignar un correo entrante a un departamento concreto mediante preguntas de elección, con la ventaja de que las probabilidades permiten derivar casos ambiguos a revisión humana.

## Benchmarks y rendimiento

Los datos disponibles corresponden a pruebas sintéticas realizadas por Tere Labs comparando cada GGUF con el modelo BF16 de referencia. No son benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

### 300 decisiones sintéticas (RTX 4090)

100 preguntas de elección múltiple, 100 de sí/no y 100 de puntuación ordenada. La concordancia cuenta las decisiones que coinciden; la TV media (total variation) mide cuánto se desplazan las probabilidades respecto a BF16 (valores más bajos indican mayor fidelidad).

| GGUF | Tamano | Concordancia BF16 | TV media |
|---|---:|---:|---:|
| Tere Labs Q4_K_M v1 | 5,20 GB | 300/300 | 0,00003725 |
| Tere Labs Q4_K_M v2 | 5,20 GB | 300/300 | 0,00005847 |
| Tere Labs Q5_K_M v1 | 6,06 GB | 300/300 | 0,00004175 |
| Tere Labs Q5_K_M v2 | 6,06 GB | 300/300 | 0,00002715 |
| parasite6 NVFP4 | 7,10 GB | 300/300 | 0,00017461 |

### 48 tickets de soporte sintéticos (RTX A6000, llama.cpp 08c00f2)

Ambos archivos v1 enrutaron correctamente los 48 tickets y coincidieron con BF16 en todos los casos. La TV de enrutamiento compara las probabilidades de equipo; la deriva de urgencia es el cambio absoluto medio en la probabilidad de ticket urgente.

| GGUF | TV media de enrutamiento | Deriva media de urgencia |
|---|---:|---:|
| Q4_K_M v1 | 0,00005630 | 0,00031725 |
| Q5_K_M v1 | 0,00003233 | 0,00024621 |

Los resultados sin matriz de importancia muestran que la calibración redujo la deriva de enrutamiento en ambas builds v1. En Q5_K_M, el control sin imatrix tuvo menor deriva de urgencia. Tere Labs advierte de que estas pruebas sintéticas no establecen la precisión en otras cargas de trabajo ni miden velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los archivos pesan 5,20 GB (Q4_K_M) y 6,06 GB (Q5_K_M); la model card indica que hay que reservar memoria adicional para la inferencia. La referencia BF16 GGUF pesa 16,99 GB.
- GPU recomendadas: las pruebas del cuantizador se realizaron en una RTX 4090 y una RTX A6000.
- Cabe en GPU de consumo: sí, con Q4_K_M (5,20 GB) o Q5_K_M (6,06 GB) más memoria adicional para el contexto y el estado de inferencia; cabe en tarjetas de gama alta como la RTX 4090 y en tarjetas con al menos esa capacidad de VRAM.
- Opciones de despliegue: llama.cpp mediante `llama-server` (se requiere una build con soporte de Nemotron Decision, PR #33620). Compatible con endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponibles. La model card indica explícitamente que las pruebas no miden velocidad.
- Almacenamiento: el repositorio ocupa 22,5 GB, pero solo es necesario descargar un archivo de modelo. Los checksums SHA256 están disponibles para verificar la integridad (v1 en `./SHA256SUMS`, v2 en `./v2/SHA256SUMS`).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión estructurada de 8B). La única comparación disponible en la información proporcionada es con otra cuantización del mismo modelo base:

| Modelo | Tamano | Concordancia BF16 | TV media | Licencia |
|---|---:|---:|---:|---|
| Tere Labs Q4_K_M v1 | 5,20 GB | 300/300 | 0,00003725 | openmdw-1.1 |
| Tere Labs Q5_K_M v2 | 6,06 GB | 300/300 | 0,00002715 | openmdw-1.1 |
| parasite6 NVFP4 | 7,10 GB | 300/300 | 0,00017461 | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; el modelo está diseñado para tareas de decisión estructurada, pero la model card no documenta su fiabilidad fuera de ese dominio.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: licencia openmdw-1.1; no se detallan en la información disponible las condiciones concretas para uso comercial.
- Las pruebas de fidelidad son sintéticas (300 decisiones y 48 tickets) y no establecen la precisión en cargas de trabajo reales. Hay que validar las probabilidades con datos propios antes de fijar umbrales automatizados.
- Los resultados de deriva muestran que, en Q5_K_M, el control sin matriz de importancia tuvo menor deriva de urgencia que la build calibrada, por lo que la calibración no mejora todos los aspectos.
- Requiere una build de llama.cpp que incluya el soporte de Nemotron Decision (PR #33620); las builds estándar pueden no funcionar.
- El recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- No se han publicado datos de latencia ni throughput; el rendimiento en producción debe medirse directamente.
- El repositorio contiene cuatro archivos GGUF; solo es necesario descargar uno, pero elegir la variante adecuada (v1 o v2) afecta a la deriva de probabilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/terelabs/Nemotron-3.5-Decision-8B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Cuantización alternativa NVFP4: https://huggingface.co/parasite6/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4-GGUF
- PR de llama.cpp con soporte Nemotron Decision: https://github.com/ggml-org/llama.cpp/pull/33620
- Documentación de la API `/v1/systemone`: https://github.com/ggml-org/llama.cpp/blob/08c00f2becc85024ef5cb4d705e402bf9a65b0a0/tools/server/README.md#post-v1systemone-typesafe-compatible-system-one-api
- Commit de llama.cpp usado en las pruebas: https://github.com/ggml-org/llama.cpp/commit/08c00f2becc85024ef5cb4d705e402bf9a65b0a0
- Web de Tere Labs: https://terelabs.dev/
- Perfil de Tere Labs en X: https://x.com/tere_labs
- Checksums v1: https://huggingface.co/terelabs/Nemotron-3.5-Decision-8B-GGUF/blob/main/SHA256SUMS
- Checksums v2: https://huggingface.co/terelabs/Nemotron-3.5-Decision-8B-GGUF/blob/main/v2/SHA256SUMS
- Resultados por tipo de pregunta (v2): https://huggingface.co/terelabs/Nemotron-3.5-Decision-8B-GGUF/blob/main/v2/comparison-v2.csv
- Resultados crudos y controles sin imatrix: https://huggingface.co/terelabs/Nemotron-3.5-Decision-8B-GGUF/blob/main/comparison.json
