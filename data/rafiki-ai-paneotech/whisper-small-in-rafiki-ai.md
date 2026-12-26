# rafiki-ai-paneotech/whisper-small-in-rafiki-ai

## Resumen

El repositorio `rafiki-ai-paneotech/whisper-small-in-rafiki-ai` no contiene pesos de un modelo propio: es una ficha de notas de uso publicada por Rafiki AI (PANEOTECH PTY LTD) sobre cómo ejecutan el modelo Whisper small de OpenAI en su plataforma, junto con mediciones propias en inglés, francés y cinco lenguas africanas. El modelo subyacente es Whisper small, un sistema de reconocimiento automático del habla (ASR) desarrollado por OpenAI, de arquitectura transformer encoder-decoder con unos 244 millones de parametros y una ventana de audio de 30 segundos.

La relevancia de esta ficha es practica: documenta una decision de ingenieria concreta, usar Whisper small (via `Systran/faster-whisper-small`, conversion a CTranslate2) en CPU con cuantizacion int8 para notas de voz en inglés y francés, y derivar el resto de idiomas a otro motor (Meta Omnilingual ASR). Los datos publicados muestran que Whisper small obtiene un WER del 7,4 % en inglés y del 13,0 % en francés en FLEURS, pero tasas de error inutilizables en kiswahili, hausa, wolof, fula y amharico, lo que justifica el enrutamiento por deteccion de idioma.

La ficha incluye ademas mediciones de tiempo real (RTF) en un servidor CPU de 24 nucleos compartido y bajo carga, lo que resulta util para estimar costes de despliegue sin GPU en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small, OpenAI) |
| Parametros totales | Aproximadamente 244 millones (Whisper small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento |
| Tipos de cuantizacion | int8 (CTranslate2); el formato original admite fp16/fp32 |
| Idiomas soportados | en, fr, sw, ha, wo, ff, am (segun metadatos); en la practica, uso fiable solo en ingles y frances segun las mediciones del autor |
| Licencia | MIT (codigo y pesos en el repositorio de OpenAI en GitHub; la pagina de Hugging Face de `openai/whisper-small` indica Apache-2.0). La ficha de Rafiki AI se publica bajo MIT por PANEOTECH PTY LTD |
| Formato de pesos | CTranslate2 (via `Systran/faster-whisper-small`); Whisper original en safetensors/PyTorch en Hugging Face |

Nota: este repositorio **no contiene pesos**. Para obtener el modelo hay que descargarlo de `openai/whisper-small` o de `Systran/faster-whisper-small`, siguiendo sus licencias y fichas respectivas.

## Arquitectura y entrenamiento

Whisper small es un modelo seq2seq de tipo transformer con encoder de audio y decoder de texto, entrenado por OpenAI sobre una gran coleccion de audio etiquetado multilingue y multitarea (transcripcion, traduccion, identificacion de idioma y deteccion de actividad de voz). El encoder procesa espectrogramas Mel de 30 segundos y el decoder genera tokens de texto de forma autoregresiva. El modelo usa tokens especiales de idioma y tarea, lo que permite forzar o detectar el idioma.

En el despliegue de Rafiki AI se ejecuta la conversion de SYSTRAN a CTranslate2 (`Systran/faster-whisper-small`, licencia MIT) a traves de la libreria `faster-whisper` (MIT), en CPU exclusivamente, con cuantizacion int8 y 4 hilos. Este formato optimiza la inferencia en CPU y reduce el consumo de memoria y el tiempo de latencia. No se dispone de informacion sobre los datos exactos de entrenamiento del modelo original en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) para segmentos de hasta 30 segundos.
- Identificacion de idioma hablado para enrutar la transcripcion a otros motores (en Rafiki AI, umbral de confianza 0,6: ingles o frances se quedan en Whisper, el resto pasa a Omnilingual ASR).
- Deteccion de actividad de voz y particionado de audio en segmentos de 30 segundos.
- Traduccion de audio a texto en ingles (capacidad original de Whisper; no detallada en esta ficha).
- Transcripcion en multiples idiomas configurados, si bien el rendimiento real en las mediciones del autor solo es aprovechable en ingles y frances.
- Procesamiento de notas de voz recibidas por WhatsApp y Telegram en flujos de agentes conversacionales.
- No se reportan capacidades de tool calling, razonamiento en multiples pasos ni vision/audio generativo en esta ficha.

