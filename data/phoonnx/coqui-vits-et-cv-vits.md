# Phoonnx/coqui-vits-et-cv-vits

## Resumen

El modelo `Phoonnx/coqui-vits-et-cv-vits` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, originalmente desarrollado por Coqui a partir de su release v0.8.0 y empaquetado por Phoonnx en formato ONNX para su uso con la librería `phoonnx`. El modelo convierte texto en estonio (`et-EE`) a audio inteligible, empleando una entrada basada en grafemas (caracteres del texto) en lugar de fonemas, lo que simplifica el front-end de procesamiento.

El modelo resuelve el problema de la síntesis de voz para el estonio, un idioma con relativamente pocos recursos en el ecosistema TTS open source. Su empaquetado en ONNX y su integración con la librería `phoonnx` lo hacen especialmente adecuado para despliegues ligeros y para su uso dentro del ecosistema OVOS (Open Voice OS), donde se integra mediante el plugin `ovos-tts-plugin-phoonnx`.

La relevancia actual del modelo reside en su licencia permisiva (BSD-3-Clause), su reducido tamaño de repositorio (0,1 GB) y su formato ONNX, que facilita la inferencia en entornos sin GPU dedicada. No obstante, se trata de un modelo con muy baja adopción (76 descargas, 0 likes) y sin benchmarks publicados, por lo que su evaluación debe realizarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (formato ONNX empaquetado) |
| Idiomas soportados | estonio (`et-EE`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en normalizing flows y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. El modelo original fue entrenado por Coqui y publicado en su release v0.8.0 de TTS. Phoonnx lo ha empaquetado en ONNX para su inferencia con su propia librería.

El modelo emplea una entrada basada en grafemas: el front-end de texto delega en `scriptconv`, que normaliza el texto y lo convierte en la entrada del modelo mediante `GraphemePhonemizer`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset (aunque la model card menciona Common Voice como fuente) ni sobre el uso de RLHF o DPO, técnicas no habituales en modelos TTS de esta generación.

## Capacidades

- Síntesis de voz a partir de texto en estonio (`et-EE`).
- Entrada basada en grafemas, sin necesidad de un diccionario fonético externo para el estonio.
- Generación de audio en formato WAV mediante la API de `phoonnx`.
- Integración con el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Inferencia en formato ONNX, apta para entornos sin GPU.
- No soporta tool calling, agentes, visión ni audio de entrada.
- No dispone de modo de razonamiento ni capacidades multilingües más allá del estonio.

## Casos de uso

- Asistentes de voz en estonio: el modelo puede integrarse en OVOS mediante el plugin `ovos-tts-plugin-phoonnx` para dotar de voz a asistentes domésticos en estonio, configurando la voz `coqui/et-cv-vits` en `mycroft.conf`.
- Lectura de textos en aplicaciones de accesibilidad: permite convertir artículos, noticias o documentos en audio para usuarios con discapacidad visual que consuman contenido en estonio.
- Sistemas de navegación o avisos por voz: su reducido tamaño (0,1 GB) y formato ONNX permiten desplegarlo en dispositivos embebidos para generar avisos hablados en estonio.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz en estonio para pruebas de concepto pueden usar el modelo con `pip install --pre phoonnx` sin infraestructura pesada.
- Generación de audiolibros o pódcast automatizados: el modelo puede sintetizar pasajes largos de texto en estonio, aunque sin control fino de prosodia más allá de lo que permite VITS.
- Investigación en TTS de bajos recursos: sirve como línea base para comparar con modelos más recientes en estonio, dado su carácter open source y su licencia permisiva.
- Integración en pipelines de CI/CD para pruebas de regresión de audio: el formato ONNX y la API de `phoonnx` permiten automatizar la generación de muestras de audio y verificar su integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo VITS empaquetado en ONNX de 0,1 GB, es probable que quepa en CPU y en GPUs de gama baja, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX sugiere que puede ejecutarse en CPU sin GPU dedicada.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `Phoonnx/coqui-vits-et-cv-vits` | VITS | estonio (et-EE) | no aplica | BSD-3-Clause | ONNX | Hugging Face (76 descargas) |
| Otros modelos VITS de Coqui | VITS | varios | no aplica | varía (a menudo MPL-2.0 o BSD) | varios | Hugging Face / GitHub Coqui |
| Modelos TTS multilingües (p. ej. XTTS) | variada | multilingüe | no aplica | varía | varios | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con Common Voice, puede heredar sesgos de representación del corpus.
- Riesgo de alucinación: en TTS, el equivalente es la generación de audio ininteligible o prosodia incorrecta ante texto fuera de dominio; no cuantificado.
- Limitaciones de contexto o idioma: el modelo solo soporta estonio (`et-EE`); no se garantiza un comportamiento correcto con otros idiomas o con texto con abundantes extranjerismos.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y sin endoso; debe conservarse el aviso de copyright.
- Advertencias para producción: la adopción es muy baja (76 descargas, 0 likes) y no hay benchmarks publicados; se recomienda evaluar la calidad de audio en el dominio concreto antes de desplegarlo.
- El modelo depende de la librería `phoonnx` en versión pre-release (`pip install --pre phoonnx`), lo que puede implicar inestabilidad de API.

## Enlaces

- [Hugging Face: Phoonnx/coqui-vits-et-cv-vits](https://huggingface.co/Phoonnx/coqui-vits-et-cv-vits)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección VITS de Phoonnx en Hugging Face](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
- [Modelo original Coqui TTS v0.8.0 (zip)](https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--et--cv--vits.zip)
