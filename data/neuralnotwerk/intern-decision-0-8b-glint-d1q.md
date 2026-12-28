# NeuralNotwerk/Intern-Decision-0.8B-Glint-d1q

## Resumen

Intern-Decision-0.8B-Glint-d1q es una conversión cuantizada en formato entero de 8 bits (`d1q`) del modelo Intern-Decision-0.8B de InternLM, publicada por NeuralNotwerk para su uso dentro del Glint Decision Server (`gds`). El modelo base está orientado a toma de decisiones mediante preguntas tipadas sobre un estado: `noul` (sí/no), `choice` (hasta 62 opciones) y `score`, en lugar de generación de texto libre. La ficha corresponde exclusivamente a la compilación calibrada de 8 bits para solicitudes de texto.

La conversión re-codifica 150 matrices del tronco (almacenadas como 156 capas lineales enteras) como códigos enteros de 8 bits, con pesos y activaciones en int8 (W8A8). Se ofrece en dos variantes: `w8a8`, la conversión directa, y `w8a8e`, una versión equalized que escala los canales de entrada de cada matriz antes de la resolución para reducir la pérdida por el paso de cuantización. El modelo es de texto únicamente: se eliminan la torre de visión y el proyector.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de decisión de 0.8B en matrices enteras sobre hardware de Intel, AMD y NVIDIA, o en CPU, con un consumo de aproximadamente 1.0 GB por archivo de pesos y latencias de decenas de milisegundos por petición. No obstante, la propia model card advierte de que ambas variantes quedan fuera de los límites por defecto de precisión definidos por `gds check` en decisiones modificadas, por lo que deben tratarse con cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con gated-delta-net y attention en 24 capas (según la model card; no se detalla más) |
| Parametros totales | 0.8B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 8,192 tokens (límite del original; medido hasta 7,903 tokens) |
| Tipos de cuantizacion | W8A8 entero (pesos y activaciones int8); matrices enteras: proyecciones gated-delta-net, attention y feed-forward de las 24 capas; en coma flotante: embedding, normas, convolución, compuertas, recurrencia y productos de attention |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `d1q.safetensors` (formato entero propietario del Glint Decision Server); dos archivos: `intern-decision-0.8b-w8a8.d1q.safetensors` y `intern-decision-0.8b-w8a8e.d1q.safetensors`, 1.0 GB cada uno |

## Arquitectura y entrenamiento

El modelo base Intern-Decision-0.8B emplea un tronco de 24 capas con mecanismos de gated-delta-net y atención. La conversión a `d1q` re-encodea 156 capas lineales enteras (150 matrices del tronco) como códigos int8, manteniendo en coma flotante el embedding (que actúa también como matriz de salida), las normas, la convolución, compuertas, recurrencia y productos de atención. Cada código se obtiene mediante GPTQ frente a estadísticas de activación recopiladas de 226 solicitudes reales de decisión (639 preguntas, 253,769 tokens); según la model card, ningún peso se redondea. La revisión fuente es `internlm/Intern-Decision-0.8B@42457fafd13d10d0b0d9be46cb30a23caa409994`.

La variante `w8a8e` aplica una ecualización previa: los canales de entrada de cada matriz entera se escalan frente a sus pesos para que los canales pequeños pierdan menos precisión en el paso a 8 bits, seleccionando los factores a partir de las mismas estadísticas. No se detallan datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones adicionales más allá de la propia cuantización GPTQ y la ecualización.

## Capacidades

- Decisión tipada sobre un estado: respuesta a preguntas `noul`, `choice` (hasta 62 opciones) y `score`, con 1 a 16 preguntas por solicitud.
- Clasificación y selección de alternativas, no generación de texto libre.
- Procesamiento de texto únicamente: la torre de visión y el proyector se excluyen en esta conversión.
- Ejecución en backend CPU y en backends de dispositivo (`sycl`, `hip`, `cuda`, `vulkan`) dentro del Glint Decision Server.
- Cálculo entero bit a bit idéntico a la simulación Python en CPU (156 de 156 productos de una solicitud dorada).
- No se mencionan soporte de tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingües.

## Casos de uso

