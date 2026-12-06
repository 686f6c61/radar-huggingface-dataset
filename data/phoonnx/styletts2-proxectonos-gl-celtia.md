# Phoonnx/styletts2-proxectonos-gl-celtia

## Resumen

styletts2-proxectonos-gl-celtia es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, entrenado por Proxecto Nos para la lengua gallega (codigo `gl-ES`) y empaquetado en formato ONNX por Phoonnx para su uso con su libreria de inferencia TTS. El modelo original, `proxectonos/Nos_StyleTTS2-Celtia-GL`, ha sido convertido a ONNX para permitir inferencia sin dependencias de PyTorch, lo que facilita su despliegue en entornos ligeros y su integracion en asistentes de voz como OVOS.

La relevancia de este modelo radica en su especializacion: es un TTS monolingue para gallego, una lengua con recursos limitados en comparacion con el castellano o el ingles. El modelo acepta texto en alfabeto Cotovia y lo convierte a fonemas Cotovia mediante la libreria scriptconv, lo que implica que el front-end linguistico esta adaptado especificamente a la fonologia del gallego. No se dispone de informacion sobre el tamano en parametros ni la longitud de contexto en la informacion proporcionada.

El repositorio ocupa 0.8 GB, lo que sugiere un modelo de tamano moderado, coherente con la arquitectura StyleTTS2, que combina un codificador de estilo, un decodificador acustico y un vocoder neuronal. La licencia declarada es Apache 2.0, lo que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gallego (`gl-ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0.8 GB |
| Entrada de texto | fonemas Cotovia, alfabeto Cotovia |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

StyleTTS2 es una arquitectura de sintesis de voz que combina un modelo de difusion basado en estilo con un discriminador adversarial y un vocoder neuronal. A diferencia de los TTS autorregresivos, StyleTTS2 genera mel-espectrogramas mediante un proceso de difusion condicionado por un vector de estilo extraido de audio de referencia, lo que permite clonacion de voz zero-shot. El modelo aqui presentado es una conversion a ONNX del checkpoint original de Proxecto Nos, orientada a inferencia eficiente sin PyTorch.

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning especifico. El front-end de texto utiliza el fonemizador `CotoviaPhonemizer` de la libreria scriptconv, que normaliza el texto y lo convierte a la representacion fonetica Cotovia, especifica para el gallego. Esta eleccion de front-end es una innovacion relevante para la lengua, ya que adapta la sintesis a las particularidades fonologicas del gallego en lugar de reutilizar un fonemizador de castellano.

## Capacidades

- Sintesis de voz a partir de texto en gallego (`gl-ES`).
- Clonacion de voz a partir de audio de referencia (el modelo "clona un hablante a partir de audio de referencia", segun la model card).
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion con el asistente de voz OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion y conversion de texto a fonemas Cotovia mediante scriptconv.
- Inferencia en ONNX, sin dependencia de PyTorch en tiempo de ejecucion.

## Casos de uso

- **Asistentes de voz en gallego**: el modelo se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en gallego en asistentes domesticos o aplicaciones de voz. Su formato ONNX reduce la huella de dependencias en dispositivos de borde.
- **Lectura de contenido web en gallego**: se puede usar para convertir articulos, noticias o documentacion en audio para accesibilidad o consumo pasivo, aprovechando el front-end Cotovia para una pronunciacion correcta de la fonologia gallega.
- **Locucion automatizada para medios locales**: generacion de voces para videos, podcasts o anuncios en gallego, con la posibilidad de clonar una voz de referencia para mantener consistencia de marca.
- **Sistemas de navegacion o avisos por voz**: sintesis de instrucciones y alertas en gallego para aplicaciones de transporte, turismo o servicios publicos en Galicia.
- **Prototipado de interfaces conversacionales**: al ser un modelo ONNX ligero (0.8 GB), permite iterar rapidamente en el desarrollo de chatbots de voz sin infraestructura GPU pesada.
- **Investigacion en TTS para lenguas de bajos recursos**: sirve como punto de partida para experimentos de adaptacion a otras variedades del gallego o para comparar front-ends foneticos (Cotovia frente a otros).
- **Accesibilidad para personas con discapacidad visual**: lectura de textos en gallego en lectores de pantalla o aplicaciones de asistencia, con voces naturales y clonables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible. El repositorio ocupa 0.8 GB, lo que sugiere que la inferencia ONNX puede ejecutarse en CPU con memoria RAM modesta, pero no se confirma el consumo exacto.
- **GPU recomendadas**: no disponible. Al ser un modelo ONNX de tamano moderado, es probable que funcione en GPU consumer (por ejemplo, RTX 3060 o superior) y en CPU, pero no hay datos oficiales.
- **Compatibilidad con GPU consumer**: probable, dado el tamano del repositorio, pero no confirmado.
- **Opciones de despliegue**: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto | Parametros |
|---|---|---|---|---|---|---|
| styletts2-proxectonos-gl-celtia | StyleTTS2 | Gallego | Apache 2.0 | ONNX | no disponible | no disponible |
| proxectonos/Nos_StyleTTS2-Celtia-GL | StyleTTS2 | Gallego | Apache 2.0 | PyTorch (original) | no disponible | no disponible |
| Otros TTS multilingues (p. ej. VITS, XTTS) | VITS / GPT-based | Multiples | variable | variable | no disponible | no disponible |

La comparativa directa con otros modelos TTS para gallego no esta disponible en la informacion proporcionada. El modelo original de Proxecto Nos es la referencia inmediata; la version de Phoonnx anade el empaquetado ONNX y la integracion con phoonnx/OVOS.

## Limitaciones y advertencias

- **Monolingue**: solo soporta gallego (`gl-ES`); no se debe usar para castellano, portugues ni otras lenguas sin un front-end adecuado.
- **Dependencia del front-end Cotovia**: la calidad de la sintesis depende de la correcta fonemizacion mediante scriptconv; errores en la normalizacion del texto afectaran a la pronunciacion.
- **Riesgo de alucinacion acustica**: como todo TTS neuronal, puede generar artefactos o pronunciaciones incorrectas en palabras fuera del vocabulario o en nombres propios.
- **Sesgos de la voz de referencia**: la clonacion de voz hereda las caracteristicas del audio de referencia; no se documentan sesgos de genero, edad o acento.
- **Licencia**: Apache 2.0 permite uso comercial, pero se debe mantener la atribucion y revisar la licencia del modelo upstream (`proxectonos/Nos_StyleTTS2-Celtia-GL`), que el autor declara como Apache 2.0.
- **Datos incompletos**: no se dispone de informacion sobre parametros, contexto, cuantizacion ni benchmarks, lo que limita la evaluacion objetiva del rendimiento.
- **Uso responsable**: la clonacion de voz puede emplearse para suplantacion; se recomienda obtener consentimiento del hablante de referencia y no usar el modelo para generar audio enganoso.

## Enlaces

- [Hugging Face: Phoonnx/styletts2-proxectonos-gl-celtia](https://huggingface.co/Phoonnx/styletts2-proxectonos-gl-celtia)
- [Modelo upstream: proxectonos/Nos_StyleTTS2-Celtia-GL](https://huggingface.co/proxectonos/Nos_StyleTTS2-Celtia-GL)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Coleccion StyleTTS2 de Phoonnx](https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7)
