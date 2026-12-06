# SakuraYuyuko/Sors-2B

## Resumen

Sors-2B es un modelo de decisión de 2.213.817.152 parámetros desarrollado por SakuraYuyuko (repositorio madousho-ai) y afinado a partir de Qwen/Qwen3.5-2B-Base. En lugar de generar texto libre, el modelo recibe un estado (texto, JSON o imágenes) junto con un conjunto de preguntas tipadas y devuelve, para cada opción permitida de cada pregunta, una probabilidad calibrada mediante softmax restringido al menú de esa pregunta. Esto elimina por completo el parseo de salida y los fallos de formato típicos de los LLM generativos en tareas de clasificación y enrutamiento.

La arquitectura reutiliza el backbone de texto de Qwen3.5-2B-Base con ajuste fino completo y congela el codificador visual de 24 bloques del modelo base, de modo que las imágenes del estado se codifican en el prefijo compartido y todas las ramas de opción las leen. Cada opción se puntúa de forma independiente mediante una cabeza escalar sobre el estado oculto final normalizado en el token `Answer:`, lo que hace que reordenar el menú solo reordene las puntuaciones, sin alterar la decisión.

Es relevante ahora porque ofrece una alternativa determinista y estructurada a los LLM generativos para enrutamiento de intenciones, ranking de opciones y decisiones tipadas, con soporte de hasta 255 opciones por pregunta sin reentrenamiento, licencia Apache-2.0 y capacidad multimodal, todo en un tamaño que cabe en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (backbone Qwen3.5-2B-Base) con codificador visual congelado de 24 bloques y cabeza escalar por opción |
| Parametros totales | 2.213.817.152 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el servidor de referencia usa `--max-tokens 16384`) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 para backbone y vision, FP32 para la cabeza escalar) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 4,43 GB) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de decisión tipada: cada pregunta se convierte en un prefijo compartido (estado seguido de la pregunta) más un sufijo corto por opción con el formato `Option: <|D1|> <texto de opción>` y `Answer:`. El prefijo se codifica una sola vez y se comparte entre todas las ramas, de modo que ninguna rama ve las demás opciones. Una cabeza escalar sobre el estado oculto final normalizado en `Answer:` produce una puntuación por opción, y la salida es una softmax restringida al menú de esa pregunta, con hasta 255 opciones definidas por petición sin reentrenamiento. El backbone y la cabeza se entrenan conjuntamente desde el primer paso sobre esa softmax; las preguntas ambiguas se entrenan hacia una distribución de probabilidad, la mitad de las preguntas ocultan las descripciones de opción y la mitad de los menús añaden una opción "none of these". El codificador visual de Qwen3.5-2B-Base (24 bloques) permanece congelado y empaquetado tal cual.

El entrenamiento usa exclusivamente un dataset sintético propio, synth-intents-v6.2, con 71.684 preguntas de sí/no, opción nombrada y puntuación ordenada en 34 dominios, en inglés y chino. Incluye 8.000 preguntas con 30 o más opciones (menús de intención) y 6.694 preguntas de sí/no escritas por programa sobre hechos verificables en estado estructurado (cabeceras y cuerpos de correo, registros de operaciones y pedidos), donde el tono del mensaje se sortea de forma independiente al hecho para forzar la lectura de campos en lugar de la impresión general. Cada pregunta se ve una sola vez (1.056 pasos con batch 72), lo que mantiene la confianza cerca de la precisión y preserva más conocimiento general del modelo base. Se entrenaron tres semillas (0, 1 y 2) con los mismos datos y ajustes; los pesos publicados corresponden a la semilla 1. Los conjuntos de evaluación no participan en el entrenamiento y se verificó que no hay texto idéntico tras normalización contra MASSIVE, JevBench, una muestra de 3.000 ítems del Decision Index, Banking77 y BoolQ.

## Capacidades

