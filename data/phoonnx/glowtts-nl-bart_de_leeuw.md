# Phoonnx/glowtts-nl-bart_de_leeuw

## Resumen

Glow-TTS neerlandés para la voz `bart_de_leeuw`, empaquetado en formato ONNX por Phoonnx a partir del modelo original publicado por Rhasspy dentro del proyecto Larynx (v1.0). Se trata de un modelo de síntesis de voz (text-to-speech) que convierte fonemas IPA generados por gruut en un espectrograma mel, que posteriormente se convierte en audio mediante el vocoder HiFi-GAN `hifigan-multi-vctk-small`. El repositorio pesa aproximadamente 0,1 GB y está pensado para su uso con la librería Python `phoonnx` y con el ecosistema de asistentes OVOS.

El modelo no es un LLM ni un transformer de texto: es un sistema TTS de dos etapas (acústica + vocoder) basado en la arquitectura Glow-TTS, un modelo normalizing flow con alineamiento monotónico por atención. Su relevancia actual es acotada: sirve para integrar una voz neerlandesa concreta en asistentes de voz autoalojados, sin dependencia de servicios en la nube y con un consumo de recursos muy bajo.

La información publicada es escasa: no se detallan parámetros, contexto ni composición del dataset de entrenamiento. La licencia figura como "other" sin especificar términos, y la model card recomienda consultar la release original de Larynx antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow con alineamiento monotónico) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por frase, sin ventana definida) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | neerlandés (`nl`) |
| Licencia | other (sin términos especificados; consultar upstream) |
| Formato de pesos | ONNX |
| Vocoder asociado | `hifigan-multi-vctk-small` (Phoonnx) |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que modela la distribución del espectrograma mel condicionada al texto fonemizado. A diferencia de los sistemas TTS autorregresivos, emplea un alineamiento monotónico mediante atención con máscara, lo que permite síntesis paralela y rápida en inferencia. La salida del modelo acústico es un espectrograma que se convierte en forma de onda con el vocoder HiFi-GAN multi-hablante `hifigan-multi-vctk-small`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de refinamiento como RLHF o fine-tuning perceptual. El modelo procede de la release v1.0 de Larynx de Rhasspy y ha sido únicamente reempaquetado a ONNX por Phoonnx; no se documentan cambios en los pesos ni reentrenamiento.

## Capacidades

- Síntesis de voz en neerlandés a partir de texto plano.
- Conversión de texto a fonemas IPA mediante el fonemizador gruut (integrado vía `scriptconv[gruut]`).
- Generación de espectrogramas mel y síntesis de audio final a través del vocoder HiFi-GAN.
- Integración como plugin TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Uso programático desde Python mediante `TTSModelManager` y el objeto `voice.synthesize_wav`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.
- No se documentan capacidades multilingües más allá del neerlandés.

## Casos de uso

- Asistentes de voz autoalojados en neerlandés: integración en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurando la voz `larynx/nl-bart_de_leeuw-glow_tts` en `mycroft.conf` para respuestas habladas sin depender de servicios cloud.
- Lectura de notificaciones y alertas en sistemas domóticos: el modelo sintetiza frases cortas con baja latencia y un consumo de recursos mínimo, adecuado para dispositivos de borde.
- Generación de audiolibros o contenido narrado en neerlandés: al procesar frase a frase, permite sintetizar textos largos concatenando segmentos.
- Pruebas de accesibilidad en aplicaciones neerlandesas: lectura en voz alta de interfaces, mensajes de error o contenido dinámico para usuarios con discapacidad visual.
- Prototipado de pipelines TTS: sirve como referencia para comparar la calidad de Glow-TTS frente a otros sistemas en tareas de conversión texto-voz en neerlandés.
- Investigación en fonética computacional: al aceptar fonemas IPA como entrada, permite experimentar con transcripciones controladas y estudiar el comportamiento del modelo ante variaciones fonéticas.
- Integración en sistemas de respuesta de voz interactiva (IVR) para mercados neerlandófonos, con despliegue local y sin coste por petición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio completo ocupa ~0,1 GB, por lo que la inferencia en CPU es viable.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) puede ejecutar el modelo con holgura, aunque no es necesario para uso en tiempo real.
- Cabe en GPU consumer: sí, con amplio margen; también funciona en CPU.
- Opciones de despliegue: librería `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `Phoonnx/glowtts-nl-bart_de_leeuw` | Glow-TTS + HiFi-GAN | neerlandés | other (sin especificar) | ONNX | Hugging Face, ~0,1 GB |
| Piper (rhasspy/piper-voices) | VITS | múltiples, incl. neerlandés | MIT (mayoría de voces) | ONNX | Hugging Face, amplia colección |
| Coqui TTS (voces neerlandesas) | Tacotron2/VITS | neerlandés | MPL 2.0 / según voz | PyTorch | GitHub, Hugging Face |
| Larynx v1.0 (original) | Glow-TTS | neerlandés | según release upstream | tflite/onnx | GitHub releases |

La comparación cuantitativa de parámetros y rendimiento no está disponible. Piper se considera la alternativa más directa por formato ONNX, licencia permisiva y soporte activo, aunque no se dispone de métricas objetivas para contrastar la calidad de esta voz concreta.

## Limitaciones y advertencias

- Licencia "other" sin términos especificados: no se puede garantizar el uso comercial sin revisar la release original de Larynx.
- Solo soporta neerlandés; no hay capacidades multilingües documentadas.
- La entrada debe pasar por el fonemizador gruut; textos con caracteres no normalizados pueden producir errores de pronunciación.
- No se documentan sesgos, pero al ser una voz única (bart_de_leeuw) la variedad prosódica y de hablante es limitada.
- Riesgo de artefactos en frases muy largas o con puntuación atípica; se recomienda segmentar por frases.
- No hay información sobre el dataset de entrenamiento, lo que impide evaluar cobertura fonética y posibles sesgos de pronunciación.
- El modelo acústico depende de un vocoder externo (`hifigan-multi-vctk-small`); la calidad final está condicionada por ambos componentes.
- Uso en producción: verificar la licencia upstream y validar la calidad perceptual en el dominio concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-nl-bart_de_leeuw
- Release original de Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/nl_bart_de_leeuw-glow_tts.tar.gz
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
