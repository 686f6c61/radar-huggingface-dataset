# simulacra-inc/chibi-tts

## Resumen

chibi-tts es un sintetizador de voz en japones de 4,5 millones de parametros desarrollado por simulacra-inc. Convierte texto en audio a 24 kHz con dos voces disponibles, yamato y mio, y esta disenado para ejecutarse tanto en Python como en el navegador mediante su propio runtime en WebAssembly/JavaScript. La arquitectura combina un transformer con un modelo source-filter para la generacion de la onda, un enfoque poco habitual que prioriza la ligereza frente a los modelos TTS neuronales de gran tamano.

El modelo no lee el texto de forma autonoma: la conversion de texto a lecturas y acentos la realiza chibi-yomi, un modelo complementario del mismo autor. chibi-tts aprendio a partir de la salida de un modelo maestro, Irodori-TTS v4.1-Small, lo que le permite alcanzar una tasa de error de fonemas inferior a la del propio maestro en el conjunto de test (0,43 % frente a 0,67 % en la voz yamato).

Su relevancia actual reside en la combinacion de tamano minimo (5,1 MB en int8 y 3,1 MB en int4), licencia Apache 2.0 y ejecucion en navegador con velocidades superiores a 57 veces el tiempo real, lo que lo hace adecuado para aplicaciones web con sintesis de voz local sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modelo source-filter |
| Parametros totales | 4.533.067 (4,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float32, int8, int4 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, 18,2 MB), GGUF (int8 5,1 MB, int4 3,1 MB) |

## Arquitectura y entrenamiento

chibi-tts emplea una arquitectura hibrida que combina un transformer con un modelo source-filter para la sintesis de la forma de onda. El transformer procesa la secuencia de entrada y el modelo source-filter genera la senal de audio a 24 kHz. El modelo no incluye un componente de lectura de texto: las lecturas y acentos se obtienen de chibi-yomi, un modelo separado del mismo autor.

El entrenamiento se realizo con datos sinteticos: las frases fueron generadas por un LLM para este proyecto (CC0 1.0) y el audio de entrenamiento es la salida de Irodori-TTS v4.1-Small en las voces yamato y mio, disenadas a partir de descripciones textuales. Cada clip fue verificado con japanese-hubert-base-phoneme-ctc-v4 para comprobar que decia su texto y alinear los fonemas, la afinacion se siguio con torchfcpe y Qwen3-ASR-1.7B realizo una segunda verificacion para detectar palabras mal leidas. Las lecturas y acentos de las frases de entrenamiento provienen de Haqumei 0.12.4.

## Capacidades

- Sintesis de voz en japones a 24 kHz con dos voces: yamato y mio.
- Conversion de texto a voz a partir de lecturas y acentos proporcionados por chibi-yomi.
- Ejecucion en Python mediante el paquete chibi_tts.
- Ejecucion en navegador mediante chibi-runtime (paquete npm) con pesos int8 e int4.
- Generacion de audio en formato WAV con soundfile.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento.
- No dispone de capacidades multilingues: solo japones.

## Casos de uso

- Lectura de contenido web en el navegador: chibi-runtime descarga los pesos int4 (3,1 MB) y los cachea, permitiendo leer articulos o noticias en japones con sintesis local sin enviar texto a un servidor externo.
- Aplicaciones de accesibilidad: integracion en lectores de pantalla o extensiones de navegador para leer texto seleccionado en japones con dos voces seleccionables, con una huella de memoria inferior a 5 MB.
- Asistentes conversacionales ligeros en el cliente: la velocidad de 57-61 veces el tiempo real en un Apple M5 permite sintetizar respuestas de forma casi instantanea sin latencia de red.
- Prototipado de interfaces de voz en japones: desarrolladores que necesitan una voz sintetica para demos o pruebas de UX pueden desplegarla en Python con una sola linea de instalacion.
- Generacion de audio para contenido educativo o narracion de textos japoneses: el modelo produce audio a 24 kHz adecuado para materiales de aprendizaje de idiomas.
- Sistemas embebidos o entornos con restricciones de memoria: con 4,5 M de parametros y cuantizacion int4, cabe en dispositivos con recursos muy limitados donde otros modelos TTS no son viables.

