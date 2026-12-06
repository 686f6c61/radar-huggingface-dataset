# Phoonnx/pockettts-it-kyutai

## Resumen

pockettts-it-kyutai es un modelo de sintesis de voz (text-to-speech) en italiano, derivado del modelo Pocket TTS de Kyutai y empaquetado por Phoonnx para su uso con la libreria ONNX phoonnx. El repositorio no contiene pesos propietarios nuevos: es una conversion y distribucion de los grafos ONNX del modelo italiano original, con el objetivo de facilitar su despliegue en entornos Python y en el asistente de voz OVOS.

El modelo resuelve el problema de disponer de TTS en italiano ligero y ejecutable en CPU, sin depender de GPUs ni de frameworks pesados. La version en int8 ocupa 165,1 MB y la version fp32 439,5 MB, con un factor de tiempo real de 0,196 y 0,310 respectivamente sobre un AMD Ryzen 5 7600 con 4 hilos, lo que lo hace adecuado para sintesis en tiempo real en hardware de consumo.

Es relevante por su licencia permisiva (CC-BY-4.0), su integracion directa con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, y por ofrecer 26 voces italianas preempaquetadas. La arquitectura subyacente es Pocket TTS, un modelo de sintesis neuronal de Kyutai; no se dispone de detalles sobre el numero de parametros ni sobre la composicion del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (Kyutai) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | italiano (`it`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (ficheros `flow_lm_main.onnx`, `text_conditioner.onnx`, `flow_lm_flow.onnx`, `mimi_decoder.onnx`, `mimi_encoder.onnx`; variantes `_int8`) |

## Arquitectura y entrenamiento

El modelo es una conversion a ONNX del modelo Pocket TTS italiano de Kyutai, realizada originalmente por KevinAHM y empaquetada por Phoonnx. La arquitectura Pocket TTS combina un modelo de flujo (`flow_lm_main`, `flow_lm_flow`), un codificador de texto (`text_conditioner`) y un codificador/decodificador de audio Mimi (`mimi_encoder`, `mimi_decoder`), siguiendo el esquema de sintesis neuronal por difusion/flow matching sobre representaciones latentes de audio. No se dispone de informacion sobre el numero de parametros, el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica de este empaquetado es la conversion a ONNX con cuantizacion int8 selectiva: el pipeline mantiene `text_conditioner.onnx` y `mimi_encoder.onnx` en fp32 mientras usa los grafos int8 para el resto, lo que reduce el tamano a 165,1 MB y el pico de memoria a 640 MiB. El front-end de texto utiliza `UnicodeCodepointPhonemizer` de la libreria scriptconv, que normaliza el texto y lo convierte en puntos de codigo Unicode como entrada del modelo. No se documentan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Sintesis de voz (text-to-speech) en italiano a partir de texto en Unicode.
- 26 voces italianas preempaquetadas: alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell y vera.
- Generacion de audio WAV mediante `voice.synthesize_wav(text, wav_file)`.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en CPU sin GPU, con factor de tiempo real inferior a 1 (sintesis mas rapida que la reproduccion).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al italiano; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz en italiano sobre OVOS: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz en `mycroft.conf` y sintetizar respuestas en tiempo real en hardware de consumo, gracias al factor de tiempo real de 0,196 en int8.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: la sintesis en CPU con 640 MiB de pico de memoria permite generar avisos hablados sin bloquear el sistema ni requerir GPU.
- Audiolibros y lectura de articulos: el modelo convierte texto plano en audio WAV; con 26 voces disponibles se pueden asignar voces distintas a narrador y personajes.
- Sistemas de accesibilidad para personas con discapacidad visual: la baja latencia y el bajo consumo de memoria lo hacen viable en equipos modestos, integrado en lectores de pantalla o interfaces de escritorio.
- Kioscos y terminales de atencion al publico en italiano: sintesis de mensajes pregrabados o dinamicos en entornos sin GPU, con despliegue via ONNX Runtime.
- Pruebas automatizadas de pipelines de voz: la version int8 permite generar corpus de audio sintetico para entrenar o evaluar reconocedores de voz en italiano con un coste computacional bajo.
- Prototipado de interfaces conversacionales: la API sencilla de phoonnx (`TTSModelManager`, `load`, `synthesize_wav`) facilita integrar TTS italiano en demos y pruebas de concepto.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones de tamano, memoria y velocidad, no benchmarks de calidad estandar. Se presentan a continuacion:

| Metrica | fp32 | int8 |
|---|---|---|
| Tamano de ficheros | 439,5 MB | 165,1 MB |
| Pico de memoria residente | 915 MiB | 640 MiB |
| Factor de tiempo real (mediana de 3 ejecuciones) | 0,310 | 0,196 |
| Tasa de error de palabra (reconocedor) | 0,077 y 0,083 (dos ejecuciones) | 0,074 |
| Prueba de 30 frases de control | supera | falla la frase 9 (1,72x la longitud fp32; permitido 0,80-1,25) |

Medido en un AMD Ryzen 5 7600 con 4 hilos. El factor de tiempo real es el tiempo de sintesis dividido por la duracion del audio; un valor menor es mas rapido. No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM: no requiere GPU; funciona en CPU. Pico de memoria residente de 640 MiB en int8 y 915 MiB en fp32.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. No se documenta soporte GPU.
- Cabe en cualquier equipo de consumo: el pico de 640 MiB permite ejecutarlo en Raspberry Pi y mini-PC modernos, aunque no se especifican requisitos minimos de CPU.
- Opciones de despliegue: phoonnx (Python) con ONNX Runtime; plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: factor de tiempo real de 0,196 (int8) y 0,310 (fp32) en Ryzen 5 7600 con 4 hilos, es decir, sintesis entre 3 y 5 veces mas rapida que la reproduccion en ese hardware.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa, se puede comparar con el modelo upstream y con otros TTS italianos, pero sin cifras verificadas:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pockettts-it-kyutai (este) | no disponible | no disponible | CC-BY-4.0 | Hugging Face, ONNX |
| kyutai/pocket-tts (italian, upstream) | no disponible | no disponible | CC-BY-4.0 | Hugging Face |
| KevinAHM/pocket-tts-onnx (italian) | no disponible | no disponible | no disponible | Hugging Face, ONNX |
| Otros TTS italianos open source | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- La version int8 falla la prueba de consistencia de longitud en la frase 9 (1,72x la longitud de la version fp32, fuera del rango permitido de 0,80 a 1,25), lo que indica posibles anomalias de prosodia o duracion en algunas frases.
- La tasa de error de palabra medida con reconocedor (0,074 en int8, 0,077-0,083 en fp32) implica que la inteligibilidad no es perfecta y puede requerir revision en produccion.
- Solo soporta italiano; no hay capacidades multilingues.
- No se documentan sesgos especificos, pero al ser un modelo entrenado con datos no descritos, pueden existir sesgos de pronunciacion, genero o variedad dialectal.
- No se dispone de informacion sobre el dataset de entrenamiento, por lo que no se puede evaluar la representatividad de las voces ni posibles sesgos.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar a Kyutai y a los autores de la conversion.
- El modelo depende de la libreria phoonnx en version pre-release (`pip install --pre phoonnx`), lo que implica posible inestabilidad de API.
- No apto para tareas de razonamiento, codigo, vision ni agentes; es exclusivamente TTS.
- El rendimiento medido corresponde a un CPU concreto (Ryzen 5 7600, 4 hilos); en hardware inferior el factor de tiempo real puede superar 1 y dejar de ser tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/pockettts-it-kyutai
- Modelo upstream (italian): https://huggingface.co/kyutai/pocket-tts/tree/main/languages/italian
- Conversion ONNX original: https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/italian
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Pocket TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91
