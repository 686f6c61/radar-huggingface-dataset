# netprojects/GLiDE-mlx-8bit

## Resumen

GLiDE-27B es un modelo de decisión desarrollado por Fastino sobre la base de Qwen3.8-27B. A diferencia de un modelo conversacional, GLiDE no genera texto: recibe un estado (texto, JSON o imágenes) y un conjunto de preguntas tipadas (`choice`, `noul` para sí/no, `score`) y devuelve una probabilidad calibrada para cada opción en un único forward pass por pregunta. Esta ficha cubre la conversión a 8 bits en formato MLX publicada por NetProjects (Internet Projects Ltd), pensada para Apple Silicon y distribuida bajo la licencia comunitaria de Fastino.

La arquitectura combina 16 capas de atención completa no causal (que ven el prompt en ambas direcciones) con 48 capas Gated DeltaNet que mantienen su recurrencia, más un mecanismo "midloop" en el que las capas 24-35 y 36-47 se ejecutan dos veces y se mezclan en float32. La respuesta se lee de un cabezal de 255 vías (`readout.safetensors`) aplicado sobre el estado oculto del último token. El resultado es un checkpoint de 26.085.330.160 parámetros y 28,2 GB de pesos que reproduce prácticamente al original en bf16.

Su relevancia es práctica: permite ejecutar un modelo de decisión de 27B en un Mac con Apple Silicon con una latencia de 0,46 s mediana por ítem de JevBench, manteniendo la fidelidad respecto a la implementación de referencia de Fastino. No es un sustituto de un LLM de chat: requiere el servidor `glide-mlx`, ya que las rutas genéricas de `mlx_lm.server` o `mlx_vlm` no implementan ni el readout ni la atención bidireccional.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 16 capas de atención completa no causal + 48 capas Gated DeltaNet, con midloop (capas 24-35 y 36-47 ejecutadas dos veces y mezcladas en float32); base Qwen3.8-27B |
| Parametros totales | 26.085.330.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los prompts evaluados llegan a ~4K tokens) |
| Tipos de cuantizacion | 8-bit MLX affine, group size 64; existe variante 4-bit de 15,3 GB |
| Idiomas soportados | no disponible |
| Licencia | Fastino Community License (licencia "other"); uso comercial con atribución "Built with Fastino GLiDE" y acuerdo aparte si los ingresos anuales superan 10 M USD |
| Formato de pesos | safetensors (MLX), más `readout.safetensors` y `decision_config.json` |
| Vision encoder | Incluido, a precisión original (pipeline image-text-to-text) |
| Tamaño del repo | 56,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B (Apache-2.0) y lo adapta a una tarea de clasificación probabilística sobre opciones discretas. La pila combina capas de atención completa sin máscara causal —de modo que cada token ve todo el prompt en ambas direcciones— con capas Gated DeltaNet que conservan su naturaleza recurrente. El bloque midloop repite las capas 24-35 y 36-47 y mezcla sus salidas en float32, un patrón de profundidad recurrente que aumenta la capacidad efectiva sin añadir parámetros. La cabeza de decisión es un readout lineal de 255 vías sobre el estado oculto del último token, seguido de un softmax sobre las opciones con la temperatura definida en `decision_config.json`.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card tampoco documenta innovaciones de decodificación especulativa ni detalles del proceso de alineación. La conversión a MLX 8-bit preserva el prompt builder y el pipeline de imágenes originales de GLiDE, y mantiene el encoder de visión y el readout a su precisión original para no degradar la calibración.

## Capacidades

- Clasificación de decisión con probabilidades calibradas sobre conjuntos de opciones definidos por el usuario (`choice`).
- Preguntas booleanas (`noul`) con salida probabilística en lugar de una respuesta determinista.
- Preguntas de puntuación (`score`) sobre una escala, también con distribución de probabilidad.
- Procesamiento de estados multimodales: texto libre, JSON estructurado e imágenes.
- Ejecución en un solo forward pass por pregunta, sin generación autorregresiva.
- Integración con Apple Silicon mediante MLX y el servidor `glide-mlx` (API `POST /v1/systemone`).
- Uso desde Python con `GlideMLX.from_pretrained(...)` y `g.decide(state, questions)`.
- Soporte de lotes de preguntas heterogéneas sobre un mismo estado.
- No dispone de tool calling, razonamiento multi-paso generativo ni modo thinking: no es un modelo de agente conversacional.

## Casos de uso

- Triaje de tickets de soporte: dado el texto de una reclamación, preguntar por la intención (`refund`, `exchange`, `info`) y por el tono del cliente (`noul`) en una sola llamada, con probabilidades que permiten enrutar a colas distintas según el umbral de confianza.
- Moderación de contenido con umbral calibrado: enviar el texto o la imagen y obtener la probabilidad de cada categoría de riesgo; la calibración permite fijar cortes operativos sin reentrenar.
- Extracción de señales estructuradas de JSON: clasificar registros de un pipeline (por ejemplo, tipología de incidencia a partir de campos de un pedido) usando el estado JSON nativo del modelo.
- Enrutamiento de documentos con componente visual: clasificar capturas, formularios escaneados o facturas por tipo documental gracias al encoder de visión integrado.
- Evaluación automática de calidad: puntuar respuestas o resúmenes con preguntas `score` y usar la distribución resultante como métrica continua en lugar de una etiqueta discreta.
- Decisión en local sin enviar datos a la nube: al ejecutarse en un Mac con MLX, permite clasificar información sensible (historiales clínicos, contratos) manteniendo los datos en el dispositivo.
- Investigación en calibración y benchmarking: servir como referencia reproducible para comparar modelos de decisión sobre JevBench con la misma API y el mismo formato de preguntas.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en un MacBook Pro M5 Max de 128 GB el 7 de noviembre de 2026:

