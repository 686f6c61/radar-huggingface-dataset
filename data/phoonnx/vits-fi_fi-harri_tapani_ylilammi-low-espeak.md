# Phoonnx/vits-fi_fi-harri_tapani_ylilammi-low-espeak

## Resumen

vits-fi_fi-harri_tapani_ylilammi-low-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su suite de voces Mimic 3 y empaquetado posteriormente por Phoonnx en formato ONNX para su libreria de TTS homonima. El modelo genera audio en finlandes (fi-FI) a partir de fonemas espeak en alfabeto IPA, y esta pensado para sintetizar la voz del locutor Harri Tapani Ylilammi en calidad "low".

El modelo resuelve el problema de la sintesis de voz offline y ligera para el idioma finlandes dentro del ecosistema OVOS/Mycroft, donde se necesita un motor TTS que funcione sin conexion y con requisitos de computo modestos. Su empaquetado en ONNX y su integracion con la libreria phoonnx (y su plugin ovos-tts-plugin-phoonnx) lo hacen directamente desplegable en asistentes de voz y aplicaciones de lectura.

Es relevante ahora porque forma parte de una coleccion creciente de voces VITS reempaquetadas para phoonnx, lo que permite reutilizar modelos clasicos de Mimic 3 en stacks modernos basados en ONNX, tanto en Python como en navegador mediante phoonnx.js. El repositorio ocupa aproximadamente 0,1 GB y la licencia es CC-BY-SA-4.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el repo no detalla variantes de cuantizacion) |
| Idiomas soportados | finlandes (fi-FI) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |
| Autor original | Mycroft AI |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un vocoder HiFi-GAN integrado. VITS produce audio de forma directa a partir de fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

La entrada no es texto crudo sino fonemas espeak en alfabeto IPA, que phoonnx genera mediante `EspeakPhonemizer` de la libreria scriptconv. El modelo procede de la voz `fi_FI/harri-tapani-ylilammi_low` del repositorio mimic3-voices de Mycroft AI y ha sido reempaquetado en ONNX por Phoonnx. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning adicionales. La etiqueta "low" en el nombre indica una variante de calidad reducida, orientada a menor coste computacional y tamano.

## Capacidades

- Sintesis de voz (text-to-speech) en finlandes a partir de texto de entrada.
- Generacion de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Fonemizacion de texto finlandes a IPA mediante espeak-ng (o el port espyak).
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al finlandes.

## Casos de uso

- Asistentes de voz offline en finlandes: el modelo se integra en OVOS mediante `ovos-tts-plugin-phoonnx` y permite sintetizar respuestas del asistente sin conexion a internet, con un repositorio de solo 0,1 GB.
- Lectura de textos y articulos en finlandes: se puede usar `synthesize_wav` para convertir parrafos en audio WAV, util para aplicaciones de accesibilidad o lectura por voz.
- Sistemas de navegacion y avisos hablados: la baja latencia de VITS y su ejecucion local lo hacen adecuado para emitir indicaciones breves en dispositivos embebidos.
- Audiolibros y contenido educativo en finlandes: permite generar narraciones a partir de texto normalizado, siempre que se respete la licencia CC-BY-SA-4.0 en la distribucion del audio derivado.
- Prototipado de interfaces de voz en navegador: mediante phoonnx.js y la demo de TigreGotico se puede probar la voz directamente en el cliente sin backend.
- Investigacion en TTS: sirve como referencia de una voz VITS "low" para comparar calidad, latencia y consumo frente a variantes de mayor calidad o modelos mas recientes.
- Pruebas de integracion en pipelines de asistentes: util para validar el flujo texto → fonemas espeak → audio en entornos de desarrollo antes de adoptar voces de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la arquitectura VITS "low", se espera un consumo muy reducido, apto para CPU.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU y en navegador, por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en CPU; no se detallan modelos concretos.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-fi_fi-harri_tapani_ylilammi-low-espeak | VITS | fi-FI | ONNX | CC-BY-SA-4.0 | Hugging Face (Phoonnx) |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | ONNX | segun cada voz | Hugging Face (Phoonnx) |
| Voces originales de MycroftAI/mimic3-voices | VITS | varios | varios | CC-BY-SA-4.0 (upstream) | GitHub MycroftAI |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo soporta finlandes (fi-FI); no es multilingue.
- La entrada debe ser texto finlandes que se fonemiza con espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Variante "low" de calidad: la fidelidad y naturalidad del audio es inferior a la de voces de mayor calidad.
- Riesgo de pronunciacion incorrecta en palabras fuera de vocabulario, nombres propios o terminos tecnicos no cubiertos por la fonemizacion.
- Licencia CC-BY-SA-4.0: el uso comercial esta permitido, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No se dispone de informacion sobre sesgos del locutor ni sobre la composicion del dataset de entrenamiento.
- No apta para tareas de razonamiento, generacion de texto, codigo o vision.
- Dependencia de espeak-ng instalado en el sistema o del extra `phoonnx[espeak]`; sin esta dependencia el modelo no funciona.

## Enlaces

- [Hugging Face: Phoonnx/vits-fi_fi-harri_tapani_ylilammi-low-espeak](https://huggingface.co/Phoonnx/vits-fi_fi-harri_tapani_ylilammi-low-espeak)
- [Repositorio upstream: MycroftAI/mimic3-voices (voz fi_FI/harri-tapani-ylilammi_low)](https://github.com/MycroftAI/mimic3-voices/tree/master/voices/fi_FI/harri-tapani-ylilammi_low)
- [Phoonnx (libreria TTS en Python y OVOS)](https://github.com/TigreGotico/phoonnx)
- [scriptconv (normalizacion y fonemizadores)](https://github.com/TigreGotico/scriptconv)
- [phoonnx.js (VITS en navegador)](https://github.com/TigreGotico/phoonnx.js)
- [Demo en vivo de phoonnx.js](https://tigregotico.pt/demo)
- [Coleccion VITS de Phoonnx en Hugging Face](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
