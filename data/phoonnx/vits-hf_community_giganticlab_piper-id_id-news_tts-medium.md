# Phoonnx/vits-hf_community_giganticlab_piper-id_ID-news_tts-medium

## Resumen

El modelo `vits-hf_community_giganticlab_piper-id_ID-news_tts-medium` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por el usuario Phoonnx para su librería ONNX de TTS llamada phoonnx. El modelo original procede de giganticlab, concretamente del checkpoint `giganticlab/piper-id_ID-news_tts-medium`, y ha sido reconvertido al formato ONNX para su uso en Python y en el ecosistema OVOS.

Se trata de una voz específica para indonesio (código `id-ID`), entrenada sobre un corpus de estilo informativo ("news"). El modelo acepta texto que se convierte primero a fonemas mediante espeak-ng (alfabeto IPA) y produce audio WAV. Es relevante para desarrolladores que necesitan una voz TTS ligera, de licencia MIT, ejecutable localmente y sin dependencias de servicios en la nube, especialmente en asistentes de voz y sistemas embebidos.

El tamaño del repositorio es de aproximadamente 0,1 GB, lo que indica un modelo compacto orientado a inferencia en CPU o GPU modesta. La ficha se basa únicamente en la información publicada en Hugging Face y en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes) |
| Idiomas soportados | indonesio (`id-ID`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (alfabeto IPA) |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx (Python / OVOS) |

## Arquitectura y entrenamiento

La arquitectura es VITS, un modelo generativo de extremo a extremo para síntesis de voz que combina un codificador de texto, un prior variacional y un decodificador basado en normalizing flows y un discriminador adversarial. VITS es conocido por producir audio de calidad razonable con un solo paso de inferencia, sin necesidad de vocoder externo, lo que explica su idoneidad para despliegues ligeros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino. La model card indica únicamente que el modelo original es de giganticlab y que la voz está orientada a un registro informativo ("news"). El empaquetado para phoonnx convierte los pesos a ONNX y utiliza `scriptconv` para la normalización de texto y la fonemización mediante `EspeakPhonemizer`.

## Capacidades

- Síntesis de voz a partir de texto en indonesio (`id-ID`).
- Conversión de texto a fonemas IPA mediante espeak-ng (o el port espyak incluido en phoonnx).
- Generación de audio en formato WAV.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador a través de phoonnx.js (demo en tigregotico.pt/demo).
- No se documentan capacidades de clonación de voz, control de emociones ni multilingüismo.
- No se documentan tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS y permite respuestas habladas en indonesio sin conexión a servicios externos, gracias a su licencia MIT y su formato ONNX.
- Lectura de noticias y artículos: al estar entrenado sobre un corpus de estilo informativo, es adecuado para convertir titulares y párrafos de noticias en audio para podcasts o boletines automatizados.
- Sistemas de accesibilidad: conversión de texto a voz para personas con discapacidad visual en aplicaciones de escritorio o web, ejecutando el modelo en local.
- Audioguías y anuncios en espacios públicos: generación de mensajes pregrabados en indonesio para estaciones, aeropuertos o comercios, con bajo coste de inferencia.
- Integración en pipelines de CI/CD para generar avisos de voz automatizados en aplicaciones de domótica o monitoreo, usando el plugin de OVOS.
- Prototipado rápido de interfaces de voz: la instalación mediante `pip install --pre phoonnx` y la carga del modelo permiten tener un TTS funcional en pocos minutos para pruebas de concepto.
- Aplicaciones web con phoonnx.js: síntesis en el navegador sin backend, útil para demos interactivas o herramientas educativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repositorio (~0,1 GB) es probable que el modelo quepa en memoria de CPU sin GPU dedicada, aunque no se confirma.
- GPU recomendadas: no disponible; al ser un modelo ONNX compacto, debería ejecutarse en CPU y en GPUs de gama baja, pero no hay datos oficiales.
- ¿Cabe en GPU consumer? No se documenta, pero el tamaño reducido sugiere que sí en la mayoría de GPUs modernas.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, y phoonnx.js en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS VITS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto / notas |
|---|---|---|---|---|---|
| vits-hf_community_giganticlab_piper-id_ID-news_tts-medium | VITS | indonesio | MIT | ONNX | Voz informativa, empaquetado para phoonnx |
| piper-id_ID-news_tts-medium (upstream) | VITS | indonesio | MIT (según upstream) | Piper | Checkpoint original de giganticlab |
| Otras voces VITS de la colección Phoonnx | VITS | varios | MIT | ONNX | Empaquetadas para phoonnx; idiomas variables |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta indonesio (`id-ID`); no se documentan otros idiomas.
- La fonemización depende de espeak-ng; si se usa el port espyak, algunos fonemas difieren y pueden producir pronunciaciones incorrectas.
- No se documentan sesgos específicos, pero al estar entrenado sobre un corpus de noticias puede presentar un registro formal y limitado a ese dominio.
- Riesgo de alucinación no aplica en el sentido textual, pero sí puede haber errores de pronunciación en palabras fuera del dominio de entrenamiento.
- La licencia es MIT, lo que permite uso comercial, pero la model card remite a los términos del release upstream para más detalle.
- No se documentan limitaciones de contexto (no aplica) ni restricciones de uso comercial adicionales.
- Para producción, conviene validar la calidad de audio y la pronunciación en el vocabulario específico de la aplicación.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_giganticlab_piper-id_ID-news_tts-medium
- Modelo upstream: https://huggingface.co/giganticlab/piper-id_ID-news_tts-medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
