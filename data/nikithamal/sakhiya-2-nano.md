# NikitHamal/sakhiya-2-nano

## Resumen
Sakhiya 2 Nano es un modelo de síntesis de voz (text-to-speech) para nepalí, desarrollado por Nikit Hamal, con una arquitectura ultraligera de codificador-decodificador neuronal acoplado a un sintetizador acústico source-filter denominado LayaSF. Con 178 000 parámetros, se distribuye en versiones ONNX INT8 de 237 KB y GGUF Q8_0 de 211 KB, lo que lo convierte en uno de los modelos TTS más compactos disponibles para un idioma con escaso soporte comercial.

El modelo resuelve el problema de generar voz en nepalí en entornos con recursos muy limitados: redes lentas, navegadores web, dispositivos embebidos y CPU sin GPU. Genera audio a 24 kHz mono y un factor de tiempo real de 0,100x en CPU con ONNX, es decir, aproximadamente diez veces más rápido que el tiempo real. Su relevancia actual radica en la combinación de tamaño mínimo, licencia de vista previa gratuita para uso no comercial y disponibilidad de SDK para navegador.

La ficha se redacta a partir de la model card y los metadatos del Hub; no se dispone de información sobre datos de entrenamiento concretos ni de implementaciones de referencia en vLLM o llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador neuronal + sintetizador acústico source-filter (LayaSF) |
| Parámetros totales | 178 000 (180 854 según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 (ONNX) y Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (ne) |
| Licencia | Sakhiya Preview Model License v2.0 (uso no comercial) |
| Formato de pesos | ONNX (INT8) y GGUF (Q8_0) |
| Frecuencia de muestreo | 24 000 Hz, mono |
| Tamaño de pesos | 237 KB ONNX INT8 / 211 KB GGUF Q8_0 |

## Arquitectura y entrenamiento
El modelo combina un codificador neuronal de fonemas y prosodia (`laya_enc.int8.onnx`, 86 KB) con un decodificador de parámetros acústicos (`laya_dec.int8.onnx`, 151 KB), seguido de un sintetizador source-filter en DSP puro a partir de los parámetros definidos en `config.json`. El sintetizador de referencia, LayaSF, se implementa en JavaScript (`docs/laya_sf.js` del repositorio). Los archivos GGUF empaquetan el modelo cuantizado de forma nativa para despliegue en entornos mínimos.

No se han publicado en la información disponible detalles sobre el corpus de entrenamiento (horas de audio, número de hablantes), la composición del dataset, técnicas de regularización, ni si hubo ajuste por refuerzo o preferencias. Tampoco se documenta el proceso de cuantización ni la técnica de vocoder empleada más allá de la mención al sintetizador source-filter.

## Capacidades
- Síntesis de voz en nepalí a 24 kHz mono.
- Codificación de fonemas y prosodia por separado de la síntesis acústica, lo que permite control fino del habla.
- Inferencia en CPU con factor de tiempo real de 0,100x con ONNX, sin necesidad de GPU.
- Ejecución en navegador mediante el SDK oficial `sakhiya.js` (Web SDK).
- Despliegue en servidores propios con ONNX Runtime o en entornos embebidos con GGUF Q8_0.
- No soporta tool calling, agentes, visión ni razonamiento multi-turno: es estrictamente un modelo TTS.
- Puntuación de calidad disponible: WER cerrado de 10,22 % y CER de 2,44 % sobre un benchmark en nepalí de 32 prompts.

## Casos de uso
- **Accesibilidad web en nepalí**: integrar el SDK `sakhiya.js` en sitios y aplicaciones para leer en voz alta titulares, avisos o formularios, aprovechando el tamaño de 237 KB y su ejecución íntegra en navegador sin GPU.
- **Atención al cliente en dispositivos de bajo coste**: desplegar el modelo en terminales POS, quioscos o routers con CPU de gama baja para respuestas habladas en nepalí con latencia baja (RTF 0,100x).
- **Aplicaciones offline en zonas con conexión muy lenta**: el GGUF Q8_0 de 211 KB cabe en cualquier firmware y permite generar avisos locales en sistemas sin acceso a internet estable.
- **Lectura de textos administrativos**: conversión de boletines, alertas meteorológicas o comunicados oficiales a audio para difusión por megafonía o radio comunitaria.
- **Aplicaciones educativas para aprendizaje del nepalí**: síntesis de palabras y frases controlada por fonemas y prosodia, útil para ejercicios de pronunciación en escuelas con ordenadores modestos.
- **Integración en pipelines de generación de audio por lotes**: procesar cientos de textos en CPU en paralelo usando ONNX Runtime, con coste de memoria mínimo por instancia.
- **Prototipado de asistentes de voz en nepalí**: usar el modelo como capa TTS en proyecto de conversación (ASR + LLM) mientras se valida el producto, gracias a la licencia no comercial y al tamaño reducido.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| WER cerrado | 10,22 % | Benchmark nepalí de 32 prompts |
| CER | 2,44 % | Benchmark nepalí de 32 prompts |
| RTF en CPU (ONNX) | 0,100x | Inferencia en CPU, aproximadamente 10x tiempo real |
| Tamaño ONNX INT8 | 237 KB | Repositorio |
| Tamaño GGUF Q8_0 | 211 KB | Repositorio |

No se han publicado resultados de benchmarks adicionales (MOS, PESQ, comparativa con otros sistemas TTS) en la información disponible.

## Requisitos de hardware
- **VRAM**: no aplica; el modelo está pensado para CPU y no requiere GPU.
- **Memoria RAM**: inferior a 50 MB para el modelo y el runtime ONNX, además del búfer de audio del sintetizador.
- **GPU recomendadas**: no necesarias; funciona en cualquier CPU con ONNX Runtime (x86, ARM). Para ejecución con GGUF puede usarse llama.cpp en CPU.
- **Consumer GPU**: sí, cualquier dispositivo; incluso teléfonos y microcontroladores con navegador moderno lo ejecutan en cliente.
- **Opciones de despliegue**: ONNX Runtime (archivos `laya_enc.int8.onnx` y `laya_dec.int8.onnx`), GGUF Q8_0 para llama.cpp, y Web SDK `sakhiya.js` para navegador.
- **Latencia y throughput**: RTF de 0,100x en CPU con ONNX, es decir, síntesis aproximadamente diez veces más rápida que el tiempo real para los textos evaluados.

## Comparativa con modelos similares
No se han identificado modelos comparables en la información proporcionada: los sistemas TTS de nepalí disponibles públicamente son escasos y no se dispone de datos de benchmarks ni de tamaños de pesos comparables documentados en esta ficha. Se puede señalar únicamente que el tamaño (178K parámetros) es dos o tres órdenes de magnitud inferior a los modelos TTS habituales de cientos de millones de parámetros, lo que lo sitúa en una categoría propia orientada a despliegue extremo.

## Limitaciones y advertencias
- El modelo solo soporta nepalí; no genera voz en otros idiomas.
- La licencia Sakhiya Preview Model License v2.0 restringe el uso a fines no comerciales (personal, educativo e investigación) y exige atribución (`Voice by Sakhiya` y enlace al repositorio).
- Prohíbe redistribuir pesos modificados, entrenar otros modelos de habla con las salidas o los pesos, y cualquier uso de suplantación de voz.
- La calidad se evaluó sobre un benchmark reducido de 32 prompts; el rendimiento en dominios léxicos no cubiertos (nombres propios, unidades, siglas) es incierto.
- No hay documentación sobre sesgos de género, acento o edad del locutor de referencia.
- Como sistema TTS puede producir habla con artefactos o prononciación incorrecta en palabras fuera de vocabulario; el WER cerrado de 10,22 % indica que cerca de una décima parte de las palabras del test no se reconocen exactamente.
- No se incluyen datos sobre consumo de memoria del runtime, dependencias nativas ni requisitos de versiones concretas de ONNX Runtime.

## Enlaces
- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2-nano
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
