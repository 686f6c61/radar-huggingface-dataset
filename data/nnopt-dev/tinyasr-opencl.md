# nnopt-dev/TinyASR-OpenCL

## Resumen

TinyASR-OpenCL es una compilación para Android del modelo de reconocimiento automático del habla TelegramMessenger/TinyASR (66 millones de parámetros), distribuida por el usuario nnopt-dev. Su propósito es ejecutar la inferencia íntegramente en la GPU del teléfono mediante kernels OpenCL propios, sin depender de la CPU ni de servicios en la nube. El mismo binario y los mismos kernels están diseñados para funcionar sobre GPUs Adreno, Mali, PowerVR y Xclipse, lo que cubre un espectro muy amplio de dispositivos Android.

El modelo cubre 73 idiomas repartidos en 38 paquetes de idioma independientes, con pesos en cuantización de 4 bits (INT4) de entre 35 y 43 MB cada uno, de modo que el usuario descarga solo el paquete que necesita. Soporta dos modos de uso: transcripción de contexto completo (todo el audio de una vez con `beam=4`) y transcripción en streaming, donde el texto aparece mientras se habla.

Es relevante ahora porque demuestra que un modelo ASR de 66M parámetros puede mantener tasas de 100 a 164 veces tiempo real en GPUs móviles de gama alta y de 3 a 60 veces en dispositivos de gama baja, con una fidelidad declarada idéntica a la del modelo PyTorch original. Esto habilita dictado, subtitulado y asistentes de voz offline sin coste de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo base TelegramMessenger/TinyASR de 66M parámetros, inferido en GPU móvil mediante kernels OpenCL propios |
| Parametros totales | 66 M |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (ventana de audio: clips de 10,8 s en las pruebas de contexto completo; procesamiento incremental de 320 ms en streaming) |
| Tipos de cuantizacion | 4 bits (INT4), pesos convertidos por el autor para este runtime |
| Idiomas soportados | 73 (en, es, it, pt, fr, de, ru, uk, be, pl, cs, sk, hu, fi, et, nl, sv, no, da, is, af, ro, sq, bg, sr, hr, bs, sl, mk, el, tr, az, ar, he, fa, ur, hi, mr, bn, gu, pa, si, or, as, ta, te, kn, ml, ka, hy, kk, ky, uz, tg, tt, ba, mn, ku, am, id, ms, vi, th, lo, my, km, ja, ko, zh, yue, tk, lt, lv) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquetes de idioma de 35 a 43 MB (4 bits) para el runtime OpenCL; no se especifica el contenedor exacto |

## Arquitectura y entrenamiento

TinyASR-OpenCL es un fine-tune derivado de TelegramMessenger/TinyASR (66M parámetros), en el que los pesos originales se han convertido a 4 bits INT4 y se acompañan de kernels OpenCL escritos a medida para ejecutar la inferencia sobre GPUs móviles Adreno, Mali, PowerVR y Xclipse. El objetivo técnico principal no es mejorar el modelo lingüísticamente, sino hacer viable su ejecución completamente en el dispositivo con un único binario Android y un conjunto único de kernels.

La información disponible no detalla la arquitectura interna del modelo base (si es transformer puro, convolutional o híbrido), ni el número de tokens de entrenamiento, la composición del dataset o el uso de técnicas como RLHF o DPO. Tampoco se documentan innovaciones de decodificación más allá del uso de `beam=4` en contexto completo y del procesamiento incremental en bloques de 320 ms en el modo streaming. Lo que sí se documenta es una validación de fidelidad: el texto producido en teléfono coincide con el del modelo PyTorch original en 1326 de 1326 textos sobre 34 dispositivos y 6 paquetes, y en 148 de 149 textos sobre un Galaxy S20 con los 38 paquetes.

## Capacidades

