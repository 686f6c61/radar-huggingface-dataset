# ttsfree/mirror-gnumanth-ninada

## Resumen

Ninada (निनाद) v5.1.2 es una suite de síntesis de voz neuronal (text-to-speech) en banda completa a 24 kHz, diseñada para ejecutarse tanto en navegador como en múltiples entornos de ejecución. El modelo original lo desarrolla gnumanth y esta ficha describe el mirror sin modificar publicado por ttsfree (`ttsfree/mirror-gnumanth-ninada`), que conserva los ficheros de runtime que consume la aplicación TTSFree4U para que las voces sigan funcionando si el repositorio de origen se mueve o desaparece.

La suite cubre 12 idiomas (sánscrito clásico, inglés indio, hindi, canarés, maratí, bengalí, tamil, telugu, malayalam, guyaratí, panyabí y odia) con dos voces por idioma (masculina y femenina), lo que da 24 voces y 48 modelos ONNX en total. Su rasgo diferencial es el enrutado dual por capacidades: un nivel Studio con vocoder HiFi-GAN v1 a 24 kHz para escritorio, WebGPU y CPUs multinúcleo, y un nivel Mobile con iSTFTNet (`c8c8_384`) para navegadores móviles y CPUs con poca memoria.

Es relevante ahora porque demuestra que es viable un TTS neuronal de banda completa en el navegador, sin servidor, mediante ONNX Runtime Web con WebGPU y WASM SIMD, con latencias de primer audio del orden de decenas de milisegundos en escritorio y de medio segundo en móvil, y con pesos cuantizados en ficheros de alrededor de 22 MB por voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS + vocoder HiFi-GAN v1 (nivel Studio) e iSTFTNet `c8c8_384` (nivel Mobile); sintesis neuronal end-to-end |
| Parametros totales | No disponible (tamano de fichero ONNX: ~27,93 MiB Studio, ~21,68 MiB Mobile por voz) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de texto a voz; segmentacion por streaming) |
| Tipos de cuantizacion | Pesos ONNX ya optimizados para runtime; no se documentan formatos de cuantizacion alternativos (no disponible) |
| Idiomas soportados | 12: `sa` (sanscrito clasico), `en` (ingles indio), `hi`, `kn`, `mr`, `bn`, `ta`, `te`, `ml`, `gu`, `pa`, `or` |
| Licencia | CC BY 4.0 para los pesos Ninada; el mirror no anade licencia nueva. Advertencia: algunas voces derivadas de Meta MMS-TTS son CC BY-NC 4.0 (solo uso no comercial) y las voces Piper de marati derivan de datos CC BY-SA 4.0 |
| Formato de pesos | ONNX (`onnx_mobile/*.onnx` en este mirror; el tier Studio vive en `onnx/*.onnx` del repo original) |

## Arquitectura y entrenamiento

La arquitectura es VITS (unidad de texto a mel) acoplada a un vocoder neuronal, con dos variantes segun el entorno de ejecucion. El nivel Studio emplea HiFi-GAN v1 sin destilar a 24 kHz, con una perdida de destilacion de 0,00 dB y un factor de tiempo real (RTF) de 0,04x en WebGPU. El nivel Mobile emplea iSTFTNet con configuracion `c8c8_384`, calentado desde los checkpoints Studio, que reduce las operaciones MAC del vocoder en un factor 4,1x (10,91 GMAC/s) y consigue un RTF de 0,66x en WASM sobre un Google Pixel 10 Pro XL, con 519 ms de computo del primer bloque y cero underruns en streaming.