## Benchmarks

La evaluacion se realizo con un reconocedor de fonemas que escucho, sin el texto, las 191 frases de test reservadas del conjunto de entrenamiento y comparo los fonemas reconocidos con la lectura de chibi-yomi.

| Tasa de error de fonemas | yamato | mio |
|---|---:|---:|
| chibi-tts | 0,43 % | 0,73 % |
| Irodori-TTS v4.1-Small (maestro) | 0,67 % | 1,29 % |

chibi-tts pronuncia la lectura que recibe, mientras que el maestro lee el texto de forma autonoma. En Chrome sobre un Apple M5, chibi-runtime lee el texto con chibi-yomi y lo sintetiza 57,1 veces (yamato) y 60,9 veces (mio) mas rapido que el tiempo real.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en float32 (18,2 MB de pesos), aproximadamente 5,1 MB en int8 y 3,1 MB en int4.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En navegador se ejecuta sobre WebAssembly/JavaScript.
- Cabe en cualquier GPU consumer, incluida la mas basica, y en CPU de portatiles y moviles.
- Opciones de despliegue: paquete Python chibi_tts (safetensors), paquete npm chibi-runtime (GGUF int8/int4 en navegador). No soporta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 57,1 veces el tiempo real (yamato) y 60,9 veces (mio) en Chrome sobre Apple M5 con chibi-runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chibi-tts | 4,5 M | no disponible | 0,43 % / 0,73 % | Apache 2.0 | Hugging Face, npm, GitHub |
| Irodori-TTS v4.1-Small | no disponible | no disponible | 0,67 % / 1,29 % | no disponible | Hugging Face |
| Semantic-DACVAE-Japanese-32dim | no disponible | no disponible | no disponible | MIT | Hugging Face |

Irodori-TTS v4.1-Small es el modelo maestro del que chibi-tts aprendio; chibi-tts obtiene una tasa de error de fonemas menor pero requiere chibi-yomi para la lectura del texto. Semantic-DACVAE-Japanese-32dim es el codec utilizado en el entrenamiento, no un modelo TTS comparable directamente.

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues.
- Depende de chibi-yomi para la conversion de texto a lecturas y acentos; sin ese modelo no puede leer texto de forma autonoma.
- Los datos de entrenamiento son sinteticos (salida de Irodori-TTS v4.1-Small), por lo que el modelo hereda las caracteristicas y posibles sesgos del maestro.
- La salida oficial de Irodori-TTS lleva marca de agua SilentCipher; no se especifica si los clips derivados la conservan.
- Solo dispone de dos voces (yamato y mio); no hay soporte para voces personalizadas.
- Los archivos GGUF solo funcionan con chibi-runtime; no son compatibles con llama.cpp ni con otros runtimes GGUF.
- No se han publicado datos sobre sesgos, alucinaciones o comportamiento fuera del dominio japones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simulacra-inc/chibi-tts
- chibi-yomi (modelo de lectura): https://huggingface.co/simulacra-inc/chibi-yomi
- Repositorio GitHub chibi-tts: https://github.com/simulacra-inc/chibi-tts
- Repositorio GitHub chibi-runtime: https://github.com/simulacra-inc/chibi-runtime
- Paquete npm chibi-runtime: https://www.npmjs.com/package/chibi-runtime
- Irodori-TTS v4.1-Small (maestro): https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Semantic-DACVAE-Japanese-32dim (codec): https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- japanese-hubert-base-phoneme-ctc-v4: https://huggingface.co/prj-beatrice/japanese-hubert-base-phoneme-ctc-v4
- Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- torchfcpe: https://github.com/CNChTu/FCPE
- Haqumei: https://github.com/o24s/haqumei
- tiny-voca (codigo base): https://github.com/n4ze3m/tiny-voca
