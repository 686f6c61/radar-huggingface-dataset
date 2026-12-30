# ttsfree/mirror-bbnb-news-native-voices

## Resumen

`ttsfree/mirror-bbnb-news-native-voices` es un espejo (mirror) de los ficheros de ejecución del repositorio `bbnb-news/native-voices`, publicado por el usuario `ttsfree`. No es un modelo entrenado por el autor del espejo: contiene copias sin modificar de grafos ONNX en cuantización int8 de los modelos Indic Tiny TTS de Sulabh Katiyar para tres idiomas índicos (oriya/odia, asamés y panyabí), junto con un vocoder Vocos compartido. El propósito declarado es servir las voces que consume la aplicación TTSFree4U (https://ttsfree4u.vercel.app) aunque el repositorio original se mueva o desaparezca.

Técnicamente, cada idioma se reparte en dos grafos ONNX (encoder de texto `enc.onnx` y decoder de flujo `dec.onnx`) más un vocoder común `voc.onnx`; en este espejo solo están presentes los ficheros del asamés (`as/enc.onnx`, `as/dec.onnx`) y el vocoder, con los SHA-256 verificados frente al origen en la revisión `2c79dd335e35d03b177fffb83731747830c9390b`. La cuantización es weight-only int8 con `DequantizeLinear` y operaciones en coma flotante, pensada para ejecutarse en `onnxruntime-web` en el navegador.

Su relevancia es acotada: no aporta innovación técnica ni un modelo nuevo, sino que documenta la procedencia, las revisiones fijadas y la cadena de licencias (CC BY 4.0 para los modelos y el corpus, MIT para Vocos, MIT/BSD para las fuentes léxicas) de un componente de síntesis de voz multilingüe para idiomas índicos con escasa cobertura en TTS abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal en dos etapas: encoder de texto + decoder de flujo, con vocoder Vocos (mel 24 kHz) |
| Parametros totales | no disponible (el repo declara 0.0 GB; los grafos suman 24 246 059 bytes en ONNX int8) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (TTS por segmentos; no aplica ventana de contexto de LLM) |
| Tipos de cuantizacion | int8 weight-only con DequantizeLinear y operaciones float |
| Idiomas soportados | asamés (`as`) en este espejo; el modelo original cubre también oriya/odia (`or`) y panyabí (`pa`) |
| Licencia | CC BY 4.0 (el espejo no añade licencia nueva; todos los derechos pertenecen a los autores originales) |
| Formato de pesos | ONNX (`enc.onnx`, `dec.onnx`, `voc.onnx`) |

Tamaño de los ficheros incluidos en el espejo:

| Fichero | Bytes | SHA-256 |
|---|---:|---|
| `as/dec.onnx` | 5 026 748 | `5abebe4d75109843aac097456b87d89ad2c3c137da155eeda4f3bc10df7961bd` |
| `as/enc.onnx` | 5 373 226 | `05afb100f2421842148d0d22e1ed8912b670effc71ca351b675183b8e21101a7` |
| `voc.onnx` | 13 842 085 | `a4f74ae39da96607f8e3f395a9b7395d95bd0227c742d29b16fd10f0e1380489` |

## Arquitectura y entrenamiento

El modelo de origen es Indic Tiny TTS, de Sulabh Katiyar, entrenado desde cero sobre el corpus AI4Bharat Rasa (CC BY 4.0) en su variante de asamés. La arquitectura es un pipeline TTS en dos etapas: un encoder de texto y un decoder de flujo que producen la representación mel, seguido de un vocoder Vocos (MIT, `charactr/vocos-mel-24khz`, entrenado sobre LibriTTS, CC BY 4.0), compartido entre los tres idiomas. Los grafos distribuidos son copias ONNX int8 weight-only: los pesos se descomprimen en tiempo de ejecución mediante `DequantizeLinear` y el resto de operaciones se ejecuta en coma flotante, condición necesaria para correr en `onnxruntime-web`.

Los identificadores de token se generan con el frontend de texto en Python propio del modelo, y los parámetros de ejecución están en el `config.json` de cada repositorio de origen. El espejo no documenta número de tokens de entrenamiento, composición detallada del dataset ni procesos de RLHF/DPO; tampoco las fuentes de búsqueda aportan datos de entrenamiento. Las fuentes auxiliares citadas son IndicXlit (MIT) y CMUdict (BSD) para el léxico latino y `indic-numtowords` (MIT) para las tablas de números.

## Capacidades

- Síntesis de voz (text-to-speech) offline sobre texto en asamés, mediante grafos ONNX ejecutables en el navegador con `onnxruntime-web`.
- Reparto por voz: el repositorio de origen cubre las tres lenguas (or, as, pa) con voces femenina y masculina; este espejo solo incluye los grafos de asamés más el vocoder compartido.
- Conversión de números y texto latino a la forma hablada en el idioma destino mediante las tablas de `indic-numtowords` y los léxicos IndicXlit/CMUdict.
- Ejecución en cliente sin GPU dedicada, al ser grafos int8 de 24,2 MB en total.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni visión.

## Casos de uso

- Lectura de noticias en el navegador: el origen se usa en www.bbnb.news para leer noticias en el idioma del lector; el modelo es adecuado porque los grafos ONNX int8 se ejecutan del lado del cliente con `onnxruntime-web` sin enviar texto a un servidor.
- Aplicaciones web de accesibilidad para hablantes de asamés: lectura en voz alta de contenido en el navegador sin servicios en la nube, útil en regiones con conectividad limitada.
- Integración en reproductores de audio para boletines o resúmenes: la separación encoder/decoder/vocoder permite procesar por segmentos y reutilizar el vocoder entre idiomas.
- Servicio de voces con tolerancia a fallos de origen: el espejo fija revisión y hashes SHA-256, de modo que un producto puede seguir sirviendo las voces aunque el repositorio original cambie o desaparezca.
- Prototipado de TTS multilingüe índico en local: con parámetros en `config.json` y frontend de texto en Python, sirve para construir demos reproducibles sin entrenamiento adicional.
- Evaluación de modelos TTS ligeros en dispositivos de gama baja: el tamaño total de los grafos (menos de 25 MB) permite empaquetarlos en una PWA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los grafos suman 24 246 059 bytes en int8, por lo que la huella en memoria es del orden de decenas de megabytes, si bien no se han publicado medidas oficiales.
- GPU recomendada: no disponible; el destino declarado de los grafos es `onnxruntime-web`, es decir, ejecución en navegador sobre CPU o WebGPU sin requisitos especificados.
- GPU de consumo: no disponible; por tamaño, cabe en cualquier equipo de consumo e incluso en dispositivos móviles, aunque no hay cifras publicadas.
- Opciones de despliegue: `onnxruntime-web` (destino principal); en servidor, ONNX Runtime con backend CPU o GPU; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-bbnb-news-native-voices` (espejo de Indic Tiny TTS + Vocos) | TTS en dos etapas + vocoder | asamés en este espejo; or, as, pa en el origen | ONNX int8 | CC BY 4.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `sulabhkatiyar/indic-tiny-tts-assamese` (origen) | TTS en dos etapas + vocoder | asamés | no disponible | CC BY 4.0 | Hugging Face (repositorio de los modelos originales) |
| `bbnb-news/native-voices` (origen de los grafos ONNX) | TTS en dos etapas + vocoder | or, as, pa | ONNX int8 | CC BY 4.0 | Hugging Face |
| `charactr/vocos-mel-24khz` | Vocoder | independiente del idioma | no disponible | MIT | Hugging Face |

No se dispone de datos de parámetros ni de resultados comparativos de rendimiento para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El espejo solo contiene los ficheros de asamés (`as/`) y el vocoder; no incluye `or/` ni `pa/`, aunque el modelo original sí los cubre. Un consumidor que espere las tres lenguas no las encontrará aquí.
- Los grafos ONNX requieren los ids de token generados por el frontend de texto en Python del modelo y los parámetros de `config.json` de cada repositorio de origen; el espejo no los incluye explícitamente.
- Es un mirror: no se garantiza ninguna corrección de errores ni evolución posterior. Los derechos pertenecen a los autores originales y el espejo no añade licencia nueva.
- Licencia CC BY 4.0: el uso comercial está permitido con atribución obligatoria a los autores originales y a las fuentes citadas (RTVC/Rasa, Vocos, IndicXlit, CMUdict, indic-numtowords).
- Los nombres de voz fueron asignados por el proyecto; la propia documentación advierte de no suplantar a los locutores del dataset.
- Riesgo de alucinación y sesgos: no es un modelo generativo de texto, pero puede producir prosodia incorrecta o palabras mal formadas en textos largos, números complejos o mezcla de alfabetos; no hay evaluación publicada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado con ocho segundos de diferencia el 30 de diciembre de 2026: indica un artefacto de respaldo, no un modelo validado por la comunidad.
- Las dos fuentes de la búsqueda web recibida (artículos de 2022 sobre Visual Studio para Arm64) no guardan relación con este modelo y no aportan información técnica adicional.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/ttsfree/mirror-bbnb-news-native-voices
- Repositorio original de los grafos ONNX: https://huggingface.co/bbnb-news/native-voices
- Indic Tiny TTS (odia): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-odia
- Indic Tiny TTS (asamés): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-assamese
- Indic Tiny TTS (panyabí): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-punjabi
- Vocoder Vocos: https://huggingface.co/charactr/vocos-mel-24khz
- Aplicación que consume las voces: https://ttsfree4u.vercel.app
- Aplicación que usa el modelo original: https://www.bbnb.news
