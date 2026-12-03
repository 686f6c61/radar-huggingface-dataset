# struan-assembly/hark-voice

## Resumen

hark-voice es un paquete de síntesis de voz (text-to-speech) distribuido como artefacto listo para producción, no como un modelo entrenado desde cero. Se trata de una exportación a ONNX del modelo Kokoro-82M v1.0 de hexgrad, empaquetada con la tabla de voces y los recursos léxicos del proyecto sherpa-onnx para su uso con el runtime sherpa-onnx. El autor del repositorio es struan-assembly, y el paquete se emplea como voz por defecto del sistema Hark para anuncios en radios de tienda.

El modelo subyacente, Kokoro-82M, es un modelo TTS compacto de aproximadamente 82 millones de parámetros, lo que lo sitúa en la gama baja de requisitos de cómputo y permite inferencia en CPU. La voz por defecto incluida es `af_heart`. El repositorio tiene un tamaño de 0,4 GB y se publica bajo licencia Apache-2.0.

Su relevancia práctica radica en que ofrece un pipeline TTS completo y autocontenido (pesos ONNX, tabla de voces, tokens y léxicos en inglés, más datos de espeak-ng) que puede desplegarse sin dependencias de frameworks de deep learning pesados, lo que simplifica el despliegue en dispositivos modestos. La información disponible sobre arquitectura interna, datos de entrenamiento y evaluación es limitada, ya que la model card se centra en el empaquetado y la atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M v1.0 exportado a ONNX (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | aproximadamente 82 M (segun el nombre del modelo base Kokoro-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye como model.onnx; no se detallan variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx), junto con voices.bin, tokens.txt y lexicos en ingles; empaquetado en hark-voice.tar.bz2 |

## Arquitectura y entrenamiento

El paquete se basa en Kokoro-82M v1.0 de hexgrad, un modelo de síntesis de voz de unos 82 millones de parámetros. La exportación a ONNX y la tabla de voces provienen del proyecto sherpa-onnx. No se detalla en la información disponible la arquitectura interna del modelo (tipo de decoder, mecanismo de alineación texto-audio, vocoder), ni el volumen o composición de los datos de entrenamiento, ni si se emplearon técnicas de ajuste como RLHF o DPO.

Como innovación práctica destacable, el empaquetado incluye todo lo necesario para la inferencia con sherpa-onnx: pesos ONNX, tabla de voces, tokens y léxicos en inglés, además de datos de espeak-ng. Se eliminaron los ficheros de chino para reducir el tamaño del paquete. El repositorio funciona como canal de distribución: los dispositivos Hark siguen la rama `main` y, cuando cambia, descargan la nueva voz y conmutan a ella.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto.
- Múltiples voces mediante la tabla de voces incluida; la voz por defecto es `af_heart`.
- Ejecución mediante el runtime sherpa-onnx, lo que permite despliegue ligero sin frameworks de deep learning pesados.
- Uso de léxicos en inglés y datos de espeak-ng para el procesamiento fonético.
- Capacidad multilingüe limitada al inglés (los ficheros de chino fueron eliminados).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Anuncios en radios de tienda: es el uso previsto por el autor; el paquete se descarga y actualiza automáticamente en los dispositivos Hark para emitir mensajes hablados.
- Avisos automatizados en comercio físico: integración en sistemas de megafonía para anuncios programados o dinámicos, aprovechando la inferencia ligera en CPU.
- Lectura de texto en aplicaciones de escritorio: al ser un modelo ONNX de 82 M, puede incorporarse en utilidades que conviertan texto en voz sin GPU.
- Sistemas de accesibilidad: narración de contenido para personas con discapacidad visual en entornos donde el inglés sea suficiente.
- Prototipado de asistentes de voz: base para experimentar con TTS en pipelines de sherpa-onnx antes de escalar a modelos mayores.
- Generación de locuciones para contenidos pregrabados: producción de audio en inglés para vídeos o tutoriales con requisitos de cómputo bajos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de unos 82 M de parámetros, es apto para ejecución en CPU.
- GPU recomendadas: no se especifican; no requiere GPU dedicada para funcionar.
- Cabe en GPU de consumo: previsiblemente sí, dado el reducido tamaño del modelo, aunque no se detallan requisitos concretos.
- Opciones de despliegue: sherpa-onnx (runtime previsto por el autor); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| hark-voice (Kokoro-82M ONNX) | ~82 M | no aplica | en | Apache-2.0 | Paquete TTS para sherpa-onnx, distribución ligera |
| Kokoro-82M (hexgrad) | ~82 M | no aplica | varios (segun model card original) | Apache-2.0 | Modelo base original; esta ficha no dispone de sus benchmarks |
| Alternativas TTS de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta inglés; los ficheros de chino se eliminaron del paquete.
- La licencia del paquete es Apache-2.0, pero los datos de espeak-ng incluidos son GPL-3.0, lo que puede condicionar la redistribución o el uso comercial combinado; conviene revisar la compatibilidad.
- No se documentan sesgos del modelo ni tasas de error de pronunciación; al ser una voz sintética, puede presentar artefactos en textos complejos o nombres propios.
- El repositorio se actualiza en la rama `main` y los dispositivos Hark descargan automáticamente la nueva voz; en producción conviene fijar una versión concreta para evitar cambios no controlados.
- No hay información sobre latencia, throughput ni calidad perceptual (MOS) que permita garantizar un rendimiento concreto en producción.
- No se documentan capacidades de control de prosodia, emoción ni clonación de voz.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/struan-assembly/hark-voice
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Proyecto sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Proyecto espeak-ng: https://github.com/espeak-ng/espeak-ng
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
