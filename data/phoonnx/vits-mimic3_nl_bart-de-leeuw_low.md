# Phoonnx/vits-mimic3_nl_bart-de-leeuw_low

## Resumen

vits-mimic3_nl_bart-de-leeuw_low es un modelo de sintesis de voz (text-to-speech) de tipo VITS, originalmente desarrollado por Mycroft AI dentro del proyecto mimic3-voices y empaquetado por Phoonnx para su uso con la libreria ONNX phoonnx. El modelo genera audio a partir de texto en neerlandes (`nl`) y forma parte de la coleccion de voces VITS que Phoonnx distribuye en Hugging Face.

La relevancia de este modelo es practica: permite sintesis de voz local en neerlandes sin depender de servicios en la nube, con un repositorio de apenas 0,1 GB y pesos en formato ONNX, lo que facilita su despliegue en entornos con recursos limitados. Se integra tanto en Python como en el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica en TTS) ni los datos de entrenamiento en la informacion proporcionada. La ficha se limita a los datos verificables de la model card y del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible (pesos ONNX; variante "low") |
| Idiomas soportados | neerlandes (`nl`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Autor original | Mycroft AI |
| Empaquetado por | Phoonnx |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de sintesis neuronal end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial en entrenamiento. Genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado en inferencia.

En este caso, el modelo procede de la voz `nl/bart-de-leeuw_low` del repositorio MycroftAI/mimic3-voices. La etiqueta "low" indica una variante de calidad reducida, pensada para entornos con limitaciones de computo. La entrada de texto no es texto crudo, sino fonemas generados por `GruutPhonemizer` de la libreria scriptconv, en alfabeto IPA. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO (no aplicables habitualmente en TTS).

## Capacidades

- Sintesis de voz en neerlandes a partir de texto, con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut.
- Ejecucion local sobre ONNX, sin dependencia de servicios externos.
- Integracion en Python a traves de `TTSModelManager` de phoonnx.
- Integracion en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Variante de baja carga ("low") orientada a dispositivos con recursos limitados.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales en neerlandes: el modelo sintetiza respuestas habladas dentro de OVOS o de un asistente propio, sin enviar texto a la nube y preservando la privacidad.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o domotica: al ser un modelo de 0,1 GB en ONNX, puede ejecutarse en una Raspberry Pi o en un mini-PC para anunciar eventos en voz alta.
- Accesibilidad para personas con discapacidad visual: lectura de contenido de pantalla o de documentos en neerlandes con latencia baja y sin conexion.
- Generacion de audiolibros o podcasts automatizados en neerlandes: integrado en un pipeline de scriptconv + phoonnx para convertir lotes de texto en WAV.
- Prototipado rapido de interfaces conversacionales: permite validar flujos de voz en neerlandes antes de invertir en un modelo TTS de mayor calidad.
- Sistemas embebidos y kioscos interactivos: la variante "low" y el formato ONNX reducen el consumo de memoria y facilitan el despliegue en hardware modesto.
- Pruebas de regresion en pipelines de TTS: sirve como voz de referencia ligera para comparar cambios en la normalizacion de texto o en el fonemizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,1 GB, por lo que la huella en memoria es reducida y cabe en CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeno, puede ejecutarse en CPU y en GPU de gama baja.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Tamano |
|---|---|---|---|---|---|
| vits-mimic3_nl_bart-de-leeuw_low (este) | VITS | nl | ONNX | CC-BY-SA-4.0 | 0,1 GB |
| Otras voces de la coleccion VITS de Phoonnx | VITS | variable | ONNX | variable | variable |
| Otras voces de mimic3-voices | VITS | variable | variable | variable | variable |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Solo sintetiza neerlandes; no es multilingue.
- La variante "low" implica menor calidad de audio que las variantes de mayor fidelidad del mismo proyecto.
- Requiere un front-end de fonemizacion (gruut) y no acepta texto crudo directamente.
- Riesgo de pronunciacion incorrecta en palabras fuera de dominio, nombres propios o neologismos, al depender de la fonemizacion automatica.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia. Conviene revisar las implicaciones para productos propietarios.
- No se dispone de informacion sobre sesgos de voz (genero, acento, edad) ni sobre la composicion del dataset de entrenamiento.
- No apta para clonacion de voz ni para control de estilo o emocion.
- El modelo esta empaquetado por un tercero (Phoonnx) a partir del original de Mycroft AI; la calidad y el mantenimiento dependen de ese empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-mimic3_nl_bart-de-leeuw_low
- Repositorio original de la voz: https://github.com/MycroftAI/mimic3-voices/tree/master/voices/nl/bart-de-leeuw_low
- Proyecto phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