| Metrica | Resultado |
|---|---|
| Misma respuesta top que el código PyTorch bf16 de Fastino | 203 / 204 preguntas (diferencia media de probabilidad 0,002) |
| Preguntas sí/no y de puntuación idénticas | 132 / 132 |
| JevBench público (231 ítems, v1.2.1, `--adapter typesafe`) | 213 / 231 (easy 48/48 · standard 72/72 · hard 93/111) |
| Tiempo por ítem de JevBench (prompts hasta ~4K tokens) | 0,46 s de mediana |

El conjunto de comparación incluye 72 peticiones con 204 preguntas: estados de texto y JSON de 30 a 1.500 palabras, 12 peticiones con imagen y los tres tipos de pregunta. La única discrepancia frente al código de referencia es un empate exacto en el propio original (margen top-2 de 0,000). No se han publicado resultados de MMLU, HumanEval ni GSM8K, que además no aplican a la naturaleza del modelo.

## Requisitos de hardware

- VRAM/unified memory estimada: 28,2 GB de pesos en 8 bits; el repo completo ocupa 56,3 GB. Con overhead de activaciones y encoder de visión, conviene disponer de al menos 40-48 GB de memoria unificada para prompts largos.
- Variante 4-bit: 15,3 GB de pesos, apta para equipos con 24-32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M-series Max y Ultra). No está pensado para CUDA; para A100/H100 habría que usar los pesos originales en PyTorch.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada suficiente; no se documenta soporte para RTX 4090 u otras GPU discretas en esta conversión.
- Despliegue: servidor `glide-mlx` v0.2.0 o superior (`python -m glide_mlx.server --model glide-mlx-8bit --port 8790`). No usar `mlx_lm.server` ni llamadas genéricas a `mlx_vlm`: no implementan el readout de 255 vías ni la atención bidireccional.
- Latencia: 0,46 s de mediana por ítem de JevBench en M5 Max de 128 GB con prompts de hasta ~4K tokens. No se publica throughput agregado ni latencia para lotes grandes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/GLiDE-mlx-8bit | 26,1B | no disponible | Decisión probabilística, multimodal, MLX 8-bit | Fastino Community | Hugging Face |
| netprojects/GLiDE-27B-MLX-4bit | 26,1B | no disponible | Igual, cuantizado a 4 bits (15,3 GB) | Fastino Community | Hugging Face |
| fastino/GLiDE-27B | 27B | no disponible | Original en PyTorch (bf16), referencia de calibración | Fastino Community | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | LLM generativo base | Apache-2.0 | Hugging Face |

La comparación con LLMs generativos no es directa: GLiDE no produce texto y su métrica natural es la calibración de probabilidades, no el rendimiento en benchmarks generativos. Frente a la variante 4-bit, el 8-bit ofrece mayor fidelidad al original a costa de duplicar el espacio en disco y memoria.

## Limitaciones y advertencias

- No es un modelo de chat: no genera texto, no soporta tool calling ni razonamiento multi-paso; usarlo como LLM produce resultados incorrectos.
- Requiere el servidor `glide-mlx`; las rutas genéricas de MLX no cargan el readout ni aplican la atención no causal, lo que invalida las respuestas.
- Solo se distribuye para Apple Silicon; no hay pesos GGUF ni soporte CUDA en esta conversión.
- La licencia Fastino Community exige mostrar "Built with Fastino GLiDE" en uso comercial y firmar un acuerdo aparte si la entidad supera 10 M USD de ingresos anuales.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento fuera del dominio de JevBench; la calibración puede degradarse en distribuciones alejadas de los datos de entrenamiento.
- Riesgo de alucinación estructuralmente distinto al de un LLM: el modelo no inventa texto, pero puede asignar alta probabilidad a opciones incorrectas si las definiciones de las preguntas son ambiguas.
- La longitud máxima de contexto no está publicada; los resultados de latencia se midieron con prompts de hasta ~4K tokens.
- Esta conversión no está afiliada a Fastino; los problemas de la cuantización deben reportarse a NetProjects, no al autor original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/GLiDE-mlx-8bit
- Modelo base: https://huggingface.co/fastino/GLiDE-27B
- Variante 4-bit: https://huggingface.co/netprojects/GLiDE-27B-MLX-4bit
- Servidor glide-mlx: https://github.com/internet-projects/glide-mlx
- NetProjects: https://netprojects.com
- Colección de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Todos los modelos de NetProjects: https://huggingface.co/netprojects
