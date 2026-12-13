# pdimas/sopro-v2-turbo-android

## Resumen

Sopro v2 turbo for Android es una exportación a ONNX del modelo de síntesis de voz Sopro v2 turbo, desarrollado originalmente por Samuel Vitorino, adaptada por el usuario pdimas para su ejecución en dispositivos Android. El modelo base es un sistema de text-to-speech con capacidad de clonación de voz, y esta versión concreta mantiene los pesos originales en precisión completa, reorganizados en dos grafos ONNX (`semantic.onnx` y `acoustic_stream_step.onnx`) para reducir las operaciones de copia de memoria en procesadores de tablet.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue, no de un modelo entrenado desde cero: su interés está en la ingeniería de exportación y en las modificaciones de los grafos para streaming en hardware móvil. El repositorio ocupa 0,6 GB e incluye los grafos ONNX, los ficheros de pesos externos, el tokenizador, el vocoder y un `manifest.json` con sumas de verificación SHA-256 para cada fichero.

El modelo se distribuye bajo licencia Apache-2.0, igual que el modelo base, y está pensado para ser consumido por la aplicación Halo Phone para Android, que descarga los ficheros y verifica su integridad contra los checksums publicados. No se dispone de información sobre arquitectura interna, número de parámetros, contexto o idiomas en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de text-to-speech; exportado como grafos ONNX separados: semantic, acoustic, vocoder, reference, streaming) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (esta exportación es en precisión completa; el modelo base está etiquetado como quantized en Hugging Face) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`.onnx` + `.weights`), tokenizer.json, manifest.json |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Sopro v2 turbo (tipo de red, número de capas, dimensión de los embeddings, mecanismo de atención o esquema de entrenamiento). La model card de esta exportación solo describe el proceso de conversión a ONNX y las modificaciones aplicadas a los grafos, no el diseño del modelo original.

Las modificaciones documentadas son de carácter de ingeniería: las claves y valores de pasado (`past_k_0`, `past_v_0`, …) se pasan como un tensor por capa en lugar de un tensor apilado, y el decodificador de streaming utiliza el operador `com.microsoft` MultiHeadAttention de ONNX Runtime. Según el autor, los resultados de los grafos modificados coinciden con los grafos sin modificar dentro del redondeo de coma flotante. El modelo se compone de varios subgrafos: `semantic`, `acoustic`, `acoustic_condition`, `acoustic_stream_prefill`, `acoustic_stream_step`, `vocoder`, `vocoder_stream_start`, `vocoder_stream_step`, `vocoder_stream_flush` y `reference`, lo que sugiere una arquitectura en dos etapas (semántica y acústica) más un vocoder, típica de los sistemas TTS con clonación de voz, aunque no se confirma en la documentación.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada.
- Clonación de voz, según las etiquetas del repositorio y el grafo `reference` incluido.
- Inferencia en streaming: los grafos `acoustic_stream_prefill`, `acoustic_stream_step`, `vocoder_stream_start`, `vocoder_stream_step` y `vocoder_stream_flush` permiten generar audio de forma incremental.
- Ejecución en Android mediante ONNX Runtime, con grafos optimizados para reducir copias de memoria en CPU de tablet.
- Verificación de integridad de los ficheros mediante sumas SHA-256 incluidas en la model card y en `manifest.json`.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada o modo thinking: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Lectura de texto en aplicaciones Android: integración de los grafos ONNX en una app móvil para convertir texto en voz en el propio dispositivo, sin depender de servicios en la nube, gracias a la exportación específica para ONNX Runtime en Android.
- Clonación de voz personalizada en el dispositivo: el grafo `reference` y las capacidades de voice cloning permiten generar una voz a partir de una muestra de referencia, útil en apps de accesibilidad o de creación de contenido.
- Asistentes de voz offline: el modo streaming (`acoustic_stream_step`, `vocoder_stream_step`) permite empezar a reproducir audio antes de generar la frase completa, reduciendo la latencia percibida en asistentes conversacionales locales.
- Audiolibros y podcasts generados en el móvil: la inferencia en local evita enviar texto sensible a servidores externos y permite generar capítulos completos por tramos con el modo streaming.
- Sistemas de navegación y avisos por voz: la ejecución en CPU de tablet y la verificación por checksums facilitan el despliegue en dispositivos con recursos limitados y actualizaciones controladas.
- Integración en la aplicación Halo Phone para Android: el repositorio está diseñado explícitamente para que esa app descargue los ficheros y valide su integridad, por lo que sirve como artefacto de distribución de un motor TTS móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que los grafos modificados producen resultados equivalentes a los originales dentro del redondeo de coma flotante, sin métricas de calidad de audio (MOS, WER) ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,6 GB en total, con pesos externos de aproximadamente 227 MB (`acoustic.weights`), 181 MB (`semantic.weights`) y 54 MB (`vocoder.weights`), lo que da una idea del orden de magnitud de la memoria necesaria, pero no se especifica el consumo en ejecución.
- GPU recomendadas: no disponible. El destino declarado es la CPU de una tablet Android mediante ONNX Runtime.
- ¿Cabe en GPU de consumo? No hay datos oficiales; por el tamaño de los pesos, es plausible en GPUs de consumo con suficiente memoria, pero no está confirmado.
- Opciones de despliegue: ONNX Runtime (requerido, incluido el operador `com.microsoft` MultiHeadAttention), con integración en Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas de TTS con clonación de voz.

## Limitaciones y advertencias

- La model card no documenta sesgos, calidad de la voz generada ni comportamiento en idiomas distintos del que se haya entrenado; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación y de artefactos de audio: no hay métricas publicadas de calidad (MOS, WER) que permitan evaluar la fidelidad de la síntesis.
- La clonación de voz plantea riesgos de suplantación de identidad y uso indebido; no se documentan salvaguardas en esta exportación.
- Los grafos modificados requieren ONNX Runtime y código que proporcione las entradas en el formato esperado (un tensor de pasado por capa); no son intercambiables con los grafos originales sin adaptar el código de inferencia.
- La licencia Apache-2.0 permite uso comercial, pero el crédito del modelo corresponde a Samuel Vitorino; conviene revisar también la licencia y condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción fuera de la aplicación citada.
- No se especifican requisitos de versión de ONNX Runtime ni de Android, lo que puede complicar la reproducibilidad del despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pdimas/sopro-v2-turbo-android
- Modelo base: https://huggingface.co/samuel-vitorino/sopro-v2-turbo
- Checkpoint del modelo base citado: `6c4aa6bba196ea3c8ee8e3e8b5dabe7a715fac92`