- Reconocimiento automático del habla (ASR) en 73 idiomas, con detección y separación por paquetes de idioma (por ejemplo `en-es-it-pt` cubre cuatro idiomas y `ar` cubre árabe estándar más 11 variantes regionales).
- Transcripción de contexto completo: el clip entero se procesa de una vez con búsqueda por haz de tamaño 4.
- Transcripción en streaming: el texto se emite mientras el usuario habla, con bloques de trabajo de 320 ms de audio.
- Entrada desde micrófono en directo o desde grabaciones almacenadas.
- Ejecución completamente en GPU del teléfono mediante OpenCL, sin llamadas a servidor.
- Compatibilidad con GPUs Adreno, Mali, PowerVR y Xclipse dentro de un mismo binario.
- Soporte multilingüe amplio: lenguas europeas, semíticas, indoáridas, del sudeste asiático, túrquicas, caucásicas, mongólicas y asiáticas orientales, incluyendo cantonés (`yue`).
- No se documentan capacidades de tool calling, razonamiento agéntico, visión, audio integrado en texto ni modo de razonamiento explícito.

## Casos de uso

- Dictado offline en el móvil: con el paquete `en-es-it-pt` (37 MB) y un Galaxy S25 el streaming tarda unos 11-12 ms por cada 320 ms de audio, de modo que la latencia percibida es despreciable y el dictado funciona sin conexión y sin coste de servidor.
- Subtitulado en tiempo real en aplicaciones de vídeo o llamadas: el modo streaming emite fragmentos a medida que habla el interlocutor; en gamas medias como Galaxy A54 (Mali-G68) el coste es de 46-52 ms por bloque, suficiente para mantener el ritmo dentro del margen de 320 ms.
- Transcripción de reuniones o notas de voz en entorno empresarial sin fuga de datos: al ejecutarse íntegramente en el dispositivo, ningún audio sale del teléfono; el coste de contexto completo es de 151 a 164 veces tiempo real en un Galaxy S25 o Z Fold8, por lo que 10 minutos de audio se resuelven en pocos segundos.
- Localización de aplicaciones y accesibilidad en mercados emergentes: con 38 paquetes independientes y tamaños de 35 a 43 MB, se puede distribución por idioma y ejecutar en teléfonos de gama baja con GPUs Mali-G52 o PowerVR GE8320, donde aún se mantiene un factor de 3 veces tiempo real en contexto completo.
- Integración en aplicaciones Android mediante descarga dinámica de paquetes: la instrucción de descarga selectiva (`hf download ... --include "build/*" --include "kernels/*"`) permite servir un único binario y descargar solo el paquete del idioma activo, reduciendo el tamaño instalado a 35-43 MB en lugar de los 1,5 GB del repositorio completo.
- Documentación de campo en zonas con conectividad limitada: ASR totalmente offline en un dispositivo Android con GPU MediaTek (Mali-G715 del Pixel 8 Pro rinde 60 veces tiempo real en contexto completo lo, que permite transcribir grabaciones largas de campo sin coral.
- Detección y transcripción en dispositivos de bajo coste para programas de digitalización: los Galaxy A03s y A12 con PowerVR GE8320 consiguen de 3 a 3 veces tiempo real, lo que habilita un modo batch para procesar grabaciones más tarde, no streaming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni WER por idioma). Lo que sí se aporta son medidas de rendimiento en dispositivos, con pesos de 4 bits:

