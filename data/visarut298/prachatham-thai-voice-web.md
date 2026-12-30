# Visarut298/prachatham-thai-voice-web

## Resumen

Prachatham Thai voice for the browser es un paquete de sintesis de voz (text-to-speech) en tailandes disenado para ejecutarse integramente en el navegador del usuario mediante WebAssembly. Lo desarrolla Visarut298 a partir de MrJMThaiTTS_CT-7M de FireH2O, que a su vez es un fine-tune en tailandes de Pocket TTS de Kyutai Labs. Su proposito es dotar a la web de prachatham.com de una funcion de lectura en voz alta de articulos largos sin servidor ni coste por uso.

El modelo es una variante reducida del original: la cabeza de muestreo (sampling head) que convierte el estado del modelo en audio pasa de 9,27 M a 0,84 M de numeros, y los pesos se almacenan en 8 bits con un factor de escala por fila. El contenedor `voice.bin` ocupa 6,5 MB, frente a 13,7 MB antes de reducir la cabeza y 30,2 MB del origen en 16 bits. La voz es fija y el ritmo se ralentizo a 0,75x, produciendo aproximadamente 10 caracteres por segundo.

La relevancia actual radica en su enfoque de inferencia local en el navegador: carga inicial de 9 MB con compresion activada, sin envio de texto a servidores, con un lector de texto tailandes propio en JavaScript que resuelve numeros, fechas, abreviaturas y palabras en ingles a fonemas. No obstante, el repositorio tiene tamanos de 0.0 GB, 0 descargas y 0 likes, y la model card advierte de que no se ha medido en telefonos moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz (TTS) con cabeza de muestreo reducida; motor xn-ptts compilado a WebAssembly |
| Parametros totales | no disponible (cabeza de muestreo: 0,84 M; original: 9,27 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits con un factor de escala por fila, comprimido con gzip (`voice.bin`, 6,5 MB); origen en 16 bits (30,2 MB) |
| Idiomas soportados | th (tailandes) |
| Licencia | cc-by-sa-4.0 (pesos `voice.bin` y `samples/`); componentes bajo MIT/Apache-2.0, Apache-2.0, CC BY 4.0 y BSD-2-Clause |
| Formato de pesos | Contenedor propio `voice.bin` (no safetensors; no carga en `transformers` ni en `pocket-tts`) |

## Arquitectura y entrenamiento

El modelo parte de MrJMThaiTTS_CT-7M de FireH2O, un fine-tune en tailandes de Pocket TTS de Kyutai Labs. La innovacion principal de esta variante es la sustitucion de la cabeza de muestreo por una version de 0,84 M de parametros, entrenada para imitar a la cabeza grande (9,27 M) utilizando unicamente voz generada por el propio modelo a partir de articulos propios y de Wikipedia en tailandes; no se emplearon grabaciones nuevas. El resto del modelo permanece sin cambios. Los pesos se cuantizaron a 8 bits con una escala por fila y se comprimieron con gzip.

Acompanan al modelo un lector de texto tailandes en JavaScript (normalizacion de numeros, fechas, abreviaturas, palabras en ingles y nombres a fonemas, con pausas), un mecanismo de reintento con semilla distinta cuando la longitud de una frase no encaja con su numero de silabas, y un ajuste de sonido con nivelado y realce de agudos. La voz de referencia se ralentizo a 0,75x. La model card indica que la inferencia no aplica time-stretching al audio de salida. No se dispone de datos sobre el numero de tokens o horas de audio usados en el entrenamiento original.

## Capacidades

- Sintesis de voz en tailandes (text-to-speech) orientada a la lectura de articulos largos en voz alta.
- Inferencia integrada en el navegador mediante WebAssembly, en un Web Worker (`worker.js`), sin servidor.
- Lector de texto tailandes en JavaScript que convierte numeros, fechas, abreviaturas, palabras en ingles y nombres a fonemas, con pausas tipo respiracion.
- Control de ritmo: la voz de referencia se ralentizo a 0,75x, con aproximadamente 10 caracteres por segundo.
- Reintento con semilla distinta para frases cuya longitud no encaja con su numero de silabas.
- Ajuste de sonido: nivelado y realce de agudos.
- Diccionario de palabras corregibles mediante `words.json` (escritura y pronunciacion en ortografia tailandesa).
- Produccion de audio PCM a 24 kHz (`Int16Array`), con pausas configurables entre clips.
- Voz fija: no dispone de codificador de voz y no puede imitar otras voces.

## Casos de uso

- Lectura en voz alta de articulos periodisticos: la voz lee articulos largos en la web de prachatham.com directamente en el dispositivo del lector, sin enviar el texto a servidores, adecuada para sitios de noticias en tailandes con requisitos de privacidad.
- Sitios web con coste cero por uso: la inferencia ocurre en WebAssembly sobre el navegador del usuario, por lo que no hay factura por peticion ni necesidad de infraestructura GPU.
- Portales de contenido en tailandes con requisitos de privacidad: el texto del articulo no sale del dispositivo, lo que resulta relevante para medios con contenido sensible o restringido.
- Aplicaciones educativas o de lectura accesible en tailandes: la conversion de numeros, fechas y abreviaturas a fonemas facilita la lectura de contenidos con cifras y formatos complejos.
- Prototipos de voz en el navegador: la carga inicial de unos 9 MB (con compresion de `.wasm`, `.js` y `.json`) permite integrar la voz solo cuando el usuario pulsa reproducir, adecuado para demos y pruebas de concepto.
- Publicacion de audio bajo licencias abiertas: los clips generados pueden compartirse manteniendo la atribucion y la licencia CC BY-SA 4.0, como en contenidos derivados de la web.

## Benchmarks y rendimiento

Los datos proceden de articulos excluidos del entrenamiento y de la seleccion del modelo, con el mismo motor y lector de texto para ambas voces:

| Metrica | Antes (13,7 MB) | Esta voz (6,5 MB) |
|---|---|---|
| Naturalidad, 300 frases x 2 semillas (UTMOS, mayor es mejor) | 3,60 | 3,59 |
| Error de letras, mismas frases (typhoon-whisper-large-v3) | 1,35 % | 1,13 % |
| Error de letras, mismas frases (wav2vec2 Thai CTC) | 1,43 % | 1,44 % |
| Naturalidad, 34 parrafos (UTMOS) | 3,32 | 3,29 |
| Error de letras, 34 parrafos (typhoon-whisper-large-v3) | 6,3 % | 5,8 % |

Velocidad en un mismo Mac, con un hilo: 19x tiempo real, frente a 15x antes. La model card advierte de que todas las diferencias estan dentro del margen de azar (la voz es mas pequena, no mejor), que UTMOS no esta entrenado para tailandes, que los errores de letras incluyen fallos de los propios reconocedores y que no se ha realizado ninguna prueba formal de escucha.

## Requisitos de hardware

- Inferencia en navegador mediante WebAssembly: no requiere GPU.
- Carga inicial de aproximadamente 9 MB si el servidor comprime `.wasm`, `.js` y `.json`, o unos 15 MB en caso contrario.
- El paquete pesa 6,5 MB (`voice.bin`) en cuantizacion de 8 bits; el origen en 16 bits ocupa 30,2 MB.
- Velocidad medida: 19x tiempo real en un hilo en un Mac (15x en la version anterior).
- Compatibilidad verificada: Chromium y WebKit en Mac. No medido en telefonos moviles.
- Requisitos del servidor: servir los ficheros desde el mismo origen que la pagina, con Content-Security-Policy que incluya `'wasm-unsafe-eval'` en `script-src` y `media-src blob:` si se reproducen clips desde blobs.
- No se carga en `transformers` ni en `pocket-tts`; para uso en Python debe emplearse el modelo original.
- No se dispone de datos de despliegue con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prachatham Thai voice (esta ficha) | Cabeza de muestreo 0,84 M; total no disponible | no disponible | UTMOS 3,59 (frases) y 3,29 (parrafos); error de letras 1,13 % (whisper) y 5,8 % (parrafos) | CC BY-SA 4.0 (pesos); componentes MIT/Apache-2.0 | Repo de Hugging Face con 0 descargas y 0 likes; demo en Spaces |
| MrJMThaiTTS_CT-7M (FireH2O) | no disponible (cabeza de muestreo 9,27 M) | no disponible | Base del modelo; la model card indica que las diferencias estan dentro del azar | CC BY-SA 4.0 | Disponible en Hugging Face |
| Pocket TTS (Kyutai Labs) | no disponible | no disponible | no disponible | CC BY 4.0 | Disponible en Hugging Face |

No se dispone de datos de otros modelos TTS en tailandes para comparar.

## Limitaciones y advertencias

- Voz unica y fija: no hay codificador de voz en el fichero, por lo que no puede imitar otras voces.
- Solo verificada en Chromium y WebKit sobre Mac; no se ha medido en telefonos moviles.
- Nombres raros, abreviaturas inusuales y algunas palabras en ingles pueden leerse mal.
- Ajustada a articulos de noticias y reportajes, no a conversacion ni a emociones.
- El modelo base es inferior al original en naturalidad nominal (3,59 frente a 3,60), aunque la diferencia esta dentro del azar.
- UTMOS no esta entrenado para tailandes; los errores de letras incluyen fallos de los reconocedores y los parrafos empeoran porque los numeros escritos con digitos cuentan como error cuando el reconocedor los deletrea.
- No se ha realizado prueba formal de escucha.
- Restricciones de licencia: los pesos y las muestras estan bajo CC BY-SA 4.0; al compartir la voz o derivados debe mantenerse la atribucion y la misma licencia. Las condiciones de uso prohibido de Pocket TTS aplican tambien.
- Reglas de uso del autor: avisar de que la voz es IA, no usarla para enganar (por ejemplo, hacer pasar su salida por grabacion de una persona real) ni para fines ilegales o abusivos.
- El contenedor `voice.bin` es propio y no carga en `transformers` ni en `pocket-tts`.
- Repositorio sin traccion publica (0 descargas, 0 likes, tamano 0.0 GB).

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/Visarut298/prachatham-thai-voice-web)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/Visarut298/prachatham-thai-voice-web)
- [Sitio web de prachatham.com](https://www.prachatham.com)
- [Modelo base MrJMThaiTTS_CT-7M (FireH2O)](https://huggingface.co/FireH2O/MrJMThaiTTS_CT-7M)
- [Modelo original Pocket TTS (Kyutai Labs)](https://huggingface.co/kyutai/pocket-tts)
- [Aviso legal completo (NOTICE.txt)](https://huggingface.co/Visarut298/prachatham-thai-voice-web/blob/main/NOTICE.txt)
