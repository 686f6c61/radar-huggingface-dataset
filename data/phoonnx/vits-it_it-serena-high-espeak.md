# Phoonnx/vits-it_it-serena-high-espeak

## Resumen

vits-it_it-serena-high-espeak es una voz de síntesis de voz (text-to-speech) en italiano, convertida al formato ONNX para su uso con la librería phoonnx. El modelo original es una voz Piper entrenada por bacca87 y publicada en el repositorio rhasspy/piper-voices, dentro de la ruta it/it_IT/serena/high. La conversión y publicación corre a cargo de TigreGotico Lda (bajo el identificador Phoonnx), que mantiene el mismo licenciamiento CC BY 4.0 del original.

Se trata de un modelo VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) de un único hablante, con una frecuencia de muestreo de 22050 Hz y una entrada de texto basada en fonemas espeak-ng en alfabeto IPA. No es un modelo de lenguaje generativo ni un sistema multimodal: es un sintetizador acústico ligero, pensado para integrarse en asistentes de voz, sistemas de lectura en voz alta o pipelines de audio en italiano.

Su relevancia radica en el tamaño reducido (114,2 MB en fp32 y 38,1 MB en int8), su bajo coste computacional (RTF de 0,239 en fp32 sobre CPU) y su integración con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx. Es una pieza útil para despliegues de TTS en producción con recursos limitados, no para investigación en modelado del lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no acepta contexto de texto largo) |
| Tipos de cuantizacion | fp32 e int8 (QInt8, quantize_dynamic de onnxruntime) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (grafos fp32 e int8) |
| Frecuencia de muestreo | 22050 Hz |
| Hablantes | 1 |
| Entrada de texto | fonemas espeak-ng, alfabeto IPA |
| Puntuacion soportada | coma, punto, exclamacion, interrogacion, dos puntos, punto y coma |
| Tamano del repo | 0,2 GB |
| Tamano del grafo | 114,2 MB (fp32) / 38,1 MB (int8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un esquema end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado conjuntamente. Piper es la implementación práctica de VITS orientada a síntesis rápida en CPU, y esta voz concreta es una conversión de los pesos originales de Piper al formato ONNX, sin modificar los pesos (la conversión no altera los parámetros; las copias int8 sí los cuantizan).

Los datos de entrenamiento no están registrados en la model card original. La tarjeta upstream menciona el dataset committa/serena-synthetic-it-27h, con licencia CC-BY-4.0, y describe el entrenamiento como "trained from scratch". No se documentan número de tokens, composición exacta del corpus, ni si hubo ajuste por RLHF o DPO (no aplica en un modelo TTS). El fonemizador empleado es espeak-ng con la voz italiana; la model card advierte que el port espyak puede diferir en algunos fonemas y producir errores de pronunciación.

La innovación técnica destacable es la cuantización dinámica a int8 realizada con onnxruntime 1.32.0, que reduce el grafo de 114,2 MB a 38,1 MB y mantiene la calidad (WER de 0,000 en la verificación con ASR nemo-parakeet-tdt-0.6b-v3 int8 sobre FLORES-200 devtest, 3 frases). El RTF medido es de 0,239 en fp32 y 0,749 en int8 sobre un Intel Core i9-11900H a 2,50 GHz con 4 hilos.

## Capacidades

- Síntesis de voz en italiano (it-IT) a partir de texto, con salida WAV a 22050 Hz.
- Fonemización mediante espeak-ng en alfabeto IPA, con soporte de puntuación de cláusula (, . ! ? : ;).
- Un único hablante (voz Serena), sin capacidad de cambio de hablante ni de estilo.
- Ejecución en CPU sin GPU, con grafos ONNX optimizados para inferencia ligera.
- Integración con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx y configuración en mycroft.conf.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.
- No es multilingüe: solo italiano.

## Casos de uso

- Asistentes de voz en italiano: el modelo sintetiza respuestas de un asistente doméstico o de escritorio con latencia baja (RTF 0,239 en fp32), adecuado para interacción conversacional en tiempo real sobre CPU.
- Lectura en voz alta de contenidos: artículos, noticias o documentación en italiano pueden convertirse a audio por lotes; el tamaño reducido (38,1 MB en int8) permite empaquetar la voz dentro de aplicaciones de escritorio o móviles.
- Integración en OVOS/Mycroft: al instalar ovos-tts-plugin-phoonnx y seleccionar la voz piper/it_IT-serena-high en mycroft.conf, el asistente obtiene una voz italiana sin depender de servicios en la nube.
- Accesibilidad: generación de audio para personas con discapacidad visual o dificultades de lectura, con un coste de infraestructura mínimo y sin conexión a internet.
- Sistemas de anuncios y avisos automatizados: megafonía, transporte público o domótica pueden sintetizar mensajes cortos en italiano con un grafo int8 de 38 MB embebido en dispositivos de bajos recursos.
- Pruebas y prototipado de pipelines TTS: sirve como voz de referencia para validar integraciones de phoonnx, comparar calidades fp32 frente a int8 o medir RTF en distintos hardware antes de escalar a otras voces Piper.
- Generación de audiolibros o pódcasts sintéticos: la puntuación de cláusula entrenada permite pausas naturales en textos largos, aunque la ausencia de control de prosodia limita la expresividad.

## Benchmarks y rendimiento

La model card incluye una verificación de calidad (QA) con ASR nemo-parakeet-tdt-0.6b-v3 int8 sobre 3 frases de FLORES-200 devtest:

| Metrica | fp32 | int8 |
|---|---|---|
| Resultado QA | pass | pass |
| WER | 0,000 | 0,000 |
| Caracteres por segundo | 18,6 a 19,4 | no disponible |
| Longitud int8 / fp32 | no aplica | 0,96 a 0,99 |
| Tamano del grafo | 114,2 MB | 38,1 MB |
| Peak RSS | 320,8 MB | 267,6 MB |
| RTF (mediana de 3, 4 hilos) | 0,239 | 0,749 |

Medido en un Intel Core i9-11900H a 2,50 GHz. El RTF es el tiempo de síntesis dividido entre la duración del audio. No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente. En GPU se podría ejecutar con ONNX Runtime con proveedor CUDA, pero no hay datos publicados.
- Cabe en cualquier consumer GPU y en prácticamente cualquier CPU: el grafo int8 ocupa 38,1 MB y el pico de RSS medido es de 267,6 MB (int8) y 320,8 MB (fp32).
- Opciones de despliegue: phoonnx (pip install --pre phoonnx) con espeak-ng instalado, o el port espyak mediante pip install --pre "phoonnx[espeak]"; integración con OVOS a través de ovos-tts-plugin-phoonnx. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: RTF de 0,239 en fp32 y 0,749 en int8 sobre Intel Core i9-11900H con 4 hilos; es decir, en fp32 el modelo sintetiza audio unas cuatro veces más rápido que su duración en ese hardware.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| vits-it_it-serena-high-espeak (este) | VITS (Piper) + ONNX | it-IT | 114,2 MB fp32 / 38,1 MB int8 | CC BY 4.0 | Conversion ONNX para phoonnx, QA con WER 0,000 |
| rhasspy/piper-voices it_IT-serena-high (upstream) | VITS (Piper) | it-IT | no disponible en la informacion | CC BY 4.0 | Modelo original de bacca87; misma voz, formato Piper nativo |
| Otras voces Piper en italiano (it_IT) | VITS (Piper) | it-IT | variable | variable segun voz | Disponibles en rhasspy/piper-voices; no se dispone de datos comparativos de rendimiento |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente TTS: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier expectativa de modelo de lenguaje es incorrecta.
- Un solo hablante y un solo idioma (italiano). No admite cambio de voz, estilo ni emoción.
- La calidad depende del fonemizador: con espeak-ng los fonemas son los esperados; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Los datos de entrenamiento no están registrados upstream; no se puede auditar la composición del corpus ni detectar sesgos demográficos o dialectales con la información disponible.
- Riesgo de alucinación acústica: como todo TTS, puede producir pronunciaciones incorrectas en palabras fuera del dominio, siglas, números o nombres propios no vistos en entrenamiento.
- La licencia CC BY 4.0 permite uso comercial con atribución; es obligatorio acreditar a bacca87 como autor de la voz original y a TigreGotico Lda por la conversión.
- El QA se realizó con solo 3 frases de FLORES-200 devtest; es una muestra muy reducida y no garantiza calidad uniforme en textos largos o dominios especializados.
- El RTF en int8 (0,749) es peor que en fp32 (0,239) en el hardware medido; la cuantización reduce tamaño y memoria, pero no necesariamente acelera la síntesis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-it_it-serena-high-espeak
- Modelo upstream (Piper): https://huggingface.co/rhasspy/piper-voices/tree/e9c8a39444359388adaa94255becb37a5a2b8e51/it/it_IT/serena/high
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- TigreGotico: https://tigregotico.pt
- Dataset de entrenamiento mencionado upstream: https://huggingface.co/datasets/committa/serena-synthetic-it-27h
