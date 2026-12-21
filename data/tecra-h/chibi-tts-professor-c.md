# tecra-H/chibi-tts-professor-c

## Resumen

chibi-tts-professor-c es un modelo de síntesis de voz (text-to-speech) en japonés desarrollado por el usuario tecra-H, afinado a partir del modelo base simulacra-inc/chibi-tts mediante el procedimiento add-voice del runtime chibi-runtime. La voz resultante, denominada professor-c, es una voz completamente sintética que representa a un profesor universitario masculino de unos 50 años, creada específicamente para prácticas de entrevistas con IA. No está modelada sobre ninguna persona real ni imita a ninguna.

El modelo se distribuye en formato GGUF cuantizado a int4 con un tamaño aproximado de 3,1 MB y 4.533.451 parámetros, lo que lo convierte en un modelo extremadamente ligero orientado a ejecución en el navegador o en entornos Node.js a través del paquete npm chibi-runtime. El archivo GGUF incluye además las voces originales yamato y mio del modelo base.

Su relevancia radica en su carácter de ejemplo de fine-tuning de voces sintéticas para TTS ligero en japonés, con licencia Apache 2.0 y un flujo de integración muy sencillo mediante JavaScript. No obstante, el repositorio no presenta descargas ni interacciones en el momento de la consulta, y la información técnica publicada es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS afinado desde simulacra-inc/chibi-tts mediante add-voice) |
| Parametros totales | 4.533.451 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (GGUF) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (chibi-runtime/chibi-tts-int4.gguf, ~3,1 MB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base simulacra-inc/chibi-tts; únicamente indica que chibi-tts-professor-c se obtiene mediante el procedimiento add-voice de chibi-runtime, que afina el modelo base para incorporar una nueva voz. El entrenamiento consistió en 1.000 pasos de fine-tuning a partir de una voz docente sintética.

El modelo resultante conserva las voces originales yamato y mio del modelo base dentro del mismo archivo GGUF, y la lectura en japonés (chibi-yomi) se obtiene del modelo oficial según el flujo habitual de chibi-runtime. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en japonés con la voz professor-c (profesor universitario masculino de unos 50 años, completamente sintética).
- Generación de audio con tasa de muestreo devuelta por el runtime (sampleRate) mediante la API speaker.speak(texto, { voice: "professor-c" }).
- Inclusión de las voces yamato y mio del modelo base en el mismo archivo GGUF.
- Integración directa en JavaScript/Node.js a través del paquete npm chibi-runtime.
- No dispone de soporte de tool calling, razonamiento multi-paso, visión ni otras modalidades; es un modelo exclusivamente de text-to-speech.

## Casos de uso

- Prácticas de entrevista con IA: el modelo genera las intervenciones habladas de un entrevistador con voz de profesor universitario, permitiendo simular entrevistas realistas en japonés dentro de una aplicación web o Node.js.
- Asistentes educativos en japonés: puede narrar explicaciones o contenidos formativos con una voz calmada y adulta adecuada para contextos académicos.
- Prototipado de aplicaciones de voz en el navegador: al pesar unos 3,1 MB en int4 y ejecutarse mediante chibi-runtime, permite añadir TTS japonés a demos sin infraestructura de servidor dedicada.
- Contenido de audio sintético para materiales de estudio: generación de locuciones en japonés para cursos, guiones o simulaciones docentes.
- Integración en pipelines de e-learning: el modelo puede invocarse desde scripts Node.js para producir audio de forma programática en la generación de contenidos.
- Evaluación de técnicas de fine-tuning de voces: sirve como referencia reproducible del procedimiento add-voice de chibi-runtime para experimentar con nuevas voces sintéticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el archivo GGUF int4 ocupa aproximadamente 3,1 MB, por lo que el modelo es extremadamente ligero.
- GPU recomendadas: no disponible; por su tamaño, no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo e incluso en CPU, dado el tamaño del archivo (int4, ~3,1 MB).
- Opciones de despliegue: chibi-runtime (paquete npm, uso en Node.js o navegador) con el archivo chibi-runtime/chibi-tts-int4.gguf; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| chibi-tts-professor-c | 4.533.451 | no disponible | ja | Apache 2.0 | GGUF (int4) | Hugging Face (0 descargas, 0 likes) |
| simulacra-inc/chibi-tts (modelo base) | no disponible | no disponible | ja | no disponible | no disponible | Hugging Face |
| Otros modelos TTS japoneses | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo base simulacra-inc/chibi-tts, del que hereda las voces yamato y mio y sobre el que añade la voz professor-c. No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Algunos sonidos palatalizados (por ejemplo, «にゅ» en «入学後») pueden sonar apagados en comparación con las voces originales, según reconoce el autor.
- La voz está diseñada exclusivamente para japonés; no hay soporte documentado de otros idiomas.
- No se han publicado benchmarks ni métricas de calidad objetivas, por lo que el rendimiento real no está cuantificado.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales sobre el uso de la voz sintética.
- El modelo depende del runtime chibi-runtime y de la descarga de la lectura japonesa (chibi-yomi) del modelo oficial, lo que introduce dependencias externas en producción.
- No se especifican la arquitectura interna, el contexto ni los datos de entrenamiento, lo que dificulta evaluar su comportamiento fuera del caso de uso previsto.

## Enlaces

- Hugging Face: https://huggingface.co/tecra-H/chibi-tts-professor-c
- Modelo base: https://huggingface.co/simulacra-inc/chibi-tts
- Paquete npm chibi-runtime: https://www.npmjs.com/package/chibi-runtime
