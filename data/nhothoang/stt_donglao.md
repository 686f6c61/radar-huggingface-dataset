# NhoThoang/STT_donglao

## Resumen

DongLao-TTS WASM es un paquete de pesos cuantizados del modelo de síntesis de voz DongLao-TTS-v1, distribuido por NhoThoang en un repositorio de 0,2 GB que permite ejecutar el modelo íntegramente en el navegador. El objetivo es eliminar la dependencia de servidores GPU, Python o APIs de backend: los pesos en formato GGUF se sirven comprimidos con gzip y se descomprimen en el cliente mediante `DecompressionStream("gzip")`, con caché en OPFS o IndexedDB.

El repositorio incluye dos variantes de cuantización del modelo TTS (`q8_0`, 56,08 MiB comprimidos; `f16`, 70,86 MiB) y un diccionario `sea-g2p` (24,33 MiB comprimidos) que convierte texto vietnamita e inglés a IPA en el propio cliente. Junto a los pesos se publica un módulo JavaScript (`donglao-tts-web.js`) y un runtime WebAssembly con soporte de `simd128` y `relaxed-simd`, capaz de generar audio streaming a 24 kHz.

Los datos técnicospublicados por el autor muestran una velocidad de entre 2,10 y 2,31 veces el tiempo real con `relaxed-simd` y `q8_0`, con un TTFA de 264-408 ms y una fidelidad prácticamente idéntica a la implementación nativa en Rust (diferencia de 0 muestras y coeficiente de correlación 1,00000). Es relevante para despliegues de TTS sin infraestructura y para aplicaciones web con requisitos de privacidad del dato (el audio se sintetiza en el dispositivo del usuario).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DongLao/DongLao-TTS-v1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0, f16 (GGUF, empaquetados con gzip) |
| Idiomas soportados | vietnamita (vi), ingles (en), cambio de codigo vi-en |
| Licencia | MIT (los pesos y el codigo del modelo); Apache-2.0 para el diccionario sea-g2p |
| Formato de pesos | GGUF comprimido (.gguf.gz), diccionario sea-g2p (.bin.gz), runtime WebAssembly |
| Frecuencia de muestreo de salida | 24 kHz en streaming |
| Runtime | WebAssembly con simd128 o relaxed-simd |
| Tamano del repositorio | 0,2 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base DongLao/DongLao-TTS-v1, por lo que no puede confirmarse si se trata de un transformer autoregresivo, un modelo de difusion o una arquitectura hibrida. Si se especifica que el modelo se distribuye como pesos GGUF, lo que sugiere una arquitectura soportada por inferencia tipo llama.cpp adaptada a TTS, y que la interfaz de inferencia expone una opcion de voz (`voice: "bich-tinh"`).

El componente diferencial publicado en este repositorio es el pipeline de ejecucion en el navegador. El flujo consta de tres piezas: un modelo G2P (`sea_g2p.wasm`) que convierte texto vietnamita e ingles a IPA con concordancia del 100 % carácter a carácter respecto a `donglaotts.phonemize` y un tiempo de 1,7-6,2 ms por frase en caliente; los pesos GGUF comprimidos con gzip, que se descomprimen en el cliente y se almacenan en OPFS o IndexedDB; y un runtime WebAssembly con aceleracion SIMD (`simd128` y `relaxed-simd`). El autor indica que los pesos mantienen el 100 % de los bytes originales de la distribucion oficial; solo se recomprimen con gzip para acelerar la descarga.

## Capacidades

- Sintesis de voz (text-to-speech) en vietnamita e ingles, con soporte de cambio de codigo vi-en en una misma frase.
- Generacion de audio en streaming a 24 kHz.
- Conversion de texto a fonemas IPA en el cliente mediante el diccionario sea-g2p.
- Ejecucion 100 % en navegador mediante WebAssembly: no requiere servidor GPU ni Python, ni siquiera una API de backend.
- Caché de pesos en OPFS / IndexedDB tras la primera descarga.
- API JavaScript de alto nivel (`DongLaoTTSWeb.init` y `tts.speak`) que devuelve un `wavBlob` y admite reproduccion automatica.
- Seleccion de voz mediante el parametro `voice` (ejemplo publicado: `"bich-tinh"`).
- Soporte de compilacion de runtime con `simd128` o `relaxed-simd`, con mayor rendimiento en el segundo caso.
- No se documentan capacidades de razonamiento, tool calling, vision ni audio como entrada.

## Casos de uso

- Lectores de articulos en navegador: integracion del modulo `donglao-tts-web.js` en una pagina web para leer contenido vietnamita o inglés sin enviar texto a un servicio externo. La ausencia de backend elimina requisitos de servidor.
- Aplicaciones web accesibles: asistencia por voz para personas con discapacidad visual o de lectura, con sintesis ejecutada localmente y sin necesidad de instalar software adicional.
- E-learning y ejercicios de idiomas: reproduccion de frases vietnamitas con mezcla de terminos ingleses, aprovechando el soporte de cambio de codigo para practicar pronunciacion.
- Prototipos y demos sin infraestructura: publicacion en GitHub Pages sin costes de GPU ni mantenimiento de contenedores, usando los pesos comprimidos y la API de una linea documentada.
- Aplicaciones con requisitos de privacidad: los textos del usuario no salen del dispositivo porque el G2P y la sintesis se ejecutan en el cliente, lo que resulta adecuado para contenido sensible o en contextos regulatorios.
- Integracion en Node.js sin navegador: el autor publica mediciones hechas con Node v26.13.0 y un solo hilo de WebAssembly, lo que permite usar el mismo runtime en scripts o pruebas automatizadas.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime WebAssembly (un hilo, Node v26.13.0) y la comparacion con la implementacion nativa en Rust. No se aportan resultados de benchmarks de calidad acustica ni comparativas con otros modelos TTS.

