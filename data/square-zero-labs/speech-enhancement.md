# square-zero-labs/speech-enhancement

## Resumen

`square-zero-labs/speech-enhancement` es un repositorio de activos de inferencia en navegador para limpieza de voz (speech enhancement) a 48 kHz, publicado por square-zero-labs bajo licencia Apache 2.0. No es un modelo entrenado desde cero por el autor, sino un empaquetado de dos grafos ONNX de terceros: el grafo sin modificar Ceva DPDFNet2 HR y una versión cuantizada a 8 bits del checkpoint de navegador de Inworld Voice Isolator.

El repositorio está orientado a ejecución en WebGPU y en el navegador, con pesos troceados en shards direccionados por contenido para un worker de WebGPU. El tamaño total del repo es de aproximadamente 0,1 GB y el pipeline declarado es `audio-to-audio`.

Su relevancia es práctica: ofrece artefactos listos para integrar reducción de ruido y mejora de voz en aplicaciones web sin depender de servidores, aunque la documentación publicada es mínima y no incluye métricas de calidad ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para mejora de voz empaquetada como grafo ONNX (DPDFNet2 HR de Ceva e Inworld Voice Isolator); arquitectura interna detallada no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; frecuencia de muestreo 48 kHz) |
| Tipos de cuantizacion | 8 bits con group-32 (solo en la variante `inworld`); la variante `dpdfnet2` es el grafo original sin cuantizar |
| Idiomas soportados | no disponible (procesamiento de audio independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, con shards direccionados por contenido en la variante `inworld` |

## Arquitectura y entrenamiento

El repositorio contiene dos directorios con activos de inferencia. El directorio `dpdfnet2` incluye el grafo ONNX Ceva DPDFNet2 HR sin modificaciones, enlazado al repositorio `Ceva-IP/DPDFNet`. El directorio `inworld` contiene un repack a 8 bits con group-32 del checkpoint de navegador de Inworld Voice Isolator: las matrices densas se cuantizaron y se dividieron en shards direccionados por contenido para su uso en un worker de WebGPU. La atribución se documenta en `inworld/NOTICE`.

No se dispone de información sobre datos de entrenamiento, número de tokens o horas de audio, composición del dataset, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá del empaquetado y la cuantización descrita. Ambos artefactos están pensados para inferencia en navegador a 48 kHz.

## Capacidades

- Mejora de voz y limpieza de audio (speech cleanup) a 48 kHz.
- Reducción de ruido de fondo y aislamiento de voz, según la naturaleza de los modelos empaquetados (DPDFNet2 e Inworld Voice Isolator).
- Procesamiento de audio a audio (`audio-to-audio`) mediante ONNX Runtime.
- Ejecución en navegador con WebGPU (variante `inworld` preparada para un worker de WebGPU).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales distintas del audio.
- No se documenta capacidad multilingüe específica; el procesamiento de audio es independiente del idioma.

## Casos de uso

- Videollamadas en el navegador: integrar el grafo ONNX en una aplicación web para limpiar la señal de micrófono antes de enviarla, aprovechando la ejecución local con WebGPU y evitando enviar audio a un servidor.
- Grabación de podcast o voz en off en herramientas web: aplicar mejora de voz a 48 kHz sobre la pista capturada en el cliente antes de subirla, reduciendo ruido de fondo sin coste de servidor.
- Dictado y transcripción en el navegador: preprocesar el audio del micrófono antes de pasarlo a un motor de reconocimiento de voz, mejorando la relación señal-ruido en entornos ruidosos.
- Atención al cliente con voz sobre navegador: limpiar el audio del usuario en el cliente antes de enviarlo a un pipeline de ASR o a un agente conversacional, con la ventaja de privacidad al no salir el audio bruto del dispositivo.
- Edición de audio ligera en aplicaciones web: ofrecer una función de "limpiar voz" sobre clips cortos directamente en el navegador usando el modelo cuantizado a 8 bits.
- Evaluación y prototipado de pipelines de audio: comparar el grafo original DPDFNet2 HR con la variante cuantizada de Inworld en condiciones reales de navegador para decidir qué artefacto desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa aproximadamente 0,1 GB, por lo que el modelo cabe holgadamente en memoria de cualquier GPU moderna e incluso en memoria de navegador.
- GPU recomendadas: no se especifican; el diseño apunta a ejecución en navegador con WebGPU, por lo que cualquier GPU con soporte WebGPU (integrada o dedicada) es candidata.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo con WebGPU; no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web con WebGPU); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| square-zero-labs/speech-enhancement | Empaquetado ONNX de mejora de voz (DPDFNet2 HR + Inworld Voice Isolator 8-bit) | Audio a 48 kHz | Apache 2.0 | Hugging Face |
| Ceva-IP/DPDFNet | Modelo original de mejora de voz (grafo ONNX) | Audio; frecuencia no detallada en la información disponible | no disponible en la información proporcionada | Hugging Face |
| Inworld Voice Isolator | Modelo de aislamiento de voz | Audio; frecuencia no detallada en la información disponible | no disponible en la información proporcionada | Hugging Face |
| mrfakename/voice-isolator-wgsl | Checkpoint de navegador de Voice Isolator para WebGPU | Audio | no disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- La model card es mínima: no hay métricas de calidad, ni detalles de entrenamiento, ni guía de uso.
- El repositorio no entrena modelos propios; la calidad depende íntegramente de los modelos de terceros empaquetados (Ceva DPDFNet2 e Inworld Voice Isolator).
- La variante `inworld` está cuantizada a 8 bits con group-32, lo que puede introducir degradación respecto al checkpoint original; no se documenta el impacto medido.
- La variante `inworld` está preparada específicamente para un worker de WebGPU, por lo que su integración fuera de ese entorno puede requerir trabajo adicional.
- No se documentan sesgos, riesgos de alucinación (no aplica a un modelo de audio) ni limitaciones de idioma.
- Licencia Apache 2.0 para el empaquetado; deben respetarse las licencias y atribuciones de los modelos de origen (ver `inworld/NOTICE` y los repositorios enlazados).
- No se especifican requisitos mínimos de navegador ni de hardware para WebGPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/square-zero-labs/speech-enhancement
- Ceva DPDFNet (grafo ONNX de origen): https://huggingface.co/Ceva-IP/DPDFNet/tree/dd6818d00f50c836fed43a6243ebe49116de5964/onnx
- Checkpoint de navegador de Voice Isolator: https://huggingface.co/mrfakename/voice-isolator-wgsl/tree/1f1415ffe6d7070bdcd61ac9f353285bfa1f2bc4
- Inworld Voice Isolator: https://huggingface.co/inworld/voice-isolator/tree/9b0285b3fe8403aa8e2f1dbb2165a80a4294c970