- Decisión tipada: devuelve una probabilidad por cada opción permitida de cada pregunta, con softmax restringida al menú de esa pregunta.
- Tres tipos de respuesta: `choice` (opción, confianza y probabilidades), `score` (puntuación esperada, confianza, leyenda y probabilidades) y `noul` (probabilidad de verdadero para preguntas de sí/no).
- Entrada multimodal: acepta el estado como texto, JSON o imágenes, codificadas por el codificador visual congelado en el prefijo compartido.
- Menús de hasta 255 opciones por pregunta sin reentrenamiento, con independencia del orden de las opciones.
- Soporte de opción "none of these" cuando el menú la incluye.
- Clasificación y enrutamiento de intenciones en 34 dominios, en inglés y chino.
- Verificación de hechos en estado estructurado (dominios de correo, dominios registrados, acortadores de URL, límites numéricos, comparación de fechas).
- Sin generación de texto libre ni parseo de salida: la respuesta es directamente estructurada.
- API compatible con el formato de petición y respuesta Jev / SystemOne (`POST /v1/systemone`).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de intenciones en atención al cliente: el modelo recibe el mensaje del usuario como estado y un menú de intenciones (cancelar suscripción, restablecer contraseña, etc.) y devuelve la probabilidad de cada una, lo que permite derivar al departamento correcto sin parsear texto generado.
- Clasificación de tickets y correos con verificación de hechos: las 6.694 preguntas de hechos sobre cabeceras y cuerpos de correo permiten comprobar si el remitente y el enlace comparten dominio registrado, si la dirección es de un servicio público gratuito o si un número supera un límite, leyendo los campos en lugar del tono del mensaje.
- Moderación y triaje de contenido multimodal: al aceptar imágenes en el estado, puede clasificar capturas o documentos escaneados contra un menú de categorías predefinido, con una probabilidad por categoría.
- Puntuación ordenada de opciones: con preguntas de tipo `score` devuelve la puntuación esperada y su leyenda, útil para ranking de candidatos, priorización de leads o selección de respuestas en un sistema de recomendación.
- Enrutamiento en agentes y pipelines: al no generar texto libre, la salida es directamente consumible por un orquestador, lo que reduce los fallos de formato en cadenas de decisión automáticas.
- Extracción de decisiones en aplicaciones multilingües inglés-chino: cubre los dos idiomas de entrenamiento para sistemas de soporte y back-office en ambos mercados.
- Clasificación con menús grandes: los menús de 30 o más opciones (8.000 ejemplos de entrenamiento) permiten seleccionar entre decenas de intenciones o productos sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos publicados: 4,43 GB en `model.safetensors` (backbone y vision en BF16, cabeza escalar en FP32), sobre un repo de 20,3 GB.
- Entorno de referencia probado por el autor: una única A100 40GB con `torch` 2.14 y `transformers` 5.17.
- VRAM estimada para inferencia: no disponible de forma oficial; los 4,43 GB de pesos en BF16 sugieren que el modelo puede caber en GPUs de consumo con 8 GB o más, aunque no se documenta una estimación oficial.
- GPU recomendadas: A100 40GB (configuración probada); el tamaño reducido hace plausible su uso en RTX 4090 y otras GPUs de consumo, sin datos oficiales de rendimiento.
- Opciones de despliegue: runtime SORS del repositorio `madousho-ai/sors` mediante `scripts/serve.py`, que expone `POST /v1/systemone`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sors-2B | 2.213.817.152 | No disponible | Decisión tipada con probabilidades por opción, multimodal | Apache-2.0 | Hugging Face y runtime SORS |
| Qwen/Qwen3.5-2B-Base | No disponible | No disponible | LLM generativo base | No disponible en la información | Hugging Face |
| Alternativas de clasificación de texto de tamaño similar | No disponible | No disponible | Clasificación generativa o discriminativa | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Solo admite inglés y chino; no se documenta soporte de castellano ni de otros idiomas.
- No genera texto libre: no es adecuado para tareas de generación, resumen o diálogo abierto.
- El conocimiento general puede degradarse respecto al modelo base por el ajuste fino, aunque el entrenamiento de una sola pasada busca preservarlo.
- Riesgo de alucinación en el sentido de asignar alta probabilidad a opciones incorrectas cuando el estado es ambiguo o está fuera de los 34 dominios de entrenamiento; la calibración se validó solo en los conjuntos del autor.
- Dependencia de un runtime propio (`sors`) y de la API Jev / SystemOne; no hay soporte documentado en ecosistemas estándar como vLLM, llama.cpp u Ollama.
- El dataset de entrenamiento es sintético y aún no se ha publicado (synth-intents-v6.2 "to be open-sourced once it is cleaned up"), lo que limita la reproducibilidad.
- El codificador visual está congelado, por lo que la calidad en imágenes depende enteramente de Qwen3.5-2B-Base.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B-Base.
- El repositorio tiene 111 descargas y 0 likes, con fecha de creación en 2026-10-08; la madurez y el soporte de la comunidad son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SakuraYuyuko/Sors-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio de código: https://github.com/madousho-ai/sors
- Diagrama de arquitectura: https://raw.githubusercontent.com/madousho-ai/sors/main/docs/sors-architecture.svg
