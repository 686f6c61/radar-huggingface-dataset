# wasi-master/omniasr-ctc-300m-waxal-mlg-sherpa-onnx

## Resumen

omniasr-ctc-300m-waxal-mlg-sherpa-onnx es una exportación al formato sherpa-onnx del modelo de reconocimiento automático del habla (ASR) waxal-benchmarking/omniasr-ctc-300m-waxal-mlg, un sistema CTC de aproximadamente 300 millones de parámetros entrenado por el equipo waxal-benchmarking y descrito en el paper arXiv:2606.02375. El modelo original forma parte de la familia Omnilingual ASR y está especializado en malgache (código ISO 639-3 "mlg"), una lengua hablada en Madagascar con recursos limitados en el ámbito del procesado de voz.

Esta variante concreta no introduce entrenamiento nuevo: toma los pesos del checkpoint f393bccf790f5ec04c35b55920b2d3bca0ce8ffa y los reempaqueta siguiendo el esquema de exportación de sherpa-onnx para Omnilingual ASR, es decir, entrada de forma de onda cruda y salida de logits CTC. Además, los pesos se cuantizan a int8 para su uso en WM Keyboard, la función Offline Omnilingual de un teclado de escritura. El repositorio ocupa 0,4 GB y se distribuye bajo licencia CC BY 4.0.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de despliegue de ASR en el borde (on-device) para una lengua de bajos recursos; por otro, ilustra el pipeline de conversión de un modelo de investigación a un artefacto consumible por una librería de inferencia ligera como sherpa-onnx. No se dispone de información sobre arquitectura interna detallada, composición del dataset ni métricas de evaluación en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (reconocimiento del habla), exportada para sherpa-onnx con entrada de forma de onda cruda y salida de logits CTC; detalles internos de la red no disponibles |
| Parametros totales | aproximadamente 300 millones (según el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de contexto textual) |
| Tipos de cuantizacion | int8 (cuantización aplicada en esta exportación) |
| Idiomas soportados | malgache (mlg), según el identificador del modelo; lista completa no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (librería sherpa-onnx); tamaño del repo 0,4 GB |
| Modelo base | waxal-benchmarking/omniasr-ctc-300m-waxal-mlg (commit f393bccf790f5ec04c35b55920b2d3bca0ce8ffa) |
| Pipeline | automatic-speech-recognition |
| Descargas / likes | 0 / 0 en el momento de la consulta |

## Arquitectura y entrenamiento

La información disponible indica que el modelo subyacente es un sistema ASR con cabecera CTC de unos 300 millones de parámetros, entrenado íntegramente por waxal-benchmarking y documentado en el paper arXiv:2606.02375. La model card de esta exportación no describe la arquitectura interna (número de capas, dimensión del modelo, tipo de encoder, mecanismo de atención ni tokenizador), por lo que esos detalles deben consultarse en la ficha del modelo base.

Esta variante concreta no incluye entrenamiento adicional: es una conversión de formato. El proceso seguido consiste en tomar el checkpoint original y exportarlo "the way sherpa-onnx exports Omnilingual ASR", es decir, con la forma de onda como entrada directa y los logits CTC como salida, y posteriormente cuantizar los pesos a int8 para reducir el tamaño y permitir la inferencia en el dispositivo dentro de WM Keyboard (función Offline Omnilingual). No se dispone de información sobre el número de tokens de audio utilizados en el entrenamiento original, la composición del corpus, ni si se aplicaron técnicas de aumento de datos o ajuste fino supervisado más allá del CTC.

## Capacidades

- Reconocimiento automático del habla (ASR) para malgache, con salida de transcripciones a partir de audio en forma de onda.
- Decodificación CTC, adecuada para alineamientos frame a frame y para integración en pipelines de inferencia ligeros.
- Inferencia offline en el dispositivo: el formato sherpa-onnx y la cuantización int8 están pensados para ejecución local sin conexión.
- Integración con teclados y aplicaciones de escritura por voz (uso declarado: WM Keyboard, función Offline Omnilingual).
- No se documentan capacidades de traducción, diarización, detección de idioma, puntuación automática ni salida con marcas de tiempo.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).
- Cobertura multilingüe: limitada al malgache según el identificador; no se confirma soporte de otras lenguas.

## Casos de uso

