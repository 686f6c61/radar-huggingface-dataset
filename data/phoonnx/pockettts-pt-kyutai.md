# Phoonnx/pockettts-pt-kyutai

## Resumen

pockettts-pt-kyutai es un modelo de sintesis de voz (text-to-speech) en portugues, derivado del modelo original Pocket TTS de Kyutai y empaquetado por Phoonnx para su uso con la libreria ONNX phoonnx. El modelo resuelve la conversion de texto a audio en portugues con un enfoque ligero y eficiente, pensado para ejecutarse en CPU sin necesidad de GPU. La relevancia actual radica en su tamano reducido (439,5 MB en fp32 y 165,1 MB en int8) y su factor de tiempo real inferior a 1, lo que permite sintesis mas rapida que la reproduccion en hardware de consumo.

El modelo forma parte de la coleccion Pocket TTS de Phoonnx, que empaqueta los modelos de Kyutai en formato ONNX para su integracion en aplicaciones Python y en el ecosistema OVOS (Open Voice OS). Incluye 26 voces en portugues predefinidas, cada una con identidad y estilo propios. La arquitectura subyacente es Pocket TTS, un sistema de sintesis neuronal que combina un modelo de flujo (flow matching) con un decodificador y codificador Mimi, junto con un condicionador de texto.

