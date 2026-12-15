# XingChen-AGI/Xing-VL2.0-Decision-20261215

## Resumen
Xing-VL2.0-Decision-20261215 es un modelo multimodal de clasificación por elección múltiple desarrollado por XingChen-AGI, afinado a partir del backbone Qwen/Qwen3.8-27B. Su función no es generar texto libre, sino seleccionar una respuesta entre una lista de hasta 255 opciones a partir de una a cuatro imágenes, una pregunta y contexto opcional, devolviendo el código de la opción elegida, su texto y una probabilidad por candidato.

El modelo resuelve tareas de decisión visual cerrada —preguntas de opción múltiple sobre imágenes, OCR, clasificación de contenido y evaluación de interfaces— con una arquitectura de backbone transformer multimodal con capas de atención bidireccional completa y recurrencia delta con compuertas. Con 26.085.330.160 parámetros en BF16, un presupuesto de entrada de 32.768 tokens y hasta 1.638.400 píxeles por imagen, se posiciona como una alternativa especializada frente a modelos generativos generalistas para pipelines de evaluación y moderación donde se requiere una respuesta categórica y una distribución de probabilidad calibrada.

Su relevancia actual radica en que reporta una puntuación agregada de 83,8415 en el Decision Index 0.3 Public Vision Suite, respondiendo 12.210 preguntas en 11 benchmarks, con licencia Apache 2.0 y pesos completos publicados en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone Qwen3.8-27B; capas de atención bidireccional completa con SDPA y recurrencia delta con compuertas original; clasificador de pooling del último token con lectura lineal de 255 vías |
| Parámetros totales | 26.085.330.160 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens de presupuesto de entrada |
| Tipos de cuantización | No disponible (los pesos se publican en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo parte del backbone Qwen/Qwen3.8-27B en BF16 y lo adapta a una tarea de clasificación cerrada. Las capas de atención son bidireccionales y de atención completa con SDPA, combinadas con una recurrencia delta con compuertas. La cabeza de clasificación aplica pooling sobre el último token y una lectura lineal de 255 vías, de la que se toman las N primeras puntuaciones para N opciones. Se aplica un blending de peso 0,25 en las capas repetidas 24–35 y 36–47 (indexadas desde cero). La regla de decisión combina una temperatura por pasada de 0,9020229703670294 con fusión condicional de puntuaciones y softmax.

El procesamiento de imagen trabaja con un mínimo de 409.600 píxeles en la vista base y 1.310.720 píxeles en la revisión de detalle, con un máximo de 1.638.400 píxeles por imagen. El OCR en línea utiliza PP-OCRv6 small con límite de lado de 960 píxeles, confianza mínima de 0,30 y hasta 1.024 tokens de OCR. La política de inferencia puede comparar puntuaciones de imagen con puntuaciones solo de texto, invertir el orden de las opciones o revisar una imagen espejada, desenfocada o de mayor resolución; los pares de movimiento de cámara siguen una ruta separada que omite el OCR. La pregunta se inserta antes de las imágenes y de nuevo antes de las opciones. El umbral de revisión por defecto es 0,85. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades
- Clasificación visual de opción múltiple con 1 a 255 opciones dentro del límite de contexto; con una sola opción la probabilidad es siempre 1.
- Respuesta binaria mediante dos opciones, por ejemplo `["Yes", "No"]`.
- Procesamiento de una a cuatro imágenes por consulta, con contexto textual opcional en el campo `state`.
- OCR integrado en línea con PP-OCRv6 small para extraer texto de documentos e infografías.
- Devolución de código de opción, texto de respuesta y probabilidad por cada candidato.
- Evaluación de interfaces y elementos de página (benchmark Mind2Web).
- Clasificación de contenido para moderación (Hateful Memes).
- Interfaz Python (`XingDecision`) y flujo JSONL por línea para procesamiento en streaming.
- No genera texto libre, coordenadas ni cajas delimitadoras.

## Casos de uso
- Moderación de contenido visual: el modelo clasifica memes e imágenes con texto en categorías predefinidas (por ejemplo, hateful / not hateful) devolviendo probabilidad por clase, lo que permite fijar umbrales de revisión humana en pipelines de confianza y seguridad.
- Extracción de información de documentos (KIE): con OCR en línea y hasta 1.024 tokens de OCR, responde preguntas de opción múltiple sobre recibos y formularios (CORD, FUNSD), útil para validación automática de campos extraídos.
- Evaluación de agentes sobre interfaces: en tareas tipo Mind2Web, el modelo elige entre elementos candidatos de una página a partir de una captura, sirviendo como componente de decisión en agentes de navegación web.
- Control de calidad en líneas de inspección: preguntas cerradas sobre imágenes de producto o vehículos (por ejemplo, "¿qué vehículo está más cerca de la cámara?") permiten clasificar incidencias sin necesidad de un modelo generativo.
- Enrutamiento y triaje de tickets con captura adjunta: el modelo selecciona la categoría correcta entre un conjunto de hasta 255 etiquetas, aprovechando el contexto textual opcional para incorporar el historial del ticket.
- Evaluación comparativa de modelos de visión: al devolver probabilidades por opción y permitir invertir el orden de las opciones o comparar con puntuaciones solo de texto, es adecuado para detectar sesgos de posición y medir calibración en suites de benchmark.
- Análisis de gráficos e infografías: con la revisión de detalle a 1.310.720 píxeles y OCR, responde preguntas de opción múltiple sobre figuras y tablas (CharXiv, InfographicVQA).

## Benchmarks y rendimiento

| Benchmark | Preguntas | Accuracy | Skill | Peso |
|---|---:|---:|---:|---:|
| CV-Bench | 2.038 | 90,92 % | 85,02 % | 1,00 |
| BLINK | 961 | 89,28 % | 83,41 % | 1,00 |
| RealWorldQA | 589 | 87,61 % | 79,75 % | 1,00 |
| CharXiv | 532 | 88,53 % | 84,71 % | 1,00 |
| InfographicVQA | 244 | 99,59 % | 99,45 % | 1,00 |
| Mind2Web | 973 | 94,04 % | 92,05 % | 1,00 |
| Winoground | 800 | 95,12 % | 90,25 % | 1,00 |
| KIE (CORD+FUNSD) | 2.465 | 95,98 % | 93,39 % | 1,00 |
| Moderation (Hateful Memes) | 1.213 | 85,16 % | 70,32 % | 1,00 |
| R-Bench-M | 665 | 59,40 % | 51,27 % | 0,50 |
| MMMU-Pro vision | 1.730 | 59,77 % | 53,86 % | 0,25 |
| Public Vision Index | 12.210 | — | 83,8415 | 9,75 |

La accuracy cuenta opciones correctas y el skill ajusta por el nivel de azar de cada benchmark. El índice es 100 veces la media ponderada de los valores de skill recortados. La fila de moderación mide clasificación sobre Hateful Memes y sus escalas de accuracy y skill son distintas. La puntuación es autodeclarada por el autor; el split privado lo evalúan por separado los mantenedores del benchmark.

## Requisitos de hardware
- Entorno de referencia probado: Linux, Python 3.12, una GPU NVIDIA A800 de 80 GB por proceso, CUDA 13.0, PyTorch 2.14.0, torchvision 0.29.0 y FlashAttention 2.8.3.post2.
- El repositorio ocupa 52,2 GB, por lo que el checkpoint en BF16 requiere del orden de 52 GB de almacenamiento y una VRAM comparable a la del modelo completo más las activaciones; no se han publicado cifras de VRAM para cuantizaciones reducidas.
- No hay datos publicados sobre ejecución en GPU de consumo (RTX 4090 u otras); por el tamaño del checkpoint en BF16, no cabe en tarjetas de 24 GB sin cuantización, y no se ofrecen pesos cuantizados en el repositorio.
- Despliegue: el autor indica explícitamente que se use la clase `XingDecision` de `xing_decision.py`; un bucle de generación causal cambia la máscara de atención y no reproduce este clasificador. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones soportadas.
- Interfaz de servicio: proceso Python persistente para reutilizar los pesos cargados, o modo JSONL (un objeto por línea) para flujos de peticiones.
- Latencia y throughput: no disponibles. El campo `calls` del resultado cuenta las pasadas de puntuación realizadas por la política de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xing-VL2.0-Decision-20261215 | 26,09 B | 32.768 tokens | Clasificación visual de opción múltiple (1–255 opciones) | Apache 2.0 | Hugging Face, pesos safetensors |
| Qwen/Qwen3.8-27B (modelo base) | ~27 B | No disponible | Generación multimodal | No disponible en la información proporcionada | Hugging Face |
| Alternativas de clasificación visual cerrada | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias
- El modelo solo admite clasificación de opción múltiple sobre imágenes: no genera texto, coordenadas ni cajas delimitadoras, lo que lo inhabilita para tareas de grounding, detección o respuesta abierta.
- Un bucle de generación causal estándar no reproduce el comportamiento del clasificador; es obligatorio usar la clase `XingDecision` y la política de inferencia incluida.
- La puntuación de 83,8415 en el Decision Index es autodeclarada; el split privado se evalúa por separado y puede diferir.
- Los resultados en MMMU-Pro vision (59,77 % de accuracy, 53,86 % de skill) y R-Bench-M (59,40 % de accuracy, 51,27 % de skill) son notablemente inferiores al resto de benchmarks, lo que indica menor fiabilidad en razonamiento visual complejo y en tareas de R-Bench-M.
- El umbral de revisión por defecto (0,85) activa pasadas adicionales de puntuación; en producción conviene ajustarlo según el coste de latencia aceptable.
- El OCR en línea tiene límites concretos (lado de 960 píxeles, confianza mínima 0,30, 1.024 tokens), por lo que textos pequeños o de baja calidad pueden no extraerse.
- No se han publicado datos sobre sesgos, idiomas soportados ni composición del dataset de entrenamiento, lo que limita la evaluación de riesgos de alucinación y de sesgo en dominios sensibles como la moderación.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni términos de uso aceptable por parte del autor.
- El repositorio no incluye pesos cuantizados, lo que restringe el despliegue a hardware con VRAM suficiente para BF16.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/XingChen-AGI/Xing-VL2.0-Decision-20261215
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Decision Index kit (commit fijado): https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- Archivo de configuración de decisiones: https://huggingface.co/XingChen-AGI/Xing-VL2.0-Decision-20261215/blob/main/decision_config.json
