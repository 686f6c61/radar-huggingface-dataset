# stigma604/clef-2-iqr-v4

## Resumen

Clef-2 IQR-V4 para Radiance es una cuantización no oficial del modelo Cloudflare/clef-2, un "decision model" que devuelve probabilidades para preguntas tipadas sobre un estado dado. Lo publica el usuario stigma604 en Hugging Face y se distribuye como un contenedor único de Radiance (`clef-2-iqr-v4.rad`, 39,3 GiB) pensado para ejecutarse en una sola tarjeta de 32 GB de VRAM.

El modelo deriva de Cloudflare/clef-2 en BF16, convertido con la herramienta `rad-convert` de Radiance 2.13.0 y cuantizado con la receta IQR-V4 de StillDeadcode para Qwen4-35B-A3B, manteniendo la cabeza de salida en BF16. La arquitectura de origen es de tipo MoE (la receta de referencia corresponde a Qwen4-35B-A3B, con 10.240 expertos), aunque la model card no detalla la arquitectura completa del modelo base.

Es relevante porque demuestra que un modelo de decisión con tablas de búsqueda grandes (embedding de tokens de 0,95 GiB y tabla de n-gramas de 19,1 GiB) puede servirse en hardware de consumo profesional (una Radeon AI PRO R9700) manteniendo una precisión cercana al modelo alojado en OpenRouter: solo el 8,3% de las respuestas cambian en inferencia una a una.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (receta IQR-V4 derivada de Qwen4-35B-A3B; arquitectura exacta del base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (usado en el benchmark de VRAM) |
| Tipos de cuantizacion | IQR-V4 (formato propietario de Radiance); existe variante IQ8R |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`), 39,3 GiB |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 es un decision model: recibe un estado (texto o JSON) y un conjunto de preguntas tipadas, y devuelve probabilidades por opción. La cuantización IQR-V4 se aplicó con la receta de StillDeadcode para Qwen4-35B-A3B, manteniendo la cabeza de salida (Clef head) en BF16 porque el modelo la lee directamente. El bloque de multi-token-prediction se eliminó durante el repack.

La calibración se hizo en CPU con 76 secuencias y 65.195 tokens, construidos a partir del dataset HuggingFaceH4/no_robots (CC BY-NC 4.0). De los 10.240 expertos, 3.081 recibieron suficiente texto para calcular estadísticas propias; el resto usa la media de su capa. Las dos tablas de búsqueda del modelo quedan fuera de VRAM: el embedding de tokens (0,95 GiB) reside en RAM del sistema y la tabla de n-gramas (19,1 GiB) se lee de disco mediante la caché de páginas (`ngram-placement: disk`), por lo que se recomienda SSD. La conversión se ejecutó en dos tarjetas distintas y los ficheros resultantes fueron idénticos byte a byte.

## Capacidades

- Evaluación de estados mediante preguntas tipadas con salida probabilística (no generación de texto libre).
- Soporte de estados en texto plano y en JSON.
- Preguntas con tipo `noul` y respuesta sí/no o por opciones, según el ejemplo de la model card.
- Procesamiento de prompts largos (hasta ~10.800 tokens probados, contexto de 32K).
- Servicio vía API HTTP compatible con el endpoint `/v1/systemone` de Radiance.
- Capacidades de imágenes y vídeo no probadas (solo se han testeado texto y JSON).
- Tool calling, agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Clasificación de emergencias en atención al cliente: con un estado textual como "The server room is on fire" y una pregunta tipada, el modelo devuelve la probabilidad de que sea una emergencia; útil para triaje automático con umbral 0,5.
- Enrutamiento de tickets en soporte técnico: se pasa el JSON del ticket como estado y preguntas tipadas sobre categoría o urgencia, obteniendo probabilidades por opción para decidir la cola.
- Moderación de contenido: evaluar si un texto cumple una política mediante preguntas sí/no, aprovechando la salida probabilística para fijar umbrales ajustables.
- Validación de formularios y datos estructurados: comprobar campos de un JSON de estado con preguntas tipadas, integrándolo en pipelines de calidad de datos.
- Sistemas de decisión en producción con requisitos de repetibilidad: ejecutando las peticiones una a una (la model card advierte que el batching altera las respuestas), se obtienen resultados idénticos entre ejecuciones.
- Despliegue on-premise en una sola GPU de 32 GB: el contenedor Radiance con Docker permite servir el modelo en una Radeon AI PRO R9700 sin depender de servicios externos, con latencias de ~150 ms medianos en prompts de ~1.400 tokens.
- Análisis de documentos largos: con prompts de ~10.800 tokens el modelo responde en ~1 s mediano en modo secuencial, adecuado para revisar contratos o informes con preguntas estructuradas.

## Benchmarks y rendimiento

La model card no incluye benchmarks clásicos (MMLU, HumanEval, GSM8K). Sí publica una comparación de precisión frente al modelo alojado `cloudflare/clef-2` en OpenRouter, con 150 peticiones de texto y 651 preguntas:

| Comparación con el modelo alojado | Respuestas cambiadas | Desplazamiento medio de probabilidad | Mayor desplazamiento |
|---|---|---|---|
| Este fichero, una petición a la vez | 54 de 651 (8,3%) | 0,047 | 0,44 |
| Este fichero, ocho peticiones a la vez | 59 de 651 (9,1%) | 0,048 | 0,50 |
| IQ8R, una petición a la vez | 49 de 651 (7,5%) | 0,042 | 0,39 |
| Modelo alojado, preguntado dos veces | 8 de 651 (1,2%) | 0,007 | 0,15 |

La mayoría de cambios son decisiones ajustadas: con margen del modelo alojado superior a 0,3 (409 preguntas) cambiaron 3 respuestas (0,7%); con margen inferior a 0,1 (111 preguntas) cambiaron 37. No hay referencia en precisión completa, por lo que estas cifras mezclan el efecto de la cuantización con diferencias entre Radiance y el servicio alojado.

Latencia (prompts únicos de ~1.400 tokens, una R9700, misma máquina; columna alojada medida desde Australia con ~21 ms de ida y vuelta):

| | Este fichero | Alojado (OpenRouter) |
|---|---|---|
| Una a una, mediana / p95 | 150 / 355 ms | 239 / 303 ms |
| Ocho a la vez, mediana / p95 | 1.057 / 1.832 ms | 267 / 372 ms |
| Ocho a la vez, peticiones por segundo | 7,3 | 27,9 |

Prompts de ~10.800 tokens (40 peticiones por fila aquí, 20 para el alojado):

| | Este fichero | Alojado (OpenRouter) |
|---|---|---|
| Una a una, mediana / p95 | 1.018 / 1.128 ms | 543 / 627 ms |
| Ocho a la vez, mediana / p95 | 9.895 / 12.440 ms | 698 / 929 ms |
| Ocho a la vez, peticiones por segundo | 0,85 | 9,5 |

## Requisitos de hardware

- VRAM: 28,7 GiB en uso sirviendo con contexto de 32K en una Radeon AI PRO R9700 (32 GB).
- El fichero `.rad` ocupa 39,3 GiB en disco; el embedding de tokens (0,95 GiB) va en RAM del sistema y la tabla de n-gramas (19,1 GiB) se lee de disco vía caché de páginas, por lo que se recomienda SSD.
- GPU recomendadas: Radeon AI PRO R9700 (probada, ROCm/gfx1201). Otras GPU de 32 GB o más no están documentadas.
- No cabe en GPU de consumo de 24 GB o menos (requiere ~28,7 GiB de VRAM en servicio).
- Despliegue: motor Radiance 2.13.0 (`stilldeadcode/radiance:2.13.0`), sin plugins extra, vía Docker con `--device /dev/kfd --device /dev/dri` y ROCm. La cabeza Clef corre en una sola tarjeta (`tp: 1`).
- Latencia y throughput: ver tabla de benchmarks (150 ms medianos en ~1.400 tokens secuencial; 7,3 req/s con 8 peticiones concurrentes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión vs alojado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-iqr-v4 (este) | no disponible | 32K | 8,3% respuestas cambiadas (secuencial) | Apache-2.0 | Hugging Face, 39,3 GiB |
| clef-2-iq8r | no disponible (mayor) | no disponible | 7,5% respuestas cambiadas (secuencial) | Apache-2.0 | Hugging Face |
| cloudflare/clef-2 (alojado) | no disponible | no disponible | referencia (1,2% entre dos pasadas) | Apache-2.0 | OpenRouter / Hugging Face |

No se dispone de datos de otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- Las respuestas dependen del batching: con ocho peticiones concurrentes, 35 de 651 respuestas difirieron respecto a la ejecución secuencial; la causa es desconocida. Para respuestas repetibles, enviar peticiones una a una.
- Radiance 2.13.0 añade un token por pregunta al codificar el prompt respecto al modelo alojado; los IDs de pregunta que empiezan por dígito lo evitan (`0urgent` en lugar de `urgent`). El efecto fue pequeño (57 respuestas cambiadas con IDs planos, 54 con IDs numéricos).
- Imágenes y vídeo no han sido probados; solo texto y estados JSON.
- Los prompts largos deben enviarse de uno en uno: con ocho concurrentes el rendimiento global empeora (0,85 req/s frente a 7,3 en prompts cortos).
- Los datos de calibración y los de test provienen del mismo dataset (HuggingFaceH4/no_robots, CC BY-NC 4.0), por lo que puede haber solapamiento de texto.
- No hay referencia en precisión completa; las cifras de precisión mezclan cuantización y diferencias de implementación.
- Es una cuantización no oficial: no es un lanzamiento de Cloudflare ni de Qwen. Los pesos fueron cuantizados y reempaquetados con la cabeza Clef y el tokenizador en un contenedor Radiance, sin el bloque de multi-token-prediction.
- Licencia Apache-2.0, igual que el original; uso comercial permitido según la licencia, con los cambios documentados por el autor.
- Requiere SSD para la tabla de n-gramas y una GPU de 32 GB con soporte ROCm; no es desplegable en GPU de consumo estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stigma604/clef-2-iqr-v4
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Variante IQ8R: https://huggingface.co/stigma604/clef-2-iq8r
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Receta de cuantización: `clef-2-iqr-v4.recipe` (incluida en el repositorio)
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/no_robots