## Casos de uso

- **Transcripcion de notas de voz en ingles y frances para agentes conversacionales en WhatsApp y Telegram**: con un WER del 7,4 % en ingles y 13,0 % en frances en FLEURS, el modelo ofrece una calidad adecuada para captar la intencion del usuario en un flujo de atencion al cliente o de gestion de reservas.
- **Enrutamiento por idioma en pipelines multilingues**: el modelo escucha los primeros 30 segundos de la nota de voz y clasifica el idioma; si la confianza en ingles o frances es igual o superior a 0,6, se transcribe con Whisper, y en caso contrario se deriva a Omnilingual ASR. Esto permite explotar la precision de Whisper en idiomas que domina sin degradar la experiencia en lenguas africanas.
- **Transcripcion en servidores sin GPU**: al ejecutarse en CPU con int8 y 4 hilos, con RTF medido de 0,47-0,50 en ingles y frances, es adecuado para entornos de bajo coste donde no se dispone de aceleradores graficos.
- **Prototipado rapido de servidores de voz**: integrar `faster-whisper` en un contenedor de CPU minimiza los requisitos de infraestructura para los primeros experimentos con un bot de voz.
- **Indexado de contenido de audio en ingles y frances**: convertir entrevistas, llamadas o notas de voz en texto para indexar y buscar en un sistema de gestion documental, dentro de un contexto de uso interno donde no se requiere tiempo real.
- **Sistema de deteccion de actividad de voz y preprocesado**: usar el modelo en combinacion con la segmentacion de audio para filtrar silencios y fragmentar grabaciones largas antes de pasar los segmentos a otro motor de ASR.

## Benchmarks y rendimiento

Mediciones publicadas por el autor de la ficha (WER y CER tras pasar a minusculas y eliminar puntuacion; una lectura por frase; primeras 30 frases de cada conjunto, 20 para wolof, fula y amharico). Ejecutadas en CPU de 24 nucleos compartido y bajo carga alta; RTF = tiempo de procesamiento dividido por duracion del audio.

| Idioma | Conjunto de prueba | Clips | WER | CER | RTF |
|---|---|---|---|---|---|
| Ingles | FLEURS en_us | 30 | 7,4 % | 3,4 % | 0,50 |
| Frances | FLEURS fr_fr | 30 | 13,0 % | 5,3 % | 0,47 |
| Kiswahili | FLEURS sw_ke | 30 | 74,2 % | 18,5 % | 0,39 |
| Hausa | FLEURS ha_ng | 30 | 88,3 % | 27,2 % | 0,59 |
| Wolof | FLEURS wo_sn | 20 | 97,1 % | 48,0 % | 0,96 |
| Fula | WAXAL ful | 20 | 99,8 % | 59,1 % | 1,68 |
| Fula | FLEURS ff_sn | 20 | 96,7 % | 59,4 % | 1,73 |
| Amharico | WAXAL amh | 20 | 130,8 % | 132,7 % | 1,24 |
| Amharico | FLEURS am_et | 20 | 124,6 % | 145,2 % | 1,42 |

Comparacion directa publicada contra Omnilingual ASR 300M en los mismos clips:

| Idioma | Whisper small WER | Omnilingual 300M WER |
|---|---|---|
| Ingles | 7,4 % | 24,8 % |
| Frances | 13,0 % | 23,8 % |

El autor advierte que estas mediciones son indicativas (20-30 frases leidas por idioma) y no un benchmark completo; no hay mediciones publicadas sobre audio real de clientes. No se han publicado resultados estandar de benchmarks (MMLU, HumanEval, GSM8K) por no tratarse de una tarea evaluable con esas metricas.

## Requisitos de hardware

