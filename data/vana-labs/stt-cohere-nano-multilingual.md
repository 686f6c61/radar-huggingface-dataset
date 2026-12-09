# Vana-Labs/stt-cohere-nano-multilingual

## Resumen

Cohere Transcribe 2 Nano (ONNX) es una exportación a formato ONNX del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere y Cohere Labs. La exportación la firma Vana-Labs y está pensada para Tetro, el transcribidor de reuniones local de Vana Labs, de modo que el modelo pueda ejecutarse con ONNX Runtime sobre CPU sin depender de frameworks de deep learning completos.

El modelo base es un sistema ASR de 450 millones de parámetros que transcribe y detecta el idioma entre catorce lenguas: árabe, chino, neerlandés, inglés, francés, alemán, griego, italiano, japonés, coreano, polaco, portugués, español y vietnamita. Esta exportación cubre únicamente la transcripción: deja fuera las marcas de tiempo por palabra y la alineación forzada que sí ofrece el modelo original.

La relevancia de esta ficha radica en su enfoque práctico: pesos cuantizados a int8 (encoder de 792 MB y decoder de 143 MB), un preprocesador que genera características log-mel de 128 bandas a partir de audio mono de 16 kHz, y un vocabulario de 16.384 tokens. Todo el paquete ocupa 0,9 GB y está publicado bajo licencia Apache 2.0, lo que facilita su integración en aplicaciones de escritorio y entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (exportado a ONNX, opset 17) |
| Parametros totales | 450 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Clips de audio de hasta 35 segundos por inferencia |
| Tipos de cuantizacion | int8 dinamica con pesos uint8 por canal (ONNX Runtime); capas selectivas en float32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (preprocessor.onnx, encoder.int8.onnx, decoder.int8.onnx, vocab.txt, config.json) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura encoder-decoder de tipo transformer orientada a reconocimiento automático del habla. El encoder procesa características log-mel de 128 bandas extraídas de audio mono a 16 kHz y devuelve las claves y valores de atención cruzada para cada capa del decoder; el decoder realiza un paso de decodificación autorregresiva con caché de autoatención y devuelve los logits de la última posición. La decodificación es voraz (greedy) y el prompt de contexto incluye tokens especiales para el inicio de transcripción, el control de puntuación y mayúsculas, el modo verbatim y la selección de idioma, con la posibilidad de usar el token de idioma desconocido para detección automática.

La exportación se realizó desde transformers a opset 17 mediante `scripts/export_onnx.py`, y la cuantización con `scripts/quantize.py` aplica cuantización dinámica de ONNX Runtime con pesos uint8 por canal a los operadores MatMul y Gemm. En el encoder, las capas `down_proj` de la feed-forward, la proyección de subsampling, la proyección hacia el decoder y las proyecciones de clave y valor de la atención cruzada permanecen en float32 para preservar calidad. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: árabe, chino, neerlandés, inglés, francés, alemán, griego, italiano, japonés, coreano, polaco, portugués, español y vietnamita.
- Detección automática del idioma hablado mediante el token de idioma desconocido (`auto_language` en la configuración).
- Control de puntuación y mayúsculas a través del token de prompt correspondiente.
- Modo verbatim para preservar muletillas y repeticiones del habla.
- Procesamiento de audio mono a 16 kHz con clips de hasta 35 segundos.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No incluye marcas de tiempo por palabra ni alineación forzada (excluidas explícitamente de esta exportación).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo especializado en ASR.

## Casos de uso

