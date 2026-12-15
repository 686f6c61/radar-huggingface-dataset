# ramy-ai-voice-7k3q/kemetone-onnx

## Resumen

KemeTone ONNX es una conversión cuantizada a int8 y exportada a formato ONNX del modelo de síntesis de voz Rabe3/kemetone, orientado a texto-a-voz en árabe egipcio. Lo publica el usuario ramy-ai-voice-7k3q bajo licencia Apache 2.0 y está pensado para despliegues ligeros en CPU, con un tamaño total de repositorio de 0,1 GB. La arquitectura subyacente sigue el diseño Kokoro, dividido en tres grafos ONNX (encoder, cabeza del decodificador y generador del decodificador) junto con una matriz de estilos de voz.

El modelo resuelve la generación de audio a 24 kHz a partir de texto en árabe egipcio, incluyendo un módulo de G2P (grafema a fonema) específico para ese dialecto. Su relevancia radica en que ofrece inferencia en CPU con un consumo de cómputo medido de 0,13-0,14 segundos por segundo de audio en un único hilo, con un pico de RSS de 443-456 MB y un arranque en frío de 1,5-2 segundos, lo que lo hace adecuado para servicios contenedorizados con recursos limitados.

La cuantización int8 reduce el peso de los tres grafos ONNX a 62 MB, 34 MB y 29 MB respectivamente, más 0,5 MB para la matriz de estilos de voz (510 filas). No se dispone de información sobre el número de parámetros del modelo original ni sobre la longitud de contexto, ya que se trata de un modelo de TTS y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro (encoder + decoder head + decoder generator), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS) |
| Tipos de cuantizacion | int8 (QDQ ONNX) |
| Idiomas soportados | arabe egipcio (egyptian-arabic) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder_qdq.onnx, dec_head_q.onnx, dec_gen_q.onnx) + voice.npy + config.json |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Kokoro, un diseño de TTS de extremo a extremo dividido en tres etapas: un encoder que recibe identificadores de texto y estilo y produce representaciones de ASR, F0, N y duraciones; una cabeza de decodificador que combina ASR, F0, N y estilo para generar características; y un generador de decodificador que produce audio a 24 kHz a partir de características, estilo y F0. La exportación a ONNX se realizó remapeando weight_norm (parametrizations.weight.original0/1 a weight_g/weight_v) antes de la exportación, y el checkpoint es anterior al LayerNorm interno de kokoro 0.9.4, cuyos valores por defecto (weight 1, bias 0) coinciden con el layer_norm sin parámetros con el que se entrenó.

La cuantización a int8 se aplica sobre los tres grafos ONNX, con nombres de fichero que indican QDQ (quantize-dequantize). La matriz de estilos de voz (voice.npy) contiene 510 filas extraídas de voices/kemetone.pt. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica si el modelo original incorpora decodificación especulativa u otras innovaciones técnicas más allá del diseño Kokoro.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe egipcio a 24 kHz.
- Conversión de grafema a fonema (G2P) específica para árabe egipcio, incluida en el repositorio (carpeta kemetone/ y config.json con el vocabulario).
- Control de estilo de voz mediante la matriz voice.npy con 510 filas de estilo.
- Inferencia en CPU con un único hilo, con cómputo medido de 0,13-0,14 s por segundo de audio.
- Despliegue como servicio HTTP mediante contenedor Docker, con endpoint /healthz y /tts protegido por token (cabecera X-Token).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del árabe egipcio.

## Casos de uso

- Atención al cliente en árabe egipcio: el modelo puede generar respuestas de voz en dialecto egipcio para asistentes telefónicos o chatbots, con un consumo de memoria inferior a 500 MB que permite desplegarlo en contenedores pequeños.
- Servicios de accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces para personas con discapacidad visual en árabe egipcio, aprovechando la inferencia en CPU sin necesidad de GPU.
- Generación de contenido audiovisual: locuciones para vídeos, podcasts o audiolibros en dialecto egipcio, con la posibilidad de seleccionar entre 510 estilos de voz disponibles en voice.npy.
- Integración en pipelines de CI/CD para pruebas de voz: el endpoint /tts con autenticación por token permite automatizar la generación de muestras de audio en pruebas de integración.
- Despliegue en dispositivos con recursos limitados: el arranque en frío de 1,5-2 s y el pico de RSS de 443-456 MB lo hacen viable en entornos edge o contenedores con menos de 1 GB de RAM.
- Prototipado rápido de aplicaciones de voz: el formato ONNX y la cuantización int8 permiten ejecutar el modelo en entornos sin GPU, facilitando el desarrollo de demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento medidos por el autor son de inferencia en CPU: 0,13-0,14 s de cómputo por segundo de audio en un único hilo, pico de RSS de 443-456 MB con el servicio en ejecución y arranque en frío de 1,5-2 s.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (inferencia en CPU); el pico de RSS medido es de 443-456 MB.
- GPU recomendadas: no disponible; el modelo está optimizado para CPU.
- Cabe en GPU de consumo: no disponible; el formato ONNX int8 está orientado a CPU.
- Opciones de despliegue: Docker (Dockerfile incluido en el repositorio), servicio HTTP con endpoints /healthz y /tts, autenticación mediante variable de entorno KEMETONE_TOKEN y cabecera X-Token.
- Latencia y throughput estimados: 0,13-0,14 s de cómputo por segundo de audio en un hilo de CPU; arranque en frío de 1,5-2 s.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo original Rabe3/kemetone (Apache 2.0, revisión 9d65fab8cd71bc31a248e53bd18fe94941753aa6) es la referencia directa, pero no se han incluido datos de parámetros, contexto ni rendimiento de ese modelo en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado únicamente en árabe egipcio; no se ha documentado soporte para otros idiomas o dialectos.
- No se dispone de información sobre sesgos conocidos del modelo original ni sobre la composición del dataset de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero no se ha documentado la fidelidad de la síntesis ni la precisión del G2P en textos fuera del dominio de entrenamiento.
- La cuantización int8 puede introducir degradación en la calidad del audio respecto al modelo original en punto flotante; no se han publicado métricas comparativas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución al modelo original Rabe3/kemetone.
- El checkpoint es anterior a kokoro 0.9.4 y depende de que el LayerNorm interno mantenga los valores por defecto (weight 1, bias 0); cambios en versiones futuras de Kokoro podrían romper la compatibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ramy-ai-voice-7k3q/kemetone-onnx
- Modelo original: https://huggingface.co/Rabe3/kemetone
