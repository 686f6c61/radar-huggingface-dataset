# Phoonnx/pocket-tts-spanish

## Resumen

Phoonnx/pocket-tts-spanish es un modelo de síntesis de voz (text-to-speech) para castellano empaquetado en formato ONNX por el proyecto Phoonnx. El modelo original es Pocket TTS, desarrollado por Kyutai, y esta versión concreta lo adapta para su uso con la librería phoonnx, una biblioteca de TTS basada en ONNX mantenida por TigreGotico. El repositorio incluye tanto los pesos en fp32 como una variante cuantizada en int8, lo que permite desplegarlo en entornos con recursos limitados.

El modelo resuelve el problema de generar audio de voz en castellano a partir de texto, con un enfoque en eficiencia: el paquete completo en fp32 ocupa 439,5 MB y la versión int8 solo 165,1 MB, con un factor de tiempo real de 0,312 y 0,202 respectivamente sobre CPU. Esto lo hace adecuado para asistentes de voz locales, sistemas embebidos y aplicaciones OVOS (Open Voice OS), donde el procesamiento en CPU y la baja latencia son requisitos.

La relevancia actual radica en su integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, que permite seleccionar entre 26 voces en castellano identificadas por nombre. La licencia CC-BY-4.0 facilita su uso comercial con atribución, y el formato ONNX garantiza portabilidad entre frameworks de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (Kyutai), empaquetado ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | es (castellano) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (flow_lm_main, text_conditioner, flow_lm_flow, mimi_decoder, mimi_encoder) |
| Tamano del repo | 0,8 GB |
| Tamano fp32 | 439,5 MB |
| Tamano int8 | 165,1 MB |
| Memoria pico fp32 | 902 MiB |
| Memoria pico int8 | 629 MiB |
| Factor de tiempo real fp32 | 0,312 |
| Factor de tiempo real int8 | 0,202 |
| Voces disponibles | 26 (alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell, vera) |
| Entrada de texto | Puntos de código Unicode |
| Front-end de texto | scriptconv (UnicodeCodepointPhonemizer) |

## Arquitectura y entrenamiento

Pocket TTS es un modelo de síntesis de voz de Kyutai cuya arquitectura interna no se detalla en la información proporcionada. El paquete ONNX se compone de cinco submodelos: `flow_lm_main.onnx` (modelo principal de flujo), `text_conditioner.onnx` (acondicionamiento de texto), `flow_lm_flow.onnx` (flujo generativo), `mimi_decoder.onnx` (decodificador de audio basado en Mimi) y `mimi_encoder.onnx` (codificador de audio). La presencia de componentes Mimi sugiere el uso del códec neural de Kyutai para la representación y generación de audio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a ONNX fue realizada por KevinAHM y el empaquetado para phoonnx por Phoonnx. En la variante int8, los componentes `text_conditioner.onnx` y `mimi_encoder.onnx` se mantienen en fp32, mientras que el resto se cuantiza a int8. La validación de la versión int8 se realizó comparando contra la fp32 mediante reconocimiento de voz: la voz int8 obtuvo una tasa de error de palabra (WER) de 0,098 frente a 0,314 y 0,118 en dos ejecuciones fp32.

## Capacidades

