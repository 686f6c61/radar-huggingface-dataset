# robware/VoxCPM2-GGUF

## Resumen

VoxCPM2-GGUF es un espejo (mirror) no modificado del fichero `voxcpm2-q8_0.gguf`, una conversión a formato GGUF del modelo de síntesis de voz openbmb/VoxCPM2 realizada por el proyecto audio.cpp. El repositorio lo mantiene el usuario robware como fuente de descarga alternativa para la aplicación de escritorio Voice Cloner en macOS, y no introduce cambios sobre el artefacto original.

El modelo subyacente, VoxCPM2 de OpenBMB, es un sistema text-to-speech con capacidad de clonación de voz. La conversión a GGUF Q8_0 (cuantización de 8 bits) reduce el peso del artefacto a aproximadamente 2,95 GB, lo que facilita su despliegue en entornos locales mediante runtimes compatibles con GGUF, como audio.cpp.

Su relevancia es acotada: se trata de un artefacto de distribución y respaldo, no de un modelo nuevo. Resulta útil para desarrolladores que necesiten una copia verificable del GGUF original o que integren síntesis de voz con clonación en aplicaciones de escritorio sin depender de un único origen de descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos de OpenBMB; conversion de ShugoAI LLC, tambien Apache-2.0) |
| Formato de pesos | GGUF (`voxcpm2-q8_0.gguf`, 2.955.000.480 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de VoxCPM2 (tipo de red, mecanismo de generacion de audio, representacion acustica o codec) en los datos proporcionados. Tampoco hay detalles sobre el corpus de entrenamiento, el numero de tokens o las tecnicas de ajuste empleadas.

Lo unico documentado es el proceso de conversion: el fichero GGUF fue generado por el proyecto audio.cpp (ShugoAI LLC) a partir de openbmb/VoxCPM2 y se distribuye sin modificaciones en este repositorio, con revision de origen `661a224e9d9adbd49c01626f85e426f5f425d771` y SHA-256 `c8e01ab4416011e12a28f24ede298a1aa5ce64b43f8e8aaad53b1e2fe7c96432`. La cuantizacion aplicada es Q8_0, que mantiene los pesos en 8 bits con escala por bloque.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, segun el pipeline declarado en el repositorio.
- Clonacion de voz, segun las etiquetas del repositorio (`voice-cloning`).
- Ejecucion local mediante runtimes compatibles con GGUF (el caso de uso documentado es la app Voice Cloner para macOS).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica / no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Otras capacidades (vision, audio de entrada, modo thinking): no disponibles.

## Casos de uso

- Respaldo de descarga en pipelines de integracion continua: el repositorio permite fijar una URL alternativa con SHA-256 verificable para evitar fallos si el origen principal (audio-cpp/audio.cpp-gguf) no esta disponible durante una compilacion.
- Aplicaciones de escritorio de clonacion de voz en macOS: es el escenario para el que se creo el espejo, integrando el GGUF Q8_0 en la app Voice Cloner para generar locuciones con una voz de referencia.
- Audiolibros y narracion local: sintesis de texto a voz en el equipo del usuario sin enviar contenido a servicios en la nube, con un artefacto de unos 3 GB que cabe en disco de portatil.
- Prototipado de asistentes de voz: generacion de respuestas habladas en demos locales de agentes conversacionales, siempre que el runtime GGUF utilizado exponga la API de TTS.
- Accesibilidad: lectura en voz alta de documentos o interfaces para usuarios con discapacidad visual, ejecutada en local.
- Generacion de voces para contenido multimedia: doblaje o locuciones de prueba con una voz clonada en flujos de postproduccion pequenos.
- Evaluacion comparativa de cuantizaciones: uso del Q8_0 como referencia de calidad frente a cuantizaciones menores del mismo modelo, si el proyecto audio.cpp las publica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero Q8_0 ocupa 2,955 GB, por lo que se necesita al menos esa cantidad de memoria (VRAM o RAM unificada) mas el overhead del runtime y los buffers de audio.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamano del artefacto es plausible en GPUs con 8 GB o mas de VRAM, pero no hay datos del autor que lo verifiquen.
- Opciones de despliegue: runtime audio.cpp (proyecto que genero el GGUF); otros runtimes compatibles con GGUF no estan documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de text-to-speech con clonacion de voz.

## Limitaciones y advertencias

- Es un espejo no oficial: el repositorio no es el origen del modelo ni de la conversion; para citas y soporte deben usarse openbmb/VoxCPM2 y audio-cpp/audio.cpp-gguf.
- Solo se publica una cuantizacion (Q8_0); no hay versiones menores para entornos con poca memoria.
- No hay informacion sobre idiomas soportados, sesgos, calidad de la clonacion ni limites de duracion del audio generado.
- La clonacion de voz plantea riesgos de suplantacion y uso indebido; aunque la licencia Apache-2.0 permite uso comercial, es responsabilidad del integrador aplicar consentimiento y controles adecuados.
- Al ser una conversion de terceros, pueden existir diferencias numericas o de comportamiento frente a los pesos originales en safetensors; no se documenta una evaluacion de paridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/robware/VoxCPM2-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Repositorio de la conversion GGUF: https://huggingface.co/audio-cpp/audio.cpp-gguf
