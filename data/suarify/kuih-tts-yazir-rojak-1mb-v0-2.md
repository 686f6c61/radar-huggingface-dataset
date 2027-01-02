# Suarify/kuih-tts-yazir-rojak-1mb-v0.2

## Resumen

kuih-tts-yazir-rojak-1mb-v0.2 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, publicado bajo licencia Apache-2.0. Consiste en un único archivo ONNX de 985 KB (992 KB de tamaño total del repo) que sintetiza una voz masculina concreta (Yazir) a 24 kHz en mono, ejecutándose íntegramente en CPU sin necesidad de GPU. Está orientado al fenómeno lingüístico del "rojak" malasio: mezcla natural de inglés local, malayo y mandarín dentro de una misma frase.

El modelo emplea el vocabulario de Kokoro v1.1 (input_ids int64 de longitud variable) y separa el sistema en dos componentes: un componente de sonido de 0,57 millones de pesos (cuantizado a 8 bits) y un componente de texto de 0,52 millones de pesos (cuantizado mayoritariamente a 4 bits), ambos desempaquetados al cargar el archivo. El componente de sonido se derivó de kuih-tts-yogesh-rojak-1mb-v0.2 y se adaptó a la voz Yazir mediante aproximadamente 600 líneas leídas del modelo de 9,3 MB (kuih-tts-yazir-rojak-9mb-v0.1), seguido de una etapa adversarial corta; el componente de texto aprendió el timing, tono y características del modelo de 9 MB a partir de 5.000 líneas.

Es relevante porque demuestra síntesis multilingüe con code-switching (inglés-malayo-mandarín) en menos de 1 MB de pesos, un tamaño compatible con despliegues embebidos, navegador o entornos con CPU muy limitada, a cambio de una calidad acústica inferior a la variante de 9,3 MB del mismo autor. El modelo admite control explícito de velocidad, tono (semitonos) y rango de entonación como entradas del grafo ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal compacta (detalle arquitectonico no disponible) en dos componentes: sonido y texto |
| Parametros totales | Aproximadamente 1,09 millones (0,57 M de sonido + 0,52 M de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (texto de entrada como secuencia de tokens input_ids int64 [1,T]; longitud maxima no disponible) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (componente de sonido) y mayoritariamente a 4 bits (componente de texto), desempaquetados al cargar el archivo |
| Idiomas soportados | Inglés (variante local malasia), malayo, mandarín; mezclas inglés-malayo y mandarín-inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo único de 985 KB) |

## Arquitectura y entrenamiento

El modelo se organiza en dos subsistemas empaquetados en un único grafo ONNX. El componente de sonido (0,57 M de pesos) parte de la base de kuih-tts-yogesh-rojak-1mb-v0.2 y se transfiere a la voz Yazir usando aproximadamente 600 líneas leídas con el modelo de 9 MB (kuih-tts-yazir-rojak-9mb-v0.1); posteriormente se aplica una etapa adversarial breve para afinar el resultado. El componente de texto (0,52 M de pesos) se entrena a continuación para replicar el timing, el tono y las características del modelo de 9 MB sobre 5.000 líneas.

Los pesos se empaquetan a 8 bits en el componente de sonido y mayoritariamente a 4 bits en el componente de texto, y se desempaquetan una sola vez en el momento de cargar el archivo, de modo que la inferencia trabaja con pesos descomprimidos en memoria. La entrada de texto son identificadores del vocabulario Kokoro v1.1 producidos por un frontend incluido en el repositorio, junto con tres escalares de control: `speed` (1 normal, mayor que 1 más rápido), `pitch` (en semitonos, 0 por defecto) y `range` (movimiento de entonación: 1 normal, 0,5 más plano, 1,5 más vivo). No se especifica en la model card el tipo exacto de arquitectura interna, ni la composición detallada del dataset, ni el uso de técnicas como RLHF o DPO.

## Capacidades

