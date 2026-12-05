# Phoonnx/styletts2-en_gh-poto_kokoro

## Resumen

styletts2-en_gh-poto_kokoro es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, desarrollado originalmente por GhanaNLP y empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo se distribuye como un checkpoint listo para ejecutarse en producción dentro del ecosistema phoonnx y del asistente de voz OVOS, sin necesidad de reconstruir el pipeline de entrenamiento.

El modelo está especializado en inglés de Ghana (en-GH) y toma como entrada fonemas en alfabeto IPA generados mediante espeak-ng, lo que lo hace adecuado para voces con acento ghanés y para aplicaciones de TTS en ese contexto lingüístico. Su tamaño de repositorio es de 0,4 GB, lo que indica un modelo compacto y desplegable en entornos con recursos limitados.

Es relevante ahora porque demuestra el patrón de empaquetado y distribución de modelos TTS en formato ONNX dentro de phoonnx, una librería que busca estandarizar la inferencia de voces StyleTTS2 y facilitar su integración en asistentes de voz de código abierto como OVOS. La licencia Apache 2.0 del modelo upstream permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; el empaquetado no detalla variantes) |
| Idiomas soportados | inglés de Ghana (en-GH) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería phoonnx) |

## Arquitectura y entrenamiento

StyleTTS2 es una arquitectura de síntesis de voz que combina un codificador de estilo y un decodificador basado en difusión para generar audio de alta calidad, con un discriminador de múltiples periodos durante el entrenamiento. El modelo aquí empaquetado proviene del checkpoint upstream `ghananlpcommunity/poto-tts-kokoro-gh`, desarrollado por GhanaNLP, y se distribuye como grafo ONNX para inferencia.

No se dispone de información sobre el número de horas de audio de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino específico. El front-end de texto utiliza espeak-ng para la fonemización a IPA; la model card advierte que el uso del port espyak puede producir diferencias fonéticas y errores de pronunciación en algunas palabras.

## Capacidades

- Síntesis de voz a partir de texto en inglés de Ghana (en-GH).
- Conversión de texto a fonemas IPA mediante espeak-ng antes de la inferencia.
- Generación de audio WAV a través de la API `synthesize_wav` de phoonnx.
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecución en formato ONNX, apta para despliegue en CPU sin GPU dedicada.
- No soporta tool calling, agentes, visión ni audio de entrada; es un modelo exclusivamente TTS.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se selecciona en `mycroft.conf` como módulo TTS y proporciona voz en inglés de Ghana para interacciones conversacionales del asistente.
- Síntesis de voz para contenido localizado en Ghana: útil para locuciones, audiolibros o avisos dirigidos a hablantes de inglés ghanés con acento nativo.
- Integración en aplicaciones Python: mediante `TTSModelManager` de phoonnx se puede generar audio WAV en un script sin infraestructura adicional.
- Sistemas de accesibilidad: lectura en voz alta de textos para usuarios con discapacidad visual en contextos donde el acento ghanés sea preferible.
- Despliegue en dispositivos de borde: al ser un modelo ONNX de 0,4 GB, puede ejecutarse en hardware modesto sin GPU.
- Prototipado de pipelines TTS: sirve como voz de referencia dentro de la colección StyleTTS2 de phoonnx para comparar calidad y latencia entre voces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser ONNX y de 0,4 GB, es probable la inferencia en CPU, pero no se confirma en la documentación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño reducido sugiere que cabría en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y espeak-ng como dependencia del front-end fonético.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| styletts2-en_gh-poto_kokoro (este) | StyleTTS2 | en-GH | Apache 2.0 | ONNX (phoonnx) | Hugging Face |
| Otras voces de la colección StyleTTS2 de Phoonnx | StyleTTS2 | variable | según upstream | ONNX (phoonnx) | Hugging Face |
| poto-tts-kokoro-gh (upstream) | StyleTTS2 | en-GH | Apache 2.0 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés de Ghana (en-GH); no es multilingüe.
- La fonemización depende de espeak-ng; el uso del port espyak puede provocar pronunciaciones incorrectas en algunas palabras, según advierte la model card.
- No se han publicado métricas de calidad (MOS, WER) ni benchmarks objetivos.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí puede haber artefactos acústicos o pronunciaciones erróneas en textos fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del upstream y conviene verificar la procedencia de los datos de entrenamiento originales.
- No hay información sobre sesgos de acento, género o variedad dialectal dentro del inglés ghanés.
- El modelo tiene pocas descargas (111) y ningún like, lo que indica validación comunitaria limitada.

## Enlaces

- [Hugging Face: Phoonnx/styletts2-en_gh-poto_kokoro](https://huggingface.co/Phoonnx/styletts2-en_gh-poto_kokoro)
- [Upstream: ghananlpcommunity/poto-tts-kokoro-gh](https://huggingface.co/ghananlpcommunity/poto-tts-kokoro-gh)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección StyleTTS2 de Phoonnx](https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7)
