# shgao/rsi-jev-v7.1-vl-3b

## Resumen

rsi-jev-v7.1-vl-3b es un modelo de decisión tipada (typed-decision) de tipo System One, desarrollado por shgao mediante un bucle de auto-mejora de agentes de IA. Se obtiene por ajuste fino completo (no LoRA) del modelo base Qwen/Qwen3.5-4B y se recorta en la capa 20 sin reentrenamiento, lo que da un total de 3.300.154.700 parámetros (3,30B). Resuelve una tarea distinta a la generación de texto: recibe un estado (texto y hasta cuatro imágenes) y una o varias preguntas tipadas (`choice`, `noul`, `score`), y devuelve una probabilidad para cada opción en un único pase forward, sin generar razonamiento ni tokens de salida.

La relevancia del modelo reside en su enfoque de computación adaptativa: incorpora cabezas de salida temprana en las capas 16 y 20, y cada pregunta se responde en la primera profundidad que alcanza suficiente confianza. El parámetro `effort` controla cuántas capas usa ese único pase (16 o 20), no cuántos tokens escribe. Esto lo hace adecuado para escenarios de clasificación y decisión de baja latencia donde no se necesita texto generado, sino una distribución de probabilidad sobre opciones predefinidas.

Esta versión (v7.1-VL) aplica el método de v7.0-VL sobre la trigésima tercera ronda de datos del bucle, con 1.747 fuentes en lugar de 977, e incorpora dos señales de entrenamiento nuevas: un warm-up de tokens enmascarados y un flujo de preguntas con definiciones de opciones intercambiadas entre nombres. Incluye un torre de visión de 0,33B parámetros y habla la API HTTP Jev del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5-4B) con torre de visión, atención prefix-bidirectional, option echo y cabezas de decisión con salida temprana |
| Parametros totales | 3.300.154.700 (3,30B): 20 capas decoder (2,23B), embeddings de tokens (0,64B), torre de visión (0,33B), cabeza principal capa 20 (0,05B), cabeza capa 16 (0,05B) |
| Parametros activos | No aplica (no es MoE); el modelo ejecuta 16 o 20 capas según `effort` |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 6,8 GB; checkpoints autocontenidos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revisión `851bf6e`) y se somete a ajuste fino completo, sin LoRA. La arquitectura conserva el decoder transformer del base, pero introduce varias modificaciones: atención prefix-bidirectional (el prompt y las opciones se atienden mutuamente en ambas direcciones), option echo (la lista de opciones se repite una vez), y cabezas de decisión con salida temprana en las capas 16 y 20 que normalizan sus queries y keys (aux QK-norm) para estabilizar el entrenamiento. La lectura de opciones se hace con tokens propios del modelo. El checkpoint de 3B es el mismo modelo recortado en la capa 20 sin reentrenamiento.

El entrenamiento se organiza en tres fases: primero, trazas de retención con 52.168 filas de cadenas de pensamiento greedy de Qwen3.5-4B cuyas preguntas siguen en el split de entrenamiento; segundo, un warm-up de 1.000 pasos con enmascaramiento del 20% de los tokens de prompt y opciones, predichos desde la posición anterior con atención prefix-bidirectional activa; tercero, una única pasada de entrenamiento de una época con 89.433 pasos de 64 preguntas (5,72M filas: 5,31M extraídas de un corpus de 7,18M filas y 1.747 fuentes, más 410.042 preguntas de imagen vistas dos veces). Una de las señales nuevas de v7.1 es el intercambio de definiciones de opciones entre nombres de opciones.

## Capacidades

- Respuesta a preguntas tipadas `choice`, `noul` y `score` sobre un documento de texto y hasta cuatro imágenes, devolviendo una probabilidad por opción.
- Decisión en un único pase forward sin generación de tokens de razonamiento (modelo System One).
- Computación adaptativa mediante `effort`: selección de 16 o 20 capas según la confianza requerida por pregunta, con profundidad registrada en `usage.depth`.
- Procesamiento multimodal: torre de visión integrada para preguntas sobre imágenes.
- Soporte de la API HTTP Jev para despliegue como servicio.
- No soporta tool calling, function calling ni razonamiento multi-paso generativo, ya que no produce texto.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación documental automatizada: el modelo puede asignar probabilidades a opciones predefinidas (categorías, etiquetas, niveles) sobre un documento de texto en un solo pase, lo que permite umbrales de confianza calibrados y descarte de casos ambiguos.
- Enrutamiento de tickets o consultas: dado un texto de entrada y una lista de opciones de departamento o tipo de incidencia, devuelve la distribución de probabilidad para derivar el caso al flujo correcto con latencia mínima.
- Verificación visual de documentos: con hasta cuatro imágenes y preguntas `choice`, puede comprobar si un formulario, etiqueta o captura cumple ciertas condiciones predefinidas.
- Puntuación de relevancia o calidad (`score`): útil para ordenar candidatos en pipelines de recuperación o moderación, asignando una puntuación probabilística a cada elemento sin generar texto explicativo.
- Control de calidad en producción con presupuesto de cómputo variable: el parámetro `effort` permite usar 16 capas en rutas de baja latencia y 20 capas cuando se requiere mayor precisión, sin cambiar el modelo desplegado.
- Evaluación automática de agentes: al responder preguntas tipadas sobre documentos e imágenes, sirve como componente de decisión en bucles de agentes que necesitan seleccionar entre opciones discretas en lugar de redactar respuestas.
- Sistemas de decisión con imágenes en entornos con recursos limitados: el recorte a 20 capas y 3,30B parámetros reduce el coste de inferencia frente al modelo 4B completo manteniendo un rendimiento cercano (62,36 frente a 63,04 en Decision Index 0.3).

