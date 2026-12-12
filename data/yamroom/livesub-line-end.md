# yamroom/livesub-line-end

## Resumen

livesub-line-end es un conjunto de modelos pequenos publicados por el usuario yamroom en Hugging Face, disenados para una tarea muy concreta dentro de los sistemas de subtitulado automatico: decidir donde puede terminar una linea de subtitulo en vivo. El modelo recibe texto de reconocimiento automatico del habla (ASR) sin puntuacion y, para cada token, estima tres probabilidades: P(corte de subtitulo), P(punto) y P(coma). De este modo se puede segmentar el flujo de transcripcion en lineas legibles sin depender de que el ASR produzca signos de puntuacion.

El repositorio incluye variantes para japones e ingles. La variante japonesa se afina a partir de ku-nlp/deberta-v2-*-japanese-char-wwm (licencia CC BY-SA 4.0) y la inglesa a partir de BERT de Google (licencia Apache-2.0). Los datos de entrenamiento son subtitulos manuales de YouTube extraidos de YODAS2 (espnet/yodas2.1, CC BY), usando solo texto.

Es relevante para desarrolladores que construyen pipelines de subtitulado en directo o post-proceso de transcripciones, porque resuelve un problema de formato que los modelos ASR habituales no cubren: la puntuacion y la segmentacion de lineas. El repo pesa 1,3 GB y los pesos se distribuyen en formato ONNX, lo que facilita el despliegue en entornos de inferencia ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2 para japones, BERT para ingles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | japones e ingles |
| Licencia | other (CC BY-SA 4.0 para la variante japonesa; Apache-2.0 de base para la inglesa) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en encoders transformer preentrenados: DeBERTa-v2 con tokenizacion por caracteres y whole word masking para japones, y BERT para ingles. Sobre estas bases se anade una cabeza de clasificacion token a token que produce tres probabilidades por token: corte de linea de subtitulo, punto y coma. No se trata de un modelo generativo, sino de un clasificador de etiquetas a nivel de token orientado a la segmentacion.

El entrenamiento se realizo con subtitulos manuales de YouTube procedentes de YODAS2 (espnet/yodas2.1, licencia CC BY), usando unicamente el texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de RLHF/DPO ni otras innovaciones tecnicas. La model card no detalla hiperparametros ni procesos de validacion.

## Capacidades

- Prediccion de corte de linea de subtitulo por token (P(caption break)).
- Prediccion de puntuacion basica por token: punto (P(full stop)) y coma (P(comma)).
- Procesamiento de texto ASR sin puntuacion para japones e ingles.
- Segmentacion de transcripciones en lineas legibles para subtitulado en vivo.
- No es un modelo generativo: no produce texto libre.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales (vision, audio).

## Casos de uso

- Subtitulado en directo: el modelo recibe el flujo de tokens del ASR y decide en que token cerrar cada linea de subtitulo, manteniendo lineas de longitud legible en pantalla.
- Post-proceso de transcripciones ASR: insertar puntos y comas en transcripciones sin puntuacion para mejorar la legibilidad de actas, entrevistas o podcasts.
- Segmentacion de subtitulos para video bajo demanda: dividir transcripciones largas en lineas con cortes naturales antes de generar ficheros SRT o VTT.
- Pipelines de accesibilidad: generar subtitulos en tiempo real para personas con discapacidad auditiva en retransmisiones de YouTube u otras plataformas.
- Herramientas de edicion de subtitulos: sugerir cortes de linea y puntuacion al editor humano, reduciendo el trabajo manual de formateo.
- Sistemas de traduccion automatica de subtitulos: segmentar primero el texto de origen en unidades con sentido para que la traduccion posterior respete los limites de linea.
- Analisis de transcripciones para mineria de texto: anadir puntuacion basica que facilite el procesamiento posterior (fraseo, busqueda, resumen).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de encoders BERT/DeBERTa pequenos y pesos ONNX, la huella deberia ser reducida, pero no se confirma en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tipo de arquitectura es plausible que quepa en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime es la via natural dado el formato de pesos; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de segmentacion y puntuacion de subtitulos con caracteristicas equiparables.

## Limitaciones y advertencias

- La licencia figura como "other"; la variante japonesa hereda CC BY-SA 4.0 y la inglesa se basa en BERT Apache-2.0, pero las condiciones exactas de uso comercial no estan detalladas en la model card.
- El modelo solo cubre japones e ingles; no se documentan otros idiomas.
- Esta especializado en texto ASR sin puntuacion; su uso fuera de ese dominio no esta validado.
- No es un modelo generativo: no debe esperarse que produzca texto, solo etiquetas por token.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un clasificador, el riesgo principal es una segmentacion o puntuacion incorrecta.
- No hay informacion sobre el numero de tokens de entrenamiento ni sobre validacion, lo que dificulta estimar su robustez en dominios distintos de YouTube.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de despliegues con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/yamroom/livesub-line-end
- Modelo base japones: https://huggingface.co/ku-nlp/deberta-v2-base-japanese-char-wwm (referenciado en la model card)
- Modelo base ingles: BERT de Google (https://huggingface.co/google-bert/bert-base-uncased)
- Dataset de entrenamiento: https://huggingface.co/datasets/espnet/yodas2.1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
