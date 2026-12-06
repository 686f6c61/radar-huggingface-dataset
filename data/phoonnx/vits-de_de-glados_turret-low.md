# Phoonnx/vits-de_de-glados_turret-low

## Resumen

vits-de_de-glados_turret-low es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su librería ONNX de TTS. El modelo original fue entrenado por systemofapwne como parte del conjunto piper-de-glados, un proyecto de voces Piper derivadas del personaje GLaDOS del videojuego Portal, y esta variante concreta corresponde a la voz "turret" en calidad baja para aleman (de-DE).

El modelo no genera texto ni razona: su única función es convertir fonemas IPA de entrada en una forma de onda de audio. La entrada de texto se procesa externamente mediante espeak-ng (fonemizador) y la normalización la realiza la librería scriptconv, de modo que el modelo en sí opera sobre representación fonética, no sobre texto crudo.

Su relevancia es práctica: ofrece una voz alemana ligera (repo de 0,1 GB) con licencia MIT, ejecutable en CPU mediante ONNX Runtime y desplegable en asistentes de voz OVOS/Mycroft. Está pensado para entornos con recursos limitados y para aplicaciones que necesitan TTS local sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference TTS, extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; variante "low" de calidad) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak / alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz condicional de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en normalizing flows y un discriminador adversarial multiperiodo para el entrenamiento. Genera audio directamente desde fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino. El modelo se distribuye como exportación ONNX de un checkpoint Piper original de systemofapwne; la variante "low" indica una configuración de menor calidad o tamaño dentro de la familia piper-de-glados. La innovación destacable es el empaquetado para phoonnx, que permite ejecución en Python y en el ecosistema OVOS con integración directa como plugin TTS.

## Capacidades

- Síntesis de voz en alemán (de-DE) a partir de fonemas IPA generados por espeak-ng.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integración como plugin de voz en asistentes OVOS/Mycroft (`ovos-tts-plugin-phoonnx`).
- Ejecución en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta visión, audio de entrada ni otras modalidades.
- No es un modelo multilingüe: únicamente alemán.

## Casos de uso

- Asistentes de voz locales en OVOS/Mycroft: el modelo se selecciona como voz en `mycroft.conf` y sintetiza respuestas del asistente en alemán sin enviar texto a servicios externos, lo que preserva la privacidad.
- Lectura de notificaciones y alertas en dispositivos embebidos: su tamaño reducido (0,1 GB) y ejecución en CPU permiten integrarlo en Raspberry Pi u otros SBC para leer mensajes del sistema en alemán.
- Prototipado rápido de interfaces de voz: con `pip install --pre phoonnx` y espeak-ng se puede generar audio de prueba en minutos, útil para validar flujos de conversación antes de invertir en una voz de mayor calidad.
- Aplicaciones de accesibilidad: conversión de texto a voz para usuarios con discapacidad visual en entornos de habla alemana, con funcionamiento offline.
- Contenido de fan y proyectos creativos: la voz derivada de GLaDOS/turret encaja en mods, juegos o narrativas interactivas que buscan un timbre robótico característico.
- Pruebas de regresión en pipelines TTS: al ser un modelo pequeño y determinista en su arquitectura, sirve como referencia para comparar calidad y latencia frente a voces de mayor tamaño en pruebas automatizadas.
- Generación de avisos en sistemas de domótica: integración con automatizaciones del hogar que anuncian eventos (temperatura, alarmas) en alemán mediante el plugin de OVOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecución en CPU mediante ONNX Runtime.
- GPU recomendadas: no necesarias; cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) puede acelerar la inferencia, pero no es requisito.
- Cabe en GPU de consumo: sí, aunque su uso previsto es CPU; el repo de 0,1 GB cabe holgadamente en cualquier GPU consumer.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte directo para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos TTS VITS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Dependencia externa: espeak-ng instalado en el sistema (o el extra `phoonnx[espeak]` con espyak) para la fonemización.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| vits-de_de-glados_turret-low | VITS | de-DE | 0,1 GB | MIT | ONNX | Voz GLaDOS/turret, calidad baja |
| Otras voces piper-de-glados (systemofapwne) | VITS | de-DE y otros | variable | MIT (upstream) | ONNX | Misma familia, distintas calidades y personajes |
| Piper TTS estándar (rhasspy/piper) | VITS | múltiples | variable | MIT | ONNX | Voces genéricas de referencia para TTS local |
| Coqui TTS (XTTS) | VITS/otros | multilingüe | varios GB | MPL-2.0 / CPML | PyTorch | Mayor calidad y clonación de voz, mucho más pesado |

La comparación con XTTS es orientativa: este modelo es mucho más ligero y limitado a alemán, mientras que XTTS ofrece multilingüismo y clonación a costa de mayor tamaño y requisitos. No se dispone de métricas comparativas de calidad (MOS) en la información proporcionada.

## Limitaciones y advertencias

- Calidad "low": la variante está etiquetada como de baja calidad dentro de la familia; puede presentar artefactos o prosodia limitada frente a voces de mayor tamaño.
- Dependencia de espeak-ng: sin el fonemizador instalado el modelo no funciona; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Sesgos: no se documentan sesgos específicos, pero al derivar de una voz de personaje de videojuego el timbre es artificial y no representa habla natural.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la síntesis puede producir pronunciaciones incorrectas en palabras fuera del vocabulario de entrenamiento o en nombres propios.
- Limitación de idioma: solo alemán (de-DE); no soporta otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero el autor remite a los términos del release upstream, que conviene revisar.
- Caveat de producción: al ser un modelo pequeño y de calidad baja, no es adecuado para aplicaciones que requieran naturalidad alta; se recomienda evaluar MOS subjetivo antes de desplegarlo en atención al cliente u otros usos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-glados_turret-low
- Upstream (systemofapwne/piper-de-glados): https://huggingface.co/systemofapwne/piper-de-glados/tree/main/de/de_DE/glados-turret/low
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