| Dispositivo | GPU | Contexto completo EN (x tiempo real) | Contexto completo Am (x tiempo real) | Streaming EN (ms/bloque) | Streaming Am (ms/bloque) |
|---|---|--:|--:|--:|--:|
| Galaxy Z Fold8 | Adreno 840 | 164 | 118 | 12 | 13 |
| Galaxy S25 Ultra | Adreno 830 | 153 | 89 | 11 | 13 |
| Galaxy S25 | Adreno 830 | 151 | 86 | 12 | 14 |
| Galaxy Z TriFold | Adreno 830 | 151 | 88 | 12 | 13 |
| Galaxy S26 | Adreno 840 | 116 | 92 | 15 | 17 |
| Galaxy S24 (Snapdragon) | Adreno 750 | 109 | 63 | 19 | 19 |
| Galaxy Z Fold6 | Adreno 750 | 100 | 63 | 18 | 18 |
| Galaxy S24 (Exynos) | Xclipse 940 | 100 | 80 | 20 | 21 |
| Xiaomi 14 | Adreno 750 | 85 | 58 | 22 | 25 |
| Pixel 8 Pro | Mali-G715 | 60 | 47 | 39 | 39 |
| pixel 11 Pro Fold | PowerVR CXTP-48-1536 | 56 | 45 | 36 | 40 |
| OnePlus 10T | Adreno 730 | 55 | 40 | 51 | 49 |
| Xperia 1 V | Adreno 740 | 52 | 49 | 37 | 34 |
| Galaxy S22 | Adreno 730 | 44 | 42 | 56 | 49 |
| Pixel 10 | PowerVR DXT-48-1536 | 42 | 34 | 49 | 49 |
| Galaxy A54 | Mali-G68 | 35 | 27 | 46 | 52 |
| Nothing Phone (4a) | Adreno 810 | 32 | 17 | 25 | 24 |
| Galaxy A36 | Adreno 710 | 32 | 17 | 28 | 27 |
| Galaxy A55 | Xclipse 530 | 30 | 21 | 25 | 29 |
| Galaxy S20 FE | Adreno 650 | 30 | 26 | 40 | 37 |
| Lenovo Tab P12 | Mali-G68 | 27 | 19 | 47 | 53 |
| Galaxy A53 | Mali-G68 | 23 | 17 | 60 | 68 |
| Galaxy A16 | Mali-G57 | 21 | 14 | 44 | 56 |
| Oppo A79 | Mali-G57 | 18 | 13 | 57 | 76 |
| OnePlus Nord CE 3 Lite | Adreno 619 | 16 | 10 | 45 | 48 |
| Xperia 10 V | Adreno 619 | 13 | 10 | 42 | 41 |
| Galaxy A06 | Mali-G52 | 13 | 9 | 58 | 68 |
| Infinix Smart 8 | Mali-G57 | 8 | 5 | 69 | 91 |
| realme C53 | Mali-G57 | 8 | 5 | 83 | 104 |
| Galaxy A05s | Adreno 610 | 6 | 4 | 65 | 91 |
| Xperia 10 II | Adreno 610 | 5 | 3 | 120 | 139 |
| Galaxy A12 | PowerVR GE8320 | 3 | 2 | 192 | 245 |
| Galaxy A03s | PowerVR GE8320 | 3 | 2 | 204 | 264 |
| Sharp Aquos sense2 | Adreno 506 | 3 | 2 | 139 | 198 |

Las cifras de contexto completo corresponden a `beam=4` y las de streaming al trabajo por cada 320 ms de audio: valores por debajo de 320 ms indican que el dispositivo mantiene el ritmo en tiempo real. Las pruebas se realizaron el 2026-12-30 con clips de 10,8 s (inglés, paquete `en-es-it-pt`) y 10,7 s (amárico, paquete `am`).

Un dato de calidad adicional: el texto en teléfono coincide con el del PyTorch original en 1326 de 1326 textos sobre 34 dispositivos y 6 paquetes, y en 148 de 149 textos en un Galaxy S20 con los 38 paquetes.

## Requisitos de hardware

