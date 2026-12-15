# Tech2wild/DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw es una cuantización EXL3 a 4,0 bits por peso (bpw) del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario Tech2wild. El modelo base lo desarrolla DeepSeek y se distribuye bajo licencia MIT. Esta variante cuantizada está pensada para su despliegue en hardware con memoria unificada, en concreto una DGX Spark (GB10, 128 GB de memoria unificada), y mantiene el pipeline image-text-to-text, por lo que conserva la capacidad de visión del modelo original.

El repositorio ocupa 288,6 GB repartidos en 41 shards y contiene 144.188.066.642 parámetros totales según los metadatos del Hub. La cuantización emplea ExLlamaV3 1.6.3 con codebook `mul1`, con un reparto de bits que asigna 4 bpw a los expertos enrutados, 6 bpw a la cabeza, 4 bpw a MTP, 6 bpw a la visión y 4 bpw al resto. No se almacenan las dos tablas Engram FP8 (capas 1 y 14, unos 203 GB), que el motor de inferencia debe leer de los pesos originales.

Su relevancia práctica radica en que permite servir un modelo de 144.000 millones de parámetros con capacidades multimodales en un único nodo de memoria unificada de 128 GB, a cambio de descargar dos shards adicionales del repositorio original y de usar un soporte de ExLlamaV3 específico para DeepSeek V4.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 (transformer con expertos enrutados, MTP y tablas Engram); familia `deepseek_v41` |
| Parametros totales | 144.188.066.642 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3 1.6.3, codebook `mul1`), 4,02 bpw globales; expertos enrutados 4 bpw, cabeza 6 bpw, MTP 4 bpw, visión 6 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato EXL3 (41 shards, 288,6 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, de arquitectura DeepSeek V4.1, que combina capas transformer con expertos enrutados, un módulo MTP (multi-token prediction) y dos tablas Engram de n-gramas en precisión FP8 situadas en las capas 1 y 14, con un total aproximado de 203 GB. El pipeline declarado es image-text-to-text, lo que indica que el modelo incorpora un encoder de visión con pesos cuantizados a 6 bpw.

Esta ficha describe una cuantización, no un entrenamiento nuevo: los pesos son los originales de DeepSeek, sin abliteración ni ajuste fino. La cuantización se realizó en una DGX Spark (GB10, 128 GB de memoria unificada) en aproximadamente 19,5 horas, a unos 28 minutos por capa, con 128 filas de calibración de 2048 tokens. Se usó ExLlamaV3 con el soporte para DeepSeek V4.1 del PR #449 de anoane, y se aplicaron parches locales solo para el empaquetado: streaming del origen de 510 GB liberando los shards de cada capa al terminar, estado de calibración residente en GPU (puerto de `--no_swap`) y exclusión de las tablas Engram. El error por capa (rfn) quedó entre 0,006 y 0,021; la capa 0 obtuvo rfn 0,013 y SQNR 44,6. Los tensores son 47.008, con el mismo layout que el pack 1017 de 4,0 bpw de bertholomus.

## Capacidades

- Generación de texto conversacional y multimodal (pipeline image-text-to-text), con plantilla de chat original de DeepSeek (`chat_template.jinja`).
- Razonamiento y predicción multi-token mediante el módulo MTP incluido en los pesos.
- Procesamiento de imágenes gracias al encoder de visión cuantizado a 6 bpw.
- Memoria de n-gramas a largo alcance mediante las tablas Engram de las capas 1 y 14 (no incluidas en este repo; deben cargarse del modelo original).
- Compatibilidad con el ecosistema ExLlamaV3 y con el servidor vLLM en la configuración TensorFold TP4 documentada por el autor.
- Soporte de tool calling, agentes e idiomas: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en una DGX Spark: el pack de 288,6 GB está diseñado para servirse en un nodo con 128 GB de memoria unificada, sustituyendo al pack 1017 en los carriles TensorFold ya existentes sin cambiar la configuración de servicio.
- Servicio multimodal en local: al conservar el pipeline image-text-to-text con visión a 6 bpw, permite consultas sobre imágenes y documentos escaneados en infraestructura propia.
- Sustitución directa de versión (weight swap): al compartir layout de tensores y ajustes con el pack 1017 de 4,0 bpw, se puede actualizar de 1017 a 1214 sin recalibrar ni rediseñar el pipeline de inferencia.
- Inferencia distribuida con TensorFold TP4: los scripts de lanzamiento y benchmarks del autor cubren el despliegue en 4 DGX Sparks con vLLM, útil para equipos que escalan horizontalmente.
- Evaluación de cuantizaciones: el rango de error por capa (rfn 0,006-0,021) y el SQNR de la capa 0 (44,6) sirven como referencia para comparar recetas EXL3 en modelos DeepSeek de gran tamaño.
- Prototipado de asistentes con memoria extendida: las tablas Engram de n-gramas aportan contexto de largo alcance en tareas de recuperación de información y conversación multi-turno, siempre que se carguen los dos shards FP8 adicionales.
- Investigación reproducible: la receta completa (hardware, versión de ExLlamaV3, parches de empaquetado y parámetros de calibración) está documentada, lo que facilita reproducir o adaptar la cuantización a otros checkpoints de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 288,6 GB, pero el despliegue real requiere además las dos tablas Engram FP8 del modelo original (unos 203 GB), por lo que el total de pesos en memoria ronda los 490 GB.
- Hardware de referencia: una DGX Spark (GB10, 128 GB de memoria unificada) se usó para cuantizar; para servir el modelo completo se documenta TensorFold TP4 sobre 4 DGX Sparks.
- GPU consumer: no cabe en una GPU consumer individual; el tamaño total de pesos descarta RTX 4090 o similares.
- Opciones de despliegue: ExLlamaV3 (librería declarada) y vLLM con TensorFold TP4 según los scripts del autor; llama.cpp, Ollama y TGI no están soportados en la información disponible.
- Latencia y throughput: no disponible; el autor remite a los benchmarks del repositorio `tonyd2wild/DeepSeek-V4.1-Flash-vLLM-DGX-Spark`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw (este) | 144,2 B | no disponible | EXL3, 4,02 bpw, 288,6 GB | MIT | Requiere 2 shards Engram externos (~203 GB) |
| bertholomus/DeepSeek-V4.1-Flash-1017-EXL3-4.0bpw | no disponible | no disponible | EXL3, 4,0 bpw | no disponible | Misma receta y layout; versión 1017 del modelo base |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 144,2 B | no disponible | safetensors FP8 originales (~510 GB) | MIT | Modelo base sin cuantizar; incluye las tablas Engram |

## Limitaciones y advertencias

- El repo no es autocontenido: sin los shards `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors` del modelo original no se puede servir, porque contienen las tablas Engram FP8.
- La cuantización a 4 bpw introduce error (rfn por capa de 0,006 a 0,021); la degradación en tareas concretas no está medida en la información disponible.
- Requiere una versión específica de ExLlamaV3 con soporte DeepSeek V4.1 (PR #449 de anoane), no una release estándar.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponible.
- El modelo base es MIT, pero conviene verificar las condiciones de uso comercial del modelo original y de las tablas Engram antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del pack.
- El despliegue en producción exige al menos 4 DGX Sparks en la configuración TP4 documentada, lo que implica un coste de infraestructura elevado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tech2wild/DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack 1017 de referencia: https://huggingface.co/bertholomus/DeepSeek-V4.1-Flash-1017-EXL3-4.0bpw
- Scripts de servicio y benchmarks: https://github.com/tonyd2wild/DeepSeek-V4.1-Flash-vLLM-DGX-Spark
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- PR de soporte DeepSeek V4.1: https://github.com/turboderp-org/exllamav3/pull/449
- Fork de anoane: https://github.com/anoane/exllamav3-anemone
- Organización DeepSeek: https://huggingface.co/deepseek-ai
