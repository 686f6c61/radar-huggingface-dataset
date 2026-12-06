# Phoonnx/vits-piper_en_GB-alan-medium

## Resumen

`Phoonnx/vits-piper_en_GB-alan-medium` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx en formato ONNX para su uso con su librería de TTS homónima. El modelo original procede de Rhasspy, concretamente de la colección `piper-voices` en la variante `en/en_GB/alan/medium`, y corresponde a una voz masculina británica de calidad media dentro del ecosistema Piper.

El modelo resuelve el problema de la síntesis de voz local y offline en inglés británico: recibe texto, lo convierte a fonemas IPA mediante espeak-ng y genera audio WAV de forma determinista y ligera (el repositorio ocupa aproximadamente 0,1 GB). No es un modelo de lenguaje generativo ni un sistema multimodal; es un sintetizador acústico especializado que se integra en asistentes de voz como OVOS.

Su relevancia actual radica en que permite desplegar TTS de calidad razonable en hardware modesto, incluso en CPU, sin dependencia de servicios en la nube, y con una licencia MIT que facilita su uso comercial. La ficha se basa en la model card del autor y en los metadatos de Hugging Face; no se dispone de información sobre el entrenamiento original más allá de la referencia a Piper.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end text-to-speech) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantización | no disponible (pesos ONNX, presumiblemente float32 o float16) |
| Idiomas soportados | en-GB (inglés británico) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador acústico basado en flujos normalizadores y un vocoder HiFi-GAN integrado, todo entrenado de forma conjunta con pérdidas adversarias y de reconstrucción. Esta variante "medium" corresponde a la voz `alan` de Piper para inglés británico, entrenada por Rhasspy sobre el corpus de Piper Voices.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o ajuste fino preferencial; la model card no los documenta. La innovación destacable es el empaquetado para phoonnx: la entrada no es texto crudo sino fonemas IPA generados por espeak-ng (o por el port espyak), lo que exige un front-end de normalización de texto (scriptconv) antes de la inferencia.

## Capacidades

- Síntesis de voz a partir de texto en inglés británico (en-GB).
- Conversión de texto a fonemas IPA mediante espeak-ng como front-end.
- Generación de audio WAV directamente desde Python con la API de phoonnx.
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecución en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, agentes, razonamiento multi-paso ni visión.
- No es multilingüe: solo inglés británico.
- No dispone de modo "thinking" ni capacidades de audio de entrada.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona en `mycroft.conf` como módulo TTS y permite respuestas habladas sin conexión a internet, adecuado por su licencia MIT y su tamaño reducido.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: se puede invocar la API de phoonnx para sintetizar frases cortas en tiempo real en CPU, sin GPU dedicada.
- Audiolibros y contenido educativo en inglés británico: la voz `alan` medium ofrece una prosodia aceptable para narración de párrafos, con la salvedad de que la entrada debe normalizarse previamente.
- Sistemas de accesibilidad para personas con discapacidad visual: integración en lectores de pantalla que requieran una voz en-GB ligera y de código abierto.
- Pruebas automatizadas de pipelines de voz: al ser un modelo ONNX determinista y pequeño, sirve como referencia en tests de integración de sistemas TTS.
- Demos web interactivas: mediante phoonnx.js se puede ofrecer síntesis en el navegador sin servidor, útil para prototipos y validación de UX de voz.
- Kioscos y dispositivos embebidos: el reducido tamaño del repositorio (0,1 GB) y la inferencia en CPU permiten desplegarlo en hardware de bajo consumo con espeak-ng instalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,1 GB) se estima un consumo de memoria en el rango de cientos de MB, ejecutable en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) aceleraría la inferencia, pero no es necesario.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), OVOS mediante `ovos-tts-plugin-phoonnx`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/vits-piper_en_GB-alan-medium | VITS | en-GB | no aplica | MIT | ONNX | Hugging Face, phoonnx, OVOS |
| rhasspy/piper-voices (en_GB-alan-medium) | VITS | en-GB | no aplica | MIT | ONNX (original) | Hugging Face, Piper |
| Otras voces Piper en-GB (p. ej. `alba`, `northern_english_male`) | VITS | en-GB | no aplica | MIT | ONNX | Hugging Face, Piper |

La comparativa se limita al ecosistema Piper, ya que no se dispone de datos de benchmarks ni de modelos alternativos documentados en la información proporcionada. La diferencia principal frente al original de Rhasspy es el empaquetado y la integración con phoonnx y OVOS, no el modelo en sí.

## Limitaciones y advertencias

- Solo soporta inglés británico; no es multilingüe ni acepta otros idiomas.
- Requiere espeak-ng instalado para generar los fonemas; sin él, la calidad se degrada y algunas palabras pueden pronunciarse mal con el port espyak.
- No es un modelo de lenguaje: no razona, no responde preguntas ni mantiene conversaciones; solo sintetiza audio a partir de texto.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí puede producir prosodia incorrecta o pronunciaciones erróneas en palabras fuera del dominio de entrenamiento.
- No se documentan sesgos específicos, pero al ser una voz entrenada con un corpus concreto puede reflejar sesgos de pronunciación o de estilo del dataset original.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo original de Rhasspy y del corpus de entrenamiento subyacente.
- El modelo está empaquetado para phoonnx; su uso fuera de esa librería requiere adaptar la carga del ONNX y el front-end de fonemas.
- No se dispone de información sobre el número de parámetros ni sobre el rendimiento objetivo (MOS, latencia) en la documentación proporcionada.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Phoonnx/vits-piper_en_GB-alan-medium)
- [Modelo original en rhasspy/piper-voices](https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_GB/alan/medium)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Repositorio phoonnx.js](https://github.com/TigreGotico/phoonnx.js)
- [Demo de phoonnx.js](https://tigregotico.pt/demo)