- El despliegue descrito funciona integramente en CPU: 4 hilos con cuantizacion int8, sobre un servidor de 24 nucleos compartido y bajo carga alta.
- No se reporta consumo de VRAM por parte del autor. Al ser un modelo de aproximadamente 244 millones de parametros en int8, se requiere memoria del orden de centenas de MB, apto para GPU de consumo, aunque el autor no lo ha medido en GPU.
- GPUs recomendadas: no disponibles en la informacion proporcionada; el modelo original de Whisper small puede ejecutarse en RTX 3060/4090 y en A100/H100, pero no hay datos publicados por Rafiki AI.
- Opciones de despliegue: `faster-whisper` con CTranslate2 (usada por Rafiki AI), y la implementacion oficial de OpenAI; no se mencionan vLLM, Ollama ni TGI en la ficha.
- Latencia y throughput: RTF de 0,47-0,50 en ingles y frances (audio de FLEURS, 30 frases), 0,39-0,59 en kiswahili y hausa, y 0,96-1,73 en wolof, fula y amharico, sobre el servidor descrito. Un RTF inferior a 1 en ingles y frances implica que el modelo procesa mas rapido que el tiempo real en ese entorno CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER ingles (FLEURS) | WER frances (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Whisper small (OpenAI) | Aprox. 244 M | 30 s | 7,4 % (medicion Rafiki AI) | 13,0 % (medicion Rafiki AI) | MIT (codigo/pesos en GitHub) / Apache-2.0 en Hugging Face | Hugging Face, GitHub, CTranslate2 via Systran |
| Omnilingual ASR 300M (Meta) | 300 M | No disponible | 24,8 % (mismos clips, medicion Rafiki AI) | 23,8 % (mismos clips) | No disponible en la informacion | Hugging Face (ficha de Rafiki AI) |
| Whisper large-v3-turbo (OpenAI) | No disponible en la ficha | 30 s | No medido por el autor; se espera superior a small en ingles y frances | No medido | Igual que Whisper | Ver ficha del modelo original |

El autor senala que `whisper large-v3-turbo` deberia ofrecer mayor precision en ingles y frances, aunque no lo han medido. No se detallan otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es una ficha descriptiva. Cualquier uso productivo debe hacerse con los pesos de `openai/whisper-small` o de `Systran/faster-whisper-small` y bajo sus respectivas licencias.
- Los resultados de las mediciones son indicativos (20-30 frases leidas por idioma); no constituyen un benchmark completo ni reflejan audio real de clientes, que es mas ruidoso y a menudo mezcla idiomas.
- El modelo no es utilizable por si solo para lenguas africanas: en las mediciones del autor, kiswahili y hausa superan el 70 % de WER y wolof, fula y amharico superan el 96 % de WER, con casos superiores al 100 %. Debe combinarse con un motor que conozca esos idiomas, como Omnilingual ASR.
- Whisper small no tiene soporte real de wolof ni fula; para esos idiomas se mide con deteccion de idioma porque no acepta forzar un idioma que no conoce.
- La identificacion de idioma se basa en los primeros 30 segundos; audios muy cortos o con ruido pueden clasificarse de forma incorrecta.
- El estado en Rafiki AI a 26 de diciembre de 2026 es de entorno de prueba, no en produccion.
- No se han publicado mediciones en audio real de clientes.
- No hay informacion sobre sesgos del modelo en la ficha proporcionada.
- El riesgo de alucinacion (transcripciones inventadas en audio ruidoso o silencioso) es propio de la familia Whisper, aunque no se cuantifica en esta ficha; conviene validar en produccion con audio propio.
- La licencia permite uso comercial tanto en MIT (repositorio de OpenAI) como en Apache-2.0 (pagina de Hugging Face); ambas lo permiten.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/rafiki-ai-paneotech/whisper-small-in-rafiki-ai
- Modelo original Whisper small en Hugging Face: https://huggingface.co/openai/whisper-small
- Repositorio de Whisper de OpenAI: https://github.com/openai/whisper
- Conversion CTranslate2 de SYSTRAN: https://huggingface.co/Systran/faster-whisper-small
- Ficha de Omnilingual ASR 300M en Rafiki AI: https://huggingface.co/rafiki-ai-paneotech/omnilingual-asr-300m-in-rafiki-ai
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Conjunto de modelos abiertos para lenguas africanas: https://huggingface.co/datasets/rafiki-ai-paneotech/african-language-open-models
- Documentacion de la plataforma multilingue de Rafiki AI: https://rafikiai.io/platform/multilingual.html
- Studio para crear agentes en WhatsApp y Telegram: https://studio.rafikiai.io
