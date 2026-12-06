# Phoonnx/vits-sv-cv

## Resumen

Phoonnx/vits-sv-cv es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx para su uso con la librería ONNX phoonnx. El modelo está entrenado específicamente para sueco (`sv`) y utiliza como entrada los caracteres del texto (graphemes), sin necesidad de un front-end fonémico complejo. Su propósito es convertir texto en sueco en audio inteligible mediante un sintetizador neuronal de extremo a extremo.

El modelo se distribuye como un artefacto ONNX de aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues ligeros en entornos con recursos limitados, como asistentes de voz embebidos o sistemas OVOS. La relevancia actual radica en su integración con el ecosistema phoonnx y OVOS, que permite su uso como plugin TTS en asistentes de voz de código abierto sin necesidad de infraestructura de GPU dedicada.

Al tratarse de un modelo VITS clásico, no dispone de las capacidades de razonamiento o contexto de los modelos de lenguaje, sino que es un componente especializado en síntesis de voz para un único idioma. No se dispone de información sobre el número de parámetros ni la longitud de contexto en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuye como ONNX) |
| Idiomas soportados | sueco (`sv`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional, un decoder basado en normalizing flows y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. El modelo original fue entrenado por Coqui y publicado en la release v0.8.0 de su repositorio TTS, y posteriormente empaquetado por Phoonnx para su ejecución en ONNX.

El modelo utiliza como entrada los caracteres del texto (graphemes) mediante el `GraphemePhonemizer` de la librería scriptconv, que normaliza el texto y lo convierte en la secuencia de entrada del modelo. El dataset de entrenamiento es Common Voice en sueco, según se indica en las notas de licencia del modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que VITS no emplea estos métodos.

## Capacidades

- Síntesis de voz a partir de texto en sueco, con salida en formato WAV.
- Entrada basada en grafemas (caracteres), sin necesidad de transcripción fonémica manual.
- Integración como plugin TTS en OVOS mediante `ovos-tts-plugin-phoonnx`.
- Ejecución en ONNX, lo que permite inferencia en CPU sin GPU dedicada.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad monolingüe: únicamente sueco.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz en sueco: el modelo puede integrarse en OVOS como plugin TTS para generar respuestas habladas en sueco en asistentes domésticos de código abierto, gracias a su formato ONNX ligero y su licencia permisiva.
- Lectura de notificaciones y alertas: en sistemas embebidos o domésticos, el modelo puede sintetizar mensajes cortos en sueco con bajo consumo de recursos, al ocupar solo 0,1 GB.
- Accesibilidad para personas con discapacidad visual: permite convertir texto en sueco en audio para lectores de pantalla o aplicaciones de accesibilidad que requieran un TTS local sin dependencia de la nube.
- Prototipado de interfaces de voz: desarrolladores que necesiten validar un flujo de voz en sueco pueden usar el modelo con `pip install --pre phoonnx` y el `TTSModelManager` sin entrenar un modelo propio.
- Sistemas de información pública: kioscos o terminales que necesiten anunciar información en sueco de forma automatizada, con inferencia en CPU y sin coste por llamada a API.
- Integración en pipelines de CI/CD para pruebas de audio: el modelo puede generar audios de referencia en pruebas automatizadas de sistemas de voz, al ser determinista y ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo se ejecuta en ONNX y puede correr en CPU; el tamaño del repo es de 0,1 GB.
- GPU recomendadas: no disponibles; al ser un modelo ONNX ligero, no requiere GPU dedicada.
- Cabe en cualquier GPU consumer y en CPU convencional, dado su tamaño reducido (0,1 GB).
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecución ONNX en CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/vits-sv-cv | VITS | sueco | no disponible | BSD-3-Clause | ONNX | Hugging Face |
| Coqui TTS vits-sv-cv (upstream) | VITS | sueco | no disponible | BSD-3-Clause | PyTorch | GitHub Coqui |
| Otros VITS de la colección Phoonnx | VITS | varios | no disponible | BSD-3-Clause | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo sintetiza sueco; no soporta otros idiomas.
- Entrada basada en grafemas: puede tener dificultades con palabras extranjeras, siglas o números no normalizados, ya que no emplea un front-end fonémico complejo.
- Riesgo de alucinación acústica: como todo TTS neuronal, puede generar pronunciaciones incorrectas o artefactos en textos fuera del dominio de entrenamiento (Common Voice).
- Licencia BSD-3-Clause: permite uso comercial, pero requiere mantener el aviso de copyright y la cláusula de exención de responsabilidad; no se especifican restricciones adicionales.
- Dependencia de la librería phoonnx y scriptconv: el uso requiere instalar `pip install --pre phoonnx`, lo que puede limitar la portabilidad a otros entornos.
- No apto para tareas de razonamiento, código o matemáticas: es exclusivamente un modelo de síntesis de voz.
- No se dispone de información sobre sesgos de género, acento o calidad en voces específicas.

## Enlaces

- [Hugging Face: Phoonnx/vits-sv-cv](https://huggingface.co/Phoonnx/vits-sv-cv)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
- [Modelo upstream Coqui TTS v0.8.0](https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--sv--cv--vits.zip)
