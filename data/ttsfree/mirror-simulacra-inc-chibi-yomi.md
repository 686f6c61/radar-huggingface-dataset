# ttsfree/mirror-simulacra-inc-chibi-yomi

## Resumen

chibi-yomi es un modelo pequeno de 10,3 millones de parametros desarrollado por simulacra-inc que convierte texto japones en sus lecturas en kana y acentos de tono (pitch accent). Su funcion es actuar como capa de grafema a fonema (G2P) para el sistema de sintesis de voz chibi-tts: genera los fonemas y un valor de tono de 0 a 3 por simbolo, junto con las fronteras entre frases acentuales. La entrada puede incluir kanji, numeros y palabras en ingles, que se resuelven mediante un diccionario auxiliar de 8.834 palabras y 64 frases (`words.tsv`).

El modelo se distribuye en dos formatos: un checkpoint en float32 (`model.safetensors`) para el paquete Python `chibi_yomi` y dos cuantizaciones GGUF (int8 e int4) pensadas para ejecutarse en el navegador mediante `chibi-runtime`. La ficha disponible corresponde a un espejo no modificado alojado por ttsfree, que conserva los ficheros de runtime con los que TTSFree4U genera las voces, verificado por SHA-256 contra el repositorio original.

Es relevante porque demuestra que un modelo de 10 millones de parametros puede cubrir la tarea de G2P japones con acentos de tono en un entorno de navegador (6,8 MB en int4), con precision competitiva frente a sistemas basados en diccionario y reglas como Haqumei, y con ventajas claras en numeros y palabras en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza CTC (token-classification) |
| Parametros totales | 10.276.003 (~10,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float32 (checkpoint), int8 (GGUF, 11,2 MB), int4 (GGUF, 6,8 MB) |
| Idiomas soportados | japones (etiqueta `ja` en la model card original); diccionario auxiliar de palabras en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32) y GGUF (int8/int4, solo para chibi-runtime) |

## Arquitectura y entrenamiento

chibi-yomi es un transformer con cabeza de clasificacion de tokens entrenada con CTC, disenado para etiquetar secuencias de texto japones con su lectura en kana y la posicion de caida del tono. La salida se organiza en frases acentuales separadas por `/` y marca la caida de tono tras la mora correspondiente; ademas produce la capa 1 que consume chibi-tts: fonemas con un valor de tono de 0 a 3 por simbolo.

El preentrenamiento utilizo frases de la Wikipedia japonesa (`wikimedia/wikipedia`, version 20231101.ja, CC BY-SA 4.0), con lecturas y acentos generados por Haqumei 0.12.4 (Apache-2.0). El ajuste fino se hizo con datos sinteticos producidos por un LLM (frases y sus lecturas, no publicos), mezclados con frases de Wikipedia y con acentos de Haqumei. El diccionario `words.tsv` recoge palabras en ingles frecuentes en las frases de Wikipedia o presentes en los datos de ajuste fino, corregidas manualmente donde la lectura era erronea, asi como frases hechas como "thank you".

## Capacidades

- Conversion de texto japones a lecturas en kana, incluyendo kanji, numeros y palabras en ingles mediante diccionario.
- Prediccion de acentos de tono: tipo de acento por frase acentual y valor de tono de 0 a 3 por fonema.
- Segmentacion en frases acentuales (marcador `/`).
- Generacion de la "capa 1" de entrada para chibi-tts: secuencia de fonemas con etiquetas especiales (`<bos>`, `<sp>`).
- Resolucion de palabras y frases en ingles dentro de texto japones (8.834 palabras y 64 frases en `words.tsv`).
- Ejecucion en navegador mediante `chibi-runtime` (npm) con pesos int4/int8 en cache local.
- Uso en Python mediante el paquete `chibi_yomi`.
- No dispone de generacion de texto libre, razonamiento, codigo, vision, tool calling ni modo de pensamiento: es exclusivamente un etiquetador G2P.

## Casos de uso

- Sintesis de voz en navegador (TTS): chibi-yomi alimenta a chibi-tts con fonemas y valores de tono; al ejecutarse con pesos int4 de 6,8 MB en el cliente, permite locuciones japonesas sin servidor de inferencia.
- Aplicaciones web de lectura asistida: extensiones o paginas que anaden furigana y marcas de acento a texto japones para estudiantes, descargando `words.tsv` y el GGUF al cache del navegador.
- Generacion de subtitulos y guiones para locucion: el modelo produce la segmentacion en frases acentuales, util para sincronizar pausas en pipelines de audio.
- Normalizacion de numeros y prestamos del ingles: con un 85,4% de acierto en numeros y 83,5% en palabras en ingles frente al 57% de Haqumei, es adecuado para voces que deben leer cifras y terminos tecnicos en japones.
- Doblaje o narracion de contenido de Wikipedia japonesa: el preentrenamiento esta alineado con ese dominio, por lo que la lectura de articulos enciclopedia es un escenario natural.
- Prototipado de front-ends G2P: comparar o sustituir sistemas basados en reglas en un pipeline Python de 41,1 MB (float32) sin dependencias pesadas.
- Sistemas embebidos o sin GPU: con 10,3 M de parametros, la inferencia en CPU del checkpoint float32 es viable para lotes pequenos de frases.

