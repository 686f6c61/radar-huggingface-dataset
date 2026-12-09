# Selbyggen/nb-whisper-large-coreml

## Resumen

nb-whisper-large-coreml es una conversión de formato del modelo NbAiLab/nb-whisper-large, desarrollado por el National Library of Norway (NbAiLab), a Core ML para su uso con WhisperKit. No se trata de un modelo nuevo: los pesos y el comportamiento son los del modelo original, y el autor de la conversión (Selbyggen) lo publica para que pueda ejecutarse sobre el Apple Neural Engine en dispositivos con silicio de Apple. El modelo resultante está pensado para reconocimiento automático del habla en noruego (bokmål, nynorsk y noruego genérico) de forma local en Mac, iPhone e iPad.

La relevancia de esta ficha radica en que permite desplegar un modelo Whisper de gran tamano (la variante "large") íntegramente en el dispositivo, sin enviar audio a servicios externos, lo que resulta útil para aplicaciones de transcripción con requisitos de privacidad. Al estar basado en nb-whisper-large, hereda el ajuste específico para noruego realizado por NbAiLab sobre la arquitectura Whisper.

El repositorio ocupa 3,1 GB y se distribuye con licencia Apache 2.0, la misma del modelo original. La conversión se realizó con whisperkittools en precisión float16 y sin cuantización, y las pruebas integradas de conversión (codificador de audio y decodificador de texto frente a la referencia en PyTorch) se superaron según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) convertido a Core ML |
| Parametros totales | no disponible (variante "large" de Whisper; cifra exacta no indicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no confirmado en la informacion) |
| Tipos de cuantizacion | float16, sin cuantizacion |
| Idiomas soportados | noruego (no), bokmål (nb), nynorsk (nn) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (para WhisperKit); tokenizer compatible con openai/whisper-large-v3 |

## Arquitectura y entrenamiento

El modelo subyacente es NbAiLab/nb-whisper-large, un Whisper de la familia "large" ajustado por el National Library of Norway para reconocimiento del habla en noruego. Whisper es una arquitectura encoder-decoder de tipo transformer entrenada originalmente por OpenAI para transcripción y traducción de voz, y la variante nb-whisper-large parte de ese modelo base y se afina con datos en noruego.

Esta publicación concreta no entrena ni modifica los pesos: es una conversión de formato a Core ML realizada con whisperkittools mediante el comando `whisperkit-generate-model --model-version NbAiLab/nb-whisper-large`, en float16 y sin cuantización. Los ficheros `config.json` y `generation_config.json` se copian sin cambios del modelo original. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) en noruego: bokmål, nynorsk y noruego genérico.
- Transcripción de audio local en dispositivos con silicio de Apple (Mac, iPhone, iPad) mediante WhisperKit y el Apple Neural Engine.
- Uso del mismo tokenizer que openai/whisper-large-v3, lo que facilita la integración con herramientas compatibles con Whisper.
- Ejecución sin conexión: el audio no sale del dispositivo, según indica la model card.
- Integración en aplicaciones Swift mediante la API de WhisperKit (`WhisperKit.download` y `WhisperKit.transcribe`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio adicional ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones en local: la app Sagt usa este modelo para transcribir grabaciones y reuniones en Mac, iPhone e iPad sin enviar audio a la nube, lo que encaja con requisitos de privacidad y cumplimiento.
- Aplicaciones de notas de voz para usuarios noruegos: integración en apps iOS/macOS que convierten dictados en texto con soporte de bokmål y nynorsk, ejecutándose en el Neural Engine.
- Subtitulado de contenido audiovisual en noruego: generación de transcripciones para vídeos o pódcasts en un pipeline local en Mac, evitando costes de API y dependencia de conectividad.
- Herramientas de accesibilidad: transcripción en tiempo real o diferida de conversaciones para personas con dificultades auditivas, aprovechando el procesamiento en dispositivo.
- Investigación en lingüística noruega: transcripción de corpus orales (entrevistas, grabaciones de campo) con un modelo ajustado específicamente al noruego y ejecutable en portátiles Apple.
- Prototipado rápido en Swift: desarrolladores que quieran validar una funcionalidad de ASR en una app Apple pueden descargar el modelo con WhisperKit y probarlo sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo se ejecuta en el Apple Neural Engine y en memoria unificada de los chips de Apple. El repositorio ocupa 3,1 GB en float16.
- Hardware recomendado: dispositivos con silicio de Apple (series M1/M2/M3/M4 en Mac; chips A-series recientes en iPhone/iPad) compatibles con Core ML y el Neural Engine.
- GPU dedicadas (NVIDIA A100, H100, RTX 4090): no es el objetivo de esta conversión; para esas GPU habría que usar el modelo original en PyTorch.
- Despliegue: WhisperKit (librería Swift) sobre Core ML; no está pensado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Selbyggen/nb-whisper-large-coreml | variante large (cifra no disponible) | no disponible | no, nb, nn | Apache 2.0 | Core ML |
| NbAiLab/nb-whisper-large | variante large (cifra no disponible) | no disponible | no, nb, nn | Apache 2.0 | PyTorch/safetensors (no confirmado) |
| openai/whisper-large-v3 | variante large (cifra no disponible) | no disponible | multilingue | Apache 2.0 (según modelo original) | PyTorch/safetensors |

La diferencia principal frente a nb-whisper-large es el formato (Core ML frente a PyTorch) y el destino de ejecución (Apple Neural Engine frente a GPU/CPU convencional). Frente a whisper-large-v3, el modelo de NbAiLab está ajustado específicamente para noruego, mientras que whisper-large-v3 es multilingue genérico. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: cualquier limitación del modelo base NbAiLab/nb-whisper-large se hereda íntegramente.
- Sesgos: no documentados en la información disponible; al estar entrenado principalmente con datos noruegos, puede rendir peor en otras variedades o acentos.
- Riesgo de alucinación en la transcripción: propio de los modelos Whisper, especialmente con audio ruidoso o silencios; no se detalla en la model card.
- Limitaciones de idioma: solo noruego (no, nb, nn); no está pensado para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- Dependencia de plataforma: el formato Core ML limita su uso a ecosistema Apple; no es portable a GPU NVIDIA ni a servidores Linux sin reconvertir.
- La información sobre el modelo base (tokens de entrenamiento, dataset, benchmarks) no está incluida en esta ficha y debe consultarse en la model card de NbAiLab/nb-whisper-large.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Selbyggen/nb-whisper-large-coreml
- Modelo base: https://huggingface.co/NbAiLab/nb-whisper-large
- WhisperKit (GitHub): https://github.com/argmaxinc/WhisperKit
- whisperkittools (GitHub): https://github.com/argmaxinc/whisperkittools
- App Sagt: https://sagtapp.com/
- Tokenizer de referencia: https://huggingface.co/openai/whisper-large-v3
