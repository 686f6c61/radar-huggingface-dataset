# snakebird/cohere-transcribe-2.0-nano-metal-q8q4

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Cohere Labs, disenado para transcripcion robusta con marcas de tiempo a nivel de palabra. Esta ficha describe la variante `snakebird/cohere-transcribe-2.0-nano-metal-q8q4`, una conversion del checkpoint original al formato del motor de inferencia cohere-metal, optimizado para Apple Silicon. La conversion la firma el usuario snakebird y no implica reentrenamiento: solo cambia el empaquetado y aplica cuantizacion.

El bundle cuantiza los pesos lineales del encoder a 8 bits y los del decoder a 4 bits, lo que reduce el peso total a aproximadamente 485 MB (fichero `weights.bin` de 484.884.480 bytes). Incluye cabezas de alineamiento para generar marcas de tiempo de palabra. Es el paquete que la aplicacion Escriba descarga en su primer arranque, lo que da una idea de su orientacion practica: transcripcion local en equipos Mac.

La relevancia de esta variante es acotada pero clara: permite ejecutar un modelo ASR multilingue (14 idiomas) en hardware Apple Silicon con latencias muy bajas (40-97 ms p50 en un M3 Pro para clips de 10 a 25 segundos) y sin dependencia de la nube. No es un modelo de proposito general ni un LLM: es exclusivamente un sistema de transcripcion de audio a texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR de Cohere Labs (encoder-decoder con cabezas de alineamiento); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible (el bundle pesa ~485 MB tras cuantizacion q8/q4, no equivale al numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Encoder q8 (8 bits), decoder q4 (4 bits); formato propietario del motor cohere-metal |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle propietario `weights.bin` + `index.json` + `vocab.json` + `alignment.json` (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El modelo base es Cohere Transcribe 2.0 Nano, presentado en el informe tecnico "cohere-transcribe-2.0: robust speech recognition with timestamps" (Mack et al., Cohere, 2026). La informacion disponible no detalla la arquitectura interna del modelo original (tipo de encoder, numero de capas, atencion, etc.), solo que es un sistema ASR con soporte de marcas de tiempo a nivel de palabra mediante cabezas de alineamiento.

Esta variante concreta no ha sido entrenada ni ajustada: es una conversion del checkpoint original (revision `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`) realizada con `tools/export.py` del repositorio cohere-metal en el commit `03ee5b8c0597c8bd414875944ddacbac96985d58`. El proceso aplica cuantizacion post-entrenamiento (encoder q8, decoder q4) y empaqueta los pesos junto con las cabezas de alineamiento en `weights.bin`. Los datos de entrenamiento, el numero de horas de audio y la composicion del dataset no estan disponibles en la informacion proporcionada.

## Capacidades

- Transcripcion de audio a texto en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Generacion de marcas de tiempo a nivel de palabra (word timestamps) gracias a las cabezas de alineamiento incluidas en el bundle.
- Transcripcion local en Apple Silicon mediante el motor cohere-metal, sin conexion a servicios externos.
- Integracion en aplicaciones Swift a traves de la API `Engine(folder:)`.
- Uso por linea de comandos con `cohere-metal transcribe --timestamps`.
- Verificacion de fidelidad: con los cuatro clips de prueba (ingles y espanol, FLEURS) del repositorio original, produce las mismas transcripciones que las salidas de referencia y las marcas de tiempo quedan dentro de 10 ms de la referencia.
- No soporta tool calling, agentes, vision ni audio de entrada mas alla de la transcripcion; es un modelo ASR especializado.

## Casos de uso

- Transcripcion local de reuniones en Mac: el modelo procesa clips de 10 a 25 segundos en 40-97 ms p50 en un M3 Pro, lo que permite transcribir grabaciones largas por segmentos con una latencia muy baja y sin enviar audio a la nube.
- Subtitulado con marcas de tiempo: las cabezas de alineamiento generan tiempos por palabra, utiles para generar subtitulos SRT/VTT sincronizados en herramientas de edicion o pipelines de video.
- Aplicaciones de dictado y notas de voz: integrado via `Engine(folder:)` en una app Swift, sirve para convertir voz en texto en tiempo casi real en equipos de escritorio Apple.
- Transcripcion multilingue de contenido: con 14 idiomas cubiertos, es adecuado para procesar entrevistas, podcasts o material formativo en espanol, ingles, aleman, frances, japones, chino, etc.
- Archivado y busqueda de audio: transcribir grabaciones historicas o llamadas para indexarlas y hacerlas buscables por texto, aprovechando la ejecucion local y la licencia Apache 2.0.
- Herramientas de accesibilidad: generar transcripciones en vivo o diferidas para personas con discapacidad auditiva en entornos macOS, sin coste de API por minuto.
- Prototipado de productos de voz en Apple Silicon: el bundle es ligero (~485 MB) y se descarga en el primer arranque de Escriba, lo que lo hace idoneo para distribuir en apps de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, WER en FLEURS, etc. no aparecen en la model card). Los unicos datos de rendimiento proporcionados son tiempos de inferencia en un Apple M3 Pro con `cohere-metal bench`:

| Clip | Sin marcas de tiempo (p50) | Con marcas de tiempo (p50) |
|---|---:|---:|
| Ingles, 10,0 s | 40 ms | 42 ms |
| Ingles, 25,7 s | 85 ms | 91 ms |
| Espanol, 25,0 s | 92 ms | 97 ms |

Ademas, la model card indica que las transcripciones coinciden con las salidas de referencia del repositorio original en los cuatro clips de prueba de ingles y espanol, con desviacion de las marcas de tiempo inferior a 10 ms.

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon (macOS 26 o posterior). No funciona en CPU x86, GPU NVIDIA ni en otros sistemas.
- VRAM/memoria: el bundle ocupa ~485 MB en disco; la memoria en inferencia no se especifica, pero por el tamano del bundle cabe holgadamente en cualquier Mac con Apple Silicon.
- GPU recomendadas: Apple M3 Pro o superiores segun los datos publicados; no hay mediciones para M1, M2, M4 ni chips Pro/Max/Ultra en la informacion disponible.
- Cabe en GPU de consumo: si, en cualquier Mac con chip de la serie M (no aplica a GPU de escritorio convencionales).
- Opciones de despliegue: motor cohere-metal (compilado con Swift, `swift build -c release`), linea de comandos `cohere-metal transcribe`, API Swift `Engine(folder:)`. No es compatible con Transformers, vLLM, llama.cpp, Ollama, TGI ni NeMo; para esos entornos debe usarse el checkpoint original.
- Latencia y throughput: 40-97 ms p50 por clip de 10-25 s en M3 Pro; el throughput agregado no esta disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos ASR (Whisper, Parakeet, etc.) ni datos de WER que permitan una comparacion rigurosa. Como referencia estructural, esta variante solo es comparable con el checkpoint original `CohereLabs/cohere-transcribe-2.0-nano` (misma funcionalidad, sin cuantizar, para Transformers/vLLM/NeMo) y con otras conversiones de cohere-metal, de las que no hay datos en la informacion disponible.

## Limitaciones y advertencias

- Formato propietario: el bundle solo funciona con el motor cohere-metal. Transformers, vLLM y NeMo no pueden cargarlo; para esos entornos hay que usar el checkpoint original.
- Dependencia de version: las marcas de tiempo requieren que el bundle y el motor sean de la misma version de cohere-metal (commit `03ee5b8c0597c8bd414875944ddacbac96985d58`). Mezclar versiones puede romper la alineacion.
- Plataforma cerrada: requiere macOS 26 o posterior y Apple Silicon; no hay soporte para Linux, Windows ni GPU dedicadas.
- Cuantizacion agresiva: el decoder en 4 bits puede degradar la precision en audio ruidoso, acentos marcados o idiomas menos representados; no se han publicado metricas de WER para esta variante cuantizada.
- Riesgo de alucinacion y errores de transcripcion: como todo sistema ASR, puede producir palabras incorrectas, especialmente con audio de baja calidad, solapamiento de hablantes o terminologia especializada.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; el comportamiento por dialecto o variedad regional no esta evaluado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene conservar los ficheros `LICENSE` y `NOTICE` y citar el trabajo original de Cohere Labs.
- Sin garantias de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversion de un tercero, no una publicacion oficial de Cohere.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/snakebird/cohere-transcribe-2.0-nano-metal-q8q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Cohere Labs: https://cohere.com/research
- Motor cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
- Commit del conversor: https://github.com/BradleyFarquharson/cohere-metal/commit/03ee5b8c0597c8bd414875944ddacbac96985d58
- Aplicacion Escriba: https://github.com/emcifuentesc/escriba
- Informe tecnico: https://cohere.com/research/papers/cohere-transcribe-2-0-robust-speech-recognition-with-timestamps-2026-12-07
