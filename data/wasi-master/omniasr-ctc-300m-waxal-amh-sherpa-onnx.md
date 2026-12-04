# wasi-master/omniasr-ctc-300m-waxal-amh-sherpa-onnx

## Resumen

omniasr-ctc-300m-waxal-amh-sherpa-onnx es una exportación del modelo de reconocimiento automático del habla (ASR) waxal-benchmarking/omniasr-ctc-300m-waxal-amh, publicada por el usuario wasi-master. El modelo original, entrenado por waxal-benchmarking, es un sistema CTC de aproximadamente 300 millones de parámetros orientado a la transcripción de audio en amhárico (amh), una de las lenguas del conjunto Waxal. Esta versión concreta ha sido convertida al formato sherpa-onnx (entrada de forma de onda cruda, salida de logits CTC) y cuantizada a int8, con el objetivo de ejecutar inferencia offline en dispositivos de gama baja.

La relevancia de esta ficha radica en su carácter práctico: no se trata de un modelo de investigación nuevo, sino de un artefacto de despliegue listo para usar con la librería sherpa-onnx, pensado para integrarse en aplicaciones como el teclado WM Keyboard en su función Offline Omnilingual. El repositorio ocupa 0,4 GB, lo que refleja la cuantización int8 y lo hace adecuado para entornos con recursos limitados.

No obstante, la información pública disponible es muy escasa: la model card es mínima, no se detallan idiomas soportados más allá del sufijo "amh", no hay benchmarks publicados en la información proporcionada y el modelo no registra descargas ni interacciones en Hugging Face en el momento de la consulta. Esta ficha se limita, por tanto, a lo que puede verificarse y marca explícitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) sobre modelo acústico de tipo transformer; detalles internos no disponibles |
| Parametros totales | Aproximadamente 300 millones (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; la ventana depende de la longitud del audio de entrada) |
| Tipos de cuantizacion | int8 (cuantización aplicada en la exportación a sherpa-onnx) |
| Idiomas soportados | Amhárico (amh), según el sufijo del nombre y el modelo base; no se detalla lista completa |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (exportación sherpa-onnx); el modelo base en safetensors no se incluye en este repo |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR con cabeza CTC de aproximadamente 300 millones de parámetros, entrenado por waxal-benchmarking para el conjunto de lenguas Waxal. La arquitectura interna exacta (número de capas, dimensión oculta, mecanismo de atención) no se detalla en la información proporcionada; la model card remite al paper arXiv:2606.02375 para los detalles de entrenamiento y evaluación. El nombre del modelo indica que la variante "amh" corresponde al amhárico.

La versión publicada por wasi-master no reentrena el modelo: lo exporta siguiendo el procedimiento habitual de sherpa-onnx para modelos Omnilingual ASR, es decir, acepta forma de onda cruda como entrada y devuelve logits CTC, y lo cuantiza a int8 para reducir el tamaño y permitir inferencia offline. No consta información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR). Toda la formación del modelo original corresponde a waxal-benchmarking.

## Capacidades

- Reconocimiento automático del habla en amhárico: transcripción de audio a texto mediante decodificación CTC.
- Entrada de forma de onda cruda: el modelo acepta audio sin extracción previa de características (fbank, MFCC), según el formato de exportación sherpa-onnx.
- Inferencia offline: diseñado para ejecutarse sin conexión en dispositivos, integrado en aplicaciones como WM Keyboard.
- Cuantización int8: reduce el coste computacional y de memoria para despliegue en hardware modesto.
- No consta soporte de tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento extendido; es un modelo exclusivamente ASR.
- Capacidades multilingües: limitadas al amhárico según la información disponible; no se documentan otros idiomas.

## Casos de uso

- Transcripción de voz en amhárico en teclados móviles: el modelo está pensado para la función Offline Omnilingual de WM Keyboard, permitiendo dictado por voz sin conexión en dispositivos Android de gama media.
- Subtitulado offline de contenido audiovisual en amhárico: al ejecutarse con sherpa-onnx en CPU, puede transcribir grabaciones o vídeos localmente sin enviar audio a la nube, lo que ayuda a cumplir requisitos de privacidad.
- Atención al cliente en lengua amhárica: transcripción de llamadas o mensajes de voz para su posterior procesamiento con NLP, siempre que se acepte la tasa de error del modelo en dominio telefónico (no documentada).
- Archivado y búsqueda de audio: indexación de grabaciones (entrevistas, reuniones, programas de radio) en amhárico para búsqueda por texto, usando la salida CTC como capa de transcripción.
- Investigación lingüística y de ASR de bajos recursos: evaluación de sistemas CTC cuantizados en lenguas africanas, comparando el rendimiento int8 frente al modelo base en safetensors.
- Aplicaciones de accesibilidad: dictado por voz para personas con movilidad reducida en entornos sin conectividad, aprovechando el tamaño reducido del repo (0,4 GB) y la inferencia en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER/CER, y la información proporcionada no contiene tablas comparativas. Para datos de evaluación del modelo base, se remite al paper arXiv:2606.02375 citado en la card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con cuantización int8 y ~300 M de parámetros, el peso de los pesos ronda los 0,3-0,4 GB, por lo que la memoria necesaria es modesta (del orden de 1 GB o menos en CPU).
- GPU recomendadas: no se especifican; el modelo está orientado a CPU mediante sherpa-onnx. Cualquier GPU con soporte ONNX Runtime podría usarse, pero no hay datos de rendimiento.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de memoria, aunque no hay validación publicada.
- Opciones de despliegue: sherpa-onnx (librería nativa del modelo); al ser ONNX, también podría ejecutarse con ONNX Runtime en otros entornos, aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos ASR (por ejemplo, Whisper o MMS), y no se dispone de métricas del modelo base en esta ficha. La comparación rigurosa requeriría los resultados del paper arXiv:2606.02375 y de evaluaciones independientes, que no constan.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado sobre un corpus específico (Waxal), puede presentar sesgos de dominio y de hablantes.
- Riesgo de alucinación: en ASR, el riesgo se manifiesta como transcripciones incorrectas o inventadas en audio ruidoso o con acentos no representados; no hay tasas de error publicadas.
- Limitaciones de contexto o idioma: el modelo está especializado en amhárico; no se garantiza su funcionamiento en otras lenguas. La longitud máxima de audio procesable no está documentada.
- Restricciones de licencia: cc-by-4.0 permite uso comercial con atribución; es necesario citar al autor original (waxal-benchmarking) y respetar los términos de la licencia.
- Caveat para producción: la cuantización int8 puede degradar la precisión frente al modelo base; no se han publicado comparativas de WER entre ambas versiones. El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción.
- La model card advierte que el modelo base "dice lo que es y no es para lo que está pensado"; conviene consultar esa card antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/wasi-master/omniasr-ctc-300m-waxal-amh-sherpa-onnx
- Modelo base: https://huggingface.co/waxal-benchmarking/omniasr-ctc-300m-waxal-amh
- Paper: https://arxiv.org/abs/2606.02375