- Memoria: no se publica la VRAM o memoria de GPU exacta; el límite práctico lo marca el paquete de idioma, de 35 a 43 MB en 4 bits, más el binario y los kernels.
- GPUs compatibles: Adreno desde la serie 506 hasta la 840, Mali desde G52 hasta G715, PowerVR GE8320, CXTP-48-1536 y DXT-48-1536, y Xclipse 530 y 940.
- Cabe en teléfonos de gama baja: Galaxy A03s y A12 (PowerVR GE8320) obtienen 2 a 3 veces tiempo real en contexto completo, suficiente para transcripción diferida pero no para streaming fluido (192-264 ms por bloque frente a los 320 ms de margen).
- Requisito para streaming cómodo: GPUs de gama alta o media-alta (Adreno 750/830/840, Xclipse 940, Mali-G715), con 11-22 ms por bloque de 320 ms.
- Despliegue: binario Android propio con kernels OpenCL; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: según la tabla anterior; los picos son de 164 veces tiempo real (Z Fold8) y los mínimos de 2 veces tiempo real (A12, A03s, Aquos sense2).
- Descarga: repositorio de 1,5 GB, pero se recomienda descargar solo `build/*`, `kernels/*` y el paquete de idioma necesario.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos ASR ejecutados en GPU móvil dentro de la información proporcionada. Los únicos puntos de referencia objetivos son el modelo base y la ausencia de rivales documentados en la ficha:

| Modelo | Parámetros | Contexto / modalidad | Licencia | Disponibilidad | Rendimiento en móvil |
|---|---|---|---|---|---|
| TinyASR-OpenCL (este) | 66 M (4 bits) | 73 idiomas, streaming y contexto completo | Apache 2.0 | Android con OpenCL, 34 GPUs verificadas | 3-164x tiempo real |
| TelegramMessenger/TinyASR (base) | 66 M | 73 idiomas | No indicada en la ficha | Pesos PyTorch en Hugging Face | No es la ruta móvil optimizada |
| Otros ASR open source | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay publicación de tasas de error (WER) por idioma en la información disponible, por lo que no se puede evaluar la precisión absoluta, solo la fidelidad respecto al modelo base.
- El idioma se elige descargando un paquete concreto: los paquetes cubren auriculares idiomáticos fijos (por ejemplo `en-fa` para inglés y persa) y no se describe detección automática del idioma hablado.
- Las pruebas de rendimiento se basan en clips cortos (aproximadamente 10,7-10,8 s); no se documenta el comportamiento con audios muy largos ni el coste de reentrenamiento de memoria.
- No se detalla la arquitectura interna ni la composición del dataset de entrenamiento, lo que limita la evaluación de sesgos.
- El repositorio pesa 1,5 GB y el flujo de uso recomendado exige descargar solo los archivos relevantes (`build/*`, `kernels/*` y un paquete de idioma); el usuario debe gestionar esa selección manualmente.
- La inferencia depende de OpenCL en la GPU: los dispositivos cuya GPU no esté en la lista validada de 34 modelos pueden tener resultados no verificados o fallos.
- Los dispositivos más antiguos (PowerVR GE8320, Adreno 506) solo alcanzan de 2 a 3 veces tiempo real y no son aptos para streaming, solo para proceso por lotes.
- Licencia Apache 2.0 del repositorio y de los pesos derivados; no se indica restricción adicional de uso comercial, aunque conviene verificar la licencia del modelo base TelegramMessenger/TinyASR.
- Riesgo de alucinación en ASR: como en cualquier transcripción automática, se pueden generar palabras plausibles no pronunciadas, especialmente en placas de idioma compartido y en audio con ruido; no hay documentación sobre el comportamiento en condiciones acústicas adversas.
- El autor del repositorio (nnopt-dev) no es el mismo que el del modelo base; la model card no declara auditoría independiente de los kernels OpenCL más allá de la coincidencia de textos con PyTorch.

## Enlaces

- [Hugging Face: nnopt-dev/TinyASR-OpenCL](https://huggingface.co/nnopt-dev/TinyASR-OpenCL)
- [Modelo base: TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
- [Muestra de audio en inglés: samples/en.wav](https://huggingface.co/nnopt-dev/TinyASR-OpenCL/blob/main/samples/en.wav)
- [Muestra de audio en español: samples/es.wav](https://huggingface.co/nnopt-dev/TinyASR-OpenCL/blob/main/samples/es.wav)
