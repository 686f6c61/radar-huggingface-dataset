# Phoonnx/coqui-vits-sv-cv-vits

## Resumen

El modelo `coqui-vits-sv-cv-vits` es un sistema de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx en formato ONNX para su uso con la libreria `phoonnx`. El modelo convierte texto en sueco (`sv`) a audio, tomando como entrada caracteres (graphemes) del texto y produciendo una forma de onda de voz. Se distribuye como un artefacto de 0,1 GB dentro del repositorio de Hugging Face.

La relevancia de este modelo radica en su caracter de componente ligero y ejecutable localmente para pipelines de TTS en sueco, integrable tanto en Python como en el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`. No es un modelo de lenguaje generativo ni un transformer autoregresivo de gran escala, sino un modelo acustico y vocoder combinados en una sola red VITS, entrenado sobre el corpus Common Voice en sueco.

La ficha se elabora a partir de la informacion disponible en la model card y los metadatos de Hugging Face. Dado que el autor no publica detalles sobre arquitectura interna, hiperparametros, datos de entrenamiento o benchmarks, varios campos se marcan como "no disponible" de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en ONNX |
| Idiomas soportados | sueco (`sv`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (graphemes) |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | `phoonnx` (Python y plugin OVOS) |
| Pipeline | text-to-speech |
| Autor original | Coqui |
| Empaquetado | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional condicionado por texto, un decoder generativo y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales. La inferencia produce directamente la forma de onda, sin necesidad de un vocoder separado. En este caso, el modelo se distribuye como un grafo ONNX exportado, lo que permite ejecucion sin dependencia del framework original de Coqui.

Los detalles de entrenamiento no estan disponibles en la informacion proporcionada: no se especifican el numero de tokens o horas de audio, la composicion exacta del dataset mas alla de la referencia a Common Voice, ni si se aplicaron tecnicas de fine-tuning o ajuste de estilo. La model card unicamente indica que el modelo procede del release `v0.8.0_models` de Coqui TTS y que la entrada de texto se procesa mediante el `GraphemePhonemizer` de la libreria `scriptconv`, que normaliza el texto y lo convierte en la secuencia de entrada del modelo.

## Capacidades

- Sintesis de voz en sueco a partir de texto plano, con entrada basada en graphemes.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de `phoonnx`.
- Integracion en el ecosistema OVOS como plugin de TTS (`ovos-tts-plugin-phoonnx`).
- Ejecucion local en Python mediante la libreria `phoonnx`.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni agentes.
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada exclusivamente al sueco.

## Casos de uso

- Asistentes de voz locales en sueco: el modelo puede integrarse en OVOS para responder con voz sintetizada en entornos domoticos o de escritorio, al ser un artefacto ligero de 0,1 GB y ejecutable sin GPU dedicada.
- Lectura de notificaciones y alertas: en aplicaciones de monitorizacion o sistemas de mensajeria, el modelo puede convertir mensajes cortos en audio para su reproduccion en altavoces o auriculares.
- Accesibilidad para personas con discapacidad visual: sintesis de contenido textual (articulos, correos, interfaces) en sueco con latencia baja y ejecucion local, sin enviar datos a servicios en la nube.
- Generacion de audiolibros o podcasts de bajo coste: para contenidos en sueco de dominio publico, el modelo permite producir narraciones por lotes mediante scripts en Python.
- Pruebas de integracion en pipelines de TTS: util como voz de referencia en tests automatizados de sistemas de sintesis, al ser un modelo ONNX reproducible y de licencia permisiva.
- Prototipado de interfaces conversacionales en sueco: desarrolladores que necesiten una voz rapida para validar un flujo de dialogo antes de invertir en un modelo de mayor calidad.
- Educacion y aprendizaje de idiomas: generacion de ejemplos de pronunciacion en sueco a partir de texto, integrable en aplicaciones de practica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la naturaleza ONNX del modelo, la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en CPU y, previsiblemente, en cualquier GPU consumer (GTX 1060 o superior) sin requisitos especiales.
- Cabe en GPU consumer: si, aunque no se detallan requisitos minimos.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|---|
| coqui-vits-sv-cv-vits | VITS | sueco | no disponible | no aplica | BSD-3-Clause | ONNX |
| Otros modelos VITS de Coqui (coleccion Phoonnx) | VITS | varios | no disponible | no aplica | BSD-3-Clause (segun upstream) | ONNX |
| Modelos TTS comerciales (p. ej. servicios cloud) | no disponible | multilingue | no disponible | no aplica | propietaria | API |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros estructurales y de licencia.

## Limitaciones y advertencias

- El modelo solo soporta sueco; no se ha validado su comportamiento en otros idiomas.
- No se han publicado evaluaciones de calidad (MOS, WER, inteligibilidad) en la informacion disponible.
- Riesgo de artefactos y errores de pronunciacion en palabras fuera del vocabulario o nombres propios, dado el uso de graphemes como entrada.
- Sesgos potenciales derivados del corpus Common Voice: la voz puede reflejar la distribucion demografica y dialectal de los hablantes del corpus, con posible infrarepresentacion de acentos minoritarios.
- La licencia BSD-3-Clause permite uso comercial, pero se recomienda verificar los terminos del corpus Common Voice subyacente antes de un despliegue en produccion.
- El modelo no es un LLM: no genera texto, no razona y no soporta herramientas; su unico proposito es la sintesis de voz.
- No se documentan limites de longitud de texto de entrada; textos muy largos pueden requerir segmentacion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-sv-cv-vits
- Repositorio original de Coqui TTS: https://github.com/coqui-ai/TTS
- Release de modelos v0.8.0: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--sv--cv--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
