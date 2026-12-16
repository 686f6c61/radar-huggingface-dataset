# Suarify/kucing-tts-arif-0.2

## Resumen

Kucing TTS: Arif es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, identificado como la voz masculina grave de la serie Kucing TTS. Se distribuye como un único fichero ONNX cuantizado de 8,46 MB (8,07 MiB) con pesos int8 y constantes fp16, pensado para ejecutarse tanto en navegador (WebGPU o WASM) como en una sola hebra de CPU en Node.js y Python. El modelo cuenta con aproximadamente 7,9 millones de pesos (7.795.388 pesos int8 contados desde el fichero ONNX publicado) y genera audio float32 a 24 kHz.

La relevancia de este modelo radica en su huella mínima y su portabilidad: el repositorio completo ocupa unos 8,7 MB incluyendo el front-end G2P, la configuración y el código de inferencia. Según la model card, alcanza unas 24 veces el tiempo real en una hebra de CPU con ONNX Runtime y unas 4,4 veces en navegador sobre WASM. Es un modelo independiente de Suarify, no un producto oficial de Kitten TTS ni afiliado a sus autores.

La calidad no está verificada: no se ha medido CER, UTMOS ni prueba de escucha humana, y el propio autor recomienda escuchar antes de desplegar. La licencia es Apache 2.0 y el único idioma soportado es el malayo (código `ms`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador compacto source-filter (text-to-speech) |
| Parametros totales | Aproximadamente 7,9 M (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el texto largo se trocea en fragmentos) |
| Tipos de cuantizacion | int8 en pesos, constantes fp16, bases DFT generadas |
| Idiomas soportados | Malayo (`ms`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8.461.859 bytes) |

## Arquitectura y entrenamiento

El modelo es un decodificador compacto de tipo source-filter entrenado sobre voz en malayo. El front-end de texto es un G2P basado en reglas del propio proyecto. La frecuencia fundamental (F0) se escala por 0,5 para situarla en el rango masculino natural, lo que da lugar a la voz grave característica de Arif. No se documenta en la model card la voz profesora o voz objetivo utilizada para este hablante.

Los pesos están cuantizados a int8 (7.795.388 pesos) con constantes en fp16 y bases DFT generadas, lo que permite un fichero ONNX de 8,46 MB. La versión 0.2 introduce un grafo seguro para WebGPU: sin operaciones float64 y con límites de slice int64 acotados. Los pesos no cambian respecto a la versión 0.1. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en malayo a partir de texto, con salida de audio float32 a 24 kHz.
- Voz masculina grave (F0 escalada por 0,5).
- Ejecución en navegador mediante WebGPU o WASM.
- Ejecución en Node.js y Python sobre una sola hebra de CPU con ONNX Runtime.
- Inferencia a través del paquete `kucing` en Python (`Kucing.from_pretrained`) y del paquete `@suarify/kucing-tts` en JavaScript (`speak`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No se documenta modo de pensamiento ni otras capacidades especiales.

## Casos de uso

- Lectura de avisos y mensajes en aplicaciones malayas: el modelo sintetiza frases cortas como "Selamat pagi, apa khabar?" en 24 kHz con una huella de 8,46 MB, adecuado para interfaces ligeras donde no cabe un TTS de mayor tamaño.
- Asistentes de voz en navegador: al ejecutarse sobre WebGPU o WASM, puede integrarse en aplicaciones web sin servidor de inferencia dedicado, con un rendimiento aproximado de 4,4 veces el tiempo real en WASM.
- Sistemas embebidos y edge computing: con unas 24 veces el tiempo real en una hebra de CPU, es viable en dispositivos con recursos limitados para locución de notificaciones o menús.
- Accesibilidad para contenido en malayo: conversión de texto a voz para lectores de pantalla o guías interactivas en malayo, aprovechando el G2P basado en reglas incluido en el repositorio.
- Prototipado rápido de voces: al ser un fichero ONNX único por voz y pesar 8,46 MB, permite iterar y comparar voces de la serie Kucing TTS sin infraestructura pesada.
- Generación de audio sintético en pipelines de datos: producción de muestras de voz en malayo para pruebas de sistemas de reconocimiento de voz o para contenido de demostración, declarando que la voz es sintética.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (CER, UTMOS ni prueba de escucha humana) en la información disponible. La model card indica explícitamente que no se ha medido CER para Arif y que la calidad debe considerarse no verificada.

| Metrica | Valor |
|---|---|
| CER | No medido |
| UTMOS | No medido |
| Prueba de escucha humana | No realizada |
| Velocidad en CPU (1 hebra, ONNX Runtime) | Aproximadamente 24x tiempo real (medido en Elena, no por voz) |
| Velocidad en navegador (WASM) | Aproximadamente 4,4x tiempo real (medido en Elena, no por voz) |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el fichero ONNX ocupa 8,46 MB, por lo que la memoria necesaria es mínima.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU (ONNX Runtime) y para navegador con WebGPU o WASM.
- Cabe en cualquier GPU de consumo y en CPU de un solo núcleo; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime en Python y Node.js, y ejecución en navegador con WebGPU o WASM mediante `@suarify/kucing-tts`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 24x tiempo real en una hebra de CPU y 4,4x en WASM en navegador, según mediciones del autor sobre la voz Elena.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card menciona que Kucing TTS es un modelo independiente de Suarify y no está afiliado a Kitten TTS, pero no ofrece cifras comparativas de parámetros, contexto, rendimiento ni licencia frente a alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kucing TTS: Arif | ~7,9 M | No disponible | CER/UTMOS no medidos; ~24x RT en CPU | Apache 2.0 | ONNX, 8,46 MB |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Calidad no verificada: no hay CER, UTMOS ni prueba de escucha humana publicados; el autor recomienda escuchar antes de desplegar.
- No es calidad de estudio: la model card lo declara explícitamente.
- Pronunciación de nombres propios, siglas y préstamos del inglés puede ser incorrecta debido al G2P basado en reglas.
- No hay puntuación publicada de code-switching (cambio de idioma).
- El texto largo se trocea en fragmentos, lo que puede alterar el ritmo de la locución.
- Solo soporta malayo (`ms`); no se documentan otros idiomas.
- Es voz sintética: debe indicarse al usuario cuando se utilice.
- La voz profesora o voz objetivo de este hablante no está documentada en la model card.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las atribuciones de créditos de modelo base y datos indicadas en el fichero `NOTICE`.
- No está afiliado ni respaldado por los autores de Kitten TTS.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-arif-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
