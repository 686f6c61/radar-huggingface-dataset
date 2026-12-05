# Phoonnx/glowtts-nl-rdh

## Resumen

Glow-TTS en neerlandés (`nl`) empaquetado en formato ONNX por Phoonnx para su uso dentro de la biblioteca de síntesis de voz `phoonnx`. El modelo original procede de Rhasspy (proyecto Larynx), publicado en su release v1.0 como `nl_rdh-glow_tts.tar.gz`, y aquí se redistribuye convertido a ONNX junto con el vocoder HiFi-GAN `hifigan-multi-vctk-small`. El autor del empaquetado es Phoonnx, no el autor del modelo original.

Se trata de un sistema TTS de dos etapas: Glow-TTS genera un espectrograma mel a partir de fonemas IPA producidos por el fonemizador gruut, y el vocoder HiFi-GAN convierte ese espectrograma en audio. No es un modelo de lenguaje ni un transformer generativo de texto: es un modelo acústico de síntesis de voz, con un tamaño de repositorio de 0,1 GB, lo que refleja su naturaleza compacta.

Su relevancia es práctica: permite añadir una voz neerlandesa de calidad razonable a asistentes de voz locales (OVOS/Mycroft) sin depender de servicios en la nube, con inferencia ONNX ligera. La licencia no está registrada en el repositorio, lo que condiciona su uso comercial hasta verificar el upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acústico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no documenta variantes) |
| Idiomas soportados | neerlandés (`nl`) |
| Licencia | other (sin licencia registrada; consultar upstream Rhasspy/Larynx) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis texto-a-voz basado en normalizing flows que aprende una correspondencia monotónica entre fonemas y frames de espectrograma mel, sin necesidad de alineamientos externos ni de un modelo autorregresivo. La entrada es una secuencia de fonemas IPA generada por gruut; la salida es un espectrograma mel que el vocoder HiFi-GAN `hifigan-multi-vctk-small` transforma en forma de onda de audio.

El modelo original fue entrenado por Rhasspy dentro del proyecto Larynx v1.0. No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, número de horas de audio, composición del dataset ni si hubo ajuste fino con RLHF o DPO (no aplicable en TTS de este tipo). La innovación destacable es la inferencia en dos etapas desacopladas y el empaquetado ONNX para ejecución local sin GPU dedicada.

## Capacidades

- Síntesis de voz en neerlandés a partir de texto escrito.
- Fonemización mediante gruut con alfabeto IPA, incluida en el extra `scriptconv[gruut]`.
- Generación de espectrogramas mel y conversión a WAV mediante vocoder HiFi-GAN.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución local en CPU vía ONNX Runtime (implícito en el formato ONNX).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No soporta visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz locales en neerlandés: integrar la voz `larynx/nl-rdh-glow_tts` en OVOS/Mycroft mediante `mycroft.conf` para respuestas habladas sin conexión a internet.
- Lectura de notificaciones y alertas en sistemas domóticos: el modelo sintetiza frases cortas con baja latencia al ejecutarse en ONNX sobre CPU.
- Accesibilidad para personas con discapacidad visual: convertir texto de pantalla a voz neerlandesa en aplicaciones de escritorio.
- Generación de audiolibros o contenido educativo en neerlandés: síntesis por lotes de párrafos mediante `voice.synthesize_wav` en un pipeline de scripts.
- Pruebas de integración de pipelines TTS: servir como voz de referencia en tests automatizados de sistemas de diálogo en neerlandés.
- Prototipado de interfaces conversacionales: validar flujos de voz en neerlandés antes de invertir en modelos TTS comerciales o de mayor tamaño.
- Sistemas empotrados o de bajo consumo: el tamaño de 0,1 GB y el formato ONNX permiten despliegue en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,1 GB) el modelo cabe holgadamente en memoria de cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU con soporte ONNX Runtime (RTX 4090, A100, H100) acelera la inferencia, pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos ~1 GB de memoria libre, incluidas GTX 1050 o superiores.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/glowtts-nl-rdh (este) | Glow-TTS + HiFi-GAN | nl | no aplica | other (sin registrar) | ONNX |
| Rhasspy Larynx nl_rdh-glow_tts (upstream) | Glow-TTS + vocoder | nl | no aplica | ver upstream | tar.gz (modelo original) |
| Otras voces Phoonnx Glow-TTS (p. ej. en, de) | Glow-TTS + HiFi-GAN | según voz | no aplica | other | ONNX |

No se dispone de datos de rendimiento comparativo (MOS, RTF) en la información proporcionada.

## Limitaciones y advertencias

- Licencia no registrada: el repositorio indica "other" sin especificar términos; es imprescindible verificar la licencia del release original de Rhasspy/Larynx antes de cualquier uso comercial.
- Solo neerlandés: no soporta otros idiomas, y la calidad fuera de ese idioma será nula.
- Dependencia del fonemizador gruut: errores en la normalización de texto o en la fonemización degradan directamente la calidad del audio.
- Modelo acústico antiguo (Larynx v1.0): la calidad natural y la expresividad son inferiores a las de modelos TTS neuronales recientes.
- Sin control de prosodia, emoción ni estilo: la síntesis es plana y limitada a una única voz.
- Riesgo de artefactos en el vocoder HiFi-GAN con espectrogramas fuera de distribución (frases muy largas o caracteres no soportados).
- No apto para generación de texto, código, razonamiento ni tareas de lenguaje: es exclusivamente un modelo TTS.
- Sin datos publicados de evaluación subjetiva (MOS) ni de robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Phoonnx/glowtts-nl-rdh
- Modelo upstream (release Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/nl_rdh-glow_tts.tar.gz
- Vocoder: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Biblioteca phoonnx: https://github.com/TigreGotico/phoonnx
- Biblioteca scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
