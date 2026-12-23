# TreyPrograms/HAVOC-1B-A400M-GGUF

## Resumen

HAVOC-1B-A400M-GGUF es un ajuste fino (fine-tune) del modelo base ibm-granite/granite-3.1-1b-a400m-instruct de IBM, publicado por el usuario TreyPrograms en formato GGUF para su ejecución con llama.cpp. El modelo conserva la arquitectura Mixture of Experts (MoE) del original: 1.000 millones de parámetros totales con 400 millones activos por token, 24 capas, 32 expertos por capa y enrutamiento top-8. La modificación se realizó mediante LoRA (r=32) sobre adaptadores de atención y del experto compartido, manteniendo congelados los expertos enrutados.

El modelo se presenta como un asistente conversacional generalista para chat, razonamiento y código, orientado a respuestas directas sin bloques de razonamiento intermedio (sin etiquetas think), y diseñado para ejecutarse en dispositivos con recursos limitados como teléfonos móviles. Su relevancia práctica reside en que ofrece un paquete GGUF cuantizado en múltiples niveles (desde F32 hasta Q1_0) con un tamaño recomendado de Q6_K de aproximadamente 1,1 GB, lo que facilita el despliegue local en hardware muy modesto.

No obstante, conviene señalar que el ajuste se realizó sobre un conjunto de datos muy reducido (504 filas) durante 5 épocas con un entrenador propio en PyTorch puro sobre Google Colab, por lo que el alcance real de las mejoras respecto al modelo base no está documentado con benchmarks. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, 24 capas, 32 expertos por capa, enrutamiento top-8 |
| Parametros totales | 1B (1.000 millones), según la model card; el recuento no está verificado |
| Parametros activos | 400M (400 millones) por token |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa `-c 2048` |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Granite 3.1 1B-A400M de IBM: 24 capas transformer con 32 expertos por capa y enrutamiento top-8, con embeddings compartidos (tied embeddings) y 1.000 millones de parámetros totales de los cuales 400 millones se activan por token. Esta configuración separa la capacidad total de almacenamiento (grande) de la carga computacional por token (pequeña), lo que reduce el coste de inferencia manteniendo una huella de parámetros amplia.

El ajuste se realizó mediante LoRA con rango 32 aplicado sobre los adaptadores de atención y del experto compartido, dejando congelados los expertos enrutados. El conjunto de entrenamiento consta de 504 filas distribuidas en identidad (44), razonamiento (210), código (95), general (90), multimodal (50) y hechos (15), entrenadas durante 5 épocas con un entrenador propio en PyTorch puro (sin transformers ni peft) ejecutado en Google Colab. No se documenta el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO. El formato de chat empleado es el formato de roles de Granite, con respuestas directas sin bloques de razonamiento. El modelo fue entrenado para razonar sobre imágenes, tablas y capturas de pantalla descritas textualmente, pero es un modelo de texto y no procesa imágenes directamente.

## Capacidades

- Generación de texto conversacional en formato multi-turno con el formato de roles de Granite.
- Razonamiento general y respuesta a preguntas, según la distribución del dataset de ajuste (210 filas de razonamiento).
- Generación y asistencia de código (95 filas de código en el dataset de ajuste).
- Razonamiento sobre contenido multimodal descrito en texto (imágenes, tablas, capturas), sin capacidad de visión nativa.
- Respuestas directas sin bloques de razonamiento intermedios (sin etiquetas think).
- Capacidad multilingüe: no documentada en la model card.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el autor menciona modelos hermanos orientados a agentes, pero no atribuye esa capacidad a HAVOC.

## Casos de uso

