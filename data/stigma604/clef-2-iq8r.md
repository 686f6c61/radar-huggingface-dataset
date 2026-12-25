# stigma604/clef-2-iq8r

## Resumen

Clef-2 IQ8R es una cuantización no oficial en 8 bits del modelo Cloudflare/clef-2, un "decision model" que devuelve probabilidades para preguntas tipadas sobre un estado dado. Lo publica el usuario stigma604 en Hugging Face como contenedor del motor de inferencia Radiance, no como pesos en safetensors ni GGUF, y está pensado para ejecutarse con ROCm sobre GPUs AMD de arquitectura gfx1201 (por ejemplo, una Radeon AI PRO R9700 de 32 GB).

El modelo base es propiedad de Cloudflare y se distribuye bajo licencia Apache-2.0. La versión IQ8R mantiene el cabezal de decisión de Clef en BF16 y cuantiza el resto del cuerpo, empaquetando además el tokenizador y el cabezal de Clef en un único fichero `.rad` de 54,2 GiB. Sus tablas de lookup (embeddings de tokens de 0,95 GiB y tabla de n-gramas de 19,1 GiB) se mantienen fuera de la VRAM, en RAM del sistema o en disco.

Su relevancia es doble: por un lado, permite ejecutar un modelo de decisión estructurado (preguntas con tipos como `noul` y respuestas en forma de probabilidad) de forma local en hardware AMD; por otro, el autor documenta con detalle sus límites (dependencia del batching, un token extra en la codificación de Radiance 2.13.0) y recomienda usar su variante más pequeña `clef-2-iqr-v4` para la mayoría de casos, ya que no necesita expertos en RAM del sistema y obtiene una precisión prácticamente equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base es un modelo de decisión con cabezal Clef y componentes tipo MoE (referencia a "expertos" y a la receta Qwen4-35B-A3B) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Al menos 32K tokens (mediciones de memoria a 32K y prompts de ~1.400 tokens) |
| Tipos de cuantizacion | IQ8R (8 bits) con cabezal de salida en BF16 |
| Idiomas soportados | No disponibles (solo se ha probado texto y estados JSON) |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`); fichero `clef-2-iq8r.rad` de 54,2 GiB |

## Arquitectura y entrenamiento

El modelo base `Cloudflare/clef-2` es un modelo de decisión: recibe un estado (texto o JSON) y una serie de preguntas tipadas y devuelve probabilidades o respuestas categorizadas para cada una. La cuantización IQ8R se generó en CPU con `rad-convert` de Radiance 2.13.0 a partir de los pesos BF16 originales, sin datos de calibración, siguiendo la receta IQ8R incluida en Radiance para Qwen4-35B-A3B, pero manteniendo el cabezal de salida en BF16 porque el cabezal Clef lo lee directamente. El empaquetado final añade el cabezal Clef y el tokenizador y elimina el bloque de multi-token prediction.

No se han publicado detalles sobre número de tokens de entrenamiento, composición del dataset ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineamiento. Según la model card, el modelo base referencia componentes tipo expertos (MoE) y el autor menciona que la cuantización se ejecuta en una sola tarjeta (`tp: 1`), de modo que los expertos que no caben en VRAM se leen desde RAM del sistema. Las dos tablas de lookup de Clef (embeddings de tokens, 0,95 GiB; n-gramas, 19,1 GiB) se colocan fuera de VRAM: una en RAM del sistema y otra en disco vía page cache (`ngram-placement: disk`).

## Capacidades

- Decisión estructurada sobre un estado: devuelve probabilidades para preguntas tipadas (por ejemplo, el tipo `noul` con instrucciones en lenguaje natural).
- Procesamiento de estados en texto plano y en JSON (según la model card, solo se han probado estos dos formatos).
- Clasificación y puntuación probabilística: útil para umbralizar respuestas binarias o comparar opciones con un score redondeado.
- Exposición vía API HTTP compatible con Radiance (`/v1/systemone`), apta para integrarse en pipelines.
- Contexto de al menos 32K tokens, lo que permite estados largos con múltiples preguntas asociadas.
- No se han validado capacidades sobre imágenes ni vídeo.
- No se documenta soporte de tool calling, razonamiento multi-paso, capacidades multilingües específicas ni modo de razonamiento.

## Casos de uso

- Triaje de incidencias en operaciones: el modelo recibe un estado textual (por ejemplo, el estado de un incidente) y devuelve la probabilidad de que sea grave, permitiendo automatizar avisos con un umbral de 0,5.
- Clasificación de tickets de soporte: enviando estado JSON con los campos del ticket y preguntas tipadas por categoría, se obtiene un vector de probabilidades que se puede pasar a un sistema de routing.
- Enrutado de peticiones en un asistente: con un contexto de al menos 32K tokens, se puede pasar una conversación larga y preguntarle si requiere escalado a un humano o si contiene una intención concreta.
- Evaluación de estados estructurados en pipelines de datos: al aceptar JSON como entrada, sirve para calcular probabilidades sobre campos concretos sin procesar todo el documento como texto libre.
- Moderación y señalización de riesgo local: al ejecutarse en una GPU AMD con ROCm, se puede desplegar en servidores controlados donde no se permite enviar estados a una API externa.
- Sistema de decisión por umbrales en batch offline: con prompts de ~1.400 tokens y 8 peticiones simultáneas se observan 5,4 peticiones por segundo y una mediana de 836 ms, suficiente para revisar lotes moderados donde la repetibilidad no sea crítica.
- Prototipado de preguntas tipadas sobre estados: el endpoint `/v1/systemone` acepta un diccionario de preguntas con tipo e instrucciones, útil para iterar definiciones de decisión antes de escalar a un servicio gestionado.

## Benchmarks y rendimiento

Los datos publicados son de fidelidad frente al modelo alojado `cloudflare/clef-2` en OpenRouter (150 peticiones de texto, 651 preguntas), no de benchmarks estándar como MMLU o HumanEval. Sobre benchmarks académicos: no se han publicado resultados en la información disponible.

| Comparación con el modelo alojado | Respuestas cambiadas | Desplazamiento medio de probabilidad | Mayor desplazamiento |
|---|---|---|---|
| Este fichero, una petición cada vez | 49 de 651 (7,5 %) | 0,042 | 0,39 |
| Este fichero, ocho peticiones a la vez | 52 de 651 (8,0 %) | 0,043 | 0,60 |
| IQR-V4, una petición cada vez | 54 de 651 (8,3 %) | 0,047 | 0,44 |
| El modelo alojado, preguntado dos veces | 8 de 651 (1,2 %) | 0,007 | 0,15 |

La mayoría de los cambios se concentra en decisiones con margen estrecho: con margen del modelo alojado superior a 0,3 (409 preguntas), solo 4 respuestas cambiaron (1,0 %); con margen inferior a 0,1 (111 preguntas), cambiaron 34.

| Latencia (prompts únicos de ~1.400 tokens, una R9700) | Este fichero | Alojado (OpenRouter) |
|---|---|---|
| Una a una, mediana / p95 | 244 / 465 ms | 239 / 303 ms |
| Ocho a la vez, mediana / p95 | 836 / 2.978 ms | 267 / 372 ms |
| Ocho a la vez, peticiones por segundo | 5,4 | 27,9 |

La petición más lenta con ocho en paralelo tardó 28,7 segundos. No se midieron prompts más largos en una sola tarjeta.

## Requisitos de hardware

- VRAM: 21,1 GiB para pesos a 32K de contexto, más 14,1 GiB de RAM del sistema fijada (pinned) en una tarjeta de 32 GB.
- GPU recomendadas: una AMD Radeon AI PRO R9700 (gfx1201, 32 GB) con ROCm; el autor indica que el cabezal Clef corre en una sola tarjeta (`tp: 1`).
- No cabe en GPUs de consumo habituales: incluso en una tarjeta de 32 GB requiere parte de los pesos y las tablas de lookup en RAM del sistema o en disco.
- Almacenamiento: se recomienda SSD, porque la tabla de n-gramas (19,1 GiB) se lee de disco a través de la page cache.
- Despliegue: motor Radiance 2.13.0 en Docker (`stilldeadcode/radiance:2.13.0`), sin plugins adicionales, con `/dev/kfd`, `/dev/dri`, `--security-opt seccomp=unconfined`, `--ulimit memlock=-1`, `--shm-size=8g` y `ROCR_VISIBLE_DEVICES=0`.
- Latencia y throughput estimados (R9700, ~1.400 tokens): 244 ms medianos y 465 ms p95 con una petición cada vez; 5,4 peticiones por segundo con ocho simultáneas.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño / memoria | Precisión frente al alojado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-iq8r (este) | Radiance `.rad` | 54,2 GiB en disco; 21,1 GiB VRAM + 14,1 GiB RAM pinned a 32K | 7,5 % respuestas cambiadas (una a una) | Apache-2.0 | HF `stigma604/clef-2-iq8r` |
| clef-2-iqr-v4 | Radiance `.rad` | más pequeño; no necesita expertos en RAM del sistema en una tarjeta de 32 GB | 8,3 % respuestas cambiadas (una a una) | Apache-2.0 (derivado) | HF `stigma604/clef-2-iqr-v4` |
| cloudflare/clef-2 | Modelo base BF16 | no disponible | referencia | Apache-2.0 | HF `Cloudflare/clef-2`; servicio en OpenRouter |

El autor recomienda explícitamente `clef-2-iqr-v4` para la mayoría de usos: ocupa menos, evita colocar expertos en RAM del sistema y su fidelidad medida es equivalente. No se dispone de datos de benchmarks estandarizados para comparar frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Dependencia del batching: una a una, dos ejecuciones fueron idénticas, pero con ocho peticiones simultáneas 50 de 651 respuestas difirieron del modo secuencial. La causa es desconocida; si se necesita repetibilidad, hay que enviar peticiones de una en una.
- Radiance 2.13.0 añade un token por pregunta al codificar el prompt respecto al modelo alojado; los identificadores de pregunta que empiezan por dígito (`0urgent` en lugar de `urgent`) evitan ese efecto. El impacto medido es pequeño (53 respuestas cambiadas con ids normales frente a 49 con ids con dígito).
- Imágenes y vídeo no han sido probados: solo texto y estados JSON.
- No hay referencia en precisión completa, por lo que las cifras de fidelidad mezclan el efecto de la cuantización con posibles diferencias entre Radiance y el servicio alojado.
- El modelo base no tiene publicados detalles de dataset, sesgos ni riesgos de alucinación; al ser un modelo de decisión, devuelve probabilidades y no texto libre, pero su comportamiento fuera de las preguntas tipadas probadas no está documentado.
- Licencia Apache-2.0 con cambios declarados: pesos cuantizados, empaquetado con cabezal Clef y tokenizador y eliminación del bloque de multi-token prediction. No es una publicación de Cloudflare ni de Qwen.
- El contenedor depende de una arquitectura concreta (gfx1201) y de ROCm; no se documenta compatibilidad con CUDA ni con otras GPUs.
- La latencia empeora notablemente con concurrencia: la cola más lenta con ocho peticiones alcanzó 28,7 segundos, y los prompts más largos no se midieron en una sola tarjeta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stigma604/clef-2-iq8r
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Variante recomendada por el autor: https://huggingface.co/stigma604/clef-2-iqr-v4
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Receta de cuantización: `clef-2-iq8r.recipe` (incluida en el repositorio)
- Licencia: `LICENSE` (Apache-2.0, incluida en el repositorio)
