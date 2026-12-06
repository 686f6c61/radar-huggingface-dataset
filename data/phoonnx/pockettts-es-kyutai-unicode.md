# Phoonnx/pockettts-es-kyutai-unicode

## Resumen

pockettts-es-kyutai-unicode es un modelo de sintesis de voz (text-to-speech) en castellano derivado de la familia Pocket TTS de Kyutai, empaquetado en formato ONNX por el usuario Phoonnx para su uso con la libreria phoonnx, una biblioteca de TTS basada en ONNX. El modelo toma como entrada los puntos de codigo Unicode del texto y genera audio, y esta disponible tanto en precision fp32 como en cuantizacion int8.

El paquete incluye cinco ficheros ONNX (flow_lm_main, text_conditioner, flow_lm_flow, mimi_decoder y mimi_encoder) que conforman el pipeline completo: codificador de texto, modelo de flujo autorregresivo, decodificador Mimi y codificador Mimi. El repositorio ocupa 0,8 GB e incluye 26 voces distintas para castellano (alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell y vera).

Su relevancia practica radica en que ofrece sintesis de voz en castellano con un factor de tiempo real de 0,202 en int8 (es decir, sintetiza cinco veces mas rapido que el tiempo real en CPU), con un pico de memoria de 629 MiB, lo que lo hace viable en hardware de consumo y en asistentes embebidos como OVOS/Mycroft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (pipeline ONNX con flow_lm_main, text_conditioner, flow_lm_flow, mimi_decoder, mimi_encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | es (castellano) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (ficheros .onnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai, empaquetada como un grafo ONNX dividido en cinco componentes: `text_conditioner.onnx` (codificacion del texto), `flow_lm_main.onnx` y `flow_lm_flow.onnx` (modelo de lenguaje de flujo que genera los tokens acusticos), `mimi_decoder.onnx` (sintesis de la forma de onda) y `mimi_encoder.onnx` (codificacion de audio, usada en el proceso de voz). El front-end de texto no usa fonemizacion linguistica, sino que convierte el texto a puntos de codigo Unicode mediante `UnicodeCodepointPhonemizer` de la libreria scriptconv.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF/DPO en la informacion proporcionada. La version int8 mantiene `text_conditioner.onnx` y `mimi_encoder.onnx` en fp32 para preservar la calidad, mientras que los otros tres componentes se cuantizan a int8. El autor indica que la voz int8 paso una comprobacion contra la voz fp32 con una tasa de error de palabra (WER) de 0,098 frente a 0,314 y 0,118 de dos ejecuciones fp32, segun un reconocedor de voz externo.

## Capacidades

- Sintesis de voz (text-to-speech) en castellano a partir de texto en puntos de codigo Unicode.
- 26 voces distintas disponibles en el paquete (alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell, vera).
- Generacion de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion como plugin de TTS en OVOS/Mycroft mediante `ovos-tts-plugin-phoonnx`.
- Ejecucion en CPU sin necesidad de GPU, con factor de tiempo real inferior a 1.
- Dos niveles de precision (fp32 e int8) para equilibrar calidad y consumo de memoria.
- No soporta tool calling, razonamiento, vision, audio de entrada ni agentes; es exclusivamente un modelo de sintesis de voz.

## Casos de uso

- Asistentes de voz embebidos en OVOS/Mycroft: el modelo se instala como plugin `ovos-tts-plugin-phoonnx` y se selecciona la voz en `mycroft.conf`, permitiendo respuestas habladas en castellano en dispositivos de bajos recursos gracias a sus 629 MiB de pico de memoria en int8.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o moviles: con un factor de tiempo real de 0,202 en int8 sobre CPU, se puede sintetizar texto corto en tiempo casi inmediato sin GPU.
- Generacion de audiolibros o podcasts automatizados: las 26 voces permiten asignar timbres distintos a narradores o personajes, y el procesamiento por lotes en CPU abarata la produccion.
- Accesibilidad para personas con discapacidad visual: integracion en lectores de pantalla o navegadores que conviertan texto seleccionado en audio en castellano en tiempo real.
- Sistemas de megafonia y anuncios automatizados en comercios o transporte: sintesis de mensajes dinamicos en castellano con bajo coste de infraestructura al ejecutarse en CPU.
- Prototipado rapido de interfaces conversacionales: al ser un paquete ONNX autocontenido de 165 MB en int8, se puede desplegar en contenedores ligeros o en el borde (edge) para pruebas de concepto de asistentes por voz.
- Dooblaje o previsualizacion de locuciones: generacion de borradores de audio en castellano antes de contratar una locucion profesional, con multiples voces para comparar tonos.

## Benchmarks y rendimiento

| Metrica | fp32 | int8 |
|---|---|---|
| Tamano de ficheros | 439,5 MB | 165,1 MB |
| Pico de memoria (proceso nuevo, una frase) | 902 MiB | 629 MiB |
| Factor de tiempo real (mediana de 3 ejecuciones) | 0,312 | 0,202 |
| WER de la voz (reconocedor externo, 5 frases) | 0,314 y 0,118 (dos ejecuciones) | 0,098 |

Mediciones realizadas en CPU AMD Ryzen 5 7600 con 4 hilos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de sintesis de voz; los datos anteriores son las unicas metricas disponibles.

## Requisitos de hardware

- VRAM: no aplica, el modelo esta disenado para ejecucion en CPU.
- Memoria RAM estimada: 902 MiB de pico en fp32 y 629 MiB en int8 para cargar la voz y sintetizar una frase.
- GPU recomendadas: no disponibles ni necesarias; el modelo no requiere GPU.
- Cabe en cualquier CPU de consumo moderna; las mediciones oficiales usan un AMD Ryzen 5 7600 con 4 hilos.
- Opciones de despliegue: libreria phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, y ejecucion directa de los ficheros ONNX con ONNX Runtime.
- Latencia y throughput: factor de tiempo real de 0,312 en fp32 y 0,202 en int8, es decir, entre 3,2 y 5 veces mas rapido que el tiempo real en la CPU de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Contexto | Notas |
|---|---|---|---|---|---|---|
| pockettts-es-kyutai-unicode | TTS Pocket TTS (Kyutai) | es | cc-by-4.0 | ONNX | no disponible | 26 voces, CPU, int8 disponible |
| Piper (voces es) | TTS neuronal VITS | multiples (incl. es) | MIT (segun voz) | ONNX | no disponible | Muy ligero, orientado a Raspberry Pi |
| Coqui TTS (XTTS v2) | TTS multilingue | 17 idiomas | CPML (no comercial) | PyTorch | no disponible | Clonacion de voz, requiere GPU para latencia baja |
| Kokoro TTS | TTS ligero | varios (incl. es) | Apache 2.0 | ONNX/PyTorch | no disponible | Muy popular en 2024-2025, calidad alta en pocos parametros |

No se dispone de datos comparativos de benchmarks entre estos modelos en la informacion proporcionada; la tabla recoge solo caracteristicas generales conocidas de cada familia.

## Limitaciones y advertencias

- Solo soporta castellano (`es`); no se ha entrenado ni validado para otros idiomas.
- El front-end usa puntos de codigo Unicode en lugar de fonemizacion linguistica, lo que puede afectar a la pronunciacion de numeros, siglas, abreviaturas o palabras extranjeras no normalizadas por scriptconv.
- No se dispone de informacion sobre sesgos de generacion (acento, genero, edad) ni sobre la composicion del dataset de entrenamiento.
- Riesgo de artefactos acusticos o pronunciacion incorrecta en textos fuera del dominio de entrenamiento; se recomienda validacion con WER en el caso de uso concreto.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero conviene verificar los terminos de la licencia upstream de kyutai/pocket-tts, ya que el autor indica que la licencia se declara en la model card de Kyutai.
- El paquete depende de la version pre-release de phoonnx (`pip install --pre phoonnx`), lo que implica posible inestabilidad de API.
- El modelo no incluye capacidades de comprension, razonamiento ni control de prosodia mas alla de lo que ofrezca la voz seleccionada.
- No hay informacion publica sobre el numero de parametros ni sobre el contexto maximo de texto de entrada; los textos muy largos pueden requerir troceado manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/pockettts-es-kyutai-unicode
- Modelo upstream (Kyutai, castellano): https://huggingface.co/kyutai/pocket-tts/tree/main/languages/spanish
- Conversion ONNX (KevinAHM): https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/spanish
- Coleccion Pocket TTS empaquetada para phoonnx: https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