- Asistente conversacional en dispositivos móviles: con cuantización Q6_K (~1,1 GB) o Q4_K_M (~822 MB), el modelo cabe en memoria de un smartphone moderno y permite chat local sin conexión, que es el objetivo declarado del autor.
- Prototipado rápido de chatbots en local: mediante `llama-cli` o `llama-server` de llama.cpp, se puede levantar un endpoint compatible con la API de OpenAI en cuestión de minutos para pruebas de integración.
- Generación de código en entornos con recursos limitados: el ajuste incluye 95 filas de código y el modelo puede asistir en tareas de autocompletado o explicación de fragmentos en equipos sin GPU dedicada.
- Educación y experimentación con arquitecturas MoE: al ser un MoE de 1B/400M activos en GGUF, sirve para estudiar el comportamiento de enrutamiento top-8 y comparar cuantizaciones en un entorno controlado.
- Razonamiento sobre descripciones de imágenes o tablas: en pipelines donde un modelo de visión externo genera una descripción textual, HAVOC puede procesar esa descripción y responder preguntas sobre ella (el autor lo entrenó para este escenario, aunque el modelo no ve imágenes).
- Evaluación de cuantizaciones extremas: el repositorio incluye Q2_0 y Q1_0, útiles para medir el deterioro de calidad en cuantizaciones agresivas con fines de investigación.
- Despliegue en entornos air-gapped: al ser un único archivo GGUF con licencia Apache 2.0, se puede distribuir y ejecutar en sistemas aislados sin dependencias de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para Q6_K y 822 MB para Q4_K_M, según los tamaños indicados en la model card; el resto de cuantizaciones no tienen tamaño documentado.
- GPU recomendadas: no se especifican en la model card; por el tamaño del modelo, cualquier GPU consumer con al menos 2 GB de VRAM es suficiente, y también es viable la ejecución en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM (por ejemplo, GTX 1050 Ti, RTX 3050, RTX 4060) y en smartphones, que es el objetivo declarado.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extensión cualquier runtime compatible con GGUF como Ollama o LM Studio; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles; el autor afirma que está "built to run fast on a phone" pero no aporta mediciones.
- Comando de ejemplo documentado: `llama-cli -hf TreyPrograms/HAVOC-1B-A400M-GGUF:Q6_K -c 2048 -t 4 --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HAVOC-1B-A400M-GGUF | 1B totales / 400M activos (MoE) | No disponible (ejemplo con 2048) | Apache 2.0 | GGUF | Fine-tune LoRA de Granite 3.1 1B-A400M sobre 504 filas |
| ibm-granite/granite-3.1-1b-a400m-instruct | 1B totales / 400M activos (MoE) | No disponible en la información proporcionada | Apache 2.0 | safetensors (formato original de IBM) | Modelo base oficial de IBM; HAVOC parte de él |
| Modelos MoE pequeños de la misma categoría (p. ej. alternativas de 1-2B con activación reducida) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada |

La comparación directa más relevante es con el modelo base de IBM: HAVOC añade un ajuste LoRA sobre identidad, razonamiento, código y otros dominios, pero no se han publicado métricas que cuantifiquen la mejora o el posible deterioro respecto al original.

## Limitaciones y advertencias

- El ajuste se realizó sobre solo 504 filas de entrenamiento, lo que limita la generalización y puede provocar sobreajuste a los ejemplos concretos del dataset.
- No hay benchmarks publicados, por lo que no se puede verificar el rendimiento real frente al modelo base ni frente a alternativas.
- Riesgo de alucinación: como todo modelo de 1B parámetros, la probabilidad de generar información incorrecta es alta, especialmente en dominios no cubiertos por el ajuste.
- El modelo es de texto: aunque fue entrenado para razonar sobre descripciones de imágenes, tablas y capturas, no procesa imágenes directamente.
- Idiomas soportados no documentados; no se garantiza un buen rendimiento fuera del inglés.
- El recuento de parámetros no está verificado por la plataforma (el propio repositorio lo advierte).
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción ni validación por la comunidad.
- El entrenamiento se realizó con un entrenador propio en PyTorch puro sobre Colab, sin documentar hiperparámetros completos ni reproducibilidad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El tamaño del repositorio es de 19,1 GB debido a la inclusión de múltiples cuantizaciones, incluidas F32 y F16 de gran tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/TreyPrograms/HAVOC-1B-A400M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.1-1b-a400m-instruct
- Repositorio de llama.cpp (runtime recomendado): https://github.com/ggerganov/llama.cpp
