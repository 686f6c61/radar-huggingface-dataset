# Phanai/qwen_extractor

## Resumen

Qwen Extractor es un modelo de lenguaje especializado, derivado por ajuste fino (LoRA) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario Phanai. No es un modelo de propósito general: está entrenado exclusivamente para una tarea de extracción de información en chino, concretamente convertir el cuerpo de una noticia tecnológica en un objeto JSON con dos claves: un titular de 15 a 30 caracteres y un resumen factual de hasta 120 caracteres que conserva cifras, unidades y fechas exactas, o bien devolver un marcador de omisión ("SKIP") cuando el texto de entrada es inválido.

El proyecto nace de una necesidad operativa concreta: sustituir una llamada diaria a una API en la nube (DeepSeek) en una pipeline de agregación de noticias tecnológicas de unas 150 entradas al día, ejecutándose en un portátil antiguo sin GPU dedicada (Ryzen 5 2500U con 32 GB de RAM, solo CPU). El repositorio publica dos variantes cuantizadas en GGUF: una de 0,8B (versión V5, alrededor de 517 MB en Q4_K_M, con 26 a 30 tokens por segundo en esa CPU) y otra de 2B (versión V4.1, alrededor de 1,26 GB, con unos 11 tokens por segundo). Su relevancia radica en demostrar la viabilidad de modelos de menos de mil millones de parámetros ajustados a una tarea estrecha como alternativa local a APIs de pago, con la privacidad de que el texto no sale de la máquina.