- Síntesis de voz a partir de texto en inglés local (malasia), malayo y mandarín, incluyendo frases con mezcla de idiomas (rojak) dentro de la misma línea.
- Salida de audio a 24 kHz en mono.
- Control de velocidad de habla mediante la entrada `speed`.
- Control de tono en semitonos mediante la entrada `pitch`.
- Control de rango de entonación mediante la entrada `range` (0,5 más plano, 1,5 más vivo).
- Ejecución completa en CPU, sin GPU.
- Empaquetado en un único archivo ONNX de 985 KB, con pesos desempaquetados al cargar.
- Frontend de texto incluido en el repositorio (`frontend/`) para producir los `input_ids` del vocabulario Kokoro v1.1.
- Dependencias declaradas: onnxruntime, soundfile, numpy, misaki==0.9.4, jieba y pypinyin.
- No se declara soporte de tool calling, agentes, visión ni razonamiento multi-paso (no aplica a un modelo TTS).
- No incluye tamil (limitación declarada explícitamente).

## Casos de uso

- **Atención al cliente en Malasia con habla mixta**: el modelo sintetiza respuestas que mezclan malayo, inglés local y mandarín, por ejemplo confirmaciones de envío o avisos de llamada, algo habitual en entornos donde el cliente alterna idiomas; al caber en menos de 1 MB se puede desplegar en servidores modestos o en el propio dispositivo.
- **Sistemas de megafonía o avisos en establecimientos**: mensajes como anuncios de apertura, cambios de turno o avisos de recogida, con control de `speed` para adaptar la locución al ritmo requerido y `range` para ajustar la entonación a un registro más plano o más vivo.
- **Locución para IVR y formularios de voz**: un árbol de decisión telefónico puede precachear las locuciones más frecuentes (por ejemplo, "Saya akan sampai dalam lima belas minit, tunggu sekejap ya") y sintetizar las variables dinámicas, con el modelo ejecutándose en CPU sin necesidad de GPU.
- **Prototipado rápido de voces para aplicaciones**: el tamaño de 985 KB permite incluirlo en un repositorio o en un paquete de aplicación y cargarlo en memoria en pocos milisegundos, útil para equipos que iteran sobre guiones de voz sin infraestructura de inferencia dedicada.
- **Integración en el navegador o en aplicaciones de escritorio**: al ser un único archivo ONNX compatible con onnxruntime, puede cargarse en entornos cliente para leer en voz alta correos, notificaciones o mensajes, dentro de las restricciones de la licencia Apache-2.0.
- **Generación de audio para contenidos multilingües de bajo coste**: doblaje de vídeos cortos, tutoriales o audios de soporte que alternan inglés y mandarín, aceptando la menor limpieza acústica respecto al modelo de 9 MB a cambio de no requerir GPU.
- **Benchmark y docencia sobre TTS de tamaño reducido**: sirve como referencia reproducible para estudiar cuantización a 4 y 8 bits en redes de texto-a-voz, con métricas publicadas (UTMOS22 y tasa de error de reconocimiento) frente a variantes de 1 MB Fast, 1 MB v0.1 y 9 MB v0.1.

## Benchmarks y rendimiento

Métricas publicadas por el autor sobre 90 líneas no usadas en entrenamiento (20 inglés local, 20 malayo, 20 mandarín, 15 inglés + malayo, 15 mandarín + inglés):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 (este modelo) | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 2,52 | 2,52 | 2,96 | 2,15 |
| Error de caracteres en reconocimiento, media | 6,4 % | 7,1 % | 7,5 % | 11,8 % |
| Error de caracteres solo en líneas de mandarín | 15,0 % | 16,2 % | 14,9 % | 24,5 % |
| Error de caracteres solo en inglés local | 3,4 % | 3,8 % | 5,6 % | 6,8 % |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 68x tiempo real | 27x tiempo real | 20x tiempo real | no medido |
| Tamano de archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |

Notas del autor: UTMOS mide calidad del sonido, no acento ni tonos; las puntuaciones dependen de las líneas de prueba, por lo que solo deben compararse dentro de esta tabla. La velocidad en navegador no ha sido medida.

## Requisitos de hardware

- **VRAM**: 0 GB; el modelo no requiere GPU y se ejecuta en CPU (unidad no especificada, datos del autor medidos en un Ryzen 7 7730U con 1 hilo).
- **GPU recomendadas**: no aplica; no se recomienda GPU para este modelo. En CPU, el rendimiento declarado es de 27x tiempo real en 1 hilo del Ryzen 7 7730U.
- **Compatibilidad con GPU de consumo**: sí, en el sentido de que no es necesaria; el modelo cabe en cualquier CPU moderna, incluidos dispositivos embebidos o navegadores.
- **Opciones de despliegue**: onnxruntime (Python, según las dependencias declaradas), y por extensión entornos que ejecuten ONNX; el autor no publica valores de latencia ni throughput en otras plataformas. No se indica soporte directo de llama.cpp, vLLM, Ollama ni TGI (no aplica a un modelo TTS ONNX).
- **Latencia y throughput**: solo el dato de velocidad de 27x tiempo real en 1 hilo de Ryzen 7 7730U (1 MB v0.2); velocidad en navegador no medida.
- **Tamaño en memoria**: archivo ONNX de 985 KB; los pesos 4 y 8 bits se desempaquetan al cargar, por lo que la huella en memoria es mayor que la del archivo, aunque no se publica la cifra exacta.

