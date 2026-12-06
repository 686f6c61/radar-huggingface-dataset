# Phoonnx/vits-hf_community_systemofapwne_piper-de-glados_de_DE-glados-low

## Resumen

Este repositorio contiene un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su uso con la librería de inferencia ONNX del mismo nombre. El modelo original fue entrenado por el usuario systemofapwne dentro del proyecto piper-de-glados, y esta versión corresponde a la variante de calidad "low" para alemán (de-DE) con la voz denominada "glados". El empaquetado añade los metadatos y la estructura necesarios para que la librería phoonnx pueda cargarlo y ejecutarlo directamente.

La relevancia de este modelo es práctica: permite incorporar síntesis de voz en alemán en aplicaciones Python y en el ecosistema OVOS (Open Voice OS) mediante un plugin de TTS, con un peso de repositorio de aproximadamente 0,1 GB, lo que facilita su despliegue en entornos con recursos limitados. Al estar en formato ONNX, la inferencia no requiere GPU necesariamente y puede ejecutarse en CPU.

Se trata de un modelo de nicho, orientado a la comunidad de asistentes de voz open source, con licencia MIT y un volumen de descargas reducido (103 en el momento de la consulta). No dispone de información publicada sobre composición del dataset de entrenamiento, número de parámetros ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; variante de calidad "low") |
| Idiomas soportados | aleman (de-DE) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial en entrenamiento, junto con alineamiento monotónico para derivar la duración de los fonemas. El resultado es un modelo que genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado en la inferencia.

En este caso, el modelo consume fonemas generados por espeak-ng en alfabeto IPA, y la normalización y conversión del texto la realiza la librería scriptconv mediante el fonemizador `EspeakPhonemizer`. No se dispone de información sobre el número de tokens, la composición del dataset, el uso de RLHF/DPO ni detalles del proceso de entrenamiento original más allá de su procedencia del proyecto piper-de-glados. La variante "low" indica una configuración de menor calidad o tamaño dentro de la familia de voces publicadas por el autor original.

## Capacidades

- Síntesis de voz en alemán (de-DE) a partir de texto escrito.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`), seleccionable mediante configuración `mycroft.conf`.
- Ejecución en navegador a través de phoonnx.js, con entrada espeak o unicode.
- Fonemización basada en espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- No soporta tool calling, agentes, razonamiento multi-paso ni visión: es exclusivamente un modelo de síntesis de voz.
- Capacidad multilingüe limitada al alemán; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se instala como plugin de TTS y se selecciona en `mycroft.conf`, permitiendo respuestas habladas en alemán dentro de un asistente doméstico open source.
- Síntesis de voz en aplicaciones Python: mediante `TTSModelManager` y `voice.synthesize_wav`, se puede generar audio en alemán para narración de textos, avisos o contenido accesible.
- Prototipado de interfaces conversacionales: al ser un modelo ligero (~0,1 GB) y en ONNX, permite iterar rápidamente en demos de voz sin infraestructura GPU.
- Generación de audio para contenido educativo o de accesibilidad en alemán: lectura de textos, subtitulado hablado o materiales para personas con discapacidad visual.
- Pruebas de integración en pipelines de voz: sirve como voz de referencia para validar sistemas de reconocimiento, diarización o agentes conversacionales en alemán.
- Despliegue en dispositivos de borde: la inferencia ONNX en CPU y el reducido tamaño lo hacen adecuado para Raspberry Pi u otros entornos con recursos limitados.
- Síntesis en navegador mediante phoonnx.js: permite generar voz en alemán del lado del cliente sin backend, útil para aplicaciones web accesibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX de ~0,1 GB, la inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime puede acelerar la inferencia, pero no es requisito.
- Cabe en GPU de consumo: sí, por su reducido tamaño, aunque no se documentan requisitos mínimos.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js en navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (vits-de_de-glados-low) | VITS | de-DE | ~0,1 GB | MIT | ONNX | Hugging Face, phoonnx |
| Otras voces piper-de-glados (systemofapwne) | VITS | de-DE | no disponible | MIT (según upstream) | ONNX | Hugging Face |
| Voces VITS de la colección Phoonnx | VITS | varios | variable | variable | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de síntesis de voz; no realiza comprensión ni generación de texto.
- Idioma limitado al alemán (de-DE); no se documentan otros idiomas.
- La fonemización depende de espeak-ng; el port espyak puede producir fonemas distintos y provocar errores de pronunciación en algunas palabras.
- No hay información publicada sobre sesgos, calidad subjetiva de la voz ni evaluación perceptual (MOS).
- Alucinación no aplica en el sentido textual, pero puede haber errores de pronunciación o prosodia no documentados.
- La licencia MIT permite uso comercial, pero se recomienda verificar los términos del release upstream (systemofapwne/piper-de-glados).
- El modelo tiene muy pocas descargas y nula interacción (0 likes), por lo que su validación en producción es limitada.
- No se especifican requisitos de versión de ONNX Runtime ni compatibilidad con otras herramientas fuera del ecosistema phoonnx.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_systemofapwne_piper-de-glados_de_DE-glados-low
- Upstream (systemofapwne/piper-de-glados): https://huggingface.co/systemofapwne/piper-de-glados/tree/main/de/de_DE/glados/low
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
