# NoxNotreve/whisperOnnx

## Resumen

whisperOnnx es una conversión a formato ONNX de un modelo Whisper, publicada por el usuario NoxNotreve en Hugging Face. El modelo procede del proyecto RTranslator, una aplicación de traducción en tiempo real desarrollada por niedev, y se distribuye empaquetado en un ZIP pensado para su uso con WhisperIME+, un teclado de entrada por voz para Android. No se trata, por tanto, de un modelo entrenado desde cero, sino de un artefacto de despliegue derivado de un Whisper original.

La relevancia de este repositorio es fundamentalmente práctica: ofrece los pesos en un formato optimizado para inferencia en dispositivos, lo que facilita la integración en aplicaciones móviles sin depender del ecosistema PyTorch. Al estar basado en Whisper, el modelo está orientado a reconocimiento automático del habla y, en su variante multilingüe original, a traducción de voz.

La información publicada es muy escasa: el repositorio tiene 0 descargas y 0 likes, no declara pipeline ni idiomas soportados, y la model card se limita a dos líneas que remiten al proyecto RTranslator. Cualquier dato sobre arquitectura concreta, tamaño de parámetros o contexto debe considerarse no disponible en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para reconocimiento de voz), convertido a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper trabaja con ventanas de audio de 30 s) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (empaquetado en ZIP) |

## Arquitectura y entrenamiento

El modelo deriva de Whisper, la familia de modelos de reconocimiento automático del habla de OpenAI basada en una arquitectura transformer encoder-decoder que procesa espectrogramas de audio en ventanas de 30 segundos. La conversión a ONNX busca eliminar la dependencia de PyTorch y permitir la ejecución con runtimes ligeros en dispositivos móviles y entornos embebidos, que es el contexto de uso de RTranslator y WhisperIME+.

No se dispone de información sobre el tamaño concreto del checkpoint (tiny, base, small, medium o large), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino o destilación. Tampoco se documenta el proceso de exportación a ONNX ni si se aplicaron optimizaciones adicionales como cuantización o fusión de operadores.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto), heredado de la arquitectura Whisper.
- Traducción de voz potencial, si el checkpoint subyacente es una variante multilingüe de Whisper.
- Ejecución mediante runtime ONNX, lo que permite inferencia sin PyTorch.
- Integración en aplicaciones Android a través de WhisperIME+.
- Soporte de tool calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades de visión o audio más allá del ASR: no disponible.

## Casos de uso

- Dictado por voz en Android: el paquete ZIP está preparado para integrarse en WhisperIME+, de modo que el usuario puede transcribir voz a texto en cualquier campo de entrada del sistema sin conexión.
- Traducción en tiempo real en conversaciones cara a cara: al proceder de RTranslator, el modelo encaja en flujos de traducción de voz entre interlocutores, combinado con módulos de traducción de texto.
- Aplicaciones de accesibilidad: transcripción local de audio para personas con dificultades auditivas o motoras, aprovechando que ONNX permite ejecución en dispositivo sin enviar audio a la nube.
- Subtitulado offline de grabaciones cortas: procesamiento de fragmentos de hasta 30 segundos con un runtime ONNX ligero en equipos sin GPU.
- Prototipado de pipelines de ASR en entornos embebidos: útil para validar integraciones en Raspberry Pi u otros dispositivos con recursos limitados, siempre que se confirme el tamaño del checkpoint.
- Investigación sobre exportación ONNX de Whisper: el artefacto sirve como referencia para estudiar cómo se comporta un Whisper convertido frente al original en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del tamaño del checkpoint Whisper subyacente, que no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; un Whisper tiny o base en ONNX podría ejecutarse en CPU, pero no hay datos que lo verifiquen.
- Opciones de despliegue: ONNX Runtime (principal), potencialmente con aceleración por CPU, GPU o NNAPI en Android.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 0,2 GB, lo que sugiere un checkpoint de tamaño pequeño o medio, aunque no se puede confirmar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| whisperOnnx (NoxNotreve) | no disponible | ventanas de 30 s (Whisper) | Apache 2.0 | ONNX | Hugging Face |
| Whisper original (OpenAI) | 39 M – 1,55 G según variante | ventanas de 30 s | MIT | PyTorch, safetensors | Hugging Face, OpenAI |
| faster-whisper (SYSTRAN) | mismas variantes que Whisper | ventanas de 30 s | MIT | CTranslate2 | Hugging Face, GitHub |
| whisper.cpp (ggerganov) | mismas variantes que Whisper | ventanas de 30 s | MIT | GGML | GitHub |

La comparación cuantitativa no es posible porque no se ha publicado el tamaño del checkpoint ni resultados de evaluación de esta conversión concreta.

## Limitaciones y advertencias

- Información insuficiente: no se documenta el tamaño del modelo, los idiomas soportados ni el proceso de conversión, lo que dificulta evaluar su idoneidad en producción.
- Procedencia derivada: al ser una conversión de un modelo de RTranslator, la calidad final depende del checkpoint original y de la fidelidad de la exportación a ONNX.
- Sesgos: no documentados; los modelos Whisper heredan sesgos de sus datos de entrenamiento, especialmente en acentos y variedades dialectales.
- Alucinación: Whisper es conocido por generar texto plausible en segmentos de silencio o ruido; no hay información sobre mitigaciones aplicadas en esta conversión.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del checkpoint Whisper original y de RTranslator antes de redistribuir.
- Mantenimiento: repositorio sin descargas ni actividad, creado y actualizado en la misma fecha, sin garantías de soporte.
- Idiomas: al no declararse, no se puede asumir soporte multilingüe; podría tratarse de una variante solo para inglés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NoxNotreve/whisperOnnx
- Proyecto RTranslator: https://github.com/niedev/RTranslator
