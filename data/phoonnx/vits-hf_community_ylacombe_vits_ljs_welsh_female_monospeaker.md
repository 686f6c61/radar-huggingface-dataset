# Phoonnx/vits-hf_community_ylacombe_vits_ljs_welsh_female_monospeaker

## Resumen

Este repositorio contiene un modelo de síntesis de voz (text-to-speech) VITS para galés (`cy-GB`) con voz femenina y un solo hablante, empaquetado en formato ONNX por el usuario Phoonnx para su uso con la librería de TTS `phoonnx`. El modelo original fue desarrollado por `ylacombe` (identificador `ylacombe/vits_ljs_welsh_female_monospeaker`), y la conversión a ONNX proviene de `BricksDisplay/vits-eng-welsh-female`. La licencia es MIT.

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador y un discriminador adversarial, lo que permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder externo. Este empaquetado concreto está diseñado para ejecutarse mediante la librería `phoonnx` (Python y OVOS) y también con `phoonnx.js` en el navegador.

El modelo es relevante para desarrolladores que necesiten una voz en galés de código abierto, ligera (repositorio de 0,1 GB) y ejecutable en entornos locales o de borde, sin depender de servicios en la nube. Su entrada es texto convertido a fonemas mediante `espeak-ng` (alfabeto IPA), lo que condiciona su integración técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech de extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | galés (`cy-GB`) |
| Licencia | MIT |
| Formato de pesos | ONNX (empaquetado para `phoonnx`) |

## Arquitectura y entrenamiento

El modelo se basa en VITS, una arquitectura de síntesis de voz de extremo a extremo que integra un codificador de texto, un prior variacional condicionado, un decodificador y un discriminador adversarial entrenado con aprendizaje adversarial, junto con alineamiento monotónico y modelado de duración. Esta combinación permite generar formas de onda directamente a partir de fonemas, sin un vocoder separado, y produce audio de forma estocástica (con variabilidad natural entre generaciones).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card no detalla el proceso de entrenamiento del modelo original. La innovación técnica destacable en este empaquetado es la conversión a ONNX y la integración con el front-end de texto de `phoonnx`, que utiliza `scriptconv` y `espeak-ng` para normalizar el texto y convertirlo a fonemas IPA antes de la síntesis.

## Capacidades

- Síntesis de voz (text-to-speech) en galés (`cy-GB`) a partir de texto.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de `phoonnx`.
- Entrada basada en fonemas IPA generados por `espeak-ng` (con alternativa `espyak`).
- Voz femenina de un solo hablante.
- Ejecución en Python (librería `phoonnx`) y en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante `phoonnx.js`, con demo en vivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de contenido en galés: convertir artículos, noticias o documentación a audio para accesibilidad o consumo pasivo, aprovechando que el modelo está especializado en `cy-GB`.
- Asistentes de voz locales en OVOS: integrar la voz en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx` para dotar de salida de voz en galés a un asistente sin conexión a la nube.
- Aplicaciones de aprendizaje de idiomas: generar pronunciaciones de frases en galés para herramientas de estudio, con control local y sin coste por petición.
- Sistemas de navegación o anuncios por voz en galés: sintetizar avisos e instrucciones en tiempo real en dispositivos con recursos limitados, dado el reducido tamaño del repositorio (0,1 GB).
- Accesibilidad web: usar `phoonnx.js` para leer contenido en galés directamente en el navegador, sin backend, mediante la demo o una integración propia.
- Prototipado de interfaces conversacionales: generar respuestas de voz en galés en bots o kioscos locales, con despliegue sencillo vía `pip install --pre phoonnx`.
- Generación de audiolibros o pódcasts en galés a partir de texto, procesando por lotes con la API de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y probablemente quepa en CPU y en GPUs de gama baja, aunque no se documentan cifras.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna debería ser suficiente, pero no se confirma.
- ¿Cabe en GPU consumer? Muy probablemente sí, dado el tamaño del repositorio, aunque no hay confirmación oficial.
- Opciones de despliegue: `phoonnx` (Python), `ovos-tts-plugin-phoonnx` (OVOS), `phoonnx.js` (navegador). Requiere `espeak-ng` instalado (o el extra `phoonnx[espeak]` con `espyak`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|
| Este modelo (Phoonnx / ylacombe, galés femenino) | VITS | `cy-GB` | MIT | ONNX | 0,1 GB |
| `ylacombe/vits_ljs_welsh_female_monospeaker` (upstream) | VITS | `cy-GB` | no disponible en la información | no disponible | no disponible |
| `BricksDisplay/vits-eng-welsh-female` (conversión ONNX) | VITS | inglés/galés | no disponible en la información | ONNX | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta galés (`cy-GB`); no es multilingüe.
- La calidad de la síntesis depende del front-end de fonemas: con `espyak` algunos fonemas difieren de `espeak-ng` y el modelo puede pronunciar mal ciertas palabras.
- Requiere instalar `espeak-ng` o el extra `phoonnx[espeak]`; sin ello, el modelo no funciona correctamente.
- Es un modelo TTS, no un modelo de lenguaje: no razona, no genera código ni soporta tool calling.
- No se documentan sesgos específicos, pero al ser una voz única y de un solo hablante, no cubre variedad de voces, edades o acentos.
- Riesgo de alucinación no aplica en el sentido de LLM, pero la síntesis puede producir artefactos o pronunciaciones incorrectas en texto no normalizado.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los términos del modelo upstream (`ylacombe/vits_ljs_welsh_female_monospeaker`) y de la conversión ONNX (`BricksDisplay/vits-eng-welsh-female`), cuyas licencias no se detallan en la información disponible.
- No hay datos de benchmarks ni de latencia/throughput, lo que dificulta evaluar su idoneidad en producción de alta demanda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_ylacombe_vits_ljs_welsh_female_monospeaker
- Modelo upstream: https://huggingface.co/ylacombe/vits_ljs_welsh_female_monospeaker
- Conversión ONNX: https://huggingface.co/BricksDisplay/vits-eng-welsh-female/tree/main/onnx
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
