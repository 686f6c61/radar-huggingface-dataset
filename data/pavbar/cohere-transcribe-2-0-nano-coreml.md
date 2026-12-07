# pavbar/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano Core ML es una conversión comunitaria del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, empaquetada en formato Core ML para su ejecución local en Apple Silicon. La conversión la firma el usuario pavbar y separa el modelo en dos paquetes Core ML independientes: un codificador de audio y un decodificador de texto. El objetivo es ofrecer transcripción de voz en el dispositivo, sin conexión a servicios en la nube, aprovechando la CPU y la GPU integradas de los Mac con chip de Apple.

El modelo base lo desarrollan Cohere y Cohere Labs y está publicado bajo licencia Apache 2.0. Esta distribución concreta hereda esa licencia y añade los artefactos de conversión a Core ML, con un tamaño de repositorio de aproximadamente 1 GB. Está pensado para clips cortos de audio en inglés: el codificador acepta hasta 800 fotogramas de características por clip y el decodificador hasta 48 tokens, incluido el prompt, lo que en la práctica limita el uso a fragmentos de menos de 8 segundos.

Su relevancia actual reside en la privacidad y la latencia: al ejecutarse íntegramente en el dispositivo, no se envía audio a terceros y se elimina la dependencia de red. A cambio, la conversión renuncia a las cabeceras de marcas de tiempo por palabra y de alineación forzada presentes en el modelo original, y emplea decodificación voraz procesando cada clip de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio y decodificador de texto separados, exportados a Core ML (arquitectura interna del modelo base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 800 fotogramas de características de audio por clip; 48 tokens de decodificación incluido el prompt |
| Tipos de cuantizacion | no disponible (la model card indica "quantized" en los tags de modelo base, sin detallar el esquema) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc); el repositorio incluye también los ficheros del procesador |
| Tamano del repositorio | ~1.0 GB |
| Revision del modelo base | 5c711e6 |
| Requisitos de plataforma | Mac con Apple Silicon, macOS 15 o posterior, Python 3.12 |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base ni los datos de entrenamiento. Lo que sí documenta es la estructura de la exportación: dos paquetes Core ML diferenciados, uno para el codificador de audio y otro para el decodificador de texto, que se ejecutan con el ajuste de CPU y GPU de Core ML. El codificador consume hasta 800 fotogramas de características por clip y el decodificador genera hasta 48 tokens incluyendo el prompt, con decodificación voraz y procesamiento independiente de cada clip.

La conversión omite deliberadamente dos cabeceras del modelo original: la de marcas de tiempo por palabra y la de alineación forzada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Cualquier dato de entrenamiento debe consultarse en la model card del modelo original de Cohere Labs.

## Capacidades

- Transcripción de voz a texto en inglés para clips cortos (menos de 8 segundos según la model card).
- Ejecución local en Apple Silicon mediante Core ML, con uso de CPU y GPU del dispositivo.
- Procesamiento de audio de entrada en formato WAV mono a 16 kHz.
- Salida de texto plano, sin marcas de tiempo ni alineación.
- Funcionamiento sin conexión a red, adecuado para escenarios con requisitos de privacidad.
- No incluye cabeceras de marcas de tiempo por palabra ni de alineación forzada (omitidas en la exportación).
- No se documenta soporte de tool calling, agentes, visión, audio más allá del ASR ni capacidades multilingües distintas del inglés.

## Casos de uso

- Dictado local en macOS: integrar el paquete Core ML en una aplicación de escritorio para transcribir notas de voz cortas sin enviar audio a servidores externos, aprovechando la GPU integrada del Mac.
- Subtitulado de fragmentos breves: dividir un vídeo en segmentos de menos de 8 segundos y transcribir cada uno por separado, concatenando después los resultados en un pipeline propio.
- Prototipado de asistentes de voz en el dispositivo: usar la transcripción local como primer paso de un pipeline de voz a texto antes de alimentar un LLM también local, manteniendo todo el flujo en el Mac.
- Herramientas de accesibilidad: transcribir comandos de voz cortos en aplicaciones de macOS para usuarios con movilidad reducida, con latencia baja al no depender de la red.
- Investigación en ASR en el borde: emplear la conversión como referencia para estudiar el rendimiento de modelos ASR en Core ML y comparar con otras exportaciones sobre el mismo hardware.
- Automatización de reuniones cortas: transcribir intervenciones individuales de pocos segundos en un flujo de trabajo que fragmente el audio y procese cada clip de forma independiente.
- Entornos con restricciones de privacidad: transcripción de audio sensible en dispositivos de campo o consultorios donde no está permitido enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, latencia ni throughput para esta conversión.

## Requisitos de hardware

- Mac con Apple Silicon (serie M) y macOS 15 o posterior; la model card no especifica un mínimo de memoria unificada.
- Tamaño del repositorio de aproximadamente 1 GB, lo que da una idea del orden de magnitud de los pesos, sin detalle de cuantización.
- Ejecución mediante Core ML con el ajuste de CPU y GPU; no se documentan opciones de despliegue alternativas como vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Python 3.12 y Git para ejecutar el script de ejemplo `transcribe.py` y sus dependencias.
- No se dispone de datos de latencia ni de throughput publicados.
- Al ser una conversión específica para Apple Silicon, no es desplegable en GPU NVIDIA ni en otros aceleradores sin una nueva conversión.

## Comparativa con modelos similares

| Modelo | Formato | Idiomas | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pavbar/cohere-transcribe-2.0-nano-coreml | Core ML (Apple Silicon) | Inglés | 800 fotogramas / 48 tokens por clip | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | Pesos originales (formato no disponible en la información) | Inglés | no disponible | Apache 2.0 | Hugging Face |
| Whisper (variantes pequeñas) | Múltiples, incluido Core ML en conversiones comunitarias | Multilingüe | Ventana de 30 s | MIT en las variantes de OpenAI | Hugging Face y otros |

La comparación con Whisper se ofrece solo como referencia de categoría; no se dispone de datos de rendimiento de esta conversión que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Solo admite inglés; no se documenta soporte multilingüe.
- Diseñado para clips de menos de 8 segundos; el audio más largo debe dividirse manualmente antes de la transcripción.
- El decodificador está limitado a 48 tokens incluido el prompt, lo que restringe la longitud de la salida.
- Se omiten las cabeceras de marcas de tiempo por palabra y de alineación forzada, por lo que no es apto para tareas que requieran sincronización temporal fina.
- Decodificación voraz y procesamiento independiente por clip: sin contexto entre segmentos, lo que puede degradar la coherencia en transcripciones largas fragmentadas.
- Conversión comunitaria no oficial; no hay garantía de paridad con el modelo original de Cohere Labs ni benchmarks publicados.
- Riesgo de errores de transcripción y alucinaciones propio de los modelos ASR, no cuantificado en esta distribución.
- Requiere hardware Apple Silicon y macOS 15 o posterior; no es portable a otras plataformas sin reconversión.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y el fichero NOTICE con los cambios de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pavbar/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revisión del modelo base utilizada: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
- Perfil del autor de la conversión: https://huggingface.co/pavbar
