# Phoonnx/vits-sl_si-artur

## Resumen

vits-sl_si-artur es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su librería ONNX de TTS. El modelo original es obra de ppisljar, que lo publicó como piper_si_artur; Phoonnx lo ha convertido al formato ONNX y lo distribuye con su nombre actual. Genera voz en esloveno de Eslovenia (sl-SI) a partir de fonemas espeak en alfabeto IPA.

El modelo resuelve la necesidad de disponer de una voz en esloveno ejecutable en local mediante ONNX Runtime, sin dependencia de servicios en la nube. Su tamaño de repositorio es de 0,1 GB, lo que lo hace muy ligero y apto para despliegues en dispositivos con recursos limitados. La relevancia actual radica en que amplía el ecosistema de voces VITS empaquetadas para phoonnx, integrándose con OVOS y con la librería de normalización de texto scriptconv.

No se dispone de información sobre el número de parámetros, la longitud de contexto ni los datos de entrenamiento en la documentación proporcionada. La ficha se limita a los datos verificables de la model card y del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variacional de inferencia de texto a voz) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | esloveno de Eslovenia (sl-SI) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional y un decodificador generativo basado en flujos normalizadores y un vocoder integrado. VITS permite generar audio de forma directa a partir de fonemas sin un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

La entrada de texto se procesa mediante fonemización con espeak-ng, generando fonemas en alfabeto IPA que alimentan el modelo. El paquete phoonnx incluye la integración con scriptconv, que normaliza el texto y aplica el fonemizador EspeakPhonemizer. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos no aparecen en la model card.

## Capacidades

- Síntesis de voz en esloveno de Eslovenia (sl-SI) a partir de texto.
- Entrada basada en fonemas espeak en alfabeto IPA, lo que permite un control preciso de la pronunciación.
- Generación de audio en formato WAV mediante la API de phoonnx.
- Integración con OVOS a través del plugin ovos-tts-plugin-phoonnx.
- Ejecución en Python mediante ONNX Runtime y en navegador mediante phoonnx.js.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo exclusivamente de TTS.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz en esloveno: el modelo puede sintetizar respuestas habladas en sl-SI dentro de un asistente doméstico basado en OVOS, usando el plugin ovos-tts-plugin-phoonnx y seleccionando la voz piper_community/ppisljar/sl-SI_artur en mycroft.conf.
- Lectura de textos en aplicaciones de accesibilidad: integración en lectores de pantalla o aplicaciones que conviertan texto a voz para usuarios eslovenos, gracias a su tamaño reducido (0,1 GB) y a la ejecución local con ONNX Runtime.
- Generación de audiolibros o contenido narrado: el modelo puede sintetizar párrafos completos en esloveno, aunque no se especifica la longitud máxima de entrada; es adecuado para narrativa por su naturaleza VITS de extremo a extremo.
- Sistemas de anuncios públicos o interfaces de voz embebidas: al ser un modelo ONNX ligero, puede desplegarse en dispositivos de borde con recursos limitados para anuncios en esloveno.
- Pruebas de pronunciación y fonética: la entrada por fonemas IPA permite a investigadores generar audio controlado para estudiar la pronunciación del esloveno o validar sistemas de reconocimiento de voz.
- Demos web de TTS: mediante phoonnx.js, el modelo puede ejecutarse en el navegador con entrada espeak o Unicode, lo que facilita demos interactivas sin backend, como la disponible en tigregotico.pt/demo.
- Integración en pipelines de subtitulado o doblaje automatizado para contenido en esloveno, usando la API de Python de phoonnx para generar WAV por frase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,1 GB, lo que sugiere un modelo muy ligero que probablemente quepa en GPU de gama baja o incluso en CPU.
- GPU recomendadas: no disponible; por su tamaño, es probable que funcione en GPU consumer como GTX 1060 o superiores, pero no se confirma en la documentación.
- Cabe en consumer GPU: sí, por el tamaño del repositorio (0,1 GB), aunque no se especifica el consumo exacto de VRAM.
- Opciones de despliegue: phoonnx (Python), OVOS mediante ovos-tts-plugin-phoonnx, phoonnx.js en navegador, y ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio repositorio referencia el modelo original ppisljar/piper_si_artur, del que deriva, pero no se ofrecen datos de rendimiento ni especificaciones para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo soporta esloveno de Eslovenia (sl-SI); no es multilingüe.
- La fonemización depende de espeak-ng; si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, según advierte la model card.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación (en TTS, errores de pronunciación o entonación) ni limitaciones de contexto.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor original (ppisljar) y respetar los términos de la licencia.
- El modelo se distribuye como ONNX para phoonnx; no se ofrecen otros formatos de pesos en la información disponible.
- No se especifican limitaciones de longitud de texto de entrada; conviene probar con frases de distinta longitud antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-sl_si-artur
- Modelo original: https://huggingface.co/ppisljar/piper_si_artur
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
