# sakasegawa/Irodori-TTS-v5-Small-MF-GGUF

## Resumen

Irodori-TTS-v5-Small-MF-GGUF es una conversión al formato GGUF del modelo de síntesis de voz Irodori-TTS v5-Small-MF, desarrollado originalmente por Aratako y cuantizado por el usuario sakasegawa para su uso exclusivo con el motor speech.cpp (versión 0.16.0 o superior). Se trata de un modelo de texto a voz especializado en japonés que incorpora su propio códec de audio, Semantic-DACVAE-Japanese-32dim, en un único archivo. Con 1.269 millones de parámetros, sintetiza voz en 4 pasos de muestreo gracias a la destilación con MeanFlow.

La relevancia de esta ficha radica en que los archivos GGUF generados son incompatibles con llama.cpp, LM Studio, Ollama y cualquier otra herramienta que lea GGUF estándar: el diseño interno sigue el formato propio de speech.cpp. Esto supone una restricción importante para quien espere integrarlo en pipelines habituales de LLM. A cambio, ofrece clonación de voz a partir de grabaciones de referencia de hasta 120 segundos, control del estilo mediante etiquetas en el texto y descripciones en lenguaje natural, y continuación de audio previo manteniendo la misma voz.

El modelo está publicado bajo licencia MIT y solo soporta japonés. El repositorio ocupa 8,1 GB e incluye cinco cuantizaciones (F16, Q8_0, Q6_K, Q5_K y Q4_K), todas con el códec de 48 kHz en F32. Es una opción interesante para desarrolladores que necesiten TTS japonés de calidad con control fino del habla y puedan asumir la dependencia de speech.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión destilado con MeanFlow (4 pasos de muestreo) para TTS, con codificador de texto, codificador de estilo, codificador de hablante, codificador de prefijo y códec de audio Semantic-DACVAE-Japanese-32dim |
| Parametros totales | 1.269.372.036 (1,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; acepta párrafos de hasta un minuto de audio por petición y referencias de voz de hasta 120 s |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K (el códec se mantiene siempre en F32) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT (el códec incluye además Apache 2.0 de su modelo base) |
| Formato de pesos | GGUF específico de speech.cpp (no compatible con llama.cpp, LM Studio ni Ollama) |

## Arquitectura y entrenamiento

El modelo base, Irodori-TTS v5-Small-MF, es una destilación de Irodori-TTS v5-Small mediante MeanFlow, una técnica que integra la guía (guidance) dentro del propio modelo y reduce la síntesis a 4 pasos de muestreo. La arquitectura completa encadena varios componentes: un codificador de texto, un codificador de estilo que procesa etiquetas y descripciones de modo de habla, un codificador de hablante y un codificador de prefijo para la clonación de voz, y el códec de audio Semantic-DACVAE-Japanese-32dim que opera a 48 kHz. La conversión GGUF empaqueta el modelo y el códec en un único archivo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí detalla que el modelo no fue entrenado con descripciones de voz en palabras, por lo que rechaza el parámetro `voice_caption`: para obtener una voz descrita verbalmente hay que grabar una referencia con el modelo irodori-tts-v5 y usar esa grabación. La validación de la conversión se realizó comparando cada etapa contra los tensores de la implementación oficial en CPU con float32, con resultados de 110 dB de SNR en CPU, 64 dB en Metal y 62 dB en una RTX 2080 con Vulkan para el codificador de texto y estilo.

## Capacidades

- Síntesis de voz en japonés a 48 kHz con 4 pasos de muestreo por defecto.
- Clonación de voz a partir de una grabación de referencia de hasta 120 segundos, codificada al añadirla.
- Uso de archivos de voz precalculados con `speech voice`; los generados para Irodori-TTS v4.1 o v5-Small son compatibles gracias al hash del códec.
- Modo `none` en el que el modelo elige la voz por sí mismo.
- Control del estilo mediante etiquetas insertadas en el texto (por ejemplo, `[cheerful, animated]`) y mediante el parámetro `instructions` con descripciones en lenguaje natural del modo de hablar.
- Continuación de audio previo: puede seguir hablando con la voz de una grabación dada, indicando el audio original y su transcripción.
- Procesamiento de párrafos de hasta un minuto de duración en una sola petición.
- Servidor HTTP compatible con la API de voz de OpenAI mediante `speech serve`, con página web de prueba integrada.
- No soporta tool calling, agentes ni razonamiento multi-paso; es exclusivamente un modelo de texto a voz.

## Casos de uso

- Audiolibros y narración en japonés: el modelo acepta párrafos de hasta un minuto por petición y permite dirigir la interpretación con etiquetas de estilo, lo que facilita alternar tonos narrativos dentro de un mismo capítulo sin cambiar de voz.
- Doblaje y locución con voz de referencia: a partir de una grabación de hasta 120 s se genera un archivo de voz reutilizable que mantiene el timbre del locutor original en todos los fragmentos posteriores, útil para series o vídeos con muchos cortes.
- Asistentes de voz para atención al cliente en japonés: el servidor integrado expone una API compatible con la de OpenAI, de modo que se puede conectar a un frontend de voz existente sin adaptar el cliente.
- Continuación de audio en producción de pódcast: la opción de continuación con el audio original y su transcripción permite generar nuevas frases con la misma voz de una grabación ya emitida, por ejemplo para corregir o ampliar una sección.
- Prototipado de interfaces conversacionales: el modo `none` permite generar voces sin necesidad de disponer de muestras, lo que agiliza demos y pruebas de concepto antes de contar con locutores reales.
- Generación de avisos y anuncios con estilo controlado: las etiquetas en el texto permiten marcar partes animadas, serias o enfáticas, adecuado para mensajes de megafonía, anuncios públicos o contenido educativo donde el tono importa.
- Integración en herramientas de accesibilidad: la síntesis a 48 kHz y la clonación de voz permiten crear lectores de pantalla o sistemas de comunicación aumentativa con la voz del propio usuario a partir de una grabación corta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye comprobaciones de fidelidad numérica de la conversión GGUF frente a la implementación oficial:

| Comprobacion | CPU, F32 | Metal, F32 | RTX 2080, Vulkan |
|---|---|---|---|
| Codificador de texto y estilo | 110 dB SNR | 64 dB | 62 dB |

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 1,65 GB y el F16 2,73 GB; el Q4_K baja a 1,11 GB. Al incluir el códec en F32, el consumo real de memoria es algo superior al tamaño del archivo, por lo que conviene reservar entre 2 y 4 GB según la cuantización.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las cuantizaciones pequeñas; una RTX 2080 con Vulkan ya está validada en la model card para las comprobaciones de precisión. Para F16 con margen, una RTX 4090 o superior resulta holgada.
- Cabe en GPU de consumo: sí, las cuantizaciones Q4_K, Q5_K y Q6_K caben en tarjetas de gama media con 4-6 GB de VRAM; la F16 requiere alrededor de 3 GB solo para los pesos.
- Opciones de despliegue: exclusivamente speech.cpp 0.16.0 o superior, mediante los comandos `speech voice`, `speech tts` y `speech serve`. No es compatible con vLLM, llama.cpp, Ollama, LM Studio ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que la síntesis usa 4 pasos de MeanFlow por defecto, lo que reduce el coste computacional frente a modelos de difusión con más pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Formato y motor |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-MF-GGUF (esta ficha) | 1,3B | Parrafos de hasta 1 min; referencias de hasta 120 s | Japones | MIT | GGUF propio de speech.cpp |
| Irodori-TTS v5-Small (original, Aratako) | 1,3B (misma base) | Igual que la version cuantizada | Japones | MIT | Pesos originales; requiere la implementacion oficial |
| Irodori-TTS v4.1 | No disponible | No disponible | Japones | No disponible | Compatible con archivos de voz de esta version |

No se dispone de datos de benchmarks comparativos con otros modelos de TTS en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento objetiva.

## Limitaciones y advertencias

- Solo soporta japonés; no se ha entrenado para otros idiomas.
- No acepta descripciones de voz en palabras (`voice_caption` queda rechazado); para una voz descrita verbalmente hay que grabar una referencia con irodori-tts-v5.
- Los archivos GGUF no funcionan en llama.cpp, LM Studio, Ollama ni ninguna herramienta que lea GGUF estándar; la dependencia de speech.cpp 0.16.0 o superior es obligatoria.
- Riesgo de alucinación y artefactos de pronunciación en textos con nombres propios, siglas o términos poco frecuentes, propio de los sistemas TTS; no se documentan tasas concretas.
- Sesgos de voz no documentados: al no haberse entrenado con descripciones verbales de voz, el modo `none` puede reproducir sesgos del corpus de entrenamiento no especificados.
- La licencia MIT permite uso comercial, pero el códec incorpora una licencia Apache 2.0 de su modelo base que debe respetarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 10 de diciembre de 2026; se trata de una conversión reciente sin validación comunitaria extensa.
- La fidelidad de la cuantización se degrada en GPU (64 dB en Metal y 62 dB en Vulkan frente a 110 dB en CPU), un dato a tener en cuenta si se busca máxima calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sakasegawa/Irodori-TTS-v5-Small-MF-GGUF
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Códec base: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Repositorio de Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación de Irodori-TTS en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/irodori-tts.md#irodori-tts-v5
- Documentación de la línea de comandos: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
