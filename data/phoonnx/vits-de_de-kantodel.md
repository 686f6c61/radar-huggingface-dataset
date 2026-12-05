# Phoonnx/vits-de_de-kantodel

## Resumen

vits-de_de-kantodel es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por nullnullvier y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo convierte texto en aleman (de-DE) en audio, tomando como entrada fonemas del programa espeak-ng en alfabeto IPA. Su relevancia radica en que es un modelo compacto (0,1 GB en el repositorio) y ligero, pensado para despliegue en entornos con recursos limitados y para integracion en asistentes de voz como OVOS.

El modelo no es un LLM ni un modelo de lenguaje: es un sistema TTS neuronal de proposito especifico. Su utilidad esta en la sintesis de voz en aleman para aplicaciones de lectura, asistentes y accesibilidad, sin necesidad de infraestructura de GPU de gran escala. La licencia MIT facilita su uso comercial.

La ficha se basa en la informacion disponible en Hugging Face y en la model card del autor; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis de voz neuronal de extremo a extremo que combina un encoder de texto, un decoder acustico y un vocoder generativo en un unico modelo. La entrada es texto convertido a fonemas mediante espeak-ng en alfabeto IPA; la salida es una forma de onda de audio. El repositorio pesa 0,1 GB, lo que indica un modelo compacto orientado a inferencia ligera.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo es un empaquetado para phoonnx del modelo upstream nullnullvier/kantodel, por lo que los detalles de entrenamiento corresponden al autor original y no estan documentados en la informacion disponible.

## Capacidades

- Sintesis de voz en aleman (de-DE) a partir de texto.
- Conversion de texto a fonemas IPA mediante espeak-ng (o espyak como alternativa).
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecucion en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, agentes, vision ni razonamiento multi-paso (no es un LLM).

## Casos de uso

- Asistentes de voz en aleman: el modelo puede integrarse en OVOS como modulo TTS para responder a los usuarios en de-DE, gracias a su licencia MIT y su tamano reducido.
- Lectura de textos y accesibilidad: sintesis de documentos o contenido web en aleman para usuarios con discapacidad visual, con latencia baja por el tamano del modelo.
- Integracion en aplicaciones Python: mediante `TTSModelManager` de phoonnx se puede generar audio WAV directamente desde texto en un pipeline de aplicacion.
- Despliegue en navegador: con phoonnx.js se puede ofrecer sintesis de voz en aleman del lado del cliente sin servidor, usando la demo de tigregotico.pt como referencia.
- Sistemas embebidos y dispositivos con recursos limitados: el modelo de 0,1 GB y su formato ONNX permiten inferencia en hardware modesto.
- Prototipado de interfaces conversacionales: para pruebas de UX de voz en aleman antes de invertir en modelos TTS de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) es probable que la inferencia quepa en CPU y en GPU de gama baja, pero no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX y el tamano sugieren viabilidad en hardware de consumo, pero no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), OVOS (`ovos-tts-plugin-phoonnx`), phoonnx.js (navegador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-de_de-kantodel | VITS | de-DE | MIT | ONNX | Hugging Face (Phoonnx) |
| Otros modelos de la coleccion VITS de Phoonnx | VITS | varios | variable | ONNX | Hugging Face (Phoonnx) |
| Modelos TTS genericos de gran escala | no disponible | varios | variable | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta aleman (de-DE); no es multilingue.
- La calidad de sintesis depende de la precision de los fonemas de espeak-ng; con espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Requiere instalar espeak-ng o el extra `phoonnx[espeak]` para el front-end de texto.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling.
- No hay datos publicados sobre sesgos, alucinacion (no aplica en el sentido de LLM) ni evaluacion de calidad de audio.
- Licencia MIT: permite uso comercial, pero se recomienda verificar la licencia del modelo upstream nullnullvier/kantodel.
- El modelo se distribuye como empaquetado de terceros (Phoonnx); la responsabilidad del entrenamiento original recae en nullnullvier.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-kantodel
- Modelo upstream: https://huggingface.co/nullnullvier/kantodel
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
