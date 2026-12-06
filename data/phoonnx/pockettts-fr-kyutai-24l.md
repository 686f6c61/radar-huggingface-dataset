# Phoonnx/pockettts-fr-kyutai-24l

## Resumen

pockettts-fr-kyutai-24l es un modelo de síntesis de voz (text-to-speech) en francés desarrollado originalmente por Kyutai dentro del proyecto Pocket TTS y empaquetado en formato ONNX por Phoonnx para su uso con la librería de inferencia phoonnx. El modelo resuelve el problema de convertir texto en francés a audio de forma eficiente en CPU: con la variante int8 ocupa 393,9 MB y alcanza un factor de tiempo real de 0,556, lo que significa que sintetiza una frase en aproximadamente la mitad del tiempo que dura el audio resultante.

La relevancia de este empaquetado radica en que elimina la dependencia de frameworks de aprendizaje profundo pesados y permite desplegar TTS en dispositivos de gama baja, asistentes domésticos (integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`) y entornos sin GPU. El modelo forma parte de una colección de 26 voces francesas empaquetadas bajo la misma arquitectura, lo que facilita cambiar de locutor sin modificar el pipeline.

La información disponible no detalla el número de parámetros, la longitud de contexto ni la composición del dataset de entrenamiento; el autor del empaquetado remite a la release upstream de Kyutai y a la conversión ONNX de KevinAHM. La licencia declarada es CC-BY-4.0, lo que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (Kyutai), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 (archivos `_int8.onnx` para `flow_lm_main`, `flow_lm_flow` y `mimi_decoder`; `text_conditioner` y `mimi_encoder` permanecen en fp32) |
| Idiomas soportados | fr (frances) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`flow_lm_main.onnx`, `text_conditioner.onnx`, `flow_lm_flow.onnx`, `mimi_decoder.onnx`, `mimi_encoder.onnx`) |
| Tamano del repositorio | 2,4 GB |
| Tamano fp32 | 1.347,2 MB |
| Tamano int8 | 393,9 MB |
| Memoria pico fp32 | 2.453 MiB |
| Memoria pico int8 | 1.603 MiB |
| Factor de tiempo real fp32 | 0,862 |
| Factor de tiempo real int8 | 0,556 |
| Entrada de texto | puntos de codigo Unicode del texto (fonemizador `UnicodeCodepointPhonemizer` de scriptconv) |
| Voces disponibles | 26 voces francesas (alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell, vera) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai, un sistema de síntesis neuronal que se descompone en cinco componentes exportados a ONNX: un modelo de flujo principal (`flow_lm_main`), un condicionador de texto (`text_conditioner`), un módulo de flujo (`flow_lm_flow`) y un codificador/decodificador de audio Mimi (`mimi_encoder`, `mimi_decoder`). Esta separación permite cuantizar de forma selectiva las partes más costosas (flujo y decodificador) mientras se mantienen en fp32 el condicionador de texto y el codificador Mimi, que son más sensibles a la pérdida de precisión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El texto de entrada no se convierte a fonemas mediante un diccionario lingüístico, sino que se pasa como puntos de código Unicode a través de `UnicodeCodepointPhonemizer` de scriptconv, lo que simplifica el front-end pero delega en el modelo la interpretación de la grafía francesa. Los archivos int8 provienen de la release upstream y el empaquetado verifica su calidad comparándolos con la voz fp32 mediante reconocimiento automático del habla.

## Capacidades

- Síntesis de voz en francés a partir de texto plano, con salida en WAV.
- 26 voces distintas empaquetadas, seleccionables por identificador (`pockettts/fr/<voz>`).
- Inferencia en CPU sin GPU, con factor de tiempo real inferior a 1 tanto en fp32 como en int8.
- Ejecución ligera: 1,6 GB de memoria pico en int8, apta para dispositivos con recursos limitados.
- Integración con asistentes de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalización de texto y conversión de script a través de scriptconv.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de TTS.
- No dispone de modo thinking, visión, audio de entrada ni capacidades multimodales más allá de la generación de voz.
- Cobertura multilingüe limitada al francés en este paquete.

## Casos de uso

- Asistentes domésticos y altavoces inteligentes: integración directa con OVOS configurando `ovos-tts-plugin-phoonnx` y la voz deseada en `mycroft.conf`; el factor de tiempo real de 0,556 en int8 permite respuestas habladas casi en tiempo real en CPU de gama media.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o móviles: el tamaño de 393,9 MB en int8 y la ausencia de GPU permiten empaquetar el modelo junto a la aplicación y sintetizar mensajes cortos sin conexión.
- Accesibilidad para personas con discapacidad visual: lectura de textos largos en francés con una de las 26 voces disponibles, manteniendo una huella de memoria de 1,6 GB en el peor caso.
- Sistemas de megafonía o anuncios automatizados en entornos con hardware modesto: el modelo puede ejecutarse en un AMD Ryzen 5 7600 con 4 hilos y generar audio por encima de la velocidad de reproducción.
- Pruebas A/B de locución: la colección de 26 voces permite comparar timbres sin cambiar de motor, útil para prototipar interfaces de voz antes de contratar grabaciones profesionales.
- Generación de audio para prototipos de videojuegos o aplicaciones educativas en francés: la licencia CC-BY-4.0 permite su uso comercial con atribución, y el formato ONNX facilita el despliegue multiplataforma.
- Investigación en TTS de bajo consumo: sirve como línea base reproducible para comparar cuantización int8 frente a fp32 en un pipeline desacoplado por componentes.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de tamaño, memoria y velocidad medidas en un AMD Ryzen 5 7600 con 4 hilos, además de una verificación de calidad mediante reconocimiento automático del habla.

| Metrica | fp32 | int8 |
|---|---|---|
| Tamano de archivos | 1.347,2 MB | 393,9 MB |
| Memoria pico (proceso nuevo, una frase) | 2.453 MiB | 1.603 MiB |
| Factor de tiempo real (mediana de 3 ejecuciones) | 0,862 | 0,556 |
| WER del reconocedor sobre 5 frases de control | 0,167 y 0,125 (dos ejecuciones) | 0,167 |

No se han publicado resultados de benchmarks estándar (MOS, MCD, WER sobre corpus amplios) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para inferencia en CPU y no requiere GPU.
- Memoria RAM: aproximadamente 2,5 GB en fp32 y 1,6 GB en int8 para cargar la voz y sintetizar una frase.
- GPU recomendadas: no disponibles ni necesarias; no se documenta soporte CUDA, ROCm ni Metal en el empaquetado.
- Cabe en cualquier ordenador de consumo con al menos 4 GB de RAM libre; probado en un AMD Ryzen 5 7600 con 4 hilos.
- Opciones de despliegue: librería phoonnx (`pip install --pre phoonnx`) en Python, o el plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS ONNX.
- Latencia y throughput: factor de tiempo real de 0,862 en fp32 y 0,556 en int8, es decir, entre 1,16 y 1,8 veces más rápido que la reproducción en tiempo real en la CPU de referencia.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. A continuación se comparan únicamente características estructurales verificables.

| Modelo | Tipo | Idiomas | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| pockettts-fr-kyutai-24l (este) | TTS neuronal | fr | 393,9 MB (int8) / 1.347,2 MB (fp32) | CC-BY-4.0 | ONNX |
| Otras voces de la coleccion Pocket TTS (Phoonnx) | TTS neuronal | varios | similar por voz | CC-BY-4.0 | ONNX |
| Modelos TTS de referencia comerciales (p. ej. servicios en la nube) | TTS neuronal | multilingue | no disponible | propietaria | API |
| Modelos TTS open source multilingues de gran tamano | TTS neuronal | multilingue | varios GB | variable | PyTorch/ONNX |

La comparación cuantitativa de calidad (MOS, WER) con alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta francés; no se ha validado su comportamiento con texto en otros idiomas ni con code-switching.
- El front-end usa puntos de código Unicode sin fonemización lingüística, por lo que la pronunciación de palabras ambiguas, siglas, números o nombres propios puede ser incorrecta; se recomienda normalizar el texto antes de la síntesis.
- Riesgo de alucinación acústica: el modelo puede generar audio inteligible pero incorrecto en frases largas o con puntuación atípica; no se documentan mecanismos de verificación.
- El WER de 0,167 medido sobre solo 5 frases de control es una muestra muy reducida y no garantiza calidad en dominios abiertos.
- No se dispone de información sobre sesgos de género, acento o edad en las 26 voces; algunas voces llevan nombres propios que sugieren un origen multilingüe y su acento francés no está documentado.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución a Kyutai y a los autores del empaquetado; conviene revisar los términos de la release upstream.
- El paquete depende de la librería phoonnx en versión preliminar (`--pre`), lo que implica posible inestabilidad de API en producción.
- No hay soporte documentado de GPU ni de aceleración por hardware; el rendimiento depende de la CPU y del número de hilos configurado.
- La fecha de creación del repositorio (2026-11-14) y la de actualización (2026-11-25) son las declaradas por Hugging Face; verificar su vigencia antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/pockettts-fr-kyutai-24l
- Release upstream de Kyutai: https://huggingface.co/kyutai/pocket-tts/tree/main/languages/french_24l
- Conversión ONNX de KevinAHM: https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/french_24l
- Colección Pocket TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
