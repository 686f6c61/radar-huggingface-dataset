# Phoonnx/vits-en-16speakers

## Resumen

vits-en-16speakers es un modelo de sintesis de voz (text-to-speech) de la familia VITS, empaquetado por Phoonnx para su uso con la libreria ONNX del mismo nombre. El modelo original procede de agentvibe, dentro del repositorio agentvibes/piper-custom-voices, y se distribuye en formato ONNX con un tamano de repositorio de aproximadamente 0,1 GB, lo que lo situa en la gama ligera de modelos TTS.

El modelo convierte texto en ingles a audio, recibiendo como entrada fonemas en alfabeto IPA generados mediante espeak-ng (o su port espyak). Esta pensado para integraciones en asistentes de voz y sistemas embebidos, especialmente dentro del ecosistema OVOS, donde se instala como plugin de TTS. Su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

La relevancia actual del modelo radica en su ligereza y su formato ONNX, que permite inferencia en CPU y en dispositivos con recursos limitados, ademas de ejecucion en navegador mediante phoonnx.js. No obstante, la informacion publica disponible es escasa: no se detallan arquitectura interna, numero de parametros ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica contexto de texto largo) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura declarada es VITS, un modelo end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial durante el entrenamiento, con alineamiento monotono aprendido. El modelo produce audio directamente a partir de fonemas, sin necesidad de un vocoder separado en la inferencia. La entrada de texto se procesa mediante espeak-ng, que genera fonemas en alfabeto IPA; phoonnx se encarga de la normalizacion y conversion del texto mediante la libreria scriptconv.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. El modelo se presenta como un empaquetado de un modelo upstream (agentvibes/piper-custom-voices) para su ejecucion con phoonnx, por lo que los detalles de entrenamiento corresponden al autor original, agentvibe, y no estan documentados en la informacion proporcionada.

## Capacidades

- Sintesis de voz en ingles a partir de texto, con salida en formato WAV.
- Soporte de 16 voces o hablantes distintos (segun el nombre del modelo, en_16Speakers).
- Entrada basada en fonemas IPA generados por espeak-ng; tambien admite entrada unicode en la version phoonnx.js.
- Integracion como plugin de TTS en OVOS (ovos-tts-plugin-phoonnx).
- Ejecucion en Python mediante phoonnx y en navegador mediante phoonnx.js.
- Inferencia en formato ONNX, apta para CPU y entornos sin GPU.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra como plugin de TTS y permite convertir las respuestas de texto del asistente en audio en tiempo real, con seleccion de voz mediante configuracion en mycroft.conf.
- Sintesis de voz en aplicaciones de escritorio en Python: mediante la API de phoonnx (TTSModelManager) se puede generar audio WAV para lectores de pantalla, notificaciones o interfaces conversacionales.
- Demos y aplicaciones web en navegador: phoonnx.js permite ejecutar el modelo VITS con entrada espeak o unicode directamente en el navegador, util para prototipos de accesibilidad o lectura de contenido.
- Sistemas embebidos y dispositivos de bajos recursos: el formato ONNX y el reducido tamano del repositorio (0,1 GB) permiten desplegar TTS en Raspberry Pi u otros dispositivos sin GPU.
- Generacion de audiolibros o contenido narrado en ingles: el modelo puede sintetizar frases largas por fragmentos y concatenar los WAV resultantes en pipelines de postproduccion.
- Pruebas de integracion continua de sistemas de voz: al ser ligero y determinista en formato ONNX, sirve para validar pipelines de TTS en CI sin depender de servicios en la nube.
- Seleccion de multiples voces: las 16 voces permiten asignar timbres distintos a personajes o contextos en una misma aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de aproximadamente 0,1 GB, es probable que quepa en memoria de CPU sin GPU, aunque no se confirma el consumo exacto.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: probable en cualquier GPU con soporte ONNX Runtime, pero no confirmado.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin ovos-tts-plugin-phoonnx para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-en-16speakers (Phoonnx) | no disponible | no aplica | no disponible | apache-2.0 | Hugging Face, ONNX |
| Piper (voces comunitarias) | no disponible | no aplica | no disponible | variable segun voz | Hugging Face, ONNX |
| Coqui TTS (VITS) | no disponible | no aplica | no disponible | MPL-2.0 (segun modelo) | GitHub, PyPI |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a licencia y formato de distribucion.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La calidad de la sintesis depende de espeak-ng: con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Requiere instalar espeak-ng o el extra phoonnx[espeak] para el front-end fonetico.
- No se documentan sesgos especificos, pero al ser un modelo entrenado con datos no detallados, pueden existir sesgos de pronunciacion o de timbre no evaluados.
- Riesgo de alucinacion no aplica en el sentido de texto generado, pero si puede producir pronunciaciones incorrectas o artefactos de audio en entradas fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero la licencia del modelo upstream (agentvibes/piper-custom-voices) debe verificarse por separado; la model card indica que el upstream declara apache-2.0.
- El modelo tiene muy pocas descargas y likes (130 descargas, 0 likes), lo que sugiere poca validacion comunitaria.
- No se dispone de informacion sobre latencia, throughput ni calidad subjetiva (MOS) para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en-16speakers
- Repositorio upstream: https://huggingface.co/agentvibes/piper-custom-voices
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- phoonnx (GitHub): https://github.com/TigreGotico/phoonnx
- scriptconv (GitHub): https://github.com/TigreGotico/scriptconv
- phoonnx.js (GitHub): https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
