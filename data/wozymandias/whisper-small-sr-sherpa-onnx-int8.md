# wozymandias/whisper-small-sr-sherpa-onnx-int8

## Resumen

whisper-small-sr-sherpa-onnx-int8 es una exportación cuantizada a int8 del modelo de reconocimiento automático del habla rawmind/whisper-small-sr-distill-v3, un Whisper small destilado para serbio y croata. Lo publica el proyecto VIdim (ВИдим), una aplicación Android offline que describe el mundo por voz a personas ciegas o con baja visión. El modelo se distribuye en el formato ONNX propietario de sherpa-onnx, pensado para inferencia local en dispositivos móviles sin conexión.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso real de ASR en el borde (edge) con requisitos estrictos de privacidad, ya que ningún audio sale del teléfono; por otro, muestra el flujo habitual de adaptación de un Whisper small a una lengua de bajos recursos mediante destilación y posterior cuantización. El resultado son dos ficheros ONNX (encoder y decoder) más el vocabulario, con un total de aproximadamente 0,4 GB en el repositorio.

El modelo cubre serbio, croata y bosnio, y está pensado exclusivamente para esas lenguas: el propio autor advierte que su inglés es algo peor que el del Whisper small general, por lo que no debe emplearse como modelo multilingüe de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), exportado a ONNX y cuantizado a int8 |
| Parametros totales | no disponible (Whisper small tiene 244 M en su versión original; la model card no lo indica para esta exportación) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio propia de Whisper small, 30 s por segmento; la model card no lo explicita) |
| Tipos de cuantizacion | int8 (pesos cuantizados a 8 bits) |
| Idiomas soportados | sr (serbio), hr (croata), bs (bosnio) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (encoder y decoder separados) + tokens.txt para sherpa-onnx |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de OpenAI Whisper small: un transformer encoder-decoder con atención completa, entrenado originalmente para transcripción y traducción de voz. Sobre esa base, rawmind aplicó un proceso de destilación específico para serbio y croata (distill v3), del que esta ficha no dispone de detalles sobre volumen de datos, composición del corpus ni si hubo ajuste fino con RLHF o DPO. La model card del repositorio solo indica que se parte de la revisión 07561e38857987fd987d8c06541b943d0c9672d4 de rawmind/whisper-small-sr-distill-v3.

La aportación de VIdim es puramente de despliegue: conversión del checkpoint al formato sherpa-onnx (encoder y decoder ONNX independientes) y cuantización de pesos a int8 mediante su script tools/asr/export_sr_whisper.py. No se ha reentrenado ni modificado el modelo más allá de la conversión y la cuantización. Los ficheros resultantes son small-encoder.int8.onnx (112.413.411 bytes), small-decoder.int8.onnx (262.200.764 bytes) y small-tokens.txt (866.987 bytes), con sus hashes SHA-256 publicados.

## Capacidades

- Reconocimiento automático del habla (transcripción) en serbio, croata y bosnio.
- Inferencia totalmente offline en dispositivo, sin envío de audio a servidores.
- Formato optimizado para sherpa-onnx, lo que permite ejecución en Android y otras plataformas compatibles con ONNX Runtime.
- Modelo de tamaño reducido (repo de 0,4 GB) apto para almacenamiento y ejecución en teléfonos.
- No se documentan capacidades de traducción, diarización, marcas de tiempo por palabra, tool calling ni agentes.
- Capacidad multilingüe limitada a las tres lenguas eslavas del sur indicadas; el inglés es peor que en el Whisper small general.

## Casos de uso

- Aplicación de accesibilidad para personas ciegas: es el caso original de VIdim, donde el usuario formula preguntas por voz y el modelo transcribe en local para que la app describa el entorno, sin que el audio salga del dispositivo.
- Asistentes de voz offline en Android: integración mediante sherpa-onnx para dictado o comandos por voz en aplicaciones que no pueden depender de conectividad.
- Transcripción de reuniones y notas de voz en serbio, croata o bosnio en entornos con requisitos de privacidad (sanidad, legal, administración pública).
- Subtitulado local de contenido audiovisual en lenguas de los Balcanes occidentales, usando el modelo como motor ASR dentro de una pipeline de sherpa-onnx.
- Digitalización de archivos orales y corpus lingüísticos en serbio/croata/bosnio para investigación, con la ventaja de que el procesado puede hacerse en máquinas sin GPU.
- Sistemas de atención al ciudadano en dispositivos de bajo consumo: al ser int8 y ONNX, puede desplegarse en mini-PC o Raspberry Pi para transcripción en kioscos o puntos de información.
- Prototipado rápido de interfaces de voz en las tres lenguas sin necesidad de infraestructura cloud, gracias a los ficheros ya empaquetados para sherpa-onnx.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| FLEURS serbio (25 frases de test), WER | whisper-small-sr-sherpa-onnx-int8 | 19,8 % |
| FLEURS serbio (25 frases de test), WER | Whisper small general exportado por sherpa-onnx | 39,1 % |

Datos medidos el 2026-12-02 con el script tools/asr/sr_whisper_eval.py de VIdim. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los ficheros (unos 375 MB en total), la inferencia en CPU es viable y en GPU requeriría muy poca memoria.
- GPU recomendadas: no se especifican; el destino principal es CPU móvil (Android) mediante sherpa-onnx. Cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede ejecutarlo, pero está sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, con margen amplio; también en dispositivos sin GPU dedicada.
- Opciones de despliegue: sherpa-onnx (formato nativo), ONNX Runtime; no se proporcionan ficheros GGUF ni se mencionan vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-small-sr-sherpa-onnx-int8 (este) | no disponible (base Whisper small, 244 M) | 30 s por segmento (Whisper) | sr, hr, bs | CC BY-SA 4.0 | ONNX int8 |
| Whisper small general (export sherpa-onnx) | 244 M | 30 s por segmento | multilingüe | MIT (OpenAI) | ONNX |
| rawmind/whisper-small-sr-distill-v3 | no disponible (base Whisper small) | 30 s por segmento | sr, hr, bs | no disponible en esta ficha | safetensors / PyTorch (formato original) |

La comparación relevante es frente al Whisper small general: en FLEURS serbio, este modelo obtiene 19,8 % de WER frente al 39,1 % del general, a costa de un peor rendimiento en inglés. Frente a su modelo base (rawmind/whisper-small-sr-distill-v3), la diferencia es de formato y cuantización, no de calidad de reconocimiento declarada.

## Limitaciones y advertencias

- Rendimiento en inglés inferior al Whisper small general; el autor recomienda usarlo solo para serbio (y por extensión croata y bosnio).
- Evaluación limitada a 25 frases de FLEURS en serbio; no hay datos publicados para croata ni bosnio, lo que reduce la confianza en esas lenguas.
- Riesgo de alucinación típico de Whisper en audio ruidoso, silencios largos o habla no cubierta por el dominio de entrenamiento.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Modelo pequeño (Whisper small) con precisión int8: puede perder algo de exactitud frente al checkpoint original en float, aunque no se han publicado mediciones de esa diferencia.
- Sin soporte documentado de marcas de tiempo, diarización ni detección de idioma; es un motor ASR mono-función.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y mantenimiento muy limitados, sin garantías de soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/wozymandias/whisper-small-sr-sherpa-onnx-int8
- Modelo base: https://huggingface.co/rawmind/whisper-small-sr-distill-v3
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
- OpenAI Whisper (modelo original, MIT): no se incluye enlace en la información proporcionada.
