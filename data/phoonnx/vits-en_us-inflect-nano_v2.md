# Phoonnx/vits-en_us-inflect-nano_v2

## Resumen

vits-en_us-inflect-nano_v2 es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por owensong bajo el nombre inflect-nano-v2 y empaquetado por Phoonnx para su biblioteca de inferencia ONNX. El modelo convierte texto en ingles estadounidense en audio, tomando como entrada fonemas en alfabeto IPA generados mediante espeak-ng, y esta disenado para ejecutarse de forma ligera en entornos de produccion y asistentes de voz.

La relevancia de este empaquetado radica en su integracion con el ecosistema OVOS (Open Voice OS) y con la biblioteca phoonnx, que permite desplegar la voz como plugin de TTS en asistentes de voz de codigo abierto. El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y su naturaleza "nano" sugiere un diseno compacto orientado a baja latencia y bajo consumo de recursos.

No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto ni los datos exactos de entrenamiento en la documentacion proporcionada. El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos podrian no estar alojados o que la informacion esta incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles estadounidense (en-us) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. VITS genera waveforms directamente a partir de fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el pipeline de inferencia.

La entrada del modelo son fonemas en alfabeto IPA generados por espeak-ng. El front-end de texto de phoonnx utiliza la biblioteca scriptconv, que normaliza el texto y lo convierte a fonemas mediante EspeakPhonemizer. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no detalla el proceso de entrenamiento upstream.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense.
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite un control preciso de la pronunciacion.
- Generacion directa de waveform sin vocoder externo, gracias a la arquitectura VITS.
- Integracion como plugin de TTS en OVOS mediante ovos-tts-plugin-phoonnx.
- Ejecucion en navegador a traves de phoonnx.js con entrada espeak o unicode.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra como plugin de TTS en mycroft.conf, permitiendo que un asistente de codigo abierto sintetice respuestas habladas en ingles con baja latencia.
- Lectura de notificaciones y alertas: al ser un modelo "nano", puede generar audio corto para notificaciones de sistema, correos o mensajes sin consumir recursos significativos.
- Accesibilidad web: mediante phoonnx.js, se puede integrar en el navegador para leer contenido de paginas web a usuarios con discapacidad visual, con la ventaja de que la inferencia ocurre en el cliente.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan una voz en ingles para probar un flujo de dialogo pueden desplegar el modelo rapidamente con pip install y espeak-ng.
- Generacion de audio para contenido educativo: sintesis de lecciones o material de aprendizaje de ingles con pronunciacion controlada mediante fonemas IPA.
- Pruebas de regresion en pipelines de TTS: al ser un modelo ligero y determinista en su front-end, es util para validar pipelines de sintesis en CI/CD antes de desplegar voces mas pesadas.
- Sistemas embebidos y edge computing: el formato ONNX y el tamano reducido permiten ejecutar la voz en dispositivos con recursos limitados, como Raspberry Pi, siempre que se instale espeak-ng.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo "nano" en formato ONNX, se espera un consumo bajo, pero no se proporcionan cifras.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: probable en RTX 4090 y gamas inferiores, pero no confirmado por el autor.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Parametros |
|---|---|---|---|---|---|
| vits-en_us-inflect-nano_v2 | VITS | en-us | Apache 2.0 | ONNX | no disponible |
| Piper (voces en_us) | VITS | multiidioma | MIT | ONNX | variable por voz |
| Coqui TTS (VITS) | VITS | multiidioma | MPL 2.0 | PyTorch/ONNX | variable |
| Kokoro | StyleTTS2 | multiidioma | Apache 2.0 | ONNX | 82M |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales y de licencia.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense; no se documentan otros idiomas.
- La entrada debe ser texto normalizado y fonemizado con espeak-ng; si se usa espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No se dispone de informacion sobre sesgos en el dataset de entrenamiento ni sobre la diversidad de voces.
- Riesgo de alucinacion acustica o artefactos en la sintesis no documentado por el autor.
- El repositorio muestra 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que podria indicar que los pesos no estan disponibles o que la informacion esta incompleta; verificar antes de usar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor del empaquetado no garantiza la procedencia ni los derechos del modelo upstream; se recomienda revisar la licencia de owensong/inflect-nano-v2-onnx.
- No se documentan limitaciones de longitud de texto; el modelo podria degradarse en entradas muy largas, aunque no hay datos al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-inflect-nano_v2
- Modelo upstream: https://huggingface.co/owensong/inflect-nano-v2-onnx
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
