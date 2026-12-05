# Phoonnx/vits-af_za-google_nwu-low-espeak

## Resumen

vits-af_za-google_nwu-low-espeak es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, desarrollado originalmente por Mycroft AI para su proyecto Mimic 3 y empaquetado por Phoonnx como modelo ONNX para su libreria de TTS homonima. El modelo convierte texto en africaans (af-ZA) en audio, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. Su relevancia radica en ser una pieza reutilizable dentro del ecosistema OVOS (Open Voice OS) y phoonnx, que permite desplegar sintesis de voz multilingue en Python y en el navegador mediante phoonnx.js.

Se trata de un modelo compacto (el repositorio ocupa aproximadamente 0,1 GB) orientado a despliegue ligero, no a maxima calidad. La variante "low" indica una configuracion de baja complejidad del sintetizador VITS, pensada para entornos con recursos limitados. El modelo no es un LLM ni procesa lenguaje natural de forma generativa: es un sistema acustico condicionado por fonemas, por lo que sus capacidades se limitan estrictamente a la sintesis de voz en africaans.

La ficha describe un modelo de nicho, con escasa documentacion publica mas alla de la model card, y sin benchmarks publicados. Su interes practico esta en la integracion con asistentes de voz de codigo abierto y en la disponibilidad de una licencia CC-BY-SA-4.0 que permite uso comercial con atribucion y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada limitada por la frase a sintetizar) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | africaans (af-ZA) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujo normalizador y un discriminador adversarial multiperiodo para el entrenamiento. El modelo genera directamente la forma de onda a partir de fonemas, sin necesidad de un vocoder separado. La variante empaquetada aqui corresponde a la voz `af_ZA/google-nwu_low` del repositorio mimic3-voices de Mycroft AI, lo que sugiere un modelo de baja capacidad ("low") derivado de datos de Google Nwu.

La entrada del modelo no es texto crudo sino fonemas en alfabeto IPA obtenidos mediante espeak-ng (a traves del fonemizador `EspeakPhonemizer` de la libreria scriptconv). El autor advierte que el uso del port espyak de espeak-ng puede producir errores de pronunciacion en algunas palabras, ya que sus fonemas difieren de los de espeak-ng original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning; la model card no los detalla.

## Capacidades

- Sintesis de voz a partir de texto en africaans (af-ZA), con salida en formato WAV.
- Conversion texto-a-fonemas mediante espeak-ng en alfabeto IPA como paso previo a la sintesis.
- Normalizacion y conversion de texto de entrada mediante la libreria scriptconv.
- Ejecucion en Python a traves de phoonnx (`TTSModelManager`) y en el navegador mediante phoonnx.js.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni vision: es exclusivamente un modelo acustico de sintesis de voz.
- Capacidad multilingue limitada al africaans; no se documentan otras lenguas.

## Casos de uso

- Asistentes de voz de codigo abierto: integracion en OVOS como modulo TTS para responder en africaans, seleccionando la voz `mimic3/af_ZA/google-nwu_low` en `mycroft.conf`.
- Aplicaciones de accesibilidad: lectura de texto en pantalla para usuarios afrikanses mediante la API de phoonnx en Python, con generacion de WAV por frase.
- Sistemas de anuncios y avisos automatizados: sintesis de mensajes cortos en africaans para altavoces inteligentes o kioscos, aprovechando el tamano reducido del modelo (0,1 GB) para despliegue en dispositivos de bajos recursos.
- Prototipado rapido de interfaces de voz: uso de phoonnx.js y la demo web para probar la voz en el navegador sin infraestructura de servidor.
- Generacion de audiolibros o contenido educativo en africaans: sintesis por lotes de parrafos en WAV, con la advertencia de revisar pronunciaciones por las diferencias entre espeak-ng y espyak.
- Investigacion en TTS de bajos recursos: modelo de referencia para comparar calidad de voces VITS "low" frente a variantes de mayor capacidad en el mismo idioma.
- Pruebas de integracion en pipelines de agentes conversacionales: uso como capa de salida de voz en asistentes que ya operan en africaans, siempre que el texto se normalice previamente con scriptconv.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en GPU de consumo y probablemente en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso GPUs integradas pueden ejecutarlo.
- Cabe en GPU de consumo: si, con margen amplio, dado el tamano reducido del modelo.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS. Requiere espeak-ng instalado (por ejemplo `apt install espeak-ng`) o el extra `phoonnx[espeak]`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-af_za-google_nwu-low-espeak (este modelo) | VITS | af-ZA | ~0,1 GB | CC-BY-SA-4.0 | ONNX |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | variable | variable (segun upstream) | ONNX |
| Voces Mimic 3 de Mycroft AI (upstream) | VITS | varios | variable | CC-BY-SA-4.0 (segun upstream) | variable |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) entre este modelo y alternativas, por lo que la comparacion se limita a parametros estructurales y licencia.

## Limitaciones y advertencias

- Modelo de nicho con documentacion escasa: no se publican parametros totales, datos de entrenamiento ni metricas de calidad.
- Riesgo de pronunciacion incorrecta si se usa el port espyak en lugar de espeak-ng, segun advierte el propio autor.
- Dependencia externa de espeak-ng para la fonemizacion; sin el instalado, el modelo no puede procesar texto correctamente.
- Cobertura linguistica limitada al africaans; no apto para otros idiomas sin un modelo distinto.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribucion y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar productos propietarios.
- Al ser un modelo TTS, no genera texto ni razona; no debe evaluarse con benchmarks de LLM.
- No se documentan sesgos especificos, pero al derivar de datos de Google Nwu y Mycroft AI puede heredar sesgos de pronunciacion o de cobertura lexica del corpus original.
- Sin garantias de calidad de audio para produccion; la variante "low" prioriza ligereza sobre naturalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-af_za-google_nwu-low-espeak
- Repositorio upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/af_ZA/google-nwu_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo web: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
