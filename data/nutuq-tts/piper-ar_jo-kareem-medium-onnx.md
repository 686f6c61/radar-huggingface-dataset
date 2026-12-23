# nutuq-tts/piper-ar_JO-kareem-medium-ONNX

## Resumen

`nutuq-tts/piper-ar_JO-kareem-medium-ONNX` es un port a ONNX de la voz árabe `ar_JO-kareem-medium` de Piper, publicada originalmente por rhasspy en `rhasspy/piper-voices`. Se trata de un modelo VITS de síntesis de voz (text-to-speech) con una única voz masculina en árabe jordano, muestreada a 22.050 Hz, que el autor (nutuq-tts) ha reempaquetado para ejecutarse íntegramente en el navegador mediante `onnxruntime-web` con aceleración WebGPU o WASM.

La aportación principal del port no es el modelo en sí (los pesos son los originales de Piper, sin modificar), sino la ingeniería alrededor: el grafo ONNX añade una salida `durations` (frames por fonema) que permite obtener marcas temporales por palabra, y el front-end de árabe de Piper (diacritizador libtashkeel + espeak-ng) se ejecuta también en el navegador, produciendo los mismos fonemas que `piper-tts` 1.8.0. El port corrige además varios defectos del original, como la lectura errónea de «...» o «!!» y la ausencia de pausas en puntos suspensivos.

Es relevante porque demuestra que un TTS neuronal de calidad puede desplegarse sin servidor, en el dispositivo del usuario, con latencia muy baja (RTF 0,010 en WebGPU sobre Apple M4 Pro, unas 100 veces más rápido que tiempo real) y un peso de descarga de entre 31 MB (fp16) y 60 MB (fp32), más 6 MB para el diacritizador y espeak-ng. El repositorio ocupa 0,1 GB y la licencia declarada es MIT, con matices importantes en las dependencias GPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech, end-to-end, no autorregresiva) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; la entrada es texto/fonemas) |
| Tipos de cuantizacion | fp32 y fp16 (ONNX) |
| Idiomas soportados | Árabe (variante jordana, `ar_JO`) |
| Licencia | MIT (pesos); el código G2P derivado de piper-tts y espeak-ng es GPL-3.0 |
| Formato de pesos | ONNX (`kareem.onnx` fp32, `kareem_fp16.onnx` fp16) |
| Frecuencia de muestreo | 22.050 Hz |
| Voz | Una, masculina («kareem») |
| Tamano del repo | 0,1 GB |
| Libreria | onnx / onnxruntime-web |
| Modelo base | rhasspy/piper-voices (`ar/ar_JO/kareem/medium`) |

## Arquitectura y entrenamiento

El modelo subyacente es VITS, una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial en entrenamiento, con un módulo de duración para alineamiento. Piper emplea esta arquitectura en su variante «medium» para producir audio a 22.050 Hz a partir de fonemas. La voz `ar_JO-kareem-medium` fue entrenada por el proyecto Piper sobre el dataset `arabicttstrain` y ajustada finamente desde la voz `lessac` de inglés estadounidense de Piper.

El port de nutuq-tts no reentrena los pesos: modifica el grafo ONNX para exponer una salida adicional `durations` (frames por fonema) que permite calcular marcas temporales por palabra con un error mediano de 0 ms en los bordes de pausa. El front-end de texto a fonemas (G2P) es un port de `piper-tts` 1.8.0 que usa `espeak-ng` compilado a WebAssembly y un diacritizador árabe (libtashkeel) en ONNX, de modo que el texto sin diacríticos se vocaliza automáticamente en el navegador. El autor documenta en `PORT.md` las correcciones aplicadas respecto al original (pausas en «...», lectura de «!!» como sukūn, separación de palabras) y las verificaciones contra `piper-tts`.

## Capacidades

- Síntesis de voz en árabe (variante jordana) a partir de texto, con una voz masculina.
- Diacritización automática de texto árabe sin vocales mediante libtashkeel, ejecutada en el navegador.
- Generación de marcas temporales por palabra (`words: [{ text, start, end }]`) derivadas de la salida `durations` del modelo.
- Conversión de texto a fonemas idéntica a la de `piper-tts` 1.8.0 y al fonemizador con el que se entrenó la voz.
- Ejecución en el dispositivo del usuario en navegadores modernos mediante `onnxruntime-web`, con backend WebGPU o WASM.
- Soporte de audio a 22.050 Hz en `Float32Array`.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- No es multilingüe: solo árabe.

## Casos de uso

- Lectura de contenido web en árabe: integrar el modelo con `onnxruntime-web` en una página para leer artículos o noticias en voz alta sin enviar texto a un servidor, con marcas temporales que permiten resaltar la palabra que se está pronunciando.
- Accesibilidad para personas con discapacidad visual: un lector de pantalla basado en navegador puede sintetizar texto árabe localmente, con la ventaja de que el audio no sale del dispositivo y la latencia es baja (RTF 0,010 en WebGPU).
- Aplicaciones educativas de aprendizaje de árabe: el modelo vocaliza texto sin diacríticos gracias al diacritizador integrado, lo que resulta útil para mostrar la pronunciación correcta de palabras y frases.
- Asistentes de voz en el navegador: al ejecutarse en un Web Worker y cachearse tras la primera carga (60 MB fp32 o 31 MB fp16 más 6 MB de dependencias), puede alimentar respuestas habladas en aplicaciones web de atención al cliente o guías interactivas en árabe jordano.
- Generación de audio para vídeos o pódcasts en árabe: el modelo puede sintetizar guiones completos en local, con marcas temporales por palabra que facilitan la sincronización de subtítulos.
- Pruebas de integración continua de pipelines de TTS: el script de exportación (`make_kareem_onnx.py`) y el de verificación de tiempos (`check_timings.py`) permiten regenerar y validar los ficheros ONNX, lo que sirve como caso de uso de reproducibilidad en un pipeline de CI.
- Demostraciones y prototipos sin backend: el paquete npm `nutuq` expone `createVoice("kareem")` y `voice.synthesize(...)`, de modo que un prototipo de TTS en árabe puede montarse en minutos sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card sí incluye datos de rendimiento medidos por el autor:

| Metrica | Valor |
|---|---|
| RTF en Apple M4 Pro, Chrome, WebGPU | 0,010 (unas 100 veces más rápido que tiempo real) |
| RTF en Apple M4 Pro, Chrome, WASM | aproximadamente 0,033 (30 veces más rápido que tiempo real) |
| Tamano de descarga fp32 | 60 MB |
| Tamano de descarga fp16 | 31 MB |
| Dependencias adicionales (diacritizador + espeak-ng) | 6 MB |
| Error mediano en bordes de pausa de las marcas temporales | 0 ms |
| Equivalencia de fonemas con piper-tts 1.8.0 | idéntica (según el autor) |

No hay datos de MMLU, HumanEval, GSM8K ni métricas de calidad de audio (MOS) en la información proporcionada.

## Requisitos de hardware

- Al ser un modelo TTS de 60 MB (fp32) o 31 MB (fp16), la VRAM necesaria para inferencia es muy reducida; no se especifica una cifra concreta en la información disponible.
- Cabe en cualquier GPU consumer moderna: la model card reporta ejecución en un Apple M4 Pro con Chrome vía WebGPU; no se detallan pruebas en RTX 4090, A100 ni H100.
- Funciona también sin GPU mediante el backend WASM de `onnxruntime-web`, con un rendimiento aproximado de 30 veces tiempo real en el hardware probado.
- Opciones de despliegue: `onnxruntime-web` en navegador (WebGPU o WASM), paquete npm `nutuq` que ejecuta el modelo en un Web Worker, y el motor `KareemEngine` del repositorio GitHub. No se mencionan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: RTF 0,010 en WebGPU y aproximadamente 0,033 en WASM sobre Apple M4 Pro con Chrome; no hay datos de latencia absoluta ni de throughput en otras plataformas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el propio autor compara el port con la implementación original de Piper en Python (`piper-tts`):

| Criterio | Piper original (piper-tts, Python) | Este port (ONNX en navegador) |
|---|---|---|
| Entorno de ejecución | Python | Navegador moderno, en dispositivo |
| Velocidad (Apple M4 Pro, Chrome) | no disponible | WebGPU: RTF 0,010; WASM: RTF ~0,033 |
| Tamano de descarga | 63 MB | 60 MB (fp32) o 31 MB (fp16) + 6 MB |
| Marcas temporales | alineamientos por fonema, opcionales | por palabra, desde `durations` |
| Texto a fonemas | referencia | idéntico a piper-tts 1.8.0 |
| Texto sin diacríticos | diacritización automática | mismo diacritizador, en navegador |
| Pausas en «...» y palabras unidas | defectos presentes | corregidos |

No se dispone de datos para comparar con otras voces árabes de Piper ni con otros sistemas TTS en árabe.

## Limitaciones y advertencias

- Una sola voz (masculina, jordana) y un solo idioma (árabe); no es multilingüe ni permite cambio de hablante.
- El dataset de entrenamiento (`arabicttstrain`) no declara su licencia en la información disponible, lo que introduce incertidumbre sobre el uso comercial de los pesos aunque la licencia del repositorio sea MIT.
- El código G2P es un port de `piper-tts` y usa `espeak-ng`, ambos GPL-3.0; el resto de Nutuq es Apache-2.0. Cualquier redistribución debe respetar las obligaciones de la GPL-3.0 sobre ese componente.
- La calidad de la diacritización automática (libtashkeel) puede fallar en texto ambiguo o dialectal, lo que afecta a la pronunciación generada.
- Al ser un modelo TTS no hay riesgo de alucinación en el sentido de generación de texto, pero sí posibles errores de pronunciación o prosodia en palabras fuera del dominio de entrenamiento.
- El rendimiento reportado (RTF 0,010) se midió en un Apple M4 Pro con Chrome y WebGPU; en equipos sin WebGPU o con GPU integradas el rendimiento será el del backend WASM o inferior.
- La primera carga requiere descargar entre 31 y 60 MB más 6 MB de dependencias; después queda en caché del navegador.
- No se han publicado métricas objetivas de calidad de audio (MOS, WER) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nutuq-tts/piper-ar_JO-kareem-medium-ONNX
- Demo en vivo: https://nutuq.khaledelansari.com/?utm_source=hf_model
- Notas del port: `PORT.md` (enlazado desde la model card del repositorio)
- Voz original en rhasspy/piper-voices: https://huggingface.co/rhasspy/piper-voices/tree/main/ar/ar_JO/kareem/medium
- Paquete npm: https://www.npmjs.com/package/nutuq
- Motor web en GitHub: https://github.com/KhaledElAnsari/nutuq/tree/main/voices/kareem/web
- Repositorio Nutuq: https://github.com/KhaledElAnsari/nutuq
- Aviso de licencias: https://github.com/KhaledElAnsari/nutuq/blob/main/NOTICE.md
- Dataset arabicttstrain: https://github.com/AliMokhammad/arabicttstrain/
- Diacritizador libtashkeel: https://github.com/mush42/libtashkeel
- piper-tts: https://github.com/OHF-Voice/piper1-gpl
- espeak-ng: https://github.com/espeak-ng/espeak-ng
