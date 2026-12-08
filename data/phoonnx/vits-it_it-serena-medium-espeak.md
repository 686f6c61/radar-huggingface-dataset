# Phoonnx/vits-it_it-serena-medium-espeak

## Resumen

vits-it_it-serena-medium-espeak es una voz de síntesis de voz (text-to-speech) en italiano estándar (it-IT) basada en la arquitectura VITS y empaquetada en formato ONNX para su uso con la librería phoonnx. No es un modelo entrenado desde cero por el autor de este repositorio: se trata de una conversión del checkpoint original `it_IT/serena/medium` del proyecto Piper, publicado por bacca87 dentro del repositorio `rhasspy/piper-voices`. TigreGotico Lda (bajo el usuario Phoonnx) ha realizado la conversión a ONNX y ha generado copias cuantizadas en int8, manteniendo la licencia CC BY 4.0 del original.

El modelo resuelve un problema muy concreto: ofrecer una voz italiana de calidad media, ligera y ejecutable en CPU, integrable en asistentes de voz y sistemas embebidos mediante phoonnx y el ecosistema OVOS/Mycroft. Con un grafo de 63,5 MB en fp32 y 19,3 MB en int8, y un pico de memoria residente por debajo de 300 MB, está pensado para despliegues de bajos recursos más que para generación de audio de alta fidelidad.

La relevancia actual es limitada pero específica: cubre el hueco de voces italianas Piper convertidas a ONNX con validación de calidad (WER 0.000 sobre FLORES-200 devtest con nemo-parakeet) y cuantización int8 verificada, algo que no todos los forks de Piper ofrecen. La entrada de texto es en fonemas espeak (alfabeto IPA), por lo que requiere espeak-ng o el port espyak para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | fp32 (original) e int8 (quantize_dynamic, QInt8) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`.onnx` y `_int8.onnx`) |
| Frecuencia de muestreo | 22050 Hz |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Fonemizador | espeak-ng, voz `it` |
| Locutores | 1 (monohablante, voz "serena") |
| Puntuacion soportada | `, . ! ? : ;` (cláusulas) |
| Tamano del repo | 0,1 GB |
| Tamano del grafo | 63,5 MB (fp32) / 19,3 MB (int8) |
| Pico de RSS | 277,8 MB (fp32) / 245,5 MB (int8) |
| RTF (mediana de 3, 4 hilos) | 0,041 (fp32) / 0,104 (int8) |

## Arquitectura y entrenamiento

VITS es un modelo generativo de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normales y un discriminador adversarial, con alineamiento monotónico aprendido (MAS). Piper reutiliza esta arquitectura con un front-end fonémico basado en espeak-ng, lo que hace que la entrada sea una secuencia de fonemas IPA en lugar de texto crudo. El modelo es monohablante y produce audio a 22050 Hz.

El entrenamiento original lo realizó bacca87 partiendo del dataset `committa/serena-synthetic-it-27h` (27 horas de habla sintética en italiano, licencia CC BY 4.0), según indica la model card upstream con la anotación "trained from scratch". No se documentan en la información disponible el número de tokens, la composición exacta del corpus, ni si hubo etapas de RLHF o ajuste fino adicional. La conversión a ONNX realizada por Phoonnx no modifica los pesos; las copias int8 se generaron con `onnxruntime.quantization.quantize_dynamic` (onnxruntime 1.32.0) y pesos QInt8, y pasan una puerta de calidad que exige audio finito y no silencioso, duración entre 0,8 y 1,25 veces la de fp32, y WER como máximo el de fp32 más 0,05.

## Capacidades

- Síntesis de voz en italiano (it-IT) a partir de fonemas espeak en alfabeto IPA.
- Generación de audio WAV a 22050 Hz, monohablante, con voz femenina identificada como "serena".
- Respeto de puntuación de cláusula (`, . ! ? : ;`) en la síntesis con phoonnx 1.96.1a1 y posteriores.
- Ejecución en CPU sin GPU, con RTF inferior a 0,11 incluso en cuantización int8.
- Integración con el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.
- No es multilingüe: solo italiano.

## Casos de uso

- Asistentes de voz locales en italiano: integrar la voz en OVOS/Mycroft mediante `ovos-tts-plugin-phoonnx` para que un asistente doméstico responda en italiano sin depender de la nube, gracias al bajo consumo (menos de 300 MB de RSS).
- Lectura de notificaciones y alertas en sistemas embebidos: el grafo int8 de 19,3 MB cabe en dispositivos con recursos limitados y permite sintetizar mensajes cortos en tiempo real (RTF 0,104 en CPU de 11ª generación Intel).
- Accesibilidad para personas con discapacidad visual: convertir texto de pantalla o documentos en audio italiano en aplicaciones de escritorio, usando la API `synthesize_wav` de phoonnx.
- Automatización de locuciones para contenidos educativos o corporativos en italiano: generar narraciones de diapositivas o guiones con una voz consistente y licencia CC BY 4.0 que permite uso comercial con atribución.
- Pruebas de regresión en pipelines de TTS: usar la voz como referencia en tests automatizados de calidad (el propio autor la valida con ASR y WER 0.000 sobre FLORES-200), sirviendo de baseline para comparar otras voces Piper.
- Prototipado de interfaces conversacionales en italiano: validar flujos de diálogo multi-turno con síntesis local antes de invertir en voces comerciales o modelos neuronales más pesados.
- Generación de audiolibros o pódcast de bajo coste: aunque la calidad es "medium", el RTF y el tamaño permiten procesar grandes volúmenes de texto en CPU sin infraestructura GPU.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las pruebas de calidad (QA) del propio autor, realizadas con ASR `nemo-parakeet-tdt-0.6b-v3` int8 sobre 3 frases de FLORES-200 devtest:

