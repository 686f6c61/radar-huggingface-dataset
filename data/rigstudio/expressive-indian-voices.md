# rigstudio/expressive-indian-voices

## Resumen

Expressive Indian Voices es un paquete de pesos para síntesis de voz (text-to-speech) en 22 idiomas de la India y en inglés, distribuido por rigstudio como conjunto de ficheros para la aplicación Editrig. No es un modelo entrenado por el autor del repositorio: se trata de una redistribución y conversión de tres componentes independientes que, combinados, forman un pipeline completo de TTS con clonación de voz y control de emoción y énfasis.

El sistema se compone de un modelo de lenguaje que convierte texto en códigos de habla (Indic-Mio, un fine-tune de MioTTS-0.6B basado en Qwen3, con 608.894.976 parámetros y cuantizado en Q8_0 a GGUF), un decodificador de códec que transforma esos códigos en audio a 44,1 kHz (MioCodec-25Hz-44.1kHz-v2 exportado a ONNX) y un codificador de hablante basado en las capas 1-2 de WavLM que extrae un embedding de voz a partir de un clip de referencia. El repositorio ocupa 1,1 GB en total.

Su relevancia práctica radica en que ofrece cobertura de idiomas poco habituales (asamés, bodo, dogri, konkani, maithili, manipuri, sánscrito, santali, etc.) con un despliegue ligero: llama.cpp para el modelo de lenguaje y ONNX Runtime para los dos modelos de audio, ejecutables en GPU de consumo. La licencia es mixta (Apache-2.0 para el modelo de lenguaje y MIT para los componentes de audio).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en tres etapas: modelo de lenguaje autorregresivo (Qwen3, base de MioTTS-0.6B) que genera códigos de habla + decodificador de códec neuronal (MioCodec, 25 Hz, 44,1 kHz) + codificador de hablante (WavLM, capas 1-2) |
| Parámetros totales | 608.894.976 (modelo de lenguaje); el decodificador ONNX pesa 375.541.416 bytes y el codificador de hablante 117.395.103 bytes en fp32 |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 para el modelo de lenguaje (GGUF); fp32 para los dos modelos ONNX |
| Idiomas soportados | 22 idiomas de la India y inglés: as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur, en |
| Licencia | Mixta: Apache-2.0 (modelo de lenguaje) y MIT (decodificador y codificador de hablante); el Hub la declara como "apache-2.0-and-mit" |
| Formato de pesos | GGUF (modelo de lenguaje) y ONNX (decodificador y codificador de hablante) |

## Arquitectura y entrenamiento

El pipeline sigue un esquema de modelado de audio discreto en dos fases. En la primera, el modelo de lenguaje Indic-Mio —un fine-tune de SPRINGLab sobre Aratako/MioTTS-0.6B, que a su vez parte de Qwen3— recibe el texto y genera una secuencia de códigos de habla discretos a una tasa de 25 Hz. En la segunda, el decodificador MioCodec reconstruye la forma de onda a 44,1 kHz a partir de esos códigos, con enmascarado por longitud (length-masked) para manejar secuencias de distinta duración. El codificador de hablante, derivado de las capas 1-2 de microsoft/wavlm-base-plus, produce un embedding de voz a partir de un clip de referencia que condiciona la síntesis.

El repositorio no entrena nada: el fichero `indic-mio-q8_0.gguf` es una copia sin modificar de `iiftekher/Indic-Mio-Q8_0-GGUF` (commit `bedb34a3c1db7aac823ba84235bc9a0103e501d5`), y los dos ONNX son exportaciones propias de Editrig de `Aratako/MioCodec-25Hz-44.1kHz-v2` (commit `67faba34153fe74e6665991c432a7327e23c5c1c`). No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; la model card remite a las fichas de los modelos originales para esos detalles. La innovación técnica destacable es la separación en tres artefactos independientes con formatos de ejecución estándar (GGUF + ONNX), lo que permite sustituir o reentrenar cada etapa por separado.

## Capacidades

- Síntesis de voz (text-to-speech) en 22 idiomas de la India y en inglés, incluyendo idiomas de bajos recursos como bodo, dogri, konkani, maithili, manipuri, sánscrito y santali.
- Control de emoción mediante etiquetas en el texto de entrada.
- Control de énfasis y acentuación de palabras (word stress).
- Clonación de voz a partir de un clip corto de referencia, mediante el codificador de hablante WavLM.
- Salida de audio a 44,1 kHz con códigos de códec a 25 Hz.
- Ejecución local en GPU con llama.cpp (modelo de lenguaje) y ONNX Runtime (decodificador y codificador).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada más allá del clip de referencia para clonación.

## Casos de uso

