# starsimpson/mms-tts-eus

## Resumen

mms-tts-eus es una exportación a ONNX del modelo facebook/mms-tts-eus, un sistema de síntesis de voz (text-to-speech) desarrollado originalmente por Meta dentro de la familia Massively Multilingual Speech (MMS). Se trata de un modelo VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) entrenado para generar audio a partir de texto en euskera, identificado por el sufijo "eus" del código ISO 639-3.

La aportación de esta ficha concreta no es un modelo nuevo, sino una conversión del checkpoint original de PyTorch a formato ONNX, publicada por el usuario starsimpson, con el objetivo de que pueda ejecutarse directamente en el navegador o en Node.js mediante la librería transformers.js. Esto reduce la barrera de despliegue para aplicaciones web que necesiten síntesis de voz en euskera sin depender de infraestructura de servidor.

El modelo resuelve un problema concreto: la disponibilidad limitada de sistemas TTS de calidad para lenguas de bajos recursos como el euskera. Al estar empaquetado en ONNX y orientado a transformers.js, es relevante para desarrolladores que quieran integrar lectura en voz alta en euskera en aplicaciones cliente ligeras. El repositorio es de tamaño reducido (aproximadamente 0,1 GB) y no presenta descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con aprendizaje adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (exportacion ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | euskera (por el codigo "eus" del identificador) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia MMS de Meta, que emplea la arquitectura VITS para síntesis de voz end-to-end. VITS combina un codificador de texto, un predictor de duración, un normalizador de flujo y un decodificador generativo entrenado con aprendizaje adversarial, lo que permite generar waveforms de audio directamente a partir de texto sin pipelines separados de alineamiento y vocoder. Esta ficha es una exportación ONNX del checkpoint original, por lo que la arquitectura y los pesos son los de facebook/mms-tts-eus.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino adicional en la información proporcionada. La model card de esta exportación es mínima y solo indica que se trata de una conversión para transformers.js. Para detalles de entrenamiento habría que consultar la documentación del modelo original de Meta.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en euskera.
- Generación de audio end-to-end mediante arquitectura VITS.
- Ejecución en navegador y Node.js gracias al formato ONNX y a transformers.js.
- Integración con la API de transformers.js para pipelines de text-to-audio.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.
- Capacidad multilingüe limitada al euskera según el identificador del modelo.

## Casos de uso

- Lectura en voz alta en aplicaciones web: integrar el modelo con transformers.js para que un sitio web lea contenido en euskera directamente en el navegador del usuario, sin enviar texto a un servidor.
- Accesibilidad para personas con discapacidad visual: proporcionar síntesis de voz en euskera en interfaces web o aplicaciones de escritorio, aprovechando que el modelo ONNX se ejecuta en cliente.
- Aplicaciones educativas de aprendizaje de euskera: generar pronunciaciones de texto para ejercicios de vocabulario y lectura, con despliegue ligero en entornos escolares sin GPU dedicada.
- Asistentes conversacionales locales: combinar el TTS con un modelo de lenguaje pequeño en el navegador para construir asistentes de voz en euskera con privacidad de datos.
- Prototipado rápido de productos de voz: al ser una exportación ONNX pequeña (0,1 GB), permite iterar en demos y pruebas de concepto sin infraestructura de servidor.
- Sistemas de anuncios o avisos automatizados: generar mensajes de voz en euskera para paneles informativos, transporte público o aplicaciones de domótica con requisitos de baja latencia y despliegue local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere que el modelo es ligero y podría ejecutarse en CPU.
- GPU recomendadas: no disponible; al ser un modelo pequeño en ONNX, probablemente funcione en CPU y en GPUs consumer, pero no hay datos oficiales.
- Compatibilidad con GPU consumer: no confirmada en la información disponible.
- Opciones de despliegue: transformers.js (navegador y Node.js); otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican a un modelo TTS VITS en ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| starsimpson/mms-tts-eus | VITS | Euskera | ONNX | no disponible | Hugging Face (transformers.js) |
| facebook/mms-tts-eus | VITS | Euskera | PyTorch | no disponible en la informacion | Hugging Face |
| Otros modelos MMS TTS por idioma | VITS | Varios | PyTorch / ONNX | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible, lo que impide confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo original facebook/mms-tts-eus.
- El modelo está orientado exclusivamente al euskera; no se documenta soporte para otros idiomas.
- Al ser una exportación ONNX de un modelo VITS, la calidad de la síntesis dependerá del checkpoint original y no se han publicado evaluaciones específicas de esta conversión.
- No hay información sobre sesgos, riesgo de alucinación en audio o limitaciones de pronunciación.
- El repositorio no registra descargas ni interacciones, por lo que su mantenimiento y soporte no están garantizados.
- Para producción, es recomendable validar la calidad del audio generado y la licencia antes de integrarlo en productos comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/starsimpson/mms-tts-eus
- Modelo original: https://huggingface.co/facebook/mms-tts-eus
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
