# Visarut298/prachatham-thai-voice-web

## Resumen

Prachatham Thai Voice Web es un modelo de sintesis de voz (text-to-speech) en tailandes disenado para ejecutarse integramente en el navegador del usuario mediante WebAssembly, sin servidor ni coste por uso. Lo publica el usuario Visarut298 para el sitio prachatham.com, donde funciona como voz de lectura en voz alta de articulos. No es un modelo entrenado desde cero: deriva del modelo base FireH2O/MrJMThaiTTS_CT-7M (version de 15 millones de parametros), que a su vez es un ajuste fino en tailandes de Pocket TTS de Kyutai Labs.

La aportacion del autor es el empaquetado para la web: pesos cuantizados a 8 bits con una escala por fila y comprimidos con gzip (`voice.bin` ocupa 13,7 MB frente a 30,2 MB en 16 bits), una voz de referencia ralentizada a 0,75x para lograr un ritmo de unos 10,1 caracteres por segundo, un lector de texto tailandes en JavaScript que convierte numeros, fechas, abreviaturas, palabras en ingles y nombres a fonemas, y un mecanismo de reintento con otra semilla cuando la longitud de una frase no encaja con su numero de silabas.

Es relevante porque demuestra un caso de despliegue TTS de tamano muy reducido (15M) totalmente on-device, con una carga inicial de unos 16 MB (22 MB sin compresion en servidor), y porque publica mediciones comparativas frente a la voz tailandesa de macOS. La licencia es CC BY-SA 4.0 para los pesos y muestras, con componentes de codigo bajo MIT/Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de Pocket TTS de Kyutai Labs; la model card no detalla la arquitectura interna) |
| Parametros totales | 15M (version de 15 millones del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits por peso con una escala por fila, mas compresion gzip |
| Idiomas soportados | Tailandes (th) |
| Licencia | CC BY-SA 4.0 (pesos y muestras); codigo propio Apache-2.0; motor xn-ptts MIT o Apache-2.0 |
| Formato de pesos | Contenedor propio `voice.bin` (no es safetensors; no carga en `transformers` ni en `pocket-tts`) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado por el autor de esta ficha. Procede de FireH2O/MrJMThaiTTS_CT-7M, un ajuste fino en tailandes de Pocket TTS de Kyutai Labs, y esta ficha utiliza la version de 15M de parametros. La model card no describe la arquitectura interna (transformer, SSM u otra), por lo que ese dato queda como no disponible.

Los cambios aplicados por Prachatham son de empaquetado e inferencia: cuantizacion a 8 bits con una escala por fila y gzip, ralentizacion de la voz de referencia a 0,75x (sin time-stretching posterior, de modo que el modelo habla a unos 10,1 caracteres por segundo), un normalizador y G2P (grafema a fonema) en JavaScript para tailandes que maneja numeros, fechas, abreviaturas, palabras en ingles y nombres, insercion de pausas donde un lector respiraria, regeneracion con otra semilla cuando una frase no encaja en su recuento de silabas, y dos pasos de decodificacion con mayor nivel y un ligero realce de agudos. El motor de inferencia es `engine/` (xn-ptts), compilado a WebAssembly y ejecutado en un Web Worker.

## Capacidades

- Sintesis de voz en tailandes a partir de texto, orientada a la lectura de articulos largos.
- Ejecucion integra en el navegador mediante WebAssembly, sin servidor ni coste por peticion.
- Normalizacion de texto tailandes: numeros, fechas, abreviaturas, palabras en ingles y nombres convertidos a fonemas mediante `ipa.json` (FastThaiG2P), `normalizer.js` (MakHamTTS) y `words.json`.
- Control basico de prosodia: pausas en puntos de respiracion y un ritmo reducido (0,75x) mediante voz de referencia ralentizada.
- Mecanismo de reintento con otra semilla cuando la longitud de la frase no coincide con su numero de silabas.
- Salida en PCM entero de 16 bits a 24 kHz (`data.pcm: Int16Array`, `data.rate: 24000`), con silencio configurable tras cada clip.
- Personalizacion de pronunciacion mediante la lista `words.json` (escritura y pronunciacion en ortografia tailandesa).
- No dispone de codificador de voz: es una voz fija y no puede clonar otras voces.
- No hay soporte declarado de tool calling, razonamiento, vision, audio de entrada ni modo de pensamiento.

## Casos de uso

- Lectura en voz alta de articulos en un sitio web: el worker recibe parrafos y devuelve clips PCM reproducibles con la Web Audio API; la generacion ocurre en el dispositivo del lector con una carga inicial de 16 MB (22 MB sin compresion en servidor).
- Educacion y aprendizaje de tailandes: lectura de textos con ritmo lento y controlado (10,1 caracteres por segundo) y pausas en puntos de respiracion, adecuado para seguir la lectura de noticias.
- Accesibilidad para personas con discapacidad visual: alternativa on-device sin depender de servicios en la nube ni de la voz del sistema operativo, con mejor naturalidad medida (UTMOS 3,51 frente a 2,44 de la voz Kanya de macOS).
- Aplicaciones web offline o con privacidad estricta: los pesos y el codigo se sirven desde el mismo origen, de modo que el texto del usuario no sale del navegador.
- Podcasting o boletines automaticos de noticias: generacion por lotes de audio a partir de textos periodisticos, aprovechando el rendimiento medido de unas 20x en tiempo real en Chromium con un hilo.
- Integracion en CMS de noticias: el pipeline JavaScript de normalizacion (fechas, cifras, abreviaturas, terminos en ingles) evita preprocesar los textos a mano antes de sintetizarlos.
- Prototipado de interfaces de voz en tailandes: el ejemplo `index.html` y la API del worker permiten incorporar la voz a una pagina con pocas lineas de codigo.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, sobre diez pasajes de unos 300 caracteres de un articulo de noticias en tailandes, en un Apple M5 Max:

| Metrica | Esta voz | Voz tailandesa de macOS (Kanya) |
|---|---|---|
| Naturalidad (UTMOS, mayor es mejor) | 3,51 | 2,44 |
| Error de lectura (Whisper large-v3-turbo) | 8,4 % | 9,7 % |
| Ritmo (caracteres por segundo) | 10,1 | 9,7 |

Ademas, la model card indica una velocidad de inferencia en Chromium con un hilo de aproximadamente 20x en tiempo real.

El propio autor advierte de que la prueba es pequena: UTMOS no esta entrenado para tailandes, el error de lectura incluye los fallos de Whisper y las cifras varian uno o dos puntos entre semillas. En la evaluacion mas amplia de FireH2O sobre Common Voice, el modelo 15M sin modificar obtuvo un 6,7 %.

## Requisitos de hardware

- Inferencia en CPU del navegador: no requiere GPU; el motor corre en WebAssembly dentro de un Web Worker.
- Memoria y carga: `voice.bin` ocupa 13,7 MB (13,7 MB en disco; la carga inicial total es de unos 16 MB si el servidor comprime `.wasm` y `.json`, o unos 22 MB si no lo hace).
- Equipos probados: Chromium y WebKit en macOS (medicion en Apple M5 Max). No se ha medido en telefonos moviles.
- Rendimiento medido: aproximadamente 20x en tiempo real en Chromium con un solo hilo.
- Despliegue: servir la carpeta desde el mismo origen que la pagina, por ejemplo con `python3 -m http.server 8000`. Requiere `'wasm-unsafe-eval'` en `script-src` de la CSP y `media-src blob:` si se reproducen clips desde blobs.
- No es compatible con vLLM, llama.cpp, Ollama, TGI, `transformers` ni `pocket-tts`: el contenedor `voice.bin` es propio. Para Python hay que usar el modelo original de FireH2O.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prachatham Thai Voice Web (este) | 15M | No disponible | UTMOS 3,51, error de lectura 8,4 %, on-device en navegador | CC BY-SA 4.0 (pesos) | Hugging Face, contenedor propio `voice.bin` |
| mrjmThaiTTS_CT-7M (FireH2O, base) | 15M en la version usada; no disponible el detalle de la variante 7M | No disponible | 6,7 % de error en Common Voice (15M sin modificar) | CC BY-SA 4.0 | Hugging Face; uso en Python |
| Pocket TTS (Kyutai Labs, original) | No disponible | No disponible | No disponible | CC BY 4.0 | Hugging Face |
| Voz tailandesa de macOS (Kanya) | No aplica (integrada en el SO) | No aplica | UTMOS 2,44, error de lectura 9,7 %, 9,7 caracteres/s | Propietaria de Apple | Incluida en macOS |

## Limitaciones y advertencias

- Voz unica y fija: el archivo no incluye codificador de voz, por lo que no se puede clonar ni cambiar la voz.
- No medido en telefonos: el funcionamiento solo esta comprobado en Chromium y WebKit sobre macOS.
- Errores de pronunciacion en nombres poco frecuentes, abreviaturas inusuales y algunas palabras en ingles; se puede corregir manualmente en `words.json`.
- Ajustado a noticias y reportajes; no esta disenado para chat ni para expresion emocional.
- Contexto y gestion de frases largas: no se documenta una longitud de contexto; el mecanismo publicado se limita a reintentar con otra semilla cuando la frase no encaja en el numero de silabas.
- La calidad se evaluo con una muestra reducida (diez pasajes de unos 300 caracteres) y con metricas no calibradas para tailandes; las cifras varian entre semillas.
- Licencia CC BY-SA 4.0 con obligacion de mantener el credito y la misma licencia al compartir la voz o sus derivados; hay componentes con licencias distintas (MIT/Apache-2.0, CC BY 4.0, BSD-2-Clause) que deben respetarse segun NOTICE.txt.
- Restricciones de uso: hay que avisar a los oyentes de que la voz es de IA, no usarla para suplantar a personas reales ni para fines ilegales o abusivos; se aplican tambien las condiciones de uso prohibido de Pocket TTS.
- El formato `voice.bin` no es safetensors y no se carga en `transformers` ni en `pocket-tts`, lo que impide reutilizarlo directamente en pipelines de Python.

## Enlaces

- Hugging Face: https://huggingface.co/Visarut298/prachatham-thai-voice-web
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Visarut298/prachatham-thai-voice-web
- Modelo base: https://huggingface.co/FireH2O/MrJMThaiTTS_CT-7M
- Pocket TTS (Kyutai Labs): https://huggingface.co/kyutai/pocket-tts
- Sitio donde se usa la voz: https://www.prachatham.com
- Muestras de audio: `samples/sample-1.wav` y `samples/sample-2.wav` en el repositorio
- Avisos completos de licencias: `NOTICE.txt` en el repositorio