## Benchmarks y rendimiento

| Benchmark | rsi-jev-v7.1-vl-3b | rsi-jev-v7.0-vl-3b | rsi-jev-v7.1-vl-4b |
|---|---|---|---|
| Decision Index 0.3 | 62,36 | 60,01 | 63,04 |
| Decision Index 0.2.1 | 61,12 | 58,84 | 61,93 |
| Pick set (gold3, paired) | +1,81 [+0,85, +2,78] vs v7.0-VL 3B | referencia | +2,60 [+1,66, +3,53] vs v7.0-VL 4B |
| New-domain set, texto | 0,5061 | 0,4984 | 0,5140 (`high`) |
| New-domain set, imágenes | 0,5030 (`auto`) | 0,5201 | 0,5054 (`high`) |
| Image families (6), gold0 | 58,37 (59,20) | no disponible | 61,64 (62,55) |
| BLINK-Twice | 0,388 (regresión desde 0,464) | 0,464 | 0,388 (regresión desde 0,464) |

El pick set se evalúa paquete contra paquete con 133 familias y clave gold3. El 4B se mide en `high` y el 3B en `auto` en el conjunto de nuevo dominio. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo ocupa 6,8 GB, lo que sugiere que en precisión completa (fp16/bf16) los 3,30B parámetros requieren aproximadamente 6,6 GB solo para pesos, más overhead de activaciones y torre de visión.
- GPU recomendadas: no disponibles de forma explícita. Por tamaño, cabría en GPUs consumer con 8-12 GB de VRAM en fp16 y en GPUs profesionales (A100, H100) para despliegues de mayor throughput.
- Cabe en GPU consumer: probablemente sí en modelos con 8 GB o más en fp16, aunque no se confirma en la documentación.
- Opciones de despliegue: el paquete oficial `rsi-jev` con extras `[fast,vision]` (`pip install "rsi-jev[fast,vision] @ git+https://github.com/Shanghua-Gao/RSI-Jev"`) y el comando `rsi-jev serve v7.1-vl-3b`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo ejecuta un único pase de 16 o 20 capas, lo que en principio reduce la latencia frente a modelos generativos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index 0.3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rsi-jev-v7.1-vl-3b | 3,30B | no disponible | 62,36 | Apache 2.0 | Hugging Face |
| rsi-jev-v7.1-vl-4b | 4,69B | no disponible | 63,04 | Apache 2.0 | Hugging Face |
| rsi-jev-v7.0-vl-3b | 3,30B (estimado) | no disponible | 60,01 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,66B | no disponible | no disponible | no disponible | Hugging Face |

La comparación con modelos de la misma categoría (decisión tipada System One) se limita a las versiones anteriores del mismo proyecto, ya que no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: solo devuelve probabilidades sobre opciones predefinidas, por lo que no sirve para tareas de generación libre, resumen o diálogo abierto.
- Regresiones conocidas en v7.1: el rendimiento en BLINK-Twice cae de 0,464 a 0,388, y empeora en preguntas sobre imágenes de nuevo dominio y en familias de imágenes.
- En el conjunto de nuevo dominio con imágenes, el 3B obtiene 0,5030 frente a 0,5201 de v7.0-VL 3B, es decir, retrocede ligeramente.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la calibración de las probabilidades por opción puede no ser fiable fuera de la distribución de entrenamiento.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no se especifican la longitud máxima de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y de las dependencias del paquete `rsi-jev`.
- Para producción es necesario usar el código del repositorio oficial, ya que activa el option echo, la atención prefix-bidirectional y la QK-norm de las cabezas de salida temprana con las que fue entrenado; servirlo con otra pila puede degradar el rendimiento.
- El modelo se creó en el marco de un bucle de auto-mejora de agentes; la reproducibilidad exacta del entrenamiento depende de las recetas y datos publicados en el repositorio del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shgao/rsi-jev-v7.1-vl-3b
- Modelo 4B: https://huggingface.co/shgao/rsi-jev-v7.1-vl-4b
- Repositorio del proyecto: https://github.com/Shanghua-Gao/RSI-Jev
- Registro de versiones: https://github.com/Shanghua-Gao/RSI-Jev/tree/main/versions
- Documentación de la API de servicio: https://github.com/Shanghua-Gao/RSI-Jev/blob/main/serve/README.md
- Código de entrenamiento v7.1: https://github.com/Shanghua-Gao/RSI-Jev/tree/main/train/v7.1/
- Código de entrenamiento v7.0: https://github.com/Shanghua-Gao/RSI-Jev/tree/main/train/v7.0/
- Receta de datos v7.1-VL: https://github.com/Shanghua-Gao/RSI-Jev/blob/main/data/v7.1-vl_recipe/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
