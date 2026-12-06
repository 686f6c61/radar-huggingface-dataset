# Phoonnx/vits-bn-multi-low-espeak

## Resumen

vits-bn-multi-low-espeak es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI dentro del repositorio mimic3-voices y empaquetado por Phoonnx para su librería de inferencia ONNX. El modelo convierte texto en bengalí (`bn`) en audio, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. Su variante "multi_low" indica una configuración de menor tamaño dentro del conjunto de voces multilingües de Mycroft, orientada a un coste computacional reducido.

El modelo resuelve el problema de la síntesis de voz en bengalí en entornos donde no se dispone de infraestructura de GPU dedicada, ya que su formato ONNX y su reducido tamaño de repositorio (0,1 GB) permiten ejecución en CPU. Es relevante para proyectos de asistentes de voz de código abierto, en particular el ecosistema OVOS (Open Voice OS), que integra el modelo mediante el plugin `ovos-tts-plugin-phoonnx`.

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face; no se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento ni resultados de benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | bengalí (`bn`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Autor original | Mycroft AI |
| Empaquetado | Phoonnx |
| Tamaño del repositorio | 0,1 GB |
| Librería | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por alineamiento monotónico y un decodificador generativo adversarial (GAN) con un discriminador de múltiples periodos. Este diseño permite generar audio de forma directa desde fonemas sin necesidad de un vocoder externo, lo que simplifica el despliegue. La variante "multi_low" corresponde a una configuración de menor capacidad dentro de las voces multilingües de mimic3-voices, pensada para reducir requisitos de cómputo y memoria.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino supervisado. El modelo toma como entrada fonemas generados por espeak-ng; la model card advierte que el uso del port espyak puede producir diferencias fonéticas y errores de pronunciación en algunas palabras, por lo que se recomienda instalar espeak-ng nativo.

## Capacidades

- Síntesis de voz en bengalí a partir de texto, con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante el fonemizador `EspeakPhonemizer` de la librería scriptconv.
- Normalización y conversión de texto previa a la fonemización, gestionada por scriptconv.
- Ejecución en CPU gracias al formato ONNX y al reducido tamaño del modelo.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador a través de phoonnx.js, con demo en vivo.
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es un modelo exclusivamente TTS.

## Casos de uso

- Asistentes de voz en bengalí: el modelo se integra en OVOS mediante `ovos-tts-plugin-phoonnx` y permite que un asistente doméstico responda oralmente en bengalí sin depender de servicios en la nube, gracias a su ejecución local en CPU.
- Lectura de contenido web en bengalí: un pipeline que extraiga texto de artículos y lo pase por scriptconv y el modelo puede generar audio para aplicaciones de accesibilidad o podcasts automatizados.
- Sistemas de anuncios públicos: en entornos con recursos limitados (por ejemplo, paneles informativos o transporte) se puede generar audio en bengalí de forma local con un modelo de 0,1 GB.
- Prototipado de interfaces de voz: desarrolladores que necesiten validar un flujo TTS en bengalí pueden usar el modelo con `pip install --pre phoonnx` y espeak-ng sin invertir en GPU.
- Aplicaciones educativas de aprendizaje de idiomas: generación de pronunciaciones de referencia en bengalí para ejercicios de escucha, con la advertencia de que la calidad depende del fonemizador espeak-ng.
- Integración en navegador: mediante phoonnx.js se puede ofrecer síntesis de voz en bengalí directamente en el cliente, útil para aplicaciones web de lectura o accesibilidad sin backend de inferencia.
- Automatización de respuestas telefónicas o IVR en bengalí: el modelo puede generar mensajes pregrabados dinámicamente en un servidor sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es previsible que funcione en CPU, pero no se confirma en la documentación.
- GPU recomendadas: no disponible; no se requiere GPU según la model card, que muestra uso en Python y OVOS sin mención de aceleración.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se especifica.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js para navegador.
- Dependencia externa: espeak-ng (o el port espyak mediante el extra `phoonnx[espeak]`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Tamaño | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-bn-multi-low-espeak | VITS | bn | ONNX | CC-BY-SA-4.0 | 0,1 GB | Hugging Face (Phoonnx) |
| Otras voces mimic3-voices | VITS | varios | ONNX | CC-BY-SA-4.0 (según upstream) | variable | GitHub MycroftAI |
| Modelos TTS comerciales (p. ej. Google Cloud TTS) | no disponible | multilingüe | API | propietaria | no aplica | servicios en la nube |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta bengalí (`bn`); no es multilingüe pese a la etiqueta "multi" en el nombre, que hace referencia a la variante de voz dentro de mimic3-voices.
- La calidad de pronunciación depende del fonemizador: con espyak pueden aparecer errores en algunas palabras; se recomienda espeak-ng nativo.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre tasas de alucinación o artefactos de audio.
- La licencia CC-BY-SA-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; es necesario revisar las implicaciones para uso comercial.
- El modelo está empaquetado para phoonnx; su uso fuera de esa librería requiere adaptar el pipeline ONNX y el front-end de fonemización.
- No hay datos publicados de benchmarks, latencia ni throughput, lo que dificulta evaluar su calidad frente a alternativas.
- La fecha de creación indicada en los metadatos (2026) es posterior a la fecha actual de referencia; conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-bn-multi-low-espeak
- Repositorio upstream (MycroftAI mimic3-voices, voz bn/multi_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/bn/multi_low
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
