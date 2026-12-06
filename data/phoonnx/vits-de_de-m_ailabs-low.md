# Phoonnx/vits-de_de-m_ailabs-low

## Resumen

vits-de_de-m_ailabs-low es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su suite de voces Mimic3 y empaquetado por Phoonnx en formato ONNX para su librería de inferencia TTS homónima. El modelo sintetiza habla en alemán estándar (de-DE) a partir de fonemas IPA generados por el fonemizador gruut, y está pensado para integrarse en asistentes de voz y sistemas de lectura en entornos de recursos limitados.

Se trata de una variante "low" de la voz m-ailabs, lo que implica un tamaño reducido (el repositorio completo ocupa aproximadamente 0,1 GB) orientado a despliegue en dispositivos con poca capacidad de cómputo, como Raspberry Pi o sistemas embebidos dentro del ecosistema OVOS/Mycroft. No es un modelo de lenguaje generativo: es un sintetizador acústico condicionado por texto fonemizado.

Su relevancia actual radica en que ofrece una voz alemana funcional, con licencia CC-BY-SA-4.0 y formato ONNX portable, dentro de una cadena de herramientas open source (phoonnx + scriptconv + gruut) que permite su uso tanto en Python como en asistentes de voz basados en OVOS sin dependencias de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; el tamaño del repo sugiere un modelo ya compacto) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por texto, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de dominio temporal y espectral. El resultado es un modelo que genera formas de onda directamente desde fonemas, sin necesidad de un vocoder externo ni de alineamientos explícitos de duración.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus ni el proceso de ajuste (por ejemplo, si hubo fine-tuning sobre el corpus M-AILABS). El modelo proviene de la colección mimic3-voices de Mycroft AI, donde las voces se entrenaron sobre corpus públicos de dominio abierto; el sufijo "m-ailabs" indica que la voz se basa en el corpus M-AILABS alemán, aunque este dato no se confirma en la model card. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo TTS.

## Capacidades

- Síntesis de voz en alemán estándar (de-DE) a partir de texto plano.
- Conversión de texto a fonemas IPA mediante el fonemizador gruut (paquete `scriptconv[gruut]`).
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`) configurable por voz.
- Ejecución en CPU mediante ONNX Runtime, sin requerir GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni visión: es un modelo puramente acústico.
- No se documentan capacidades de clonación de voz, control de estilo ni emoción.

## Casos de uso

- Asistentes de voz en OVOS/Mycroft: el modelo se instala como plugin `ovos-tts-plugin-phoonnx` y se selecciona la voz `mimic3/de_DE/m-ailabs_low` en `mycroft.conf`, proporcionando respuestas habladas en alemán en un asistente doméstico autoalojado.
- Lectura de notificaciones y alertas en sistemas embebidos: al ser un modelo compacto (repo de 0,1 GB) y ejecutable en CPU vía ONNX, encaja en dispositivos tipo Raspberry Pi que deben anunciar eventos en alemán sin conexión a internet.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o aplicaciones de escritorio que conviertan texto seleccionado en audio alemán mediante `synthesize_wav`.
- Síntesis por lotes para audiolibros o podcasts de bajo coste: el modelo puede procesar grandes volúmenes de texto a WAV en pipelines offline, aunque la calidad "low" lo hace más adecuado para contenido informativo que para producción editorial.
- Pruebas automatizadas de sistemas de diálogo: generar respuestas habladas sintéticas en alemán para validar pipelines de reconocimiento de voz y de interacción conversacional sin depender de grabaciones humanas.
- Prototipado de interfaces de voz multilingües: combinar esta voz alemana con otras voces de la colección VITS de Phoonnx para construir demos de asistentes que cambien de idioma según la configuración.
- Educación y aprendizaje de pronunciación: generar ejemplos de fonemas IPA alemanes para herramientas de enseñanza de fonética, aprovechando que la entrada es directamente fonémica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoría de despliegues; el modelo está pensado para inferencia en CPU con ONNX Runtime. El tamaño del repositorio (0,1 GB) sugiere un consumo de memoria en el orden de cientos de MB al cargar el modelo y el runtime.
- GPU recomendadas: no se documentan; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) podría acelerar la inferencia, pero no es un requisito.
- Cabe en GPU de consumo: sí, con enorme margen, dado el tamaño reducido del modelo.
- Cabe en dispositivos de bajos recursos: sí, es el caso de uso previsto (Raspberry Pi, mini-PC, sistemas embebidos).
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime directamente.
- Latencia y throughput: no disponibles. Al ser una variante "low", se espera una latencia inferior a la de voces VITS de mayor tamaño, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-de_de-m_ailabs-low (este) | VITS | de-DE | repo 0,1 GB | CC-BY-SA-4.0 | ONNX | Hugging Face (Phoonnx) |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | variable | segun voz | ONNX | Hugging Face (Phoonnx) |
| Voces Mimic3 originales (Mycroft AI) | VITS | varios | variable | CC-BY-SA-4.0 (segun upstream) | varios (no ONNX empaquetado) | GitHub MycroftAI/mimic3-voices |
| Piper (voces ONNX) | VITS | varios, incl. de_DE | variable | MIT en el runtime; voces con licencias diversas | ONNX | GitHub rhasspy/piper |

No se dispone de datos de benchmarks que permitan comparar la calidad subjetiva (MOS) o la latencia frente a estas alternativas. La comparación se limita a parámetros estructurales y de licencia.

## Limitaciones y advertencias

- Calidad "low": la variante está optimizada por tamaño y velocidad, no por naturalidad; es esperable una calidad acústica inferior a la de voces VITS completas o modelos neuronales más recientes.
- Monolingüe: solo soporta alemán (de-DE); no sintetiza otros idiomas ni code-switching.
- Dependencia del front-end fonémico: la calidad depende de la correcta fonemización con gruut; errores en el texto normalizado (números, abreviaturas, nombres propios) se traducen directamente en pronunciaciones incorrectas.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones si se integra en productos propietarios.
- Sesgos: no se documentan sesgos de género, acento o prosodia; al derivar del corpus M-AILABS, puede reflejar las características de los hablantes de dicho corpus (probablemente una única voz).
- Sin control de prosodia ni emoción: no se ofrecen parámetros de estilo, velocidad o entonación más allá de los que exponga phoonnx.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo es de pronunciación defectuosa o artefactos acústicos en entradas atípicas.
- Documentación escasa: la model card no detalla parámetros, datos de entrenamiento ni métricas; para producción conviene validar la calidad con muestras propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-m_ailabs-low
- Repositorio upstream (MycroftAI/mimic3-voices, voz de_DE/m-ailabs_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/de_DE/m-ailabs_low
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx en Hugging Face: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
