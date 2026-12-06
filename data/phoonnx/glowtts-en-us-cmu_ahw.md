# Phoonnx/glowtts-en-us-cmu_ahw

## Resumen

Glow-TTS en inglés estadounidense (en-US) con la voz `cmu_ahw`, empaquetado en formato ONNX por Phoonnx para su uso con la librería de síntesis de voz `phoonnx`. El modelo original es un Glow-TTS desarrollado por Rhasspy dentro del proyecto Larynx v1.0, un sistema de TTS neuronal ligero pensado para asistentes de voz locales. Phoonnx se limita a convertir los pesos originales a ONNX y a integrarlos en su ecosistema, de modo que puedan ejecutarse en Python y en el asistente OVOS.

Se trata de un modelo acústico que transforma fonemas (no texto directo) en un espectrograma mel, que después se convierte en audio mediante el vocoder HiFi-GAN `hifigan-multi-vctk-small`, también alojado en Hugging Face. El front-end de texto se delega en la librería `scriptconv`, que normaliza el texto y lo convierte a fonemas IPA mediante el fonemizador `GruutPhonemizer`. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja el tamaño compacto típico de los modelos Glow-TTS.

Su relevancia actual es la de un componente de infraestructura para TTS local de bajo coste: no requiere GPU, funciona en CPU y se integra en pipelines de asistentes de voz offline. No es un modelo de propósito general ni compite con los TTS neuronales grandes actuales, sino que cubre el nicho de síntesis determinista, rápida y ejecutable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acústico flow-based) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de TTS, sin contexto conversacional) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | other (sin licencia registrada; consultar el release upstream de Rhasspy) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder asociado | hifigan-multi-vctk-small |
| Tamaño del repositorio | ~0,1 GB |
| Librería de ejecución | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que aprende una correspondencia monotónica entre fonemas y frames de espectrograma mel sin necesidad de alineamientos externos, gracias a un mecanismo de atención monotónica y a la búsqueda de alineamiento más probable (MAS). La arquitectura combina un encoder de texto, un decoder autoregresivo inverso y un prior condicionado por el texto, lo que permite síntesis rápida y determinista por comparación con los TTS autoregresivos clásicos. El vocoder HiFi-GAN, en su variante multi-VCTK small, convierte el espectrograma mel en forma de onda.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o ajuste fino adicional. El modelo procede del release público de Larynx v1.0 de Rhasspy, un proyecto orientado a TTS de código abierto para asistentes locales. Phoonnx no ha reentrenado el modelo: solo ha realizado la conversión a ONNX y el empaquetado para su librería. La innovación técnica relevante es la integración con `scriptconv` y el fonemizador gruut, que resuelve la normalización de texto y la conversión a IPA antes de la inferencia.

## Capacidades

- Síntesis de voz en inglés estadounidense a partir de texto, con salida en formato WAV.
- Conversión interna de texto a fonemas IPA mediante gruut, incluyendo normalización de texto.
- Generación de espectrogramas mel con un modelo acústico Glow-TTS y síntesis de audio con HiFi-GAN.
- Ejecución en CPU sin necesidad de GPU, adecuada para dispositivos de bajos recursos.
- Integración con el asistente OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Uso programático en Python a través de `phoonnx.model_manager.TTSModelManager`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No es multilingüe: únicamente en-US.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS como módulo TTS para leer respuestas del asistente en tiempo real, sin depender de servicios en la nube y con latencia baja en CPU.
- Lectura de notificaciones y alertas en dispositivos embebidos: al ser un modelo ONNX de pequeño tamaño, puede ejecutarse en Raspberry Pi o similares para convertir mensajes de texto en audio.
- Accesibilidad: conversión de texto a voz para aplicaciones de lectura de pantalla o interfaces para personas con discapacidad visual, con una voz en inglés estadounidense predecible.
- Generación de audio para pruebas automatizadas: útil en pipelines de test de sistemas de reconocimiento de voz, donde se necesita sintetizar frases controladas en en-US.
- Prototipado de interfaces conversacionales: permite validar flujos de diálogo con audio real antes de invertir en un TTS comercial o en un modelo neuronal mayor.
- Síntesis por lotes de contenido en inglés: generación de audiolibros cortos, avisos o mensajes pregrabados donde no se requiere clonación de voz ni expresividad avanzada.
- Integración en sistemas de domótica: respuestas habladas para comandos de voz en el hogar, ejecutadas localmente y sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; el modelo está pensado para CPU. El repositorio completo ocupa ~0,1 GB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se requieren. Cualquier GPU compatible con ONNX Runtime puede acelerar la inferencia, pero no es un requisito.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/glowtts-en-us-cmu_ahw | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Hugging Face |
| Rhasspy Larynx en-us_cmu_ahw (original) | Glow-TTS + HiFi-GAN | en-US | tar.gz (upstream) | según release de Larynx | GitHub releases de Rhasspy |
| Piper (rhasspy/piper-voices) | VITS | múltiples | ONNX | MIT (mayoritariamente) | Hugging Face |

La comparación con Piper es la más directa: Piper es el sucesor práctico de Larynx dentro del ecosistema Rhasspy, con modelos VITS más modernos, licencias más claras y un catálogo de voces mucho mayor. El modelo de Phoonnx conserva la arquitectura Glow-TTS original de Larynx v1.0 y añade el empaquetado ONNX y la integración con `scriptconv`/gruut. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explícitamente que no hay licencia registrada y recomienda consultar el release upstream de Rhasspy antes de cualquier uso, especialmente comercial.
- Modelo monolingüe: solo sintetiza inglés estadounidense; no admite otros idiomas ni acentos.
- Entrada basada en fonemas: el texto debe pasar por el front-end de `scriptconv` con gruut; un uso directo sin ese pipeline puede producir errores de pronunciación.
- Calidad de voz limitada: al tratarse de un Glow-TTS de Larynx v1.0 con vocoder small, la naturalidad y expresividad son inferiores a las de TTS neuronales actuales.
- Riesgo de alucinación en TTS: puede producir pronunciaciones incorrectas en palabras fuera del vocabulario o en nombres propios, y artefactos en el audio.
- Sin soporte de clonación de voz ni control de estilo o emoción.
- Dependencia del vocoder externo `hifigan-multi-vctk-small`, que phoonnx descarga automáticamente; su disponibilidad es un requisito adicional.
- Repositorio con muy pocas descargas (85) y sin likes, lo que sugiere una validación comunitaria escasa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad objetiva (MOS u otras métricas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-cmu_ahw
- Vocoder asociado: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Release upstream de Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_ahw-glow_tts.tar.gz