El modelo se distribuye bajo licencia Apache 2.0, no incluye plantilla de conversación embebida (requiere un Modelfile con plantilla ChatML exacta) y tiene un alcance funcional muy acotado: no soporta conversación general ni otras tareas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-0.8B), ajustada con LoRA sobre todas las capas lineales |
| Parametros totales | Modelo base de 0,8B (variante V5) y variante de 2B (V4.1); alcance del recuento sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (según configuración de referencia del Modelfile) |
| Tipos de cuantizacion | Q4_K_M en los ficheros GGUF distribuidos (0,8B V5: aproximado 517 MB; 2B V4.1: aproximado 1,26 GB) |
| Idiomas soportados | Chino para salida; acepta entrada en chino y en inglés (los textos en inglés se traducen y resumen en chino, con errores de conversión de unidades) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF cuantizado (el repo tiene un tamaño total de 2,9 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-0.8B, un transformer decoder-only de tipo generativo de texto. Sobre él se aplica un ajuste fino supervisado con LoRA (r=16, cubriendo todas las capas lineales) mediante Unsloth sobre una GPU T4 gratuita de Google Colab. La función de pérdida se calcula solo sobre la parte de respuesta, con el objetivo de evitar que el modelo aprenda a repetir el cuerpo de la noticia. La selección del punto de control se hace por pérdida de validación, y posteriormente se exporta a GGUF con cuantización Q4_K_M.

La peculiaridad más reseñable del entrenamiento es el origen de los datos: no es un corpus recolectado de la web ni generado por anotadores, sino pares reales producidos en producción, donde el modelo DeepSeek actúa como profesor y los textos originales de las noticias como entradas. La versión V5 de la variante de 0,8B utiliza 241 pares (205 de entrenamiento y 36 de validación), tras ampliar y depurar el conjunto de la V4 (que tenía 167). La variante de 2B (V4.1) sigue usando 167 pares (150 de entrenamiento y 17 de validación) y no se ha reentrenado con el V5. Se añadieron además algunas muestras sintéticas de la categoría SKIP para cubrir entradas no válidas.

El proyecto incorpora un ciclo de mejora de datos ("data flywheel"): cada ejecución de la pipeline archiva automáticamente nuevos pares original-respuesta, y los fallos en producción que acuden al respaldo en la nube se reinyectan con prioridad como ejemplos difíciles. La reproducción completa está documentada en dos cuadernos de notas de entrenamiento SFT incluidos en el repositorio.

## Capacidades

- Tarea única de extracción: recibir el cuerpo limpio de una noticia y devolver un JSON con las claves "新闻标题" (titular de 15 a 30 caracteres) y "核心摘要" (resumen objetivo de hasta 120 caracteres, conservando números, unidades, variaciones interanuales y fechas exactas).
- Detección de entrada inválida mediante la salida fija `{"新闻标题":"SKIP","核心摘要":"SKIP"}` para páginas vacías, errores 404, muros de pago o ruido de navegación.
- Traducción implícita al chino: acepta noticias en inglés y las devuelve tituladas y resumidas en chino, con limitaciones en la conversión de magnitudes (billion/trillion frente a 亿/万亿).
- Generación de JSON estricto en modo de respuesta forzada (se recomienda `format: json` en Ollama y temperatura 0,2, o decodificación voraz para mayor consistencia).
- No soporta tool calling, function calling, razonamiento multi-paso, ni capacidades de agente.
- No soporta visión, audio ni modalidades no textuales.
- No tiene capacidades multilingües generales: el chino es el idioma objetivo y el modelo no mantiene conversaciones abiertas.
- Requiere desactivar el pensamiento del modelo base (parámetro `think: false`) porque la variante base Qwen3.5 activa por defecto el modo de pensamiento y su contenido contaminaría la salida.

## Casos de uso

- Pipeline de agregación de noticias en local: el modelo sustituye una llamada a API de pago en el paso de "texto → titular y resumen", con coste marginal limitado al consumo eléctrico y sin enviar datos a terceros. Es apto porque la tarea está muy acotada y la velocidad en CPU (26 a 30 tokens por segundo en la variante de 0,8B) cubre el ritmo de unas 150 noticias al día.
- Extracción de titulares y resúmenes en un boletín o carpeta personal de noticias tecnológicas: el modelo devuelve el JSON con los dos campos fijos y el sistema almacena directamente el resultado sin postprocesado.
- Filtrado de contenidos no válidos en un rastreador: los muros de pago, los 404 y las páginas de navegación se detectan mediante el SKIP, de modo que la pipeline puede descartar la entrada antes de la fase de almacenamiento.
- Procesamiento offline en un portátil sin GPU: el modelo de 0,8B en Q4_K_M ocupa roughly 517 MB y se ejecuta en CPU con Ollama, lo que lo hace adecuado para entornos sin acceso a modelos en la nube o con restricciones de confidencialidad.
- Resumen de noticias internacionales en chino para una audiencia local: el modelo acepta el cuerpo en inglés y produce titulares y resúmenes en chino, aunque con errores en la conversión de unidades grandes (de ahí la necesidad de revisión o validación de magnitudes).
- Prototipado e investigación sobre modelos pequeños etiquetados para tareas concretas: los cuadernos de entrenamiento SFT y los scripts de evaluación (`work/sft_eval/`) sirven como referencia para construir un ciclo de datos propio a partir de una API en la nube.
- Integración en un flujo de control de calidad periodística: el modelo actúa como extractor de factoides numéricos (fechas, cifras, variaciones) que después se validan contra el texto original, gracias a la disciplina de preservar unidades y números del contrato de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica evaluaciones específicas de la tarea:

| Evaluacion | Resultado | Notas |
|---|---|---|
| Verificación offline V5 (0,8B), 36 muestras | 30/36 (83,3 %) | Fallos: 4 titulares demasiado largos, 1 resumen de 166 caracteres y 1 SKIP omitido |
| Verificación offline V4.1 (2B), 17 muestras | 17/17 (100 %) | El mayor tamaño elimina los excesos de longitud |
| Longitud media del resumen (V5, 0,8B) | 93,8 caracteres | Frente a unos 158 a 166 en la línea base V4 en producción |
| Resúmenes de más de 200 caracteres (V5) | 0 de 36 | Se había eliminado la cola larga presente en V4 (aproximadamente 16 %) |
| Cumplimiento de resumen ≤ 120 caracteres (V5) | 94 % (32 de 34) | Un caso de 166 y otro de 122 caracteres |
| Longitud media del titular (V5) | 29,9 caracteres | El 44 % de los titulares supera el límite del contrato (30 caracteres) |
| Recuperación de SKIP (V5) | 2 de 3, sin falsos positivos | El fallo es una transcripción de curso en vídeo |
| Tasa de alucinación numérica anclada (V5) | 0,00 | La métrica no detecta errores de magnitud ni de unidad |
| Recuperación de cifras del profesor (V5) | Aproximadamente 0,46 | Conjunto de pruebas distinto, no comparable directamente con V4 (0,48 a 0,52) |
| Similitud de titular en producción (base V4, 0,8B frente a DeepSeek) | 0,86 | Muchos titulares son idénticos literalmente al del profesor |
| Recuperación de cifras del profesor (base V4) | 0,48 | Aproximadamente la mitad de las cifras del profesor se conservan |
| Alucinación numérica en producción (base V4) | 0,14 | Cifras del resumen no presentes en el cuerpo |
| Infracciones de disciplina en producción (base V4) | 0 | Sin fugas de plantilla, sin titulares en inglés, sin andamiaje tipo "背景: / 趋势:" |

Nota del propio autor: la evaluación offline mide solo el cumplimiento del contrato de formato y longitud, no la calidad del titular ni la integridad de las cifras; la evaluación comparativa en producción se hizo sobre la línea base V4 y la V5 aún no se ha sometido a esta prueba.

## Requisitos de hardware

- VRAM e memoria para inferencia: la variante de 0,8B en Q4_K_M ocupa approximately 517 MB de pesos; la de 2B en Q4_K_M ocupa approximately 1,26 GB. Con una ventana de contexto de 4096 tokens y una sobrecarga de caché KV, puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU dedicada. En el entorno de referencia del autor (Ryzen 5 2500U, 32 GB de RAM, solo CPU) la variante de 0,8B obtiene 26 a 30 tokens por segundo y la de 2B approximately 11 tokens por segundo (un documento largo puede tardar cerca de un minuto). No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo: por tamaño de pesos, la variante de 0,8B en Q4_K_M cabe en tarjetas con 1 a 2 GB de VRAM efectiva y la de 2B en tarjetas con 2 a 3 GB; está documentada la ejecución por CPU, pero no hay rendimiento medido en GPU de consumo.
- Opciones de despliegue: Ollama (con un Modelfile obligatorio y plantilla ChatML exacta); también es posible usar llama.cpp o cualquier otro runtime GGUF. La variante 0,8B es la opción por defecto por velocidad; la 2B es la opción de calidad con mayor disciplina de longitud.
- Latencia y rendimiento estimados: 26 a 30 tokens por segundo (0,8B) y aproximadamente 11 tokens por segundo (2B) en CPU antigua; el proyecto no publica mediciones en GPU.
- Configuración de inferencia de referencia: temperatura 0,2, num_ctx 4096, num_predict 500 y repeat_penalty 1,0 a 1,05 (no aumentar: penaliza la estructura de la plantilla de conversación y puede corromper el JSON). Se recomienda `think: false` y `format: json`. Para necesidades de consistencia, decodificación voraz (temperatura 0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste a la tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen Extractor 0,8B V5 (este) | 0,8B | 4096 tokens | Especifico de extraccion de noticias en chino | Apache 2.0 | GGUF Q4_K_M |
| Qwen Extractor 2B V4.1 | 2B | 4096 tokens | Especifico de extraccion de noticias en chino | Apache 2.0 | GGUF Q4_K_M |
| Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | Generico, sin el contrato JSON de la tarea | Apache 2.0 (segun el base_model) | No disponible en la informacion proporcionada |
| DeepSeek (profesor) | No disponible | No disponible | Generico, usado como referencia de calidad | No disponible | API en la nube |

No se conocen alternativas directas de "extractor de titulares y resúmenes" del mismo tamaño entrenadas de forma pública en la información disponible; los únicos puntos de comparación son el modelo base y el profesor en la nube. Puede usarse cualquier otro modelo instructivo del rango 0,5B a 2B (por ejemplo, otros Qwen o Llama pequeños) como alternativa genérica, pero habría que ajustarlo con instrucciones y no se han publicado comparaciones cuantitativas.

## Limitaciones y advertencias

- Las fuentes en inglés son el principal punto débil: la conversión entre billion/trillion y 亿/万亿 puede ser errónea (casos reales de 10 000 millones de dólares escrito como 10 亿, o 6 700 millones escrito como 670 亿) y puede dejar alguna palabra en inglés; las herramientas de validación de "cifra presente en el texto" no detectan este tipo de error, ya que la cifra está presente pero la unidad no. Se recomienda verificación humana selectiva o reglas de validación de magnitud.
- Inestabilidad entre ejecuciones: con temperatura 0,2, la misma entrada produce cifras contradictorias aproximadamente la mitad de las veces; para escenarios que exigen consistencia hay que usar decodificación voraz (temperatura 0) o añadir una validación.
- El exceso de longitud del resumen, aunque reducido desde V5 (longitud media de 94, sin casos por encima de 200), puede superar los 120 caracteres; si se necesita una restricción estricta de 120, el pipeline debe truncar y validar, sin confiar en que el modelo se autoregule.
- La longitud de los titulares es un modo de fallo emergente en V5: el 44 % sopera los 30 caracteres del contrato.
- Conjuntos de entrenamiento pequeños (241 y 167 muestras): la generalización a formatos atípicos de página es limitada y depende del ciclo continuo de mejora de datos.
- El SKIP solo cubre los casos inválidos definidos en el contrato (vacío, 404, muro de pago, ruido de navegación); las plantillas de página raíz captadas por error se resumen con fidelidad y deberían filtrarse en la capa de rastreo.
- Coste de velocidad de la variante 2B: un documento largo en CPU antigua puede tardar cerca de un minuto; además, no se ha evaluado en línea que su fidelidad numérica o su alineación de titulares sean superiores a las de la 0,8B.
- El modelo no tiene plantilla de conversación embebida: con la plantilla por defecto de Ollama la salida se rompe; es obligatorio especificar una plantilla ChatML idéntica a la de entrenamiento y un conjunto de system prompt fijo literal, que no debe reescribirse.
- Alcance muy restringido: no es apto para conversación general, razonamiento, código ni atención al cliente; el único idioma de salida es el chino.
- La tasa de alucinación numérica 0,00 de la evaluación offline no equivale a veracidad factual: la métrica no detecta errores de magnitud o de unidad.
- La variante 2B (V4.1) no se ha reentrenado con el conjunto V5 (241 muestras); su calidad no está alineada con la de la versión 0,8B V5 en lo relativo a la disciplina de longitud.
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución y avisos de licencia; hay que verificar las condiciones de la licencia del modelo base Qwen por si hubiera restricciones adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Phanai/qwen_extractor
- Fichero GGUF 0,8B V5: https://huggingface.co/Phanai/qwen_extractor/resolve/main/qwen3.5_0.8b_news_extractor_v5.gguf
- Fichero GGUF 2B V4.1: https://huggingface.co/Phanai/qwen_extractor/resolve/main/qwen3.5_2b_news_extractor_v4.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuaderno de entrenamiento SFT de 0,8B (referenciado en la model card): `Qwen3_5_0.8b_SFT训练笔记*.ipynb`, en el repositorio
- Cuaderno de entrenamiento SFT de 2B (referenciado en la model card): `Qwen3_5_2b_SFT训练笔记*.ipynb`, en el repositorio
- Scripts y datos de evaluación: `work/sft_eval/`, en el repositorio
- Informe de evaluación: `work/sft_eval/SFT三轮结果分析.md`, en el repositorio
- Generador del conjunto de datos: `work/build_dataset.py --live`, en el repositorio