## Comparativa con modelos similares

Comparación con las variantes del mismo autor publicadas en la model card (no se dispone de otros modelos comparables en la información proporcionada):

| Modelo | Parametros | Contexto/entrada | Rendimiento (UTMOS22) | Error de caracteres (media) | Velocidad (1 hilo) | Licencia | Tamano |
|---|---|---|---|---|---|---|---|
| kuih-tts-yazir-rojak-1mb-v0.2 | ~1,09 M | input_ids [1,T] | 2,52 | 7,1 % | 27x tiempo real | Apache-2.0 | 985 KB |
| kuih-tts-yazir-rojak-1mb-fast-0.2 | ~1 M (no detallado) | input_ids [1,T] | 2,52 | 6,4 % | 68x tiempo real | Apache-2.0 (según modelo de la misma familia) | 992 KB |
| kuih-tts-yazir-rojak-9mb-v0.1 | ~9 M (no detallado) | input_ids [1,T] | 2,96 | 7,5 % | 20x tiempo real | Apache-2.0 (según modelo de la misma familia) | 9,3 MB |
| kuih-tts-yazir-rojak-1mb-v0.1 | ~1 M (no detallado) | input_ids [1,T] | 2,15 | 11,8 % | no medido | Apache-2.0 (según modelo de la misma familia) | 986 KB |

Observaciones de la comparativa: frente a la variante 1 MB Fast 0.2, este modelo es 2,5x más lento (27x frente a 68x tiempo real) y tiene mayor error de caracteres (7,1 % frente a 6,4 %) con la misma naturalidad UTMOS22 (2,52). Frente al modelo de 9,3 MB, pierde 0,44 puntos de UTMOS22 y gana 0,4 puntos porcentuales de precisión en reconocimiento (7,5 % frente a 7,1 %). En mandarín, el modelo de 9 MB mantiene el mejor error de caracteres (14,9 % frente a 16,2 %).

## Limitaciones y advertencias

- La calidad acústica es inferior a la del modelo de 9,3 MB: el autor indica que las palabras son igual de claras, pero el sonido es menos limpio; recomienda el modelo de 9 MB para la mejor calidad.
- No soporta tamil.
- Algunas expresiones coloquiales (slang) pueden sintetizarse de forma incorrecta.
- La naturalidad medida (UTMOS22 de 2,52 sobre 5) es modesta; UTMOS no evalúa acento ni tonos.
- La velocidad en navegador no ha sido medida, por lo que no hay datos de rendimiento para despliegues web en cliente.
- No se detalla ni la arquitectura interna exacta ni la composición del dataset de entrenamiento, lo que dificulta auditar sesgos o cobertura lingüística más allá de los idiomas declarados.
- Licencia Apache-2.0 permite uso comercial y no comercial, salvo donde una licencia upstream se declare en el frontmatter de la model card; los términos completos y créditos están en el repositorio GitHub suarify/kuih-tts (`LICENSE` y `NOTICE`).
- El modelo y sus salidas se ofrecen "AS IS", sin garantía de ningún tipo, expresa o implícita, y Suarify no asume responsabilidad por el uso.
- No es un modelo de propósito general: no ofrece tool calling, agentes, visión ni razonamiento; debe usarse solo como motor TTS.
- El modelo fue creado y actualizado el 30 de diciembre de 2026, por lo que tiene muy poca tracción o validación comunitaria (0 descargas y 1 like en el momento de la ficha).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-v0.2
- Variante rápida 1 MB Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-fast-0.2
- Variante de mayor calidad 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-9mb-v0.1
- Modelo base de la voz (Yogesh 1 MB): https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-v0.2/resolve/main/samples/01.wav (y 02.wav a 10.wav en la misma ruta)
- Otros enlaces (papers, blogs, demos adicionales): no disponible