La licencia CC-BY-4.0 permite uso comercial con atribucion. El modelo esta disenado para despliegue en entornos con recursos limitados, como asistentes de voz embebidos, aplicaciones de accesibilidad o sistemas de atencion automatizada en portugues, donde el coste computacional y la latencia son factores criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (flow matching con codificador/decodificador Mimi y condicionador de texto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, int8 |
| Idiomas soportados | portugues (pt) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (flow_lm_main.onnx, text_conditioner.onnx, flow_lm_flow.onnx, mimi_decoder.onnx, mimi_encoder.onnx; versiones int8 para todos salvo text_conditioner y mimi_encoder) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Pocket TTS de Kyutai, que combina un modelo de flujo (flow_lm_main y flow_lm_flow) con un condicionador de texto (text_conditioner) y un codificador/decodificador de audio Mimi (mimi_encoder y mimi_decoder). El texto de entrada se procesa como puntos de codigo Unicode mediante el fonemizador `UnicodeCodepointPhonemizer` de la libreria scriptconv, que normaliza y convierte el texto en la representacion de entrada del modelo. La sintesis se realiza en un unico paso de flujo, lo que contribuye a la baja latencia.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo original fue desarrollado por Kyutai y posteriormente convertido a ONNX por KevinAHM, y finalmente empaquetado por Phoonnx. La version int8 mantiene el condicionador de texto y el codificador Mimi en fp32 para preservar la calidad, mientras que el resto de componentes se cuantizan a int8. Segun la model card, la voz int8 supero la comprobacion contra la voz fp32 con una tasa de error de palabra (WER) de 0,236 en 5 frases de prueba, frente a 0,255 y 0,055 de dos ejecuciones fp32.

## Capacidades

- Sintesis de voz en portugues a partir de texto Unicode, con normalizacion y conversion mediante scriptconv.
- 26 voces predefinidas en portugues con identidades diferenciadas (alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell, vera).
- Ejecucion en CPU sin GPU, con factor de tiempo real de 0,314 en fp32 y 0,202 en int8 (medido en AMD Ryzen 5 7600 con 4 hilos).
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Soporte de cuantizacion int8 para reducir el uso de memoria (627 MiB de pico frente a 900 MiB en fp32).
- No se ha documentado soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento (thinking mode).

## Casos de uso

- Asistentes de voz embebidos en portugues: el modelo puede integrarse en dispositivos con recursos limitados (Raspberry Pi, routers, altavoces inteligentes) gracias a su bajo consumo de memoria (627 MiB en int8) y su ejecucion en CPU sin GPU.
- Atencion al cliente automatizada en portugues: sintesis de respuestas en sistemas IVR o chatbots telefonicos, donde la baja latencia (RTF de 0,202 en int8) permite respuestas casi en tiempo real.
- Accesibilidad para personas con discapacidad visual: lectura de texto en portugues en aplicaciones de escritorio o moviles, con multiples voces para adaptarse a preferencias del usuario.
- Integracion en OVOS (Open Voice OS): el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz en `mycroft.conf` y usar el modelo como motor TTS del asistente, con las 26 voces disponibles.
- Generacion de audiolibros o contenido narrado en portugues: la variedad de voces y la calidad de sintesis permiten producir narraciones con diferentes estilos y timbres.
- Prototipado rapido de aplicaciones TTS: la instalacion mediante `pip install --pre phoonnx` y la API de `TTSModelManager` facilitan la integracion en pipelines de Python sin dependencias pesadas.
- Sistemas de anuncios publicos o senalizacion automatizada: sintesis de mensajes en portugues para aeropuertos, estaciones o comercios, donde se requiere robustez y bajo coste computacional.

## Benchmarks y rendimiento

| Metrica | fp32 | int8 |
|---|---|---|
| Tamano de archivos | 439,5 MB | 165,1 MB |
| Memoria pico (RSS) | 900 MiB | 627 MiB |
| Factor de tiempo real (RTF) | 0,314 | 0,202 |
| WER en 5 frases de prueba | 0,255 / 0,055 (dos ejecuciones) | 0,236 |

Medido en AMD Ryzen 5 7600 con 4 hilos. El RTF es la mediana de 3 ejecuciones; un valor menor indica mayor velocidad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que se trata de un modelo TTS y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo se ejecuta en CPU. Memoria RAM pico de 900 MiB en fp32 y 627 MiB en int8.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. No se han documentado requisitos de GPU.
- Cabe en GPU de consumo: si, aunque no es necesario; el modelo esta optimizado para CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se ha documentado soporte para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: RTF de 0,314 en fp32 y 0,202 en int8 en AMD Ryzen 5 7600 con 4 hilos, lo que indica sintesis mas rapida que la reproduccion en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| pockettts-pt-kyutai (este) | no disponible | no disponible | pt | CC-BY-4.0 | ONNX | 26 voces, RTF 0,202 int8, 165 MB |
| kyutai/pocket-tts (portuguese) | no disponible | no disponible | pt | CC-BY-4.0 | no disponible | Modelo original upstream, sin empaquetar para ONNX |
| KevinAHM/pocket-tts-onnx (portuguese) | no disponible | no disponible | pt | no disponible | ONNX | Conversion ONNX intermedia, sin empaquetado phoonnx |

No se dispone de informacion sobre otros modelos TTS comparables en la misma categoria con datos de rendimiento verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta portugues; no se ha documentado soporte para otros idiomas.
- No se dispone de informacion sobre sesgos conocidos en el dataset de entrenamiento ni sobre el riesgo de alucinacion en la sintesis (aunque en TTS el riesgo se manifiesta como pronunciacion incorrecta o artefactos de audio).
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero requiere citar al autor original (Kyutai) y a los empaquetadores (Phoonnx, KevinAHM).
- La calidad de la sintesis puede variar segun la voz seleccionada y el texto de entrada; el WER de 0,236 en int8 indica que la cuantizacion introduce cierta degradacion frente a fp32 (0,055 en una de las ejecuciones).
- El modelo esta pensado para frases cortas o moderadas; no se ha documentado el comportamiento con textos muy largos ni la gestion de contextos extensos.
- La fecha de creacion (2026-11-14) y actualizacion (2026-11-25) son posteriores a la fecha actual, lo que puede indicar un error en los metadatos o una fecha futura planificada; se recomienda verificar la disponibilidad real.
- No se ha documentado soporte para tool calling, agentes ni razonamiento multi-paso, ya que es un modelo TTS y no un modelo de lenguaje.

## Enlaces

- [Hugging Face: Phoonnx/pockettts-pt-kyutai](https://huggingface.co/Phoonnx/pockettts-pt-kyutai)
- [Modelo original: kyutai/pocket-tts/languages/portuguese](https://huggingface.co/kyutai/pocket-tts/tree/main/languages/portuguese)
- [Conversion ONNX: KevinAHM/pocket-tts-onnx/onnx/portuguese](https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/portuguese)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Coleccion Pocket TTS de Phoonnx](https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91)
