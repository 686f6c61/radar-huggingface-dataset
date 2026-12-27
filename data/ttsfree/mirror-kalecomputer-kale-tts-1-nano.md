# ttsfree/mirror-kalecomputer-kale-tts-1-nano

## Resumen

`ttsfree/mirror-kalecomputer-kale-tts-1-nano` es un espejo sin modificaciones de los ficheros de ejecución del modelo de síntesis de voz Kale TTS 1 Nano (`KaleComputer/kale-tts-1-nano`), un modelo TTS ligero en formato ONNX que TTSFree4U (https://ttsfree4u.vercel.app) descarga del repositorio original. El espejo existe para garantizar que las voces sigan funcionando si el repositorio de origen se mueve o desaparece; no añade licencia nueva ni cambios sobre los pesos originales. Todos los derechos permanecen en los autores originales.

El artefacto principal es un único fichero `kale-tts-1-nano.onnx` de 14.767.138 bytes (aproximadamente 14,8 MB), acompañado de 9 voces embebidas (pares `voices/*.bin` y `voices/*.extra.bin`, cada una de unos 522 KB), un `tokenizer.json` de 1.789 bytes y un frontend de grafema a fonema (G2P) con léxicos y ficheros binarios para inglés general y para inglés británico (`en-gb`). La licencia declarada es Apache 2.0 y la clase de derechos registrada por TTSFree4U es "clean".

El modelo es relevante por su tamaño reducido: al ser un ONNX de ~15 MB puede ejecutarse en navegador o en dispositivos con recursos limitados, sin GPU dedicada, y se distribuye como parte de una arquitectura por niveles (fast, character, quality y premium) donde Kale TTS 1 Nano ocupa el nivel "character". La información disponible no detalla arquitectura interna, número de parámetros, contexto ni idiomas soportados más allá de los recursos léxicos incluidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (TTS) exportada a ONNX; arquitectura interna no disponible |
| Parámetros totales | No disponible (tamaño del fichero ONNX: 14.767.138 bytes) |
| Parámetros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos distribuidos en ONNX sin cuantizaciones alternativas listadas) |
| Idiomas soportados | No disponibles oficialmente; los recursos del frontend G2P incluidos cubren inglés general y inglés británico (`en-gb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`kale-tts-1-nano.onnx`), más ficheros binarios de voces (`.bin`, `.extra.bin`), tokenizer JSON y léxicos TSV/BIN |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo más allá de que se distribuye como un grafo ONNX de ~14,8 MB y que utiliza un frontend de grafema a fonema con léxicos separados para inglés general y para `en-gb` (`g2p.bin`, `lexicon.tsv`, `override.public.tsv`, `terms.tsv`). Las voces se almacenan como embeddings binarios independientes: hay 9 voces identificadas (`d03`, `d13`, `f06`, `h013f`, `m3`, `s057b`, `t071`, `w165`, `w602`, `x328` — diez ficheros de voz en total combinando `.bin` y `.extra.bin`), lo que indica un mecanismo de condicionamiento por embedding de hablante o estilo en lugar de pesos separados por voz.

Según las notas de atribución de TTSFree4U, los datos de entrenamiento de `kale-tts-1-data` se distribuyen con licencia CC BY 4.0 y los profesores empleados para destilación son Maya-1 y Kokoro-82M, ambos Apache 2.0. El nivel "character" al que pertenece este modelo se describe como pesos y código Apache 2.0. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas (por ejemplo, decodificación especulativa o atención lineal).

## Capacidades

- Síntesis de voz (TTS) a partir de texto, en formato ONNX, con decenas de megabytes de huella.
- Voces múltiples preentrenadas: los ficheros de voz incluidos permiten seleccionar entre varios perfiles de hablante sin reentrenamiento.
- Frontend de grafema a fonema integrado, con léxicos y reglas de pronunciación separados para inglés estándar y para `en-gb`.
- Ejecución en tiempo de inferencia sobre ONNX Runtime, lo que facilita el despliegue en navegador y en entornos sin GPU.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales distintas del audio de salida.
- Idiomas adicionales al inglés: no disponibles en la información proporcionada.

## Casos de uso

- Narración en aplicaciones web del navegador: al ser un ONNX de ~15 MB con ONNX Runtime, el modelo puede ejecutarse del lado del cliente para leer texto en voz alta sin enviar el contenido a servidores externos.
- Asistentes de voz en dispositivos con recursos limitados: el tamaño reducido permite embeber TTS en Raspberry Pi, navegadores o aplicaciones móviles donde no cabe un modelo Kokoro-82M completo.
- Sistemas de accesibilidad: leer artículos, formularios o notificaciones en voz alta con voces configurables, usando las 9 voces incluidas para adaptar el timbre al usuario.
- Prototipos de interfaz conversacional: la integración con el stack de TTSFree4U permite usar Kale TTS 1 Nano en el nivel "character" junto a los niveles "fast" (Chotu-TTS v0.3), "quality" (Kokoro-82M) y "premium" (Phonon 40M).
- Normalización de pronunciación en inglés británico: los léxicos `en-gb` específicos permiten generar audio con pronunciación británica más consistente que un G2P genérico.
- Generación de voz para contenido de audio a pequeña escala: la licencia Apache 2.0 y la ausencia de restricciones no comerciales permiten usar el modelo en proyectos comerciales, a diferencia del nivel premium (Phonon, CC BY-NC 4.0).
- Espejo de respaldo para despliegues: cualquier sistema que dependa del repositorio original puede apuntar a este espejo con SHA-256 verificados para garantizar continuidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se dispone de cifras publicadas. Con un fichero ONNX de ~14,8 MB y embeddings de voz de ~522 KB, la huella de memoria razonable está en el orden de decenas o centenas de MB en ejecución con ONNX Runtime, aunque la cifra exacta no está documentada.
- GPU recomendadas: no disponible. El modelo está diseñado para ONNX Runtime y puede ejecutarse en CPU.
- GPU de consumo: apto para ejecución en CPU moderna y, presumiblemente, en cualquier GPU con soporte ONNX Runtime; no hay listado oficial de GPUs compatibles.
- Opciones de despliegue: ONNX Runtime (C++, Python, JavaScript/WebAssembly), integración mediante el stack de TTSFree4U; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Formato | Licencia | Notas |
|---|---|---|---|---|
| Kale TTS 1 Nano (este espejo) | ~14,8 MB (ONNX) | ONNX + voces binarias | Apache 2.0 | Nivel "character" de TTSFree4U |
| Chotu-TTS v0.3 (`KingNish/Chotu-TTS-v0.3`) | No disponible | No disponible | Apache 2.0 | Destilado de Kokoro; nivel "fast" de TTSFree4U |
| Kokoro-82M (`hexgrad/Kokoro-82M`) | ~82 M parámetros | ONNX disponible | Apache 2.0 | Nivel "quality" de TTSFree4U; profesor usado para Kale |
| Phonon 40M (`gradium/phonon` / `Phonon-31m-en`) | 31-40 M parámetros | No disponible | CC BY-NC 4.0 (Phonon 40M) | Nivel "premium"; uso no comercial |
| mesm-tts (`mesmertech/mesm-tts`) | No disponible | No disponible | Apache 2.0 | Emplea Phonon-31m-en y gradium/phonon-voices como profesores |

Los datos de parámetros, contexto y benchmarks de los modelos comparados no están disponibles en la información proporcionada; la comparativa se limita a lo que aparece en las notas de atribución de TTSFree4U.

## Limitaciones y advertencias

- Es un espejo, no un modelo nuevo: cualquier incidencia en el repositorio original (KaleComputer/kale-tts-1-nano) debe reportarse allí; este espejo añade verificación de integridad por SHA-256 pero no soporte.
- El tamaño del repositorio se reporta como 0.0 GB a pesar de contener ficheros que suman decenas de MB; conviene verificar el estado del mirror antes de usarlo en producción.
- Idiomas soportados: la model card no declara lista de idiomas; los léxicos incluidos corresponden a inglés general e inglés británico, por lo que el uso en otros idiomas no está respaldado.
- No hay datos sobre arquitectura, parámetros, contexto ni benchmarks, lo que dificulta evaluar su calidad objetiva frente a alternativas.
- Licencia Apache 2.0 para el modelo, pero los datos de entrenamiento son CC BY 4.0 (requiere atribución) y los profesores (Maya-1, Kokoro-82M) son Apache 2.0; conviene mantener las atribuciones en redistribuciones.
- La licencia Apache 2.0 no cubre el nivel "premium" (Phonon 40M es CC BY-NC 4.0 y no es comercial); no confundir niveles al integrar el modelo en productos con publicidad o planes de pago.
- No se ha documentado ningún modo de pensamiento ni etiquetas think; el modelo no genera texto, solo audio.
- Al ser un TTS de ~15 MB con voces predefinidas, no permite clonación de voz arbitraria más allá de las 10 voces embebidas.

## Enlaces

- Repositorio de este espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-kalecomputer-kale-tts-1-nano
- Repositorio original del modelo: https://huggingface.co/KaleComputer/kale-tts-1-nano
- Aplicación TTSFree4U que consume este modelo: https://ttsfree4u.vercel.app
- Modelo profesor Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Chotu-TTS v0.3 (nivel "fast" del mismo stack): https://huggingface.co/KingNish/Chotu-TTS-v0.3
- mesm-tts (nivel "fast", voces): https://huggingface.co/mesmertech/mesm-tts
- Voces de Phonon: https://huggingface.co/gradium/phonon-voices
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Revisión fijada en el origen: `5421c973389b50a0100f91070157a3879e7a3889`