| Metrica | fp32 | int8 |
|---|---|---|
| Resultado QA | pass | pass |
| WER | 0.000 | 0.000 |
| Caracteres por segundo | 18,5 a 20,3 | no disponible |
| Longitud int8 / fp32 | no aplica | 0,93 a 1,01 |
| Tamano del grafo | 63,5 MB | 19,3 MB |
| Pico de RSS | 277,8 MB | 245,5 MB |
| RTF (mediana de 3, 4 hilos) | 0,041 | 0,104 |

Medido en un Intel Core i9-11900H a 2,50 GHz. El RTF es tiempo de síntesis dividido entre duración del audio. No se han publicado resultados de benchmarks comparativos con otros modelos TTS (MOS, CMOS, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU con ONNX Runtime.
- RAM: pico de RSS de 277,8 MB en fp32 y 245,5 MB en int8.
- GPU recomendadas: no aplica; no se documenta soporte GPU en la información disponible.
- Cabe en cualquier equipo de consumo: el grafo int8 de 19,3 MB y el fp32 de 63,5 MB son triviales para cualquier portátil o Raspberry Pi moderna.
- Opciones de despliegue: phoonnx (recomendado, con `pip install --pre phoonnx`), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, y ONNX Runtime directamente para integraciones a medida.
- Dependencia obligatoria: espeak-ng instalado en el sistema (`apt install espeak-ng`) o el port espyak (`pip install --pre "phoonnx[espeak]"`), con la advertencia de que algunos fonemas de espyak difieren y pueden producir palabras mal pronunciadas.
- Latencia y throughput: RTF 0,041 en fp32 y 0,104 en int8 con 4 hilos en i9-11900H; es decir, el modelo sintetiza audio entre 10 y 24 veces más rápido que tiempo real en ese hardware.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto/entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| vits-it_it-serena-medium-espeak (este) | VITS (Piper) | it-IT | fonemas espeak IPA | CC BY 4.0 | ONNX fp32/int8 | Conversion validada con WER 0.000, int8 disponible |
| rhasspy/piper-voices it_IT/serena/medium | VITS (Piper) | it-IT | fonemas espeak IPA | CC BY 4.0 | Checkpoint Piper (no ONNX en ese repo) | Modelo upstream; requiere Piper para inferencia |
| Otras voces Piper italianas (p. ej. it_IT/riccardo) | VITS (Piper) | it-IT | fonemas espeak IPA | CC BY 4.0 (segun voz) | Piper / ONNX segun conversion | Calidad y hablante distintos; no se dispone de datos comparativos en la informacion |
| Modelos TTS neuronales grandes (p. ej. XTTS, Bark) | Transformer/AR | multilingue | texto crudo | varía (a menudo no comercial) | PyTorch/safetensors | Mayor calidad potencial pero mucho mas pesados; no disponible comparativa directa en la informacion |

No se dispone de comparativas cuantitativas (MOS, WER cruzado) entre esta voz y alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente TTS: no realiza ninguna otra tarea (no hay razonamiento, código, visión ni tool calling).
- Solo italiano (it-IT); no soporta otros idiomas ni cambio de hablante.
- La entrada debe ser fonemas espeak en IPA; no acepta texto crudo sin fonemizador. Sin espeak-ng instalado, espyak puede pronunciar mal algunas palabras.
- Calidad "medium": adecuada para asistentes y notificaciones, pero no para doblaje profesional o audiolibros de alta fidelidad.
- Dataset de entrenamiento sintético (27 h, `committa/serena-synthetic-it-27h`), lo que puede introducir artefactos o sesgos propios del generador original; no se documentan sesgos específicos.
- Riesgo de alucinación acústica: como todo TTS, puede producir pronunciaciones incorrectas en nombres propios, siglas o extranjerismos no cubiertos por el fonemizador.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribución a bacca87 (autor original) y a TigreGotico Lda por la conversión; hay que incluir el crédito en el producto.
- La validación de calidad se basa en solo 3 frases de FLORES-200 devtest; es una muestra muy pequeña y no garantiza comportamiento uniforme en dominios especializados.
- El repositorio tiene muy pocas descargas (41) y ningún "like", por lo que la comunidad de validación es prácticamente inexistente; conviene probar exhaustivamente antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-it_it-serena-medium-espeak
- Modelo upstream (Piper, bacca87): https://huggingface.co/rhasspy/piper-voices/tree/e9c8a39444359388adaa94255becb37a5a2b8e51/it/it_IT/serena/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- TigreGotico: https://tigregotico.pt
- Dataset de entrenamiento: https://huggingface.co/datasets/committa/serena-synthetic-it-27h