- Dictado por voz en malgache en el teclado WM Keyboard: el modelo se ejecuta offline con pesos int8 y decodificación CTC, lo que permite transcribir voz a texto sin enviar audio a servidores externos y preservar la privacidad del usuario.
- Subtitulado local de audio en malgache: integrado en una aplicación de escritorio o móvil mediante sherpa-onnx, puede generar transcripciones de grabaciones o vídeos para su revisión posterior.
- Transcripción de reuniones y notas de voz en entornos con conectividad limitada: al ser un modelo de 300 M de parámetros cuantizado a int8, cabe en dispositivos de gama media y evita la dependencia de la nube.
- Investigación en ASR para lenguas de bajos recursos: sirve como línea base reproducible para comparar con otros sistemas sobre malgache, dado que el modelo base está publicado y referenciado en un paper.
- Indexación y búsqueda de contenido audiovisual en malgache: la transcripción generada puede alimentar motores de búsqueda o sistemas de gestión documental que hasta ahora no cubrían esta lengua.
- Aplicaciones de accesibilidad: conversión de voz a texto para personas con dificultades motrices en Madagascar, ejecutándose localmente en el dispositivo sin coste de API.
- Evaluación de pipelines de exportación a sherpa-onnx: este repositorio es un ejemplo práctico de conversión de un modelo de investigación a un artefacto ONNX cuantizado, útil para equipos que quieran replicar el proceso con otros checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta exportación no incluye métricas de WER, CER ni comparaciones con otros sistemas; para datos de evaluación del modelo original debe consultarse la ficha de waxal-benchmarking/omniasr-ctc-300m-waxal-mlg y el paper arXiv:2606.02375.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,4 GB con pesos int8, por lo que la huella de memoria es del orden de cientos de megabytes; no se dispone de cifras oficiales de consumo en ejecución.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, un modelo de 300 M de parámetros cuantizado a int8 es viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque no hay validación publicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria libre; también es apto para CPU.
- Opciones de despliegue: sherpa-onnx (formato nativo del repositorio), con soporte para ejecución en CPU y en dispositivos móviles; otras alternativas como vLLM o TGI no aplican a un modelo ASR CTC de este tipo.
- Latencia y throughput estimados: no disponibles. Dependerán del hardware, de la duración del audio y de la implementación de decodificación CTC empleada.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con alternativas de la misma categoría (ASR para lenguas de bajos recursos). Los modelos ASR multilingües de referencia como Whisper (OpenAI) o MMS (Meta) cubren un espectro de lenguas mucho mayor, pero no se han publicado en la información proporcionada métricas que permitan comparar su rendimiento en malgache frente a este modelo. Se indica "no disponible" para los campos de rendimiento y contexto comparativos.

| Modelo | Parametros | Idiomas | Licencia | Formato | Rendimiento en malgache |
|---|---|---|---|---|---|
| omniasr-ctc-300m-waxal-mlg-sherpa-onnx | ~300 M | malgache (mlg) | CC BY 4.0 | ONNX int8 | no disponible |
| waxal-benchmarking/omniasr-ctc-300m-waxal-mlg (base) | ~300 M | malgache (mlg) | no disponible en esta ficha | safetensors (presumible) | no disponible |
| Whisper (OpenAI) | 39 M - 1,55 B según variante | ~99 idiomas | MIT | varios | no disponible |
| MMS (Meta) | ~1 B | >1000 idiomas | CC BY-NC 4.0 | varios | no disponible |

## Limitaciones y advertencias

- Modelo especializado en una única lengua (malgache); no debe esperarse un comportamiento correcto en otros idiomas.
- Al ser una conversión de formato con cuantización int8, puede existir una degradación de precisión respecto al checkpoint original en float; no se han publicado mediciones de esa pérdida.
- No se documentan sesgos conocidos, pero al tratarse de un corpus de una lengua de bajos recursos, la cobertura de acentos, registros y vocabulario puede ser limitada.
- Riesgo de alucinación y de transcripciones erróneas en audio con ruido, solapamiento de hablantes o vocabulario técnico no visto en entrenamiento.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero conviene revisar la licencia del modelo base y del corpus de entrenamiento antes de desplegarlo en producción.
- El repositorio registra 0 descargas y 0 likes, y fue creado en noviembre de 2026; no hay evidencia de uso en producción ni de validación comunitaria.
- La model card advierte explícitamente de que debe consultarse la ficha del modelo base para conocer "what the model is and is not meant for"; esta exportación no añade garantías propias.
- No se dispone de información sobre el tokenizador, el manejo de puntuación ni el formato exacto de las transcripciones de salida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wasi-master/omniasr-ctc-300m-waxal-mlg-sherpa-onnx
- Modelo base: https://huggingface.co/waxal-benchmarking/omniasr-ctc-300m-waxal-mlg
- Paper de referencia: https://arxiv.org/abs/2606.02375
- sherpa-onnx (librería de inferencia): no se ha incluido un enlace explícito en la información proporcionada
