# RobustDwn/Qwen3.5-4B-Heretic-MLX-mxfp4

## Resumen

Qwen3.5-4B-Heretic-MLX-mxfp4 es una cuantización en formato MLX (mxfp4, 4 bits) del modelo abliterado coder3101/Qwen3.5-4B-heretic, a su vez derivado de Qwen/Qwen3.5-4B. Lo publica el usuario RobustDwn en Hugging Face y está pensado para ejecutarse en Apple Silicon mediante la librería MLX, con soporte de pipeline image-text-to-text (visión y texto). El objetivo del modelo es ofrecer una variante sin los mecanismos de rechazo del modelo original, manteniendo el resto de capacidades y con una divergencia KL mínima respecto al original.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo multimodal de 4.000 millones de parámetros en hardware Apple con un peso de repositorio de 2,4 GB; por otro, documenta el proceso de abliteración con métricas concretas (divergencia KL de 0,0406 y reducción de rechazos de 94/100 a 4/100 según el autor). El modelo soporta modo de razonamiento con etiquetas think, desactivado por defecto, y está etiquetado para inglés y chino.

Al tratarse de una cuantización de un modelo derivado, conviene evaluar con cautela tanto la pérdida por cuantización como el efecto de la abliteración sobre la calidad en tareas sensibles. La licencia declarada es Apache 2.0, heredada del modelo base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de capas y atención no disponibles |
| Parametros totales | 4B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | mxfp4 (4 bits) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx, mlx-vlm 0.3.12) |

Otros datos relevantes: tamaño del repositorio de 2,4 GB, pipeline image-text-to-text, modelo base coder3101/Qwen3.5-4B-heretic, creado y actualizado el 24 de diciembre de 2026.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original (número de capas, tipo de atención, configuración del componente visual ni longitud de contexto). Se sabe que Qwen3.5-4B es un modelo multimodal de la familia Qwen3.5, con soporte de entrada de imagen y texto, y que esta versión ha sido convertida a formato MLX desde coder3101/Qwen3.5-4B-heretic mediante mlx-vlm 0.3.12, y cuantizada a mxfp4 (4 bits).

El proceso de modificación respecto al modelo original es una abliteración realizada con Heretic v1.2.0 mediante supresión multidireccional de rechazos. El autor reporta una divergencia KL de 0,0406 frente al original y una tasa de rechazos de 4/100 frente a 94/100 del original, medidas sobre un conjunto de evaluación no especificado. No se aportan datos sobre tokens de entrenamiento, composición del dataset, ni sobre fases de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes (pipeline image-text-to-text): el modelo acepta entradas de imagen y texto.
- Modo de razonamiento (thinking) con etiquetas think, desactivado por defecto; el autor recomienda parámetros de muestreo distintos según el modo (thinking o instruct) y el tipo de tarea.
- Razonamiento y tareas de codificación: el autor incluye ajustes de muestreo específicos para tareas de programación precisas (por ejemplo, WebDev).
- Comportamiento sin rechazos: la abliteración reduce las negativas del modelo original (4/100 frente a 94/100 según la medición del autor).
- No se documenta soporte explícito de tool calling, function calling ni uso agente en la información disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantización mxfp4 (repositorio de 2,4 GB) permiten ejecutar el modelo en equipos Apple sin GPU dedicada, usando mlx-vlm para el pipeline de imagen y texto.
- Asistentes conversacionales multilingües inglés-chino: el modelo está etiquetado para ambos idiomas y su formato conversacional permite integrarlo en aplicaciones de chat.
- Análisis de imágenes con descripción y preguntas: al ser un modelo image-text-to-text, se puede emplear para generar descripciones, responder preguntas sobre capturas o extraer información de documentos escaneados.
- Generación de código asistida: el autor proporciona parámetros de muestreo recomendados para tareas de codificación precisas, lo que permite usarlo como asistente de programación en local.
- Investigación sobre seguridad y alineación: la variante abliterada, con métricas de divergencia KL y tasa de rechazos publicadas, sirve para estudiar el efecto de la supresión de rechazos en modelos de 4B.
- Prototipado de aplicaciones multimodales sin conexión: gracias a su tamaño reducido y su formato para MLX, es adecuado para demos y pruebas de concepto en entornos sin acceso a la nube.
- Evaluación de cuantización mxfp4: útil para comparar la degradación de calidad de una cuantización de 4 bits frente al modelo en precisión completa en tareas de texto e imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de evaluación proporcionado por el autor es la comparación de abliteración frente al modelo original Qwen/Qwen3.5-4B:

| Metrica | Este modelo | Modelo original (Qwen/Qwen3.5-4B) |
|---|---|---|
| Divergencia KL | 0,0406 | 0 (por definición) |
| Rechazos | 4/100 | 94/100 |

No se especifica el conjunto de evaluación usado para medir los rechazos.

## Requisitos de hardware

- Tamaño del repositorio: 2,4 GB en formato MLX mxfp4 (4 bits). La VRAM o memoria unificada necesaria para inferencia no está publicada; como referencia, los pesos ocupan aproximadamente esos 2,4 GB y hay que sumar la memoria del contexto y del componente de visión.
- Diseñado para Apple Silicon mediante MLX y mlx-vlm (versión 0.3.12 usada en la conversión). No se indica compatibilidad con GPUs NVIDIA.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la información disponible.
- Opciones de despliegue: MLX (librería declarada). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El autor incluye parámetros de muestreo recomendados por modo (thinking e instruct) y advierte de que un presence_penalty alto puede provocar mezcla de idiomas y una ligera caída de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| RobustDwn/Qwen3.5-4B-Heretic-MLX-mxfp4 | 4B | No disponible | MLX mxfp4 (4 bits) | Apache 2.0 | Abliterado, multimodal, para Apple Silicon |
| coder3101/Qwen3.5-4B-heretic | 4B | No disponible | No disponible | No disponible | Modelo base de esta conversión, también abliterado |
| Qwen/Qwen3.5-4B | 4B | No disponible | No disponible | Apache 2.0 | Modelo original con rechazos (94/100 según el autor) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo: el modelo puede responder a peticiones que el original rechazaría. No debe desplegarse sin filtros externos en aplicaciones de cara al público.
- La cuantización mxfp4 de 4 bits introduce pérdida de precisión adicional respecto al modelo abliterado en precisión completa; no se han publicado evaluaciones de esa degradación.
- Solo se declaran inglés y chino como idiomas soportados; el rendimiento en castellano no está documentado.
- El autor advierte de que valores altos de presence_penalty pueden causar mezcla de idiomas y una ligera disminución del rendimiento.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de benchmarks; al ser un modelo de 4B, la tasa de alucinación puede ser relevante en tareas factuales.
- La longitud de contexto no está documentada, lo que dificulta planificar aplicaciones con conversaciones largas.
- El recuento de parámetros no está verificado y el repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de uso.
- La licencia Apache 2.0 permite uso comercial, pero el modelo derivado incorpora una modificación (abliteración) cuyas implicaciones legales o de responsabilidad en producción deben evaluarse por el usuario.
- No se documenta soporte de tool calling ni de agentes, por lo que no conviene asumirlo en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RobustDwn/Qwen3.5-4B-Heretic-MLX-mxfp4
- Modelo base abliterado: https://huggingface.co/coder3101/Qwen3.5-4B-heretic
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia original: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Herramienta Heretic: https://github.com/p-e-w/heretic