- Clasificación binaria de solicitudes: utilizar preguntas `noul` para decidir si un ticket cumple un criterio (por ejemplo, si requiere escalado). La model card reporta una concordancia del 97.1% (variante `w8a8`) y del 97.6% (`w8a8e`) con el original en 205 respuestas `noul`.
- Selección entre alternativas acotadas: usar preguntas `choice` de hasta 62 opciones para enrutar peticiones a uno de varios flujos o categorías. La concordancia reportada es del 100.0% (`w8a8`) y 94.9% (`w8a8e`) en 59 respuestas `choice`, con la advertencia de que los cambios se concentran en márgenes muy estrechos.
- Puntuación de candidatos: emplear preguntas `score` para ordenar estados o alternativas. Dato relevante: el tráfico del autor no incluía este tipo de pregunta; solo se evaluó sobre 40 solicitudes inventadas (120 respuestas), con diferencia media de 0.0092 (`w8a8`) y 0.0090 (`w8a8e`).
- Control de acceso o elegibilidad en el borde: desplegar sobre CPU con los kernels enteros, sin GPU, para decidir si una petición pasa un filtro previo, aprovechando el tamaño de 1.0 GB de pesos.
- Procesamiento por lotes de peticiones de decisión con contexto largo: la ventana de hasta 8,192 tokens permite incluir el estado completo; la solicitud más larga medida (7,903 tokens) se resolvió en 525 ms en Radeon AI PRO R9700.
- Evaluación y monitorización fuera de línea: ejecutar `gds check` contra el modelo float32 para medir el desplazamiento de decisiones antes de desplegar, dados los límites por defecto (media 0.01, percentil 99 0.06, máximo 0.15, 1.5% de decisiones cambiadas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (la propia model card indica que no se midieron los benchmarks publicados del original). Los únicos datos de rendimiento son frente al modelo original en float32 y la latencia en hardware concreto:

| Metrica | w8a8 (HIP, R9700) | w8a8e (HIP, R9700) | w8a8 (simulacion entera) | w8a8e (simulacion entera) |
|---|---|---|---|---|
| Diferencia media | 0.0113 | 0.0096 | 0.0097 | 0.0073 |
| Percentil 99 | 0.040 | 0.030 | 0.030 | 0.032 |
| Maximo | 0.044 | 0.031 | 0.045 | 0.036 |
| Decisiones cambiadas | 6 (2.3%), fuera de limites | 8 (3.0%), fuera de limites | 3 (2.2%), fuera de limites | 1 (0.7%) |
| Respuestas evaluadas | 264 (205 noul, 59 choice) | 264 | 135 (38 solicitudes) | 135 |

Decisiones cambiadas por margen del original (ejecución HIP): con margen inferior a 0.03, 5 de 25 en `w8a8` y 7 de 25 en `w8a8e`; con margen 0.03-0.05, 1 de 13 en ambas; con margen 0.05-0.10 y ≥0.10, cero cambios en ambas. En `score` (40 solicitudes inventadas, 120 respuestas): media 0.0092, máximo 0.046 y 3 cambios en `w8a8`; media 0.0090, máximo 0.024 y 3 cambios en `w8a8e`. La ejecución HIP y la simulación difieren entre sí en una media de 0.014 (135 respuestas, 6 decisiones) para `w8a8` y 0.009 (3 decisiones) para `w8a8e`.

| Rendimiento (HIP, Radeon AI PRO R9700) | Valor |
|---|---|
| 87 solicitudes, de una en una | 14.2 s |
| Throughput | 15,501 tokens/s |
| Mediana por solicitud (<1,500 tokens) | 47 ms |
| Solicitud más larga (7,903 tokens) | 525 ms |

## Requisitos de hardware

- Peso en disco: 1.0 GB por archivo `d1q.safetensors` (el repositorio completo ocupa 2.0 GB).
- Inferencia medida en GPU de gama profesional: Radeon AI PRO R9700 vía backend HIP.
- No se han medido: SYCL (Arc Pro B70), CUDA (RTX 4090), Vulkan (B70, R9700, RTX 4090) ni Metal; los kernels correspondientes se compilan desde `kernels/<nombre>/`, por lo que el soporte existe en el proyecto pero sin cifras de precisión ni velocidad publicadas.
- Backend CPU disponible y verificado bit a bit frente a la simulación; no se reportan latencias de CPU.
- Despliegue exclusivamente mediante Glint Decision Server (`gds`), servicio HTTP `POST /v1/systemone`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- VRAM estimada: no disponible; el consumo real en GPU no se detalla en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intern-Decision-0.8B-Glint-d1q (`w8a8` / `w8a8e`) | 0.8B | 8,192 tokens | `d1q.safetensors` (int8), solo Glint | Apache 2.0 | Hugging Face, ejecución solo en Glint |
| internlm/Intern-Decision-0.8B (original) | 0.8B | 8,192 tokens | Peso original en coma flotante; incluye torre de visión | No disponible en la información | Hugging Face |
| Otros modelos de clasificación/decisiones de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos frente a alternativas de otros autores: la model card no incluye benchmarks del original ni comparaciones con terceros.

## Limitaciones y advertencias

- Precisión fuera de límites: tanto `w8a8` como `w8a8e` superan el umbral por defecto de 1.5% de decisiones cambiadas en la ejecución HIP (2.3% y 3.0% respectivamente); `w8a8` también supera la media máxima de 0.01 (0.0113). Solo `w8a8e` en simulación entera cumple (0.7%).
- Los cambios de decisión se concentran en márgenes estrechos del original: la model card recomienda tratar como indecisas las respuestas próximas a un empate, con cualquiera de las dos variantes.
- Tipos de pregunta: no se evaluó `score` con tráfico real; los resultados provienen de 40 solicitudes inventadas.
- No medido: precisión sobre preguntas con respuesta correcta conocida, contextos superiores a 7,903 tokens, backends SYCL, CUDA, Vulkan y Metal, ni solicitudes fuera del tráfico propio del autor.
- Dependencia total de Glint Decision Server: el modelo "solo se ejecuta en Glint"; no es utilizable en otros runtimes.
- Sin visión: esta conversión elimina torre de visión y proyector, aunque el original los incluyera.
- Idiomas: no hay información sobre idiomas soportados; no asumir cobertura multilingüe.
- Licencia Apache 2.0 del repositorio; deben considerarse además las condiciones del modelo base `internlm/Intern-Decision-0.8B` para uso comercial.
- Repositorio recién creado (descargas y likes en 0): ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/Intern-Decision-0.8B-Glint-d1q
- Modelo base: https://huggingface.co/internlm/Intern-Decision-0.8B
- Repositorio Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Revisión fuente del modelo base: `internlm/Intern-Decision-0.8B@42457fafd13d10d0b0d9be46cb30a23caa409994`
