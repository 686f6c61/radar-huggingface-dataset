# Phoonnx/vits-hf_community_systemofapwne_piper-de-glados_de_DE-glados-turret-medium

## Resumen

Este modelo es una voz de síntesis de habla (text-to-speech) en alemán empaquetada por Phoonnx para su librería de inferencia ONNX homónima. El modelo subyacente es un VITS desarrollado por el usuario systemofapwne, originalmente distribuido en el formato de Piper (la familia de voces neuronales ligeras para asistentes de voz), y aquí se redistribuye en formato ONNX con la integración necesaria para funcionar dentro del ecosistema phoonnx y OVOS. La voz se identifica como `de_DE-glados-turret-medium`, lo que sugiere un timbre sintético asociado al personaje GLaDOS y una calidad "medium" dentro de la escala de Piper.

El modelo resuelve un problema muy concreto: ofrecer una voz alemana de baja latencia y tamaño reducido (el repositorio ocupa unos 0,1 GB) que pueda ejecutarse en entornos con recursos limitados, como asistentes domésticos, dispositivos embebidos o aplicaciones de escritorio, sin necesidad de GPUs dedicadas. Al estar basado en VITS y empaquetado en ONNX, prioriza la eficiencia de inferencia sobre la expresividad o el control fino de prosodia, algo habitual en esta familia de voces.

Su relevancia actual es de nicho: no compite con los grandes sistemas TTS comerciales o de investigación reciente, sino que cubre la necesidad de voces libres (licencia MIT), ejecutables localmente y con integración directa en pipelines de voz open source como phoonnx y OVOS. La información pública disponible es escasa: la model card se limita a describir el empaquetado y el uso, sin detallar datos de entrenamiento, métricas de calidad ni composición del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el tamaño del repo sugiere un modelo ligero, pero no se documentan variantes) |
| Idiomas soportados | alemán (de-DE) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en VITS, una arquitectura end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. VITS es conocida por producir habla de calidad razonable con inferencia rápida y sin necesidad de vocoder externo, ya que genera la forma de onda directamente. La variante aquí distribuida corresponde a la escala "medium" del pipeline de Piper, pensada para un equilibrio entre calidad y velocidad en CPU.

No se dispone de información sobre el número de tokens de audio utilizados, la composición del dataset de entrenamiento, el hablante o hablantes de origen, ni sobre si se aplicaron técnicas de ajuste como RLHF (no aplicable en TTS) o fine-tuning sobre un modelo base. La model card únicamente indica que la entrada de texto se convierte a fonemas mediante espeak-ng (alfabeto IPA) antes de alimentar el modelo, y que la voz se empaqueta para phoonnx con soporte para espeak-ng o el port espyak. Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de VITS y del empaquetado ONNX.

## Capacidades

- Síntesis de voz en alemán (de-DE) a partir de texto escrito.
- Conversión de texto a fonemas IPA mediante espeak-ng, con normalización de texto previa a cargo de scriptconv.
- Generación de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`), seleccionable por configuración.
- Ejecución en navegador mediante phoonnx.js (según la documentación del ecosistema phoonnx).
- No se documentan capacidades de clonación de voz, control de emoción, multilingüismo, tool calling ni razonamiento; es un modelo puramente de síntesis.

## Casos de uso

- Asistentes de voz domésticos autoalojados: la voz puede integrarse en OVOS como módulo TTS para responder en alemán con baja latencia en hardware modesto, gracias a su tamaño reducido y su formato ONNX.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: el modelo permite convertir cadenas cortas en audio localmente, sin depender de servicios en la nube, lo que es adecuado para entornos con requisitos de privacidad.
- Accesibilidad para usuarios germanoparlantes: lectura en voz alta de contenido textual en pantalla (documentos, correos, interfaces) mediante una voz libre y ejecutable en CPU.
- Prototipado de interfaces conversacionales: al ser un modelo ligero y con licencia MIT, sirve para validar flujos de voz en alemán antes de invertir en voces comerciales o modelos de mayor calidad.
- Sistemas embebidos y dispositivos de bajo consumo: el tamaño del repositorio (0,1 GB) y la inferencia ONNX permiten desplegarlo en Raspberry Pi u otros dispositivos sin GPU dedicada.
- Demos web de TTS: mediante phoonnx.js, la voz puede ejecutarse en el navegador para demostraciones interactivas de síntesis en alemán sin backend.
- Generación de audiolibros o contenido pregrabado de bajo coste: para material no crítico donde la naturalidad no sea el requisito principal, permite automatizar la locución en alemán con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se documenta; por el tamaño del repositorio (0,1 GB) y la naturaleza de VITS, es esperable que la inferencia se realice en CPU sin necesidad de GPU, aunque no hay cifras oficiales.
- GPU recomendadas: no aplica de forma obligatoria; cualquier GPU moderna podría acelerar la inferencia vía ONNX Runtime, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el tamaño reducido del modelo, aunque no se confirma en la documentación.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js para navegador; requiere espeak-ng instalado en el sistema o el extra `phoonnx[espeak]` con el port espyak.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamaño | Notas |
|---|---|---|---|---|---|---|
| Este modelo (glados-turret-medium) | VITS | de-DE | MIT | ONNX | ~0,1 GB | Empaquetado para phoonnx/OVOS |
| Otras voces Piper de alemán (p. ej. thorsten-medium) | VITS | de-DE | MIT (según voz) | ONNX | Similar | Misma familia Piper; calidad y timbre variables |
| Coqui TTS (modelos VITS multilingües) | VITS / otros | Multilingüe | MPL-2.0 / varias | PyTorch, ONNX | Variable | Ecosistema más amplio, mayor coste de recursos |
| Modelos TTS comerciales (p. ej. ElevenLabs, Azure) | Propietaria | Multilingüe | Comercial | API | No aplica | Mayor naturalidad, pero dependencia de nube y coste |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada; la comparación se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- La información pública es muy escasa: no se documentan datos de entrenamiento, hablante de origen, métricas de calidad ni evaluación subjetiva (MOS), lo que dificulta valorar su naturalidad frente a otras voces.
- La entrada debe pasar por espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, según advierte la propia model card.
- Es un modelo monolingüe (alemán); no soporta otros idiomas ni cambio de voz o emoción.
- Riesgo de prosodia limitada y artefactos en textos largos o con puntuación atípica, algo común en voces Piper de escala "medium"; no se documenta comportamiento en estos casos.
- La licencia MIT permite uso comercial, pero la model card remite a los términos del release upstream (systemofapwne/piper-de-glados); conviene verificar que no existan restricciones adicionales en el modelo original.
- El nombre "glados" sugiere un timbre sintético o robótico inspirado en un personaje; no es una voz neutra o natural para todos los contextos.
- No se documentan sesgos de género, acento o registro, pero al derivar de un hablante o estilo concreto, el modelo heredará sus características.
- Para producción en OVOS, depende de la instalación correcta de espeak-ng y del plugin; fallos en estas dependencias impiden la síntesis.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_systemofapwne_piper-de-glados_de_DE-glados-turret-medium
- Modelo upstream: https://huggingface.co/systemofapwne/piper-de-glados/tree/main/de/de_DE/glados-turret/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo de phoonnx.js: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
