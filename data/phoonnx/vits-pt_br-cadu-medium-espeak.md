# Phoonnx/vits-pt_br-cadu-medium-espeak

## Resumen

El modelo `vits-pt_br-cadu-medium-espeak` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su uso con la librería ONNX del mismo nombre. Convierte texto en portugués de Brasil (`pt-BR`) en audio, tomando como entrada fonemas en alfabeto IPA generados por espeak-ng.

El modelo pertenece a la familia de voces Piper, concretamente a la voz `pt_BR/cadu/medium`, y se distribuye en formato ONNX para inferencia eficiente en CPU y GPU. Su propósito es ofrecer TTS local, ligero y sin dependencias de servicios en la nube, integrable en asistentes de voz y sistemas embebidos.

Es relevante porque forma parte del ecosistema OVOS/Mycroft y de la colección de voces VITS empaquetadas por Phoonnx, lo que facilita su integración en pipelines de asistentes conversacionales open source. No obstante, el propio autor indica que este repositorio ha sido sustituido por una versión retrenada (`vits-pt_br-cadu-medium-espeak-v2`) sobre los modelos base de Piper 1.5, por lo que se considera una versión heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS, variacional con decoder adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | portugues de Brasil (`pt-BR`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0.1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema end-to-end de síntesis de voz que combina un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial entrenado de forma conjunta. VITS produce audio de forma directa desde fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

El entrenamiento original corresponde a Rhasspy dentro del proyecto Piper, sobre la voz `pt_BR/cadu/medium`. La model card no detalla el número de tokens de audio, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). El autor indica que la voz fue posteriormente retrenada sobre los modelos base de Piper 1.5, dando lugar a la versión v2 que reemplaza a este repositorio. No se dispone de más detalles sobre hiperparámetros o datos de entrenamiento.

## Capacidades

- Síntesis de voz a partir de texto en portugués de Brasil (`pt-BR`).
- Entrada basada en fonemas espeak-ng en alfabeto IPA, lo que permite control fonético preciso.
- Generación de audio en formato WAV mediante la API de phoonnx.
- Integración con OVOS/Mycroft a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en el navegador mediante phoonnx.js (con entrada espeak o unicode).
- Inferencia local en ONNX, sin dependencia de servicios en la nube.
- No soporta tool calling, agentes, visión ni razonamiento multi-paso (es un modelo puramente TTS).

## Casos de uso

- Asistentes de voz locales: integración en OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, seleccionando la voz `piper/pt_BR-cadu-medium` en `mycroft.conf` para respuestas habladas en portugués de Brasil sin enviar datos a la nube.
- Lectura de contenido en aplicaciones de accesibilidad: conversión de texto a voz para lectores de pantalla o aplicaciones de apoyo a personas con discapacidad visual, aprovechando la inferencia ONNX en CPU.
- Sistemas de anuncios automatizados: generación de avisos hablados en portugués de Brasil para transporte público, comercios o domótica, con baja latencia y despliegue en hardware modesto.
- Prototipado de interfaces conversacionales: uso en entornos de desarrollo para validar flujos de voz antes de invertir en voces comerciales, gracias a su licencia MIT y su tamaño reducido (0.1 GB).
- Síntesis en el navegador: mediante phoonnx.js, generar audio en aplicaciones web sin backend, útil para demos y herramientas educativas.
- Generación de audio para contenidos multimedia: narración de textos breves en portugués de Brasil para vídeos, podcasts o tutoriales en entornos controlados.
- Investigación en TTS: base para experimentos de fonemización, normalización de texto o comparación de voces Piper, dado su carácter abierto y su integración con scriptconv.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo VITS de tamaño medio (~0.1 GB en ONNX), es esperable que quepa en GPU consumer, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio, aunque no se especifica.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, y phoonnx.js en el navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS VITS).
- Latencia y throughput estimados: no disponible.
- Requiere espeak-ng instalado (`apt install espeak-ng`) o la extra `phoonnx[espeak]` para la fonemización.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-pt_br-cadu-medium-espeak (este) | VITS | pt-BR | MIT | ONNX | Hugging Face, empaquetado para phoonnx |
| vits-pt_br-cadu-medium-espeak-v2 | VITS (retrenado sobre Piper 1.5) | pt-BR | MIT (según upstream) | ONNX | Hugging Face, reemplaza a este repositorio |
| Otras voces Piper pt_BR (p. ej. `pt_BR-faber-medium`) | VITS | pt-BR | MIT (según upstream) | ONNX | Hugging Face (rhasspy/piper-voices) |

No se dispone de datos de rendimiento comparativo entre estas voces en la información proporcionada.

## Limitaciones y advertencias

- Repositorio obsoleto: el autor indica que la voz retrenada `vits-pt_br-cadu-medium-espeak-v2` reemplaza a este modelo; se recomienda usar la versión v2.
- Dependencia de espeak-ng: sin espeak-ng instalado, la fonemización puede diferir; el autor advierte que con el port espyak algunas palabras pueden pronunciarse incorrectamente.
- Idioma limitado: solo soporta portugués de Brasil (`pt-BR`); no está pensado para otros idiomas.
- Calidad de voz media: la voz es de tipo `medium`, por lo que la fidelidad y naturalidad serán inferiores a voces de mayor tamaño o modelos comerciales.
- Riesgo de pronunciación incorrecta en palabras con fonética irregular o extranjerismos, derivado de la fonemización automática.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia upstream declarada en rhasspy/piper-voices.
- No apto para tareas de razonamiento, generación de texto, código o visión; es exclusivamente un modelo TTS.
- Sin datos publicados de benchmarks, latencia o consumo de recursos, lo que dificulta la planificación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-pt_br-cadu-medium-espeak
- Versión retrenada (v2): https://huggingface.co/Phoonnx/vits-pt_br-cadu-medium-espeak-v2
- Upstream Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/pt/pt_BR/cadu/medium
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
