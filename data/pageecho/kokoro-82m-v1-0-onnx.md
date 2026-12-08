# PageEcho/Kokoro-82M-v1.0-ONNX

## Resumen

Kokoro-82M v1.0 ONNX (q8f16) es un espejo (mirror) del export ONNX del modelo de sintesis de voz Kokoro-82M, desarrollado originalmente por hexgrad. El modelo base es un TTS de 82 millones de parametros basado en la arquitectura StyleTTS 2, que genera audio mono a 24 kHz a partir de tokens de fonemas. Este repositorio concreto lo publica PageEcho, desarrollador de una aplicacion de lectura offline para iOS e iPadOS, y su unico proposito es preservar byte a byte los ficheros exactos con los que se verifico dicha aplicacion.

No se trata de un modelo nuevo ni de una conversion propia: todos los ficheros son identicos a los de `onnx-community/Kokoro-82M-v1.0-ONNX` en la revision `1939ad2a8e416c0acfeecc08a694d14ef25f2231`. Solo se espeja una de las precisiones disponibles, `model_q8f16.onnx` (pesos de 8 bits con fp16), junto con los 55 packs de voces.

Su relevancia radica en que Kokoro-82M es un modelo TTS extremadamente compacto (82 M de parametros, ~86 MB en esta cuantizacion) que cabe holgadamente en dispositivos moviles y permite sintesis de voz en local, sin conexion y con baja latencia. Este mirror garantiza reproducibilidad para quienes integren exactamente esa version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (basada en), 82 M de parametros |
| Parametros totales | 82 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | maximo 510 tokens de fonemas por peticion |
| Tipos de cuantizacion | q8f16 (pesos int8 con fp16); solo esa precision en este mirror |
| Idiomas soportados | Ingles americano (a), ingles britanico (b), japones (j), mandarin (z), espanol (e), frances (f), hindi (h), italiano (i), portugues brasileno (p) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_q8f16.onnx`, 86,0 MB) |

## Arquitectura y entrenamiento

El modelo sigue la linea de StyleTTS 2, una arquitectura de sintesis de voz que combina un encoder de estilo y un decoder acustico con componentes de difusion para generar waveforms de alta calidad. Kokoro-82M reduce el tamano a 82 M de parametros manteniendo calidad competitiva para su escala. La salida es audio mono a 24 kHz.

La entrada no es texto en crudo sino tokens de fonemas, por lo que se requiere un paso previo de conversion grafema-a-fonema (G2P). El autor del mirror indica que PageEcho usa una implementacion basada en Misaki escrita en Swift. Cada voz se representa mediante un pack en formato float32 crudo de 512 filas por 256 valores, donde la fila seleccionada depende del numero de tokens de entrada. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, numero de tokens, ni si hubo etapas de RLHF o ajuste fino con preferencias.

## Capacidades

- Sintesis de texto a voz (TTS) de alta calidad a 24 kHz, mono.
- Multilingue: 9 variantes de idioma cubiertas por los 55 packs de voces (ingles US/UK, japones, mandarin, espanol, frances, hindi, italiano y portugues brasileno).
- Seleccion de voz por pack; la primera letra del nombre indica idioma y la segunda el genero.
- Ejecucion en dispositivo mediante ONNX Runtime, incluido iOS/iPadOS.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Requiere G2P externo; el modelo en si no procesa texto directamente.

## Casos de uso

- Lectura de libros en voz alta en aplicaciones moviles: PageEcho lo usa en su app de iOS/iPadOS para narrar libros sin conexion, aprovechando que el modelo ocupa ~86 MB y se ejecuta en el dispositivo.
- Asistentes de accesibilidad: conversion de texto a voz para lectores de pantalla o personas con discapacidad visual, con voces en varios idiomas y sin dependencia de la nube.
- Generacion de audio para contenido educativo: narracion de materiales didacticos en distintos idiomas usando los packs de voces correspondientes.
- Prototipado rapido de interfaces de voz: integracion en aplicaciones de escritorio o moviles mediante ONNX Runtime para pruebas de UX de voz.
- Localizacion de contenido: sintesis de un mismo texto en varios idiomas (espanol, frances, italiano, portugues, etc.) cambiando el pack de voz.
- Sistemas embebidos y dispositivos con recursos limitados: su tamano reducido permite desplegarlo en hardware de baja capacidad sin GPU dedicada, siempre que se gestione el troceado de entradas de mas de 510 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor del mirror indica explicitamente que PageEcho no ha registrado mediciones de velocidad ni de memoria para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el fichero ONNX q8f16 pesa 86,0 MB, por lo que el uso de memoria es muy reducido y compatible con ejecucion en CPU.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en dispositivo (CPU/NPU movil) mediante ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente si, dado su tamano, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: ONNX Runtime (principal, incluido iOS/iPadOS); no se documentan otras opciones en la informacion disponible.
- Latencia y throughput: no disponibles; el autor no aporta mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos TTS, por lo que no es posible establecer una comparativa fundamentada.

## Limitaciones y advertencias

- Es un mirror, no un modelo nuevo: no incorpora mejoras, conversiones ni cambios respecto al original; para otras precisiones o versiones mas recientes debe acudirse al repositorio de onnx-community.
- Limite de 510 tokens de fonemas por peticion: las entradas mas largas deben trocearse antes de llegar al modelo.
- Requiere un paso G2P externo; sin el, el modelo no puede procesar texto directamente.
- Solo se incluye la precision q8f16; no hay otras cuantizaciones en este repositorio.
- No se han publicado mediciones de latencia, memoria ni calidad subjetiva (MOS) en la informacion disponible.
- Riesgo de sesgos y de errores de pronunciacion inherentes al modelo base y a los packs de voces; no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el mirror no esta afiliado ni respaldado por hexgrad ni por ONNX Community.
- Al ser un modelo TTS, no debe evaluarse con criterios de modelos de lenguaje (no genera texto, codigo ni razonamiento).

## Enlaces

- Repositorio mirror: https://huggingface.co/PageEcho/Kokoro-82M-v1.0-ONNX
- Modelo base original: https://huggingface.co/hexgrad/Kokoro-82M
- Export ONNX original: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Revision espejada: `onnx-community/Kokoro-82M-v1.0-ONNX@1939ad2a8e416c0acfeecc08a694d14ef25f2231`
- App de PageEcho: https://page-echo.com
- App Store: https://apps.apple.com/app/id6755965837