- Síntesis de voz en castellano a partir de texto, con salida en formato WAV.
- 26 voces distintas identificadas por nombre, seleccionables mediante el gestor de modelos de phoonnx.
- Procesamiento de texto mediante normalización y conversión a puntos de código Unicode a través de scriptconv.
- Inferencia en CPU con factor de tiempo real inferior a 1 (más rápido que tiempo real) tanto en fp32 como en int8.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Soporte de cuantización int8 con pérdida mínima de calidad (WER de 0,098 frente a 0,118 en fp32).
- No se documentan capacidades de clonación de voz, control de prosodia avanzado ni emociones.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS y permite seleccionar la voz en `mycroft.conf`, generando respuestas habladas en castellano sin depender de servicios en la nube.
- Sistemas embebidos y Raspberry Pi: con 165,1 MB en int8 y 629 MiB de memoria pico, cabe en dispositivos de recursos limitados y sintetiza más rápido que tiempo real en CPU.
- Lectura de notificaciones y alertas: integrado en pipelines de automatización del hogar, convierte mensajes de texto en audio para altavoces conectados.
- Audiolibros y contenido accesible: las 26 voces permiten asignar timbres distintos a narradores o personajes en la generación de contenido de audio.
- Pruebas automatizadas de sistemas de voz: la baja latencia y el formato ONNX facilitan la generación de datasets de audio sintético para evaluar reconocedores de voz.
- Aplicaciones de accesibilidad: conversión de texto a voz para personas con discapacidad visual en entornos de escritorio o móviles con inferencia local.
- Prototipado de interfaces conversacionales: el factor de tiempo real de 0,202 en int8 permite iterar rápidamente en el diseño de flujos de diálogo sin costes de API.

## Benchmarks y rendimiento

| Metrica | fp32 | int8 |
|---|---|---|
| Tamano de archivos | 439,5 MB | 165,1 MB |
| Memoria pico (proceso nuevo, una frase) | 902 MiB | 629 MiB |
| Factor de tiempo real (mediana de 3 ejecuciones) | 0,312 | 0,202 |
| WER en 5 frases de comprobación | 0,314 y 0,118 (dos ejecuciones) | 0,098 |

Mediciones realizadas en CPU AMD Ryzen 5 7600 con 4 hilos. No se han publicado resultados de benchmarks estándar (MOS, MCD, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica, el modelo está diseñado para inferencia en CPU.
- Memoria RAM: aproximadamente 902 MiB en fp32 y 629 MiB en int8 para un proceso que carga la voz y sintetiza una frase.
- CPU: funciona en CPU de escritorio; las mediciones se realizaron en un AMD Ryzen 5 7600 con 4 hilos.
- GPU: no se documenta soporte GPU; el empaquetado es ONNX y puede ejecutarse con proveedores de ejecución ONNX si están disponibles, pero no se proporcionan datos.
- Despliegue: librería phoonnx (`pip install --pre phoonnx`), plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia: factor de tiempo real de 0,312 (fp32) y 0,202 (int8), es decir, síntesis más rápida que tiempo real en la CPU de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/pocket-tts-spanish | TTS (Pocket TTS) | es | 165,1-439,5 MB | CC-BY-4.0 | ONNX |
| Kyutai/pocket-tts (upstream) | TTS (Pocket TTS) | multi (incluye es) | no disponible | CC-BY-4.0 | no disponible |
| KevinAHM/pocket-tts-onnx | TTS (Pocket TTS) | multi (incluye es) | no disponible | no disponible | ONNX |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta castellano (`es`); no se documentan otros idiomas en este paquete.
- El modelo está entrenado para síntesis a partir de texto; no se documentan capacidades de clonación de voz ni control de emociones.
- La calidad se ha validado con solo 5 frases de comprobación mediante reconocimiento de voz; el WER de 0,098 en int8 no garantiza calidad uniforme en todos los dominios.
- El front-end de texto depende de scriptconv y del fonemizador `UnicodeCodepointPhonemizer`; textos con caracteres especiales, abreviaturas o números pueden requerir normalización adicional.
- La licencia CC-BY-4.0 permite uso comercial pero exige atribución al autor original (Kyutai) y a los empaquetadores.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos no especificados, puede reproducir sesgos de pronunciación o prosodia.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir artefactos o pronunciaciones incorrectas en textos fuera de distribución.
- No se proporcionan datos sobre el rendimiento en GPU ni sobre latencia en hardware distinto al Ryzen 5 7600 de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/pocket-tts-spanish
- Modelo upstream: https://huggingface.co/kyutai/pocket-tts/tree/main/languages/spanish
- Conversión ONNX: https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/spanish
- Colección Pocket TTS para phoonnx: https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
