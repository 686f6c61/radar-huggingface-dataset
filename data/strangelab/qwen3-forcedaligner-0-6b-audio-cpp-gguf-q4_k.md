# strangelab/Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q4_K

## Resumen

Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q4_K es una cuantizacion en formato GGUF (Q4_K) del modelo Qwen/Qwen3-ForcedAligner-0.6B, preparada por el usuario strangelab para su uso con la libreria audio.cpp. El modelo resuelve una tarea concreta: el alineamiento forzado (forced alignment) de un texto ya transcrito contra un audio, devolviendo marcas temporales a nivel de palabra. No realiza reconocimiento de voz por si mismo: requiere que el usuario aporte tanto el audio como la transcripcion exacta.

Con 0,6 mil millones de parametros, el paquete Q4_K ocupa unos 764 MB (frente a los 1.143 MB del paquete Q8_0 estandar), lo que supone un ahorro del 33,15 % en descarga. Esta pensado para ejecutarse en CPU local (los datos publicados se obtuvieron en un Apple M4) y para generar subtitulos, editar leyendas o resaltar fragmentos de habla en flujos offline. El modelo base esta bajo licencia Apache 2.0 y declara soporte para ingles, japones y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3 (modelo de alineamiento forzado, transformer); detalles internos no disponibles |
| Parametros totales | 0,6B (segun nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (esta variante); el autor compara con Q8_0 |
| Idiomas soportados | Ingles, japones, coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (audio.cpp) |
| Tamano del paquete | 763.885.600 bytes (~764 MB) |
| Libreria | audio.cpp |
| Modelo base | Qwen/Qwen3-ForcedAligner-0.6B |
| Pipeline | automatic-speech-recognition (alineamiento forzado) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion Q4_K del Qwen3-ForcedAligner-0.6B, un modelo de 0,6B parametros disenado especificamente para alinear texto con audio. La informacion disponible no detalla la arquitectura interna mas alla de su relacion con la familia Qwen3, ni el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica de esta variante es el empaquetado para audio.cpp: el paquete Q4_K incluye el divisor de palabras en japones y el diccionario de coreano, y reduce el tamano de descarga un 33,15 % respecto al Q8_0 estandar. El autor documenta una opcion de configuracion, `clamp_timestamps_to_audio=true`, que elimina los desbordamientos de marca temporal fuera del audio: con la configuracion por defecto, 12 finales de clip en Q4 y 12 en Q8 superaron el limite del audio (el mayor exceso en Q4 fue de 90,0 ms); al activar el limite integrado, todos los desbordamientos desaparecieron al reproducir los clips afectados.

## Capacidades

- Alineamiento forzado de transcripcion contra audio con marcas temporales a nivel de palabra.
- Generacion de archivos de marcas temporales (por ejemplo, `words.json`) aptos para subtitulos.
- Soporte multilingue declarado para ingles, japones y coreano, con divisor de palabras japones y diccionario coreano incluidos en el paquete.
- Ejecucion offline en CPU local, sin dependencia de servicios en la nube.
- Opcion integrada de limitar las marcas temporales al rango del audio (`clamp_timestamps_to_audio`).
- No realiza reconocimiento de voz: necesita una transcripcion previa (el autor sugiere combinar con Qwen3-ASR 1.7B Q8 para obtener marcas temporales sin transcripcion).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del alineamiento.

## Casos de uso

- Generacion de subtitulos a partir de transcripciones existentes: se aporta un WAV corto y su texto exacto, y el modelo devuelve marcas temporales por palabra; el paquete Q4_K de 764 MB es adecuado para equipos sin GPU.
- Edicion de leyendas y resaltado de habla: las marcas temporales por palabra permiten sincronizar resaltados o karaoke en videos ya transcritos, ejecutandose en CPU local.
- Flujos offline en macOS con Apple Silicon: el autor proporciona un ejemplo completo con audio.cpp en un Mac con CPU Apple M4, sin conexion a red tras la descarga.
- Segmentacion de contenido en japones y coreano: el paquete incluye el divisor de palabras japones y el diccionario coreano, lo que facilita el alineamiento en esos idiomas.
- Integracion en pipelines de transcripcion propios: si ya se dispone de un ASR (por ejemplo, Qwen3-ASR 1.7B Q8), este modelo anade marcas temporales por palabra a la salida.
- Prototipado y evaluacion de calidad de alineamiento: el autor publica metricas de tolerancia (dentro de 50 ms, fuera de 200 ms) que permiten comparar cuantizaciones Q4_K frente a Q8_0 en el mismo flujo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados). Evaluacion en CPU Apple M4; ICSI room (36 extractos) y AMI headset (31 extractos), 8 palabras en ingles cada uno; FLEURS ja/ko solo para segmentacion.

