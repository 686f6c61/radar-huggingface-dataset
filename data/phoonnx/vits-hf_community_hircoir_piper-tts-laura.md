# Phoonnx/vits-hf_community_HirCoir_Piper-TTS-Laura

## Resumen

vits-hf_community_HirCoir_Piper-TTS-Laura es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por HirCoir y empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo toma texto en espanol (variante es-MX) y produce audio sintetizado con una voz identificada como "Laura". El repositorio tiene un tamano de 0,1 GB, lo que refleja un modelo compacto orientado a despliegue ligero.

La relevancia de este modelo radica en su formato: los pesos se distribuyen en ONNX, lo que permite ejecutar la inferencia sin depender de frameworks de deep learning pesados, y su integración con el ecosistema phoonnx/OVOS facilita su uso en asistentes de voz y pipelines de TTS en produccion. Al tratarse de un modelo VITS (end-to-end, no autorregresivo), la sintesis es rapida y adecuada para aplicaciones de baja latencia.

El modelo se publico en noviembre de 2026 y acumula 129 descargas. Su licencia es CC-BY-NC-4.0, lo que restringe el uso comercial. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada; esta ficha refleja unicamente lo que consta en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | espanol, variante es-MX |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial en entrenamiento. Genera audio directamente a partir de fonemas, sin necesidad de un modelo acustico y un vocoder separados. El modelo original fue entrenado por HirCoir (repositorio HirCoir/Piper-TTS-Laura) y Phoonnx lo ha reempaquetado en ONNX para su libreria de inferencia.

La entrada de texto se procesa mediante fonemizacion con espeak-ng: el texto se convierte a fonemas en alfabeto IPA antes de alimentar el modelo. Phoonnx utiliza la libreria scriptconv para la normalizacion y conversion de texto, con el fonemizador `EspeakPhonemizer`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning especificas.

## Capacidades

- Sintesis de voz a partir de texto en espanol (es-MX) con la voz "Laura".
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Entrada basada en fonemas espeak-ng en alfabeto IPA, lo que permite control fino de la pronunciacion.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, agentes, vision ni razonamiento multi-paso (es un modelo exclusivamente TTS).

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra como plugin TTS (`ovos-tts-plugin-phoonnx`) y permite dotar de voz en espanol a asistentes domesticos o chatbots de voz, seleccionando la voz `piper_community/HirCoir/es-MX_Laura` en la configuracion.
- Lectura de contenido en aplicaciones web: mediante phoonnx.js se puede sintetizar texto en el navegador sin backend, util para lectores de articulos, accesibilidad o interfaces conversacionales.
- Generacion de audiolibros o narracion automatizada: al ser un modelo VITS no autorregresivo, la sintesis es rapida y adecuada para procesar lotes de texto largo en pipelines offline.
- Sistemas de atencion al cliente con respuesta vocal: integrado en un backend Python con phoonnx, permite convertir respuestas de texto en audio para IVR o chatbots telefonicos en espanol de Mexico.
- Prototipado de interfaces de voz: el bajo tamano del repositorio (0,1 GB) y el formato ONNX facilitan desplegar el modelo en entornos con recursos limitados para pruebas de concepto.
- Accesibilidad para personas con discapacidad visual: el modelo puede leer en voz alta contenido textual en espanol dentro de aplicaciones de escritorio o moviles que integren phoonnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo VITS compacto (repo de 0,1 GB) y en formato ONNX, es probable que quepa en CPU y en GPUs de gama baja, pero no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada; por el tamano del modelo es plausible que funcione en cualquier GPU consumer, pero no se aporta dato.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, y phoonnx.js en navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa del titular de los derechos.
- El modelo solo soporta espanol en variante es-MX; no se garantiza un rendimiento adecuado en otras variantes del espanol ni en otros idiomas.
- La fonemizacion depende de espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, segun advierte la model card.
- No se dispone de informacion sobre sesgos, calidad de la voz en dominios especificos ni robustez ante texto ruidoso.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si puede producir pronunciaciones incorrectas ante entradas fuera de dominio o fonemas no vistos.
- No hay datos publicados de benchmarks ni de evaluacion subjetiva (MOS) de la calidad de la voz.
- El repositorio tiene pocas descargas (129) y ningun "like", lo que sugiere una adopcion limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_HirCoir_Piper-TTS-Laura
- Modelo upstream: https://huggingface.co/HirCoir/Piper-TTS-Laura
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
