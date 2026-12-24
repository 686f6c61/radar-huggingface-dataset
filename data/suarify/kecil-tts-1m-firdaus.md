# Suarify/kecil-tts-1m-firdaus

## Resumen

Kecil TTS 1M Firdaus (v2) es un modelo de síntesis de voz (text-to-speech) en malayo de Malasia, desarrollado por Suarify, que genera una voz masculina sintética denominada Firdaus. Su propuesta principal es el minimalismo: el archivo cuantizado `onnx/model_quantized.onnx` ocupa 991.929 bytes (menos de 1 MB), lo que lo convierte en un modelo extremadamente ligero apto para ejecución local y en navegador mediante transformers.js y ONNX Runtime.

El modelo no recibe texto directamente, sino identificadores de fonemas (`input_ids` int64) junto con un valor de velocidad (`speed` float32), y produce una onda de audio mono a 24 kHz en float32. La conversión de texto a fonemas corre a cargo de un frontend compartido (Kecil) que queda fuera del presupuesto de parámetros del modelo. La versión v2 integra en el propio grafo la temporización, el tono y un ajuste de énfasis consonántico C=1.6, además de sustituir cuatro bloques acústicos por una red convolucional INT8 compacta.

Es relevante porque demuestra que un TTS con inteligibilidad razonable para una lengua de recursos medios como el malayo puede caber en menos de 1 MB y ejecutarse offline, lo cual abre la puerta a despliegues en dispositivos con recursos muy limitados, aplicaciones web sin servidor y escenarios sin conectividad. El modelo se publica bajo CC BY 4.0 y su versión anterior se conserva para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional compacta cuantizada a INT8 (sustituye cuatro bloques acusticos de la version anterior); frontend de fonemas externo y compartido |
| Parametros totales | no disponible (el autor indica que el presupuesto del modelo excluye el frontend compartido y el runtime; el archivo pesa 991.929 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada variable en tokens de fonemas; se recomienda un cero al inicio y otro al final) |
| Tipos de cuantizacion | INT8 (archivo `onnx/model_quantized.onnx`) |
| Idiomas soportados | malayo de Malasia (`ms`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX cuantizado (`onnx/model_quantized.onnx`); consumible via transformers.js y via el loader Python `kecil_tts` |

## Arquitectura y entrenamiento

La version v2 reemplaza cuatro bloques acusticos de la generacion anterior por una red convolucional compacta cuantizada a INT8. Sobre el grafo se incorporan de forma fija la temporizacion, el tono y el ajuste de enfasis consonántico en C=1.6, de modo que en inferencia solo se necesitan los identificadores de fonemas y un valor de velocidad. La salida es una onda mono a 24 kHz en float32.

No se han publicado en la informacion disponible datos sobre el corpus de entrenamiento (numero de tokens o de horas de audio), la composicion del dataset, el procedimiento de alineamiento fonetico ni si se emplearon tecnicas de ajuste como RLHF o DPO. El modelo base declarado es `Suarify/kecil-tts-firdaus-v0.1`, y el autor conserva la revision anterior (`8a0c61f081b3ea20fadbc90ab8d80f0201cf0c7d`) para reproducibilidad. El frontend que convierte texto en fonemas (Kecil, con estres desactivado, `r` preservada, diptongos con glide y `a` final) es compartido y no forma parte del presupuesto de parametros del modelo.

## Capacidades

- Sintesis de voz (text-to-speech) en malayo de Malasia con voz masculina sintetica ("Firdaus").
- Entrada por identificadores de fonemas (`input_ids` int64, forma `[1, tokens]`) con un cero en cada extremo, mas un control escalar de velocidad (`speed` float32, forma `[1]`).
- Salida de audio mono a 24 kHz en float32, lista para escribir a WAV mediante `soundfile`.
- Ejecucion offline una vez descargado el modelo.
- Consumo desde navegador y Node mediante transformers.js y el paquete npm `@suarify/kecil-tts-1m`.
- Consumo desde Python mediante el loader `kecil_tts` (`KecilTTS.from_pretrained`).
- No dispone de soporte de tool calling, agentes, vision, audio de entrada, razonamiento multi-paso ni modo de pensamiento: es un modelo puramente acustico de sintesis.

## Casos de uso

- Avisos y locuciones en aplicaciones web offline: el paquete npm `@suarify/kecil-tts-1m` expone una funcion `speak` que devuelve un WAV; con menos de 1 MB de pesos, el modelo se puede precargar en el cliente y generar avisos en malayo sin llamadas a un servidor TTS.
- Atencion telefonica automatizada en malayo: los ejemplos de la model card incluyen saludos y avisos de llamada grabada ("Selamat pagi, boleh saya bantu encik hari ini?" o "Untuk keselamatan, panggilan ini mungkin dirakam"), lo que encaja con mensajes de bienvenida y avisos legales en IVR.
- Notificaciones de reparto y logistica: frases como "Rider kami tak jumpa rumah puan" muestran el caso de avisos breves para conductores o clientes en aplicaciones de mensajeria.
- Sistemas empotrados y dispositivos IoT: al ocupar menos de 1 MB y ejecutarse sobre ONNX Runtime, es viable en microcontroladores con capacidad de inferencia ONNX o en dispositivos de bajo consumo para avisos hablados en malayo.
- Accesibilidad y lectura de pantalla en malayo: lectura en voz alta de textos cortos de interfaz en navegador para usuarios con discapacidad visual, ejecutandose en el propio cliente.
- Herramientas educativas y de idiomas: generacion de muestras de pronunciacion en malayo de Malasia para ejercicios de escucha, con control de velocidad ajustable.
- Pruebas y desarrollo de pipelines TTS: al ser un modelo de menos de 1 MB, sirve como referencia ligera para validar frontends de fonemas y pipelines de audio antes de pasar a voces de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas como MOS, WER sobre transcripcion inversa, latencia ni throughput; unicamente ofrece tres muestras de audio generadas (`samples/sample1.wav`, `samples/sample2.wav` y `samples/sample3.wav`) para evaluacion auditiva.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; dado que el archivo ONNX cuantizado pesa 991.929 bytes, el peso en memoria es del orden de 1 MB, mas el overhead de ONNX Runtime y del frontend de fonemas.
- GPU recomendadas: no se especifican; por tamano, el modelo no requiere GPU dedicada.
- Cabe en GPU de consumo, en CPU y en navegador: el caso de uso principal es transformers.js sobre ONNX Runtime, con ejecucion offline en cliente.
- Opciones de despliegue: transformers.js (via npm `@suarify/kecil-tts-1m`), ONNX Runtime, loader Python `kecil_tts` y demos en GitHub Pages y Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (mismo tamano o misma tarea en malayo) con los que contrastar parametros, contexto, rendimiento y disponibilidad. La unica referencia interna es la version anterior del propio modelo, `Suarify/kecil-tts-firdaus-v0.1`, conservada en la revision `8a0c61f081b3ea20fadbc90ab8d80f0201cf0c7d`, y el repositorio de voces originales de 8 MB `suarify/kecil-tts-js`.

## Limitaciones y advertencias

- Es una voz sintetica: el autor exige declarar de forma explicita que la voz es generada cuando se utilice.
- Solo cubre malayo de Malasia (`ms`); no hay soporte declarado de otros idiomas ni de mezcla de idiomas.
- El autor advierte de que hay que revisar de oido nombres propios, palabras en ingles y cantidades, lo que indica riesgo de errores en esos casos.
- La entrada no es texto sino identificadores de fonemas con un cero en cada extremo; un uso incorrecto del frontend o de los delimitadores degrada la salida.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribucion; hay que consultar `NOTICE` y `LICENSE` en el repositorio para los terminos exactos y la forma de acreditar.
- El presupuesto del modelo excluye el frontend compartido y el runtime, por lo que el consumo total real del sistema es superior al megabyte del archivo ONNX.
- El repositorio declara un tamano de 0.0 GB y el modelo tiene un historial muy corto (creado el 2026-12-18, actualizado el 2026-12-22, 86 descargas y 0 likes), por lo que no hay evidencia publica de validacion en produccion.
- No se han publicado metricas objetivas de calidad ni evaluaciones de sesgo; al ser una voz sintetica unica y masculina, no hay variedad de voces ni de acentos documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-firdaus
- Revision anterior: https://huggingface.co/Suarify/kecil-tts-1m-firdaus/tree/8a0c61f081b3ea20fadbc90ab8d80f0201cf0c7d
- Modelo base: https://huggingface.co/Suarify/kecil-tts-firdaus-v0.1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Suarify/kecil-tts-1mb
- Repositorio GitHub: https://github.com/suarify/kecil-tts-1m-js
- Paquete npm: https://www.npmjs.com/package/@suarify/kecil-tts-1m
- Demo en GitHub Pages: https://suarify.github.io/kecil-tts-1m-js/
- Voces originales de 8 MB: https://github.com/suarify/kecil-tts-js
