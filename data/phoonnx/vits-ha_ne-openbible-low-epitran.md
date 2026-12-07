# Phoonnx/vits-ha_ne-openbible-low-epitran

## Resumen

vits-ha_ne-openbible-low-epitran es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su proyecto Mimic 3 y empaquetado por Phoonnx para su biblioteca de inferencia ONNX. El modelo genera audio a partir de texto en hausa (código `ha`, variante `ha-NE`), un idioma de la familia chádica hablado principalmente en Nigeria y Níger. Resuelve el problema de la síntesis de voz de baja latencia en un idioma con recursos limitados, ofreciendo una alternativa libre y ejecutable en local para aplicaciones de asistencia por voz.

El modelo se distribuye en formato ONNX, lo que permite su despliegue en entornos sin GPU y en dispositivos de recursos modestos. Con un tamaño de repositorio de 0,1 GB, es un modelo compacto pensado para inferencia en tiempo real. La entrada de texto no es texto plano directo, sino fonemas IPA generados mediante el fonemizador Epitran, lo que condiciona tanto el preprocesado como la calidad de la síntesis.

Su relevancia actual radica en su integración con el ecosistema OVOS (Open Voice OS) y phoonnx, que facilita su uso como plugin de TTS en asistentes de voz de código abierto. Es, por tanto, una pieza de infraestructura para aplicaciones de voz multilingües de bajo coste, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantización | no disponible (pesos ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | hausa (ha-NE) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de reconstrucción y de confrontación. Este diseño permite generar audio de forma directa desde la secuencia de fonemas sin necesidad de un vocoder externo, lo que reduce la latencia y simplifica el despliegue. El modelo concreto se corresponde con la voz `ha_NE/openbible_low` del repositorio mimic3-voices de Mycroft AI, entrenada presumiblemente sobre un corpus de dominio bíblico (openbible) en hausa de Níger.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). La innovación técnica destacable es el uso de Epitran como fonemizador: el texto se normaliza y convierte a fonemas IPA antes de entrar al modelo, lo que exige instalar el extra `scriptconv[epitran]`. El empaquetado en ONNX por parte de Phoonnx es la aportación práctica principal, ya que permite ejecutar el modelo sin dependencias de PyTorch en producción.

## Capacidades

- Síntesis de voz a partir de texto en hausa (ha-NE), con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante Epitran, con normalización previa del texto.
- Inferencia en local y en CPU gracias al formato ONNX.
- Integración como plugin de TTS en OVOS mediante `ovos-tts-plugin-phoonnx`.
- Carga y gestión de voces a través de `TTSModelManager` de phoonnx.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada exclusivamente al hausa.

## Casos de uso

- Asistentes de voz de código abierto: el modelo se integra en OVOS como módulo TTS, permitiendo que un asistente doméstico responda en hausa con latencia baja gracias a la inferencia ONNX en CPU.
- Lectura de contenido textual en hausa: aplicaciones de accesibilidad que conviertan artículos o documentos a audio para usuarios con discapacidad visual en Nigeria y Níger.
- Sistemas de información pública: despliegue en quioscos o dispositivos de bajo coste que anuncien avisos en hausa sin conexión a internet.
- Prototipado de interfaces de voz: desarrolladores que necesiten una voz hausa libre para validar flujos de conversación antes de invertir en modelos comerciales.
- Educación y alfabetización: herramientas que lean material didáctico en hausa para entornos con conectividad limitada.
- Investigación en TTS de bajos recursos: el modelo sirve como referencia para comparar técnicas de fonemización (Epitran) y empaquetado ONNX en idiomas con pocos datos.
- Integración en pipelines de domótica: respuestas habladas en hausa dentro de sistemas de automatización del hogar basados en OVOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,1 GB) se estima un consumo de memoria muy bajo, inferior a 1 GB en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Si se usa GPU, cualquier modelo con soporte ONNX Runtime (RTX 4090, A100, H100) funcionaría sin aprovecharse plenamente.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos (Raspberry Pi, según el soporte de ONNX Runtime).
- Opciones de despliegue: ONNX Runtime a través de phoonnx; plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles; al ser un modelo VITS compacto en ONNX, se espera latencia de tiempo real o inferior en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-ha_ne-openbible-low-epitran | VITS | hausa (ha-NE) | ONNX | CC-BY-SA-4.0 | Hugging Face (Phoonnx) |
| Otras voces mimic3-voices (p. ej. en_US, es_ES) | VITS | varios | ONNX / otros | según voz | GitHub MycroftAI |
| Coqui TTS (modelos VITS multilingües) | VITS / otros | varios | PyTorch / ONNX | MPL-2.0 o según modelo | GitHub Coqui |
| Piper TTS | VITS | varios | ONNX | MIT (código) / según voz | GitHub rhasspy |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo sintetiza hausa (ha-NE); no admite otros idiomas ni cambios de voz.
- La entrada debe pasar por Epitran para generar fonemas IPA; texto plano sin fonemizar producirá resultados incorrectos.
- Al estar entrenado sobre un corpus bíblico (openbible), el dominio y el estilo prosódico pueden estar sesgados hacia ese registro.
- Riesgo de pronunciación incorrecta en palabras fuera del vocabulario o con ortografía no estándar.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribución y compartir obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No hay datos publicados sobre sesgos de género, dialecto o calidad perceptual (MOS).
- El modelo es antiguo dentro del ecosistema (Mycroft AI discontinuó su actividad), por lo que no se esperan actualizaciones.
- Para producción, conviene validar la calidad de la fonemización con Epitran en el vocabulario concreto de la aplicación.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-ha_ne-openbible-low-epitran
- Repositorio upstream (MycroftAI mimic3-voices): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/ha_NE/openbible_low
- phoonnx (librería de inferencia): https://github.com/TigreGotico/phoonnx
- scriptconv (normalización y fonemizadores): https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
