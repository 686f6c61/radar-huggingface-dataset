# Skywalker0410/CodingDINO

## Resumen

CodingDINO es un modelo de visión-lenguaje de 27.781 millones de parámetros desarrollado por Skywalker0410 (repositorio personal en Hugging Face) que representa imágenes y vídeos como programas ejecutables. Parte del modelo base Qwen3.8-27B y se entrena mediante aprendizaje por refuerzo agéntico (GRPO) para generar código que, al ejecutarse y renderizarse, reconstruya el objetivo visual desde el mismo punto de vista o marca temporal. La idea central extiende el principio de consistencia de DINO a la reconstrucción 2D y 3D: el modelo compara cada objetivo con lo que su propio código produce.

El checkpoint soporta dos modos de inferencia: CodingDINO-Single, que escribe un programa en una sola pasada sin retroalimentación de renderizado, y CodingDINO interactivo, que inspecciona vistas renderizadas y diagnósticos de ejecución y revisa su código. Según la model card, el modelo interactivo ocupa el primer puesto en 10 de las 12 métricas principales de seis benchmarks, y el primer borrador conserva el 85,4 % de la calidad multi-turno (media de la ratio single-pass/multi-turno sobre las 12 métricas).

Se distribuye con licencia Apache 2.0, con los idiomas inglés y chino, y un tamaño de repositorio de 55,6 GB. Es relevante porque aborda la conversión imagen-a-código y vídeo-a-código (HTML, SVG, Three.js, Blender) con verificación por renderizado en bucle, un enfoque poco habitual frente a los modelos imagen-a-texto convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador visual de anchura 1.152 + backbone de lenguaje de 64 capas y anchura 5.120 con capas gated delta-rule y atención causal; cargado con `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (con licencia del modelo base y atribuciones adjuntas) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.8-27B |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 55,6 GB |
| Paso de RL del checkpoint | 65 |

## Arquitectura y entrenamiento

CodingDINO parte de Qwen3.8-27B. El codificador visual tiene anchura 1.152 y alimenta un backbone de lenguaje de 64 capas y anchura 5.120 que combina capas gated delta-rule con atención causal. El ajuste supervisado utiliza trayectorias de DeepSeek-V4.1-Flash cuyos programas finales superan comprobaciones de ejecución y renderizado.

Durante el aprendizaje por refuerzo multi-turno se emplea Group Relative Policy Optimization (GRPO), comparando los propios intentos del modelo sobre la misma tarea. Las entregas inválidas reciben recompensa cero. Para programas válidos, codificadores congelados DINOv2-L y DINOv3-L/16 miden la similitud entre el renderizado final y el objetivo. En Three.js y Blender la recompensa también compara mapas de profundidad relativa estimados por Depth Anything V2 Small. En vídeo, la puntuación es la media sobre las marcas temporales correspondientes. La innovación destacable es el bucle de verificación por renderizado: el modelo puede inspeccionar vistas renderizadas y diagnósticos de ejecución y revisar su código, no solo generar texto.

## Capacidades

- Generación de código a partir de imágenes: capturas de pantalla a HTML, diagramas a SVG, imágenes de objetos a scripts de Blender.
- Generación de código a partir de vídeo: un único programa genera la secuencia a partir de objetos, estado y reglas de movimiento compartidos.
- Razonamiento agéntico multi-turno: inspecciona renderizados y diagnósticos de ejecución y revisa sus programas.
- Dos modos de inferencia: CodingDINO-Single (una pasada, sin retroalimentación) y CodingDINO interactivo (con retroalimentación de renderizado).
- Soporte de reconstrucción 2D y 3D (Three.js, Blender) con control paramétrico explícito de geometría, disposición y movimiento.
- Capacidades multilingües limitadas a inglés y chino.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio adicional: no disponible en la información proporcionada (sí dispone de entrada de imagen y vídeo).

## Casos de uso

- Conversión de capturas de pantalla a HTML: el modelo recibe una imagen de una interfaz y devuelve código HTML en el mensaje del asistente; útil para prototipado rápido de front-end a partir de diseños.
- Conversión de diagramas a SVG: a partir de una imagen de un diagrama, genera SVG editable, adecuado para documentación técnica y regeneración de figuras.
- Reconstrucción de objetos en Blender: una imagen de un objeto se convierte en un script de Blender; el control paramétrico (por ejemplo, el número de pétalos de una rosa) permite variaciones editables.
- Generación de escenas Three.js: para gráficos web interactivos, el modelo produce código Three.js verificable por renderizado y comparación de profundidad.
- Vídeo a programa animado: a partir de un vídeo, genera un único programa que reproduce la secuencia con objetos, estado y reglas de movimiento compartidos, útil para animaciones reproducibles y editables.
- Pipelines de verificación automática de código visual: el modo interactivo inspecciona renderizados y diagnósticos, lo que permite integrarlo en flujos que validan que el código generado produce la salida visual esperada antes de aceptarlo.
- Evaluación y benchmarking de modelos imagen-a-código: los registros de evaluación publicados (seis benchmarks) permiten reproducir y comparar resultados en tareas de reconstrucción visual.

## Benchmarks y rendimiento

La model card indica que, en seis benchmarks, el modelo interactivo ocupa el primer puesto en 10 de las 12 métricas principales, y que el primer borrador conserva el 85,4 % de la calidad multi-turno (media de la ratio single-pass/multi-turno sobre las 12 métricas). No se proporcionan los valores numéricos por benchmark ni las comparaciones con modelos similares en la información disponible.

| Metrica | Resultado |
|---|---|
| Métricas principales lideradas (6 benchmarks) | 10 de 12 |
| Retención de calidad single-pass frente a multi-turno | 85,4 % (media sobre 12 métricas) |
| Valores por benchmark (MMLU, HumanEval, GSM8K, etc.) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 27.781 millones de parámetros en safetensors, el checkpoint completo ocupa 55,6 GB, por lo que en precisión nativa requiere al menos esa cantidad de memoria más overhead.
- GPU recomendadas: no disponible de forma explícita; el servidor de referencia usa Linux, Python 3.13, vLLM 0.29.0 y Transformers 5.12.1. Por tamaño, cabría esperar A100/H100 de 80 GB para el checkpoint completo, pero no se confirma en la información.
- ¿Cabe en GPU consumer? No confirmado; con cuantización a 4 bits podría aproximarse a 14-16 GB, pero no se documentan tipos de cuantización ni requisitos.
- Opciones de despliegue: vLLM 0.29.0 y Transformers 5.12.1 según la configuración de referencia; llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| CodingDINO | 27,78 B | no disponible | Apache 2.0 | Imagen/vídeo a código con RL agéntico y verificación por renderizado |
| Qwen3.8-27B (base) | ~27 B (no confirmado) | no disponible | no disponible | Modelo base multimodal de Qwen |
| Alternativas imagen-a-código | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos ni de especificaciones de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Riesgo de alucinación en la generación de código: los programas pueden no ejecutarse o no renderizar correctamente; el modo interactivo mitiga parcialmente este riesgo mediante inspección de diagnósticos, pero el modo Single no.
- Entregas inválidas reciben recompensa cero durante el entrenamiento, lo que puede sesgar el modelo hacia tareas con verificación de renderizado disponible.
- No se documentan sesgos conocidos, longitud de contexto ni tipos de cuantización.
- El checkpoint corresponde al paso de RL 65; no se indica estabilidad posterior ni versiones alternativas.
- Licencia Apache 2.0, pero se adjuntan la licencia del modelo base y atribuciones que deben respetarse; los materiales de terceros conservan sus propios derechos.
- El repositorio es de un autor individual (Skywalker0410), con 249 descargas y 3 likes en el momento de la consulta; no hay evidencia de uso en producción a gran escala.
- La configuración de referencia requiere vLLM 0.29.0 y Transformers 5.12.1, versiones específicas que pueden limitar la portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Skywalker0410/CodingDINO
- ModelScope (próximamente): https://www.modelscope.ai/models/Skywalker0410/CodingDINO
- Página del proyecto: https://skywalker-yqz.github.io/CodingDINO/
- Repositorio GitHub: https://github.com/Skywalker-yqz/CodingDINO
- Paper (arXiv): https://arxiv.org/abs/2611.40817
- PDF del paper: https://arxiv.org/pdf/2611.40817
- Hugging Face Papers: https://huggingface.co/papers/2611.40817
- Registros de evaluación: https://huggingface.co/Skywalker0410/CodingDINO-evallog
- ModelScope de evaluación (próximamente): https://www.modelscope.ai/models/Skywalker0410/CodingDINO-evallog
