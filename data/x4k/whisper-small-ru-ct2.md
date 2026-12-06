# x4k/whisper-small-ru-ct2

## Resumen

x4k/whisper-small-ru-ct2 es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper Small de OpenAI, orientada a ruso y empaquetada en formato CTranslate2. El nombre del repositorio indica tres decisiones clave: el tamaño "small" del modelo original (unos 244 millones de parámetros en la arquitectura Whisper), el idioma objetivo "ru" (ruso) y el motor de inferencia "ct2" (CTranslate2), un runtime optimizado para CPU y GPU que reduce el uso de memoria y acelera la decodificación frente a implementaciones en PyTorch.

El modelo se publica bajo licencia Apache 2.0, heredada del Whisper original, lo que permite uso comercial sin restricciones adicionales. El repositorio no incluye información sobre el proceso de ajuste fino, el conjunto de datos empleado para el ruso ni métricas de evaluación, por lo que su rendimiento real en ese idioma no puede verificarse a partir de la información disponible.

La relevancia de esta ficha es práctica: se trata de un artefacto listo para desplegar en entornos de inferencia con CTranslate2 (por ejemplo, mediante faster-whisper), lo que lo convierte en una opción candidata para transcripción de audio en ruso sobre hardware modesto, siempre que se validen sus resultados con datos propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small), convertido a CTranslate2 |
| Parámetros totales | aproximadamente 244 millones (heredados de Whisper Small; no confirmado en la model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantización | no disponible (CTranslate2 admite float32, float16, int8 e int8_float16, pero el autor no especifica la variante publicada) |
| Idiomas soportados | ruso (según el nombre del repositorio); no disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (ct2); no disponible el detalle de los ficheros incluidos |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Small: un transformer encoder-decoder con atención multi-cabeza estándar, entrenado originalmente por OpenAI sobre cientos de miles de horas de audio débilmente supervisado y orientado a transcripción multilingüe y traducción de voz. El encoder procesa espectrogramas mel de 80 canales en ventanas de 30 segundos y el decoder genera tokens de texto de forma autorregresiva.

El repositorio es una conversión de formato, no un modelo entrenado desde cero. CTranslate2 transforma los pesos para ejecutar la inferencia con kernels optimizados, cuantización opcional y gestión de memoria más eficiente. La model card no documenta el proceso de ajuste fino al ruso, el volumen de datos de audio empleado, ni si se aplicaron técnicas como destilación o decodificación especulativa. Tampoco se especifica si la conversión incluye cuantización int8, lo que afectaría directamente a la precisión de la transcripción.

## Capacidades

- Transcripción de voz a texto en ruso, asumiendo que el ajuste fino se realizó correctamente sobre ese idioma.
- Detección de idioma y transcripción multilingüe heredadas de Whisper Small, aunque el ajuste al ruso puede haber degradado el rendimiento en otros idiomas.
- Segmentación temporal del audio con marcas de tiempo a nivel de segmento, capacidad nativa de Whisper.
- Manejo de audio con ruido moderado y distintos acentos, en la medida en que el ajuste fino lo preserve.
- Inferencia eficiente en CPU y GPU gracias al runtime CTranslate2.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido, ya que no son capacidades propias de un modelo ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en ruso: el modelo procesa ventanas de 30 segundos y puede encadenarse sobre audio largo con segmentación previa, generando actas o subtítulos con marcas de tiempo.
- Subtitulado automático de vídeo: integrado en pipelines de postproducción, permite generar pistas SRT en ruso con menor coste computacional que modelos de mayor tamaño.
- Atención al cliente basada en voz: transcripción de llamadas en ruso para su posterior análisis de sentimiento o indexación en sistemas de búsqueda, aprovechando la inferencia en CPU de CTranslate2.
- Archivado y búsqueda de contenido audiovisual: conversión masiva de grabaciones a texto indexable, donde el bajo consumo de recursos permite procesar lotes grandes en servidores sin GPU dedicada.
- Aplicaciones de accesibilidad: generación de subtítulos en tiempo casi real para personas con discapacidad auditiva en entornos de habla rusa, desplegando el modelo con faster-whisper sobre hardware de gama media.
- Investigación lingüística y corpus de habla: transcripción de grabaciones de campo en ruso para construir corpus anotados, con la ventaja de que la licencia Apache 2.0 permite redistribuir los resultados sin restricciones.
- Prototipado rápido en entornos con recursos limitados: al ser un modelo small convertido a CTranslate2, cabe en portátiles y permite validar productos de voz antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER (word error rate) sobre conjuntos rusos como Common Voice, FLEURS o Golos, ni comparaciones con el Whisper Small original o con versiones ajustadas al ruso de otros autores.

## Requisitos de hardware

- VRAM estimada: entre 1 y 2 GB en float16 para los aproximadamente 244 millones de parámetros; en int8 puede reducirse por debajo de 1 GB. Cifra orientativa, no confirmada por el autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria, incluidas RTX 3060, RTX 4060 o superiores; en A100 o H100 el modelo queda sobredimensionado para la GPU y el cuello de botella será el preprocesado de audio.
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en tarjetas de gama media y baja, e incluso en iGPU con suficiente memoria compartida.
- Despliegue: CTranslate2 es compatible con faster-whisper, que es la vía natural para servir este modelo; también puede integrarse en servicios propios mediante la API de CTranslate2. No es compatible directamente con vLLM, llama.cpp u Ollama, orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles. En CPU, un modelo small en CTranslate2 suele transcribir audio en tiempo real o varias veces más rápido según el número de hilos; en GPU la latencia por segmento de 30 segundos es del orden de décimas de segundo, pero son estimaciones generales no verificadas para este artefacto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| x4k/whisper-small-ru-ct2 | ~244 M | ventanas de 30 s | ruso (presunto) | Apache 2.0 | CTranslate2 |
| openai/whisper-small | ~244 M | ventanas de 30 s | multilingüe (99 idiomas) | Apache 2.0 | PyTorch safetensors |
| whisper-small ajustado a ruso en PyTorch (otras variantes de la comunidad) | ~244 M | ventanas de 30 s | ruso | variable, a menudo Apache 2.0 | PyTorch |
| faster-whisper small | ~244 M | ventanas de 30 s | multilingüe | Apache 2.0 | CTranslate2 |

La diferencia principal frente a openai/whisper-small es el ajuste al ruso y el formato CTranslate2, que aporta eficiencia de inferencia a cambio de atarse al runtime. Frente a faster-whisper small, la ventaja sería el ajuste específico al ruso, aunque no hay métricas que lo confirmen. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- No hay métricas publicadas: se desconoce el WER real en ruso y si el ajuste fino mejora o degrada el modelo base.
- La model card está prácticamente vacía; no se documenta el dataset de ajuste, el procedimiento ni la variante de cuantización, lo que impide reproducir o auditar el resultado.
- Riesgo de alucinación: como todos los modelos Whisper, puede generar texto plausible en segmentos con silencio, ruido o habla ininteligible, especialmente en audio de baja calidad.
- El ajuste a un solo idioma puede degradar la detección de idioma y la transcripción multilingüe del modelo original.
- Sin información sobre sesgos: no se han evaluado sesgos de género, acento o dialecto en el conjunto de ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que los datos de ajuste no impongan restricciones adicionales no declaradas.
- El formato CTranslate2 limita el ecosistema de herramientas; para fine-tuning adicional habría que reconvertir a PyTorch.
- El repositorio registra cero descargas y cero likes, sin evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/x4k/whisper-small-ru-ct2
- Modelo base Whisper Small de OpenAI: https://huggingface.co/openai/whisper-small
- Repositorio de Whisper en GitHub: https://github.com/openai/whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper (runtime compatible): https://github.com/SYSTRAN/faster-whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