- Audiolibros y narración multilingüe: el modelo puede generar narraciones en cualquiera de los 22 idiomas soportados a partir de texto plano, con etiquetas de emoción para diferenciar diálogos y pasajes descriptivos, y con una única voz clonada consistente a lo largo de toda la obra.
- Atención al cliente en idiomas regionales: permite construir interfaces de voz para usuarios de asamés, bengalí, guyaratí, canarés, malabar, maratí, tamil, telugu u oriya, idiomas que la mayoría de los TTS comerciales no cubren, ejecutando el pipeline en una GPU local sin depender de servicios en la nube.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de documentos, noticias o interfaces en lenguas indias con control de énfasis para resaltar términos clave, usando el modelo de lenguaje en Q8_0 y el decodificador ONNX en un equipo con GPU de consumo.
- Doblaje y localización de contenido audiovisual: generación de pistas de voz en distintos idiomas indios manteniendo la misma identidad de voz mediante el codificador de hablante, útil para doblar material formativo o corporativo a varios idiomas con un solo locutor de referencia.
- Sistemas de megafonía y avisos públicos: síntesis de anuncios en estaciones, aeropuertos o comercios en el idioma local, con la ventaja de que el pipeline completo cabe en 1,1 GB de disco y se ejecuta con llama.cpp y ONNX Runtime sin infraestructura especializada.
- Prototipado de asistentes de voz para investigación lingüística: el acceso a los tres componentes por separado (GGUF, decodificador ONNX y codificador ONNX) permite experimentar con embeddings de hablante, tasas de códec o cuantizaciones alternativas del modelo de lenguaje sin reentrenar el pipeline completo.
- Generación de voces para videojuegos y contenido interactivo: clonación de voces de actores con su consentimiento y generación de líneas de diálogo con marcas de emoción, ejecutable en local para evitar enviar guiones a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de lenguaje en Q8_0 ocupa 653 MB en disco, por lo que necesita del orden de 1 GB de VRAM o memoria unificada; el decodificador ONNX en fp32 ocupa 375 MB y el codificador de hablante 117 MB, lo que suma aproximadamente 1,2 GB adicionales. En total, el pipeline completo requiere del orden de 2-3 GB de VRAM, aunque no se han publicado mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funcionaría en RTX 3050, RTX 4060, RTX 4090, A100 o H100. Para el modelo de lenguaje, llama.cpp permite descargar capas a CPU si la VRAM es insuficiente.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño reducido de los tres artefactos.
- Opciones de despliegue: llama.cpp para `indic-mio-q8_0.gguf` y ONNX Runtime para `mio-decoder.onnx` y `mio-speaker.onnx`, que es exactamente el esquema que usa la aplicación Editrig. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Expressive Indian Voices (este paquete) | 608,9 M (LM) + códec y codificador | No disponible | 22 idiomas de la India + inglés | Apache-2.0 + MIT | GGUF + ONNX |
| Aratako/MioTTS-0.6B | 0,6 B | No disponible | No disponible | No disponible | No disponible |
| SPRINGLab/Indic-Mio | No disponible | No disponible | No disponible | Apache-2.0 | No disponible |
| iiftekher/Indic-Mio-Q8_0-GGUF | No disponible | No disponible | No disponible | Apache-2.0 | GGUF |

La comparativa se limita a los modelos de los que este paquete deriva, ya que no se dispone de datos de benchmarks ni de especificaciones completas de alternativas TTS multilingües indias en la información proporcionada. La diferencia principal de este repositorio frente a sus fuentes es que integra las tres etapas (modelo de lenguaje, decodificador y codificador de hablante) en formatos listos para ejecución local y con licencias explícitas por componente.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al tratarse de un modelo entrenado sobre datos de habla india, la calidad puede variar entre idiomas y dialectos, especialmente en los de menor representación (bodo, dogri, konkani, manipuri, santali).
- Riesgo de alucinación: el modelo de lenguaje genera códigos de habla a partir de texto; no se ha publicado información sobre su comportamiento ante entradas ambiguas, errores de pronunciación en nombres propios o texto fuera de dominio.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; el soporte se limita a los 22 idiomas indios listados y al inglés, sin cobertura de otras lenguas.
- Restricciones de licencia: la licencia es mixta. El modelo de lenguaje es Apache-2.0 (con NOTICE de SPRINGLab e iiftekher) y los dos ONNX son MIT (MioCodec, AliasingFreeNeuralAudioSynthesis y WavLM). Es obligatorio conservar los ficheros de licencia y el NOTICE al redistribuir.
- Clonación de voz: el codificador de hablante permite copiar una voz a partir de un clip corto. La model card exige el consentimiento del hablante y prohíbe imitar a alguien sin permiso; en producción conviene añadir controles de consentimiento y trazabilidad.
- Caveat de producción: el repositorio no entrena nada y redistribuye artefactos de terceros; la calidad final depende de los modelos originales y de la versión de llama.cpp y ONNX Runtime utilizada. No hay métricas publicadas de latencia, throughput ni calidad subjetiva (MOS).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/rigstudio/expressive-indian-voices
- Modelo de lenguaje original (GGUF): https://huggingface.co/iiftekher/Indic-Mio-Q8_0-GGUF
- Modelo de lenguaje upstream: https://huggingface.co/SPRINGLab/Indic-Mio
- Base del modelo de lenguaje: https://huggingface.co/Aratako/MioTTS-0.6B
- Códec original: https://huggingface.co/Aratako/MioCodec-25Hz-44.1kHz-v2
- Codificador de hablante base: https://huggingface.co/microsoft/wavlm-base-plus
- Aplicación Editrig: https://editrig.app