El entrenamiento se apoya en los corpus `ai4bharat/Rasa` (CC BY 4.0) y `SPRINGLab/IndicTTS-English` (CC BY 4.0), con inicializacion caliente desde los donantes IISc SPIRE SYSPIN VITS (MIT). La version v5.1.2 descongelo por completo los checkpoints de ingles indio para pasar de 48 kHz a 24 kHz con narraciones de estudio de locutor unico: el resultado reportado es una planitud espectral de 0,0005 en masculino y 0,0260 en femenino, un ruido de fondo 11x menor que en v5.1.1 y un WER de Whisper-small.en de 1,56 % (masculino) y 4,23 % (femenino). En el lado de entrada, el tokenizador se adapto de `hemanth/ninada` (MIT) y la fonemizacion usa eSpeak-NG (GPL-3.0-or-later). No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Sintesis de voz neuronal a 24 kHz en banda completa, con diez voces masculinas y femeninas por idioma (24 voces, 48 modelos ONNX).
- Streaming de audio de baja latencia: ~43 ms de tiempo al primer audio en Studio y 519 ms de computo del primer bloque en Mobile.
- Ejecucion 100 % en navegador con ONNX Runtime Web: WebGPU en escritorio y WASM SIMD en movil, mediante AudioWorklet.
- SDKs de streaming en JavaScript y Python para integracion en aplicaciones web y backends.
- Enrutado automatico por capacidades: selecciona Studio o Mobile segun GPU, memoria y nucleos disponibles.
- Soporte de 12 idiomas y sus alfabetos nativos (devanagari, bengali, tamil, telugu, malayalam, guyaratí, gurmuji, oriya, canares, latin).
- Reproduccion de actores de voz de Google en marati (OpenSLR SLR64, CC BY-SA 4.0) y voces de MMS-TTS para oriya y panyabí.

## Casos de uso

- Narracion web multilingue sin servidor: integrar el SDK JavaScript en una pagina para leer articulos o avisos en los 12 idiomas con voces masculinas y femeninas, aprovechando que los pesos ONNX (~22 MB por voz) pueden cargarse bajo demanda.
- Accesibilidad y lectores de pantalla: generar audio bajo demanda en el navegador con AudioWorklet y latencias de ~43 ms en escritorio, sin enviar texto a un servicio externo.
- Asistentes de voz en movil: usar el tier iSTFTNet para respuestas habladas en aplicaciones hibridas con WASM SIMD, donde el RTF de 0,66x en un Pixel 10 Pro XL permite streaming continuo sin underruns.
- Aprendizaje de idiomas indicos: producir locuciones de practica en hindi, tamil, canares, maratí, malayalam, etc., con voz masculina o femenina y vocabulario nativo del alfabeto correspondiente.
- Doblaje y preproduccion de contenidos: generar borradores de voz en ingles indio a 24 kHz con WER de 1,56 % en masculino para revisiones rapidas sobre guion.
- Locucion para sistemas embebidos y aplicaciones de escritorio: desplegar los ficheros ONNX con el backend de Python del SDK para anuncios en interfaces de usuario locales sin conexion.
- Prototipado de servicios de atencion al cliente en idiomas de la India: usar los 24 niveles de voz para validar prosodia y naturalidad antes de contratar un TTS comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad natural (MOS, CMOS) en la informacion disponible. Los datos de rendimiento y fidelidad reportados por el autor son los siguientes:

| Metrica | Valor | Entorno |
|---|---|---|
| Time to first audio (TTFA) | ~43 ms | Studio, WebGPU |
| RTF | 0,04x | Studio, WebGPU |
| RTF | 0,66x | Mobile iSTFTNet, WASM SIMD, Pixel 10 Pro XL |
| Computo del primer bloque | 519 ms | Mobile iSTFTNet |
| Carga computacional del vocoder | 10,91 GMAC/s | Mobile `c8c8_384` |
| Perdida de destilacion | 0,00 dB | Studio HiFi-GAN v1 |
| Planitud espectral | 0,0005 (M) / 0,0260 (F) | Ingles indio, v5.1.2 |
| WER (Whisper-small.en) | 1,56 % (M) / 4,23 % (F) | Ingles indio, v5.1.2 |
| Underruns en streaming | 0 | Mobile, Pixel 10 Pro XL |

## Requisitos de hardware

