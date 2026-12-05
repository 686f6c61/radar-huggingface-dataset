# Phoonnx/vits-en_us-kronk

## Resumen

vits-en_us-kronk es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, publicado por el usuario Phoonnx como empaquetado listo para su uso con la librería ONNX phoonnx. El modelo original procede de russdill/kronk (variante medium para en_US) y ha sido convertido a formato ONNX para su ejecución ligera en Python, en el navegador mediante phoonnx.js y en entornos OVOS/Mycroft. Su función es convertir texto en inglés estadounidense en audio inteligible de forma local, sin dependencia de servicios en la nube.

El modelo es relevante para desarrolladores que necesitan un motor TTS pequeño, rápido y de código abierto (licencia MIT) que pueda ejecutarse en CPU o GPU modesta dentro de asistentes de voz, aplicaciones de accesibilidad o pipelines de generación de audio. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja un modelo compacto orientado a inferencia en tiempo real más que a máxima calidad de estudio.

La entrada no es texto plano directo, sino fonemas en alfabeto IPA generados por espeak-ng (o su port espyak), lo que condiciona tanto la integración como la calidad de pronunciación. No se dispone de información sobre número de parámetros, contexto ni datos de entrenamiento en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (variante medium, upstream russdill/kronk) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin contexto de texto) |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Tamaño del repositorio | ~0,1 GB |
| Librería de ejecución | phoonnx (Python), phoonnx.js (navegador), plugin OVOS |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un sistema neuronal extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujo normalizador y un discriminador adversarial durante el entrenamiento. VITS genera waveforms directamente a partir de fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue. La variante empaquetada corresponde a la versión "medium" de russdill/kronk para en_US.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino adicional. La innovación práctica de este empaquetado es la conversión a ONNX y su integración con phoonnx y scriptconv, que gestionan la normalización de texto y la fonemización mediante espeak-ng antes de alimentar al modelo. El front-end de texto depende de espeak-ng instalado en el sistema o del port espyak incluido en el extra `phoonnx[espeak]`.

## Capacidades

- Síntesis de voz en inglés estadounidense a partir de texto, generando audio WAV.
- Fonemización mediante espeak-ng o espyak (con posibles divergencias fonéticas en espyak).
- Ejecución local en Python mediante phoonnx y en navegador mediante phoonnx.js.
- Integración con asistentes de voz OVOS/Mycroft a través de `ovos-tts-plugin-phoonnx`.
- Salida de audio en formato WAV mediante la API `synthesize_wav`.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No soporta visión, audio de entrada ni otras modalidades distintas de TTS.
- Capacidad multilingüe limitada exclusivamente a en-US.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas sin conexión a internet y con latencia baja gracias a su tamaño reducido (~0,1 GB).
- Aplicaciones de accesibilidad: lectura de texto en pantalla para personas con discapacidad visual, ejecutándose en el propio dispositivo sin enviar contenido a servicios externos.
- Generación de audio para contenidos educativos: creación de narraciones para cursos, audiolibros o materiales didácticos en inglés estadounidense con un pipeline reproducible en Python.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan un TTS rápido para validar flujos de voz antes de invertir en modelos de mayor calidad.
- Sistemas embebidos y edge computing: al ser ONNX y compacto, puede desplegarse en dispositivos con recursos limitados donde no cabe un modelo TTS de gran tamaño.
- Síntesis en el navegador: mediante phoonnx.js se puede generar voz en el cliente sin backend, útil para demos interactivas o aplicaciones web offline.
- Automatización de pruebas de pipelines de audio: generación de clips de referencia para validar sistemas de reconocimiento de voz o de procesamiento de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repositorio (~0,1 GB) es plausible su ejecución en CPU, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX y el tamaño reducido sugieren viabilidad en hardware modesto, pero no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin OVOS (`ovos-tts-plugin-phoonnx`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamaño | Notas |
|---|---|---|---|---|---|---|
| vits-en_us-kronk (este) | VITS medium | en-US | MIT | ONNX | ~0,1 GB | Empaquetado para phoonnx |
| Otros VITS de la colección Phoonnx | VITS | varios | según upstream | ONNX | variable | Misma librería de ejecución |
| Upstream russdill/kronk (en_US medium) | VITS | en-US | según upstream | no disponible | no disponible | Origen del modelo empaquetado |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo soporta inglés estadounidense (en-US); no es multilingüe.
- La calidad de pronunciación depende de la fonemización con espeak-ng; el uso de espyak puede producir errores en algunas palabras, según advierte la model card.
- Requiere instalar espeak-ng en el sistema o el extra `phoonnx[espeak]` para el port espyak.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluación de robustez frente a texto ambiguo o ruidoso.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede producir pronunciaciones incorrectas o entonación artificial en textos complejos.
- Licencia MIT permite uso comercial, pero la model card remite a los términos del release upstream; conviene verificar las condiciones originales de russdill/kronk.
- El modelo está pensado para inferencia ligera; no se recomienda para producciones de audio de alta fidelidad sin evaluación previa.
- No hay datos publicados de benchmarks ni de latencia que permitan garantizar SLA en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-kronk
- Upstream (russdill/kronk en_US medium): https://huggingface.co/russdill/kronk/tree/main/en/en_US/kronk/medium
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