## Benchmarks y rendimiento

Resultados publicados en la model card original (con diccionario de palabras en ingles, frente a Haqumei 0.12.4). Las frases y palabras en ingles son conjunto retenido de los datos de ajuste fino, lo que favorece a chibi-yomi.

| Conjunto de evaluacion | chibi-yomi | Haqumei 0.12.4 |
|---|---:|---:|
| Lectura de frases, JSUT (1.000 frases) | 83,5% | 85,3% |
| Tipos de acento, frases JSUT | 85,6% | 85,7% |
| Lecturas de kanji, JKYB (13.536 frases) | 97,4% | 99,3% |
| Numeros (335 frases) | 85,4% | 57,0% |
| Palabras en ingles (316 frases) | 83,5% | 57,3% |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier formato; el checkpoint float32 ocupa 41,1 MB y los GGUF 11,2 MB (int8) y 6,8 MB (int4), por lo que la memoria de pesos es despreciable y el consumo real dependera de la longitud de la secuencia.
- GPU recomendadas: no se requiere GPU; apto para CPU, navegador, Raspberry Pi o telefonos.
- Cabe en cualquier GPU de consumo, incluida RTX 4090 y modelos anteriores, y en entornos sin GPU.
- Opciones de despliegue: paquete Python `chibi_yomi` (checkpoint safetensors) y `chibi-runtime` (npm, GGUF int8/int4 en navegador). Los GGUF solo funcionan con chibi-runtime, no son compatibles con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: la model card remite al repositorio de GitHub para los datos de velocidad en navegador; no se proporcionan cifras en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (JSUT / JKYB) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| chibi-yomi | 10,3 M | no disponible | 83,5% / 97,4% | Apache-2.0 | HF, Python, navegador |
| Haqumei 0.12.4 | no aplica (diccionario + reglas) | no aplica | 85,3% / 99,3% | Apache-2.0 | GitHub |
| Otros modelos G2P japoneses con pitch accent | no disponible | no disponible | no disponible | no disponible | no disponible |

Haqumei obtiene una ligera ventaja en kanji y frases JSUT, mientras que chibi-yomi supera ampliamente a Haqumei en numeros (85,4% frente a 57,0%) y palabras en ingles (83,5% frente a 57,3%), y aporta acentos de tono y fonemas de forma integrada para TTS.

## Limitaciones y advertencias

- El espejo ttsfree no modifica los ficheros ni anade licencia; todos los derechos son de los autores originales (simulacra-inc).
- La evaluacion de palabras y numeros en ingles es sobre datos retenidos del ajuste fino, lo que puede sobreestimar el rendimiento real en textos fuera de esa distribucion.
- El reparto de aciertos en acentos y kanji queda ligeramente por debajo de Haqumei, por lo que en esos dos apartados no es una mejora.
- No hay datos publicados sobre contexto maximo, sesgos, riesgo de alucinacion linguistica ni comportamiento con texto fuera de dominio japones.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio original es un proyecto pequeno con pocas descargas y sin mantenimiento garantizado.
- Los GGUF solo son utilizables con chibi-runtime; no se pueden cargar en herramientas estandar de inferencia.
- `words.tsv` cubre 8.834 palabras y 64 frases en ingles; terminos fuera de ese diccionario pueden leerse de forma incorrecta.
- El modelo no es un modelo de lenguaje general: no admite instrucciones, razonamiento, codigo ni llamadas a herramientas.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/ttsfree/mirror-simulacra-inc-chibi-yomi
- Repositorio original en Hugging Face: https://huggingface.co/simulacra-inc/chibi-yomi
- Codigo y entrenamiento: https://github.com/simulacra-inc/chibi-yomi
- Runtime de navegador: https://github.com/simulacra-inc/chibi-runtime
- Paquete npm: https://www.npmjs.com/package/chibi-runtime
- TTSFree4U: https://ttsfree4u.vercel.app
- Dataset de preentrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
- Haqumei: https://github.com/o24s/haqumei
- JSUT Label: https://github.com/sarulab-speech/jsut-label
- JKYB: https://github.com/Parakeet-Inc/Joyo-Kanji-Yomi-Benchmark-Parakeet-Edition