- Escritorio con WebGPU: tier Studio con ficheros ONNX de ~27,93 MiB por voz; TTFA de ~43 ms y RTF de 0,04x.
- Navegadores moviles y CPUs de poca memoria: tier Mobile con ficheros de ~21,68 MiB; funciona en WASM SIMD con RTF de 0,66x en Pixel 10 Pro XL.
- No se proporcionan requisitos minimos de VRAM ni una lista de GPU concretas (no disponible); el despliegue es en navegador o via ONNX Runtime, por lo que la memoria depende del runtime y del tier.
- Opciones de despliegue: ONNX Runtime Web (WebGPU o WASM), SDK JavaScript y SDK Python del repositorio `hemanth/ninada`, y el playground web de GitHub Pages.
- No se documentan metricas de throughput para GPU de servidor (A100, H100, RTX 4090) ni integraciones con vLLM, TGI, llama.cpp u Ollama (no disponible).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ninada v5.1.2 (Studio/Mobile) | ~28 MiB / ~22 MiB ONNX por voz; 24 voces, 12 idiomas | Streaming en tiempo real | TTFA ~43 ms WebGPU; RTF 0,66x WASM movil; WER 1,56 % en ingles indio (M) | CC BY 4.0 (con componentes CC BY-NC 4.0 y CC BY-SA 4.0) | Hugging Face, GitHub, demo web |
| Meta MMS-TTS (`mms-tts-ory`, `mms-tts-pan`) | No disponible | No disponible | No disponible | CC BY-NC 4.0 (solo no comercial) | Hugging Face |
| Piper de marati (OpenSLR SLR64) | No disponible | Streaming | No disponible | CC BY-SA 4.0, con base Hi-Fi TTS CC BY 4.0 | Hugging Face |

La comparativa se limita a los modelos citados en la informacion proporcionada; no hay datos de benchmarks cruzados entre ellos.

## Limitaciones y advertencias

- El mirror no anade licencia nueva: los derechos siguen siendo de los autores originales de `gnumanth/ninada` (CC BY 4.0), con excepciones importantes.
- La voz de odia (ଦେବାଶିଷ) y la de panyabí (ਹਰਪ੍ਰੀਤ), basadas en Meta MMS-TTS (`mms-tts-ory`, `mms-tts-pan`), son CC BY-NC 4.0 y no pueden usarse en planes publicitarios o de pago; deben retirarse antes de monetizar.
- Las voces Piper de marati derivan de los datos de habla de Google en OpenSLR SLR64 (CC BY-SA 4.0), lo que impone obligaciones de comparticion con la misma licencia, y su fonemizador eSpeak-NG es GPL-3.0-or-later.
- Los nombres de actores de voz (Pradeep, Priyanka, Gurpreet, Simran, Amit, Kavita, etc.) fueron asignados por el proyecto TTSFree4U, no por los autores originales.
- No se documentan sesgos conocidos ni tasas de alucinacion, pero en TTS implican riesgos de pronunciacion incorrecta o entonacion atipica en idiomas de poco recurso.
- La calidad e fidelidad reportada se limita al ingles indio; no hay metricas equivalentes para los 11 idiomas restantes.
- El repo mirror solo contiene el tier Mobile (`onnx_mobile/*.onnx`, 0,3 GB); suponen un talon de verificación SHA-256 frente al origen fijado en la revision `49d843ebf835318fdcbedcf106d6e8c7fd340278`.
- No hay informacion sobre cuantizacion mas alla de los ONNX provistos, ni sobre rendimiento en GPU de servidor, ni casos de fallo en produccion.

## Enlaces

- Mirror en Hugging Face: https://huggingface.co/ttsfree/mirror-gnumanth-ninada
- Repositorio de origen: https://huggingface.co/gnumanth/ninada
- Estudio web (demo): https://hemanth.github.io/ninada/
- Repositorio GitHub y SDKs: https://github.com/hemanth/ninada
- Manifiestos curados del dataset: https://huggingface.co/datasets/gnumanth/ninada-sanskrit-indic
- Tokenizador adaptado: https://huggingface.co/hemanth/ninada
- Aplicacion que consume el mirror: https://ttsfree4u.vercel.app
- Paper (referencia arxiv de las etiquetas): arXiv:2611.10035
- Datasets de entrenamiento citados: `ai4bharat/Rasa`, `SPRINGLab/IndicTTS-English`
