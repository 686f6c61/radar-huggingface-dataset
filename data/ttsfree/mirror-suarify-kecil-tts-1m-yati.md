# ttsfree/mirror-suarify-kecil-tts-1m-yati

## Resumen

`ttsfree/mirror-suarify-kecil-tts-1m-yati` es un repositorio espejo (mirror) de los ficheros de ejecucion del modelo de sintesis de voz **Kecil TTS 1M**, desarrollado originalmente por el usuario **Suarify**. El mirror lo mantiene el proyecto **TTSFree4U** con el objetivo de que las voces sigan funcionando aunque el repositorio original se mueva o desaparezca; no anade licencia ni modificaciones sobre el modelo de origen.

El modelo es un TTS pequeno (la nomenclatura "1M" indica del orden de un millon de parametros, aunque el dato exacto no esta publicado en la informacion disponible) distribuido en formato ONNX cuantizado, con un unico fichero `onnx/model_quantized.onnx` de aproximadamente 991 KB. Su arquitectura se deriva de la linea Paradee-8M (Apache-2.0) y las voces de referencia proceden de Kokoro-82M (Apache-2.0), con audio sintetico de entrenamiento generado mediante Chatterbox Multilingual (MIT) y un frontend G2P para malayo.

Es relevante ahora por su perfil extremadamente ligero (menos de 1 MB de pesos), lo que permite inferencia en navegador o en dispositivos sin GPU, y por su licencia CC BY 4.0 con atribucion obligatoria. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Paradee-8M (Apache-2.0); familia Kecil TTS |
| Parametros totales | No disponible (denominacion comercial "1M") |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`) |
| Idiomas soportados | Malayo (G2P malayo incluido en el pipeline TTSFree4U); no disponible para el modelo aislado |
| Licencia | CC BY 4.0 (atribucion obligatoria) |
| Formato de pesos | ONNX (approx. 991.945 bytes) |

## Arquitectura y entrenamiento

La model card del mirror indica que la arquitectura base es **Paradee-8M (Apache-2.0)**, adaptada por Suarify para las voces Kecil TTS 1M. El entrenamiento emplea habla sintetica generada con **Chatterbox Multilingual (Resemble AI, MIT)** como profesor, y voces de referencia tomadas de **Kokoro-82M (Apache-2.0)**. El frontend de fonetizacion (G2P) para malayo es de Suarify bajo Apache-2.0 e incluye un lexico embebido con licencia CC BY-SA 4.0 procedente de WikiPron/Wiktionary (ver `src/lib/tts/ms-frontend/NOTICE`).

No se especifican en la informacion disponible el numero de horas de audio de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla la innovacion tecnica concreta aplicada sobre la arquitectura Paradee-8M mas alla de la destilacion desde Chatterbox Multilingual y el uso de voces de referencia de Kokoro-82M.

## Capacidades

- Sintesis de voz (text-to-speech) en malayo a partir de texto, mediante el pipeline G2P incluido en el frontend de TTSFree4U.
- Voces pre-entrenadas (varias voces Kecil TTS 1M) destiladas desde habla sintetica de Chatterbox Multilingual.
- Ejecucion en CPU o navegador gracias al formato ONNX cuantizado y al tamano reducido de los pesos.
- Integrable en aplicaciones web que consuman modelos ONNX de forma local.
- No se dispone de informacion sobre soporte de tool calling, razonamiento, vision, audio de entrada o capacidades multilingues adicionales: el modelo es exclusivamente TTS.

## Casos de uso

- **Lectura de texto en aplicaciones web malayas**: el fichero ONNX cuantizado de menos de 1 MB puede cargarse en el cliente y sintetizar frases en malayo sin servidor, reduciendo costes de backend para narraciones cortas.
- **Accesibilidad en interfaces**: integrar el modelo para leer en voz alta formularios, avisos o contenidos dinamicos en malayo en aplicaciones locales o PWA con requisitos de conectividad estrictos.
- **Prototipado de asistentes de voz ligeros**: usar el modelo como modulo TTS de un asistente offline embebido en Raspberry Pi o dispositivos con menos de 1 GB de RAM, aprovechando que no requiere GPU.
- **Generacion de avisos automaticos en entornos embebidos (IoT)**: anuncios breves de estado o alertas en malayo, con inferencia en CPU de bajo consumo, evitando servicios en la nube y problemas de privacidad.
- **Pruebas de concepto de TTS en navegador**: el modelo sirve como referencia para comparar calidad de sintesis en aplicaciones de lectura asistida o herramientas educativas antes de escalar a modelos mayores.
- **Integracion en pipelines de TTSFree4U**: las voces Kecil TTS 1M forman parte del "fast tier" del servicio TTSFree4U, por lo que el mirror sirve como respaldo operativo si el repositorio original deja de estar disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no aplica practicamente; los pesos ocupan menos de 1 MB en ONNX cuantizado, por lo que la inferencia puede ejecutarse en CPU.
- **GPU recomendadas**: ninguna en particular; el modelo esta disenado para ejecucion en CPU o en navegador. Cualquier GPU moderna, aunque no es necesaria.
- **Consumer GPU**: cabe ampliamente en cualquier GPU de consumo, integrada o incluso en CPU.
- **Despliegue**: ONNX Runtime (Python, JavaScript/WebAssembly), integracion via el frontend de TTSFree4U. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI (no son aplicables a este tipo de modelo).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kecil TTS 1M (mirror) | ~1M (no confirmado) | No disponible | CC BY 4.0 | ONNX |
| Suarify/kecil-tts-1m-yati (origen) | ~1M (no confirmado) | No disponible | CC BY 4.0 | Repo original |
| Kokoro-82M | 82M | No disponible | Apache-2.0 | Disponible (voz de referencia, no intercambiable) |
| Paradee-8M | 8M | No disponible | Apache-2.0 | Arquitectura base, no disponible como modelo TTS directo comparable |

## Limitaciones y advertencias

- El repositorio es un **mirror no modificado**; cualquier problema de calidad, sesgos o licencia recae sobre el modelo de origen Suarify/kecil-tts-1m-yati.
- Licencia **CC BY 4.0** con atribucion obligatoria: es necesario conservar la autoria de Suarify y el aviso de licencia en cualquier redistribucion o uso comercial.
- El modelo esta orientado al **malayo** exclusivamente; no se ha verificado soporte multilingue.
- No hay informacion sobre sesgos de voces, calidad de pronunciacion ni cobertura fonetica mas alla de lo indicado en la model card.
- EL pipeline TTSFree4U embebe un lexico G2P con licencia **CC BY-SA 4.0** (WikiPron/Wiktionary) cuya atribucion tambien debe respetarse (`src/lib/tts/ms-frontend/NOTICE`).
- El repo tiene 0 descargas y 0 likes: no hay evidencia publica de uso ni de validacion comunitaria.
- No se han publicado benchmarks; cualquier evaluacion de calidad debe realizarse internamente.

## Enlaces

- Repositorio mirror: https://huggingface.co/ttsfree/mirror-suarify-kecil-tts-1m-yati
- Repositorio original: https://huggingface.co/Suarify/kecil-tts-1m-yati
- Revision fijada en el origen: `2fd66a4bd1a8bf0ff75309f1e5980b2d3329ad4f`
- Servicio TTSFree4U: https://ttsfree4u.vercel.app
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