| Metrica | Q8_0 | Q4_K |
|---|---|---|
| Tamano del paquete (bytes) | 1.142.622.368 | 763.885.600 |
| Ahorro de descarga frente a Q8_0 (%) | - | 33,15 |
| ICSI dentro de 50 ms (de 576) | 349 | 349 |
| ICSI fuera de 200 ms o ausente (de 576) | 37 | 32 |
| ICSI intervalos positivos dentro del audio (de 288) | 287 | 288 |
| AMI dentro de 50 ms (de 496) | 383 | 385 |
| AMI fuera de 200 ms o ausente (de 496) | 30 | 31 |
| AMI intervalos positivos dentro del audio (de 248) | 247 | 247 |
| Unidades japonesas coincidentes con Q8 en 5 clips (de 138) | - | 138 |
| Unidades coreanas coincidentes con Q8 en 5 clips (de 102) | - | 102 |

El autor indica ademas que, en una comparacion externa con CrispASR Ultra con cabeza local F32 (802 de 1.072 fronteras dentro de 50 ms frente a 734 aqui), ese par de 687 MB usa un modelo distinto y su GGUF no carga directamente en audio.cpp.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; el paquete Q4_K ocupa 764 MB en disco y en memoria al cargarse.
- GPU recomendadas: no se documentan; el ejemplo probado usa CPU Apple M4 con backend `cpu` y 6 hilos.
- Cabe en GPU consumer: no se especifica; el enfoque declarado es ejecucion en CPU local.
- Opciones de despliegue: audio.cpp (CLI `audiocpp_cli --task align --family qwen3_forced_aligner`), con release probada v0.9.8-mr3-acemusic para macOS arm64 Metal. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo reporta el ejemplo de 9 palabras con marcas temporales (la primera palabra, "Some", de la muestra 6.400 a 15.360 a 16 kHz, es decir, 0,40 a 0,96 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (fronteras dentro de 50 ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B (Q4_K, audio.cpp) | 0,6B | No disponible | 734 de 1.072 (dato del autor) | Apache 2.0 | GGUF para audio.cpp |
| Qwen3-ForcedAligner-0.6B (Q8_0, audio.cpp) | 0,6B | No disponible | Mismo modelo base; ICSI 349/576 y AMI 383/496 | Apache 2.0 | GGUF para audio.cpp (1.143 MB) |
| CrispASR Ultra con cabeza local F32 | No disponible | No disponible | 802 de 1.072 (dato del autor) | No disponible | GGUF de 687 MB; no carga directamente en audio.cpp |

## Limitaciones y advertencias

- No realiza reconocimiento de voz: sin transcripcion previa no puede producir marcas temporales; se necesita un ASR separado (por ejemplo, Qwen3-ASR 1.7B Q8, 2.473 MB adicionales).
- No divide automaticamente un transcript largo en clips: el autor recomienda usar segmentos cortos que coincidan con el audio y revisar los finales de clip antes de exportar.
- Con la configuracion por defecto, algunas marcas temporales pueden superar el limite del audio (hasta 90,0 ms en Q4 en las pruebas del autor); se recomienda activar `clamp_timestamps_to_audio=true`.
- La cuantizacion Q4_K introduce cambios en las marcas temporales de palabras individuales respecto a Q8_0, aunque las metricas agregadas son muy similares.
- Idiomas soportados limitados a ingles, japones y coreano; no se documenta soporte para castellano.
- Datos de benchmarks declarados por el autor y marcados como no verificados; no hay evaluacion independiente publicada.
- No se documentan sesgos conocidos, riesgo de alucinacion ni restricciones adicionales de licencia (Apache 2.0 permite uso comercial).
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q4_K
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Paquete Q8_0 de referencia: https://huggingface.co/audio-cpp/audio.cpp-gguf/blob/d10b30545a7488e023baf7e34833c26a431734d7/Qwen3-ForcedAligner-0.6B-GGUF/qwen3-forced-aligner-0.6b-q8_0.gguf
- Qwen3 ASR 1.7B Q8 (reconocedor opcional): https://huggingface.co/audio-cpp/audio.cpp-gguf/blob/d10b30545a7488e023baf7e34833c26a431734d7/Qwen3-ASR-1.7B-GGUF/qwen3-asr-1.7b-q8_0.gguf
- Documentacion de audio.cpp para el modelo: https://github.com/0xShug0/audio.cpp/blob/dd01a168d1b653b4eb7506d1b7b3453c0a2345e3/docs/models/qwen3_forced_aligner.md
- Release de audio.cpp probada: https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- CrispASR Ultra (comparativa externa): https://huggingface.co/wjqserver/Qwen3-ForcedAligner-Ultra-GGUF/tree/7c57343575164ebd24cf0062b5bdc4990fe28205
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