| Configuracion | Velocidad | TTFA | RAM WASM | Concordancia con Rust nativo |
|---|---|---|---|---|
| relaxed-simd + q8_0 | 2,10-2,31x tiempo real | 264-408 ms | 125,3 MiB (+ 74,4 MiB G2P) | 0 muestras de diferencia, r = 1,00000, SNR 55,7-85,2 dB |
| simd128 + q8_0 | 1,80-1,89x tiempo real | 353 ms | 125,3 MiB | 0 muestras de diferencia, r = 1,00000, SNR 78,6 dB |
| relaxed-simd + f16 | 1,29-1,59x tiempo real | 328 ms | 157,9 MiB | 0 muestras de diferencia, r = 1,00000, SNR 50,5-84,0 dB |

Adicionalmente, `sea_g2p.wasm` logra una concordancia del 100 % carácter a carácter con `donglaotts.phonemize`, con un coste en caliente de 1,7-6,2 ms por frase. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni metricas de calidad de voz como MOS.

## Requisitos de hardware

- VRAM para inferencia en GPU: no aplica. El runtime es WebAssembly y se ejecuta en CPU; no se documenta uso de GPU.
- GPU recomendadas: ninguna. Funciona en cualquier navegador que soporte WebAssembly SIMD (`simd128` o `relaxed-simd`).
- Memoria RAM del runtime WASM: 125,3 MiB con la variante `q8_0` y 157,9 MiB con `f16`, mas 74,4 MiB adicionales para el componente G2P. La variante `q8_0` es la recomendada por el autor por ser "la mas rapida y ligera".
- Almacenamiento en el cliente: los pesos descomprimidos ocupan 60,41 MiB (`q8_0`), 77,28 MiB (`f16`) y 59,92 MiB (`sea_g2p`), almacenables en OPFS o IndexedDB tras la descarga.
- Transferencia inicial: 56,08 MiB (`q8_0`), 70,86 MiB (`f16`) y 24,33 MiB (`sea_g2p`), en gzip.
- Opciones de despliegue: navegador con WebAssembly SIMD, modulos JavaScript servidos desde cualquier hosting estatico (GitHub Pages) o Node.js para ejecucion en servidor/pruebas.
- Latencia y throughput: 264-408 ms de TTFA y 2,10-2,31x tiempo real con `relaxed-simd` + `q8_0`; baja a 1,29-1,59x tiempo real con `f16`. No se proporcionan mediciones en dispositivos moviles.

## Comparativa con modelos similares

No se dispone de datos sobre modelos TTS comparables (parametros, contexto, calidad de voz ni licencias) en la informacion proporcionada, por lo que la tabla comparativa se limita a las variantes publicadas en este mismo repositorio.

| Variante | Tamano comprimido | Tamano descomprimido | Velocidad | TTFA | RAM WASM |
|---|---|---|---|---|---|
| q8_0 (recomendada) | 56,08 MiB | 60,41 MiB | 2,10-2,31x RT (relaxed-simd) | 264-408 ms | 125,3 MiB |
| f16 | 70,86 MiB | 77,28 MiB | 1,29-1,59x RT (relaxed-simd) | 328 ms | 157,9 MiB |
| sea_g2p (componente G2P) | 24,33 MiB | 59,92 MiB | 1,7-6,2 ms/frase | no aplica | 74,4 MiB (adicionales) |

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo, alucinaciones vocales ni calidad subjetiva de la sintesis; no se publica MOS ni evaluaciones por oyentes.
- No se documentan voces disponibles mas alla del ejemplo `"bich-tinh"`. La disponibilidad de voces adicionales no esta descrita.
- No se documenta la longitud maxima de texto por peticion ni el comportamiento en frases largas o con puntuacion atipica.
- El runtime depende de WebAssembly SIMD; los navegadores o entornos sin `simd128` o `relaxed-simd` no podran ejecutarlo. No se detalla el fallback en esos casos.
- El modelo se ejecuta en CPU del dispositivo: en terminales de baja potencia, las velocidades publicadas (medidas en Node v26.13.0) podrian no ser representativas.
- La primera carga exige descargar entre 56 y 71 MiB de pesos mas 24 MiB de G2P; en conexiones lentas esto puede generar en el usuario una espera perceptible. El almacenamiento en OPFS/IndexedDB mitiga las cargas posteriores.
- La licencia MIT de los pesos y del codigo del modelo permite uso comercial con atribucion; el diccionario `sea_g2p` esta bajo Apache-2.0 y debe cumplirse tambien su clausula de atribucion.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, y el modelo base DongLao-TTS-v1 no se documenta aqui en profundidad; conviene verificar la ficha del modelo base antes de adoptarlo en produccion.
- No se detalla el tratamiento de la entrada de texto arbitrario (caracteres fuera del vietnamita e ingles, emojis, urls), que en un pipeline G2P puede generar errores de conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NhoThoang/STT_donglao
- Demo en GitHub Pages: https://nhothoang.github.io/STT_donglao/
- Repositorio de código en GitHub: https://github.com/NhoThoang/STT_donglao
- Modelo base: https://huggingface.co/DongLao/DongLao-TTS-v1
- Repositorio del modelo base: https://github.com/DongLaoAI/donglao-tts
- Diccionario G2P: https://github.com/pnnbao97/sea-g2p