- Transcripción de reuniones en local: Tetro, la aplicación para la que se creó esta exportación, puede transcribir reuniones en el equipo del usuario sin enviar audio a la nube, dividiendo las grabaciones en fragmentos de hasta 35 segundos y ejecutando el encoder y el decoder en CPU con ONNX Runtime.
- Subtitulado de vídeo y pódcast: el modelo transcribe contenido en cualquiera de los 14 idiomas soportados y detecta el idioma automáticamente, lo que simplifica el procesamiento por lotes de archivos de audio de origen diverso.
- Actas y notas de voz: integrado en una aplicación de escritorio, permite convertir notas de voz en texto con puntuación y mayúsculas, usando el modo verbatim cuando se necesita fidelidad literal.
- Atención al cliente con transcripción de llamadas: al ejecutarse en CPU y con un paquete de 0,9 GB, puede desplegarse en servidores modestos para transcribir llamadas grabadas y alimentar sistemas de análisis de calidad.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en entornos sin conectividad, aprovechando que el modelo no requiere GPU ni servicios externos.
- Investigación lingüística y corpus multilingües: la detección automática de idioma y el soporte de 14 lenguas permiten etiquetar y transcribir colecciones de audio de forma homogénea con un único modelo.
- Procesamiento por lotes en pipelines de datos: la exportación ONNX permite integrar el modelo en flujos de preprocesado con ONNX Runtime, sin dependencias de PyTorch, lo que reduce el tamaño del contenedor de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las comprobaciones realizadas miden la fidelidad de la exportación respecto al modelo base, no la precisión del reconocimiento: en precisión completa, los grafos ONNX produjeron los mismos tokens que la implementación de transformers en 15 clips de FLEURS que cubren los 14 idiomas; con los archivos int8, 13 de los 15 clips salieron idénticos, con 6 ediciones de token sobre un total de 1.079. Al cuantizar todas las capas del encoder, entre el 3 y el 5 por ciento de los tokens cambiaban y el clip en japonés empeoraba visiblemente, por lo que algunas capas del encoder se mantienen en float32.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta, ya que la exportación está diseñada para ejecutarse en CPU; el paquete completo ocupa 0,9 GB en disco.
- GPU recomendadas: no se especifican; el modelo se ejecuta con ONNX Runtime en CPU. Cualquier GPU compatible con ONNX Runtime podría usarse, pero no está documentado.
- Cabe en GPU de consumo: no se documenta; el diseño está orientado a CPU.
- Opciones de despliegue: ONNX Runtime (versión 1.22 es la usada por Tetro), con los tres grafos (preprocessor, encoder y decoder) y decodificación voraz implementada por el usuario.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el modelo base CohereLabs/cohere-transcribe-2.0-nano (450 M de parámetros, Apache 2.0) es la alternativa directa en formato transformers, mientras que esta exportación ONNX int8 prioriza el despliegue en CPU y el tamaño reducido (0,9 GB) frente al modelo original.

## Limitaciones y advertencias

- Solo transcribe clips de hasta 35 segundos; el audio más largo debe dividirse previamente, lo que puede cortar palabras en las fronteras de los fragmentos.
- La exportación no incluye marcas de tiempo por palabra ni alineación forzada, por lo que no sirve para tareas que requieran sincronización fina.
- La decodificación es voraz, sin búsqueda por haz, lo que puede reducir la calidad frente a decodificaciones más costosas.
- La cuantización int8 introduce pequeñas diferencias respecto al modelo base: 6 ediciones de token en 1.079 en las pruebas realizadas, con degradación visible en japonés cuando se cuantizan todas las capas del encoder.
- El preprocesador omite el dither del extractor de características original (como hace NeMo en inferencia), lo que puede afectar a comparaciones con otras implementaciones.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo ASR, los errores se manifiestan como transcripciones incorrectas, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero los archivos son modificados respecto a los pesos originales (convertidos a ONNX y parcialmente cuantizados); se debe mantener la atribución a Cohere y Cohere Labs.
- No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre sesgos por idioma o variedad dialectal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vana-Labs/stt-cohere-nano-multilingual
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revisión del modelo base usada en la exportación: `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`
- Repositorio de scripts de exportación, cuantización y verificación: carpeta `scripts/` dentro del repositorio del modelo
