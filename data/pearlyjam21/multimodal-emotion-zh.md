# pearlyjam21/multimodal-emotion-zh

## Resumen

Multimodal emotion (face + voice + Traditional Chinese text) es un conjunto de tres clasificadores de emociones de pequeno tamano mas una regla de fusion tardia, publicado por el usuario pearlyjam21 en Hugging Face. No es un modelo generativo ni un transformer de gran escala: es un paquete de inferencia orientado a un caso de uso muy concreto, dotar de percepcion emocional basica al robot social Reachy Mini Wireless, cuyo ordenador de a bordo es una Raspberry Pi CM4. Por eso todos los componentes se exportan a ONNX y se ejecutan en CPU con ONNX Runtime, sin necesidad de PyTorch.

El sistema combina tres ramas independientes: una red MobileNetV3-Large para expresion facial (17 MB), un estudiante compacto ECAPA-TDNN de 1,9 millones de parametros para emocion en voz (7,6 MB) y un fine-tune de bert-base-chinese cuantizado a int8 dinamico para texto en chino tradicional (98 MB). Una regla de fusion log-lineal ponderada combina las distribuciones por frase hablada, con pesos 0,9 : 0,5 : 0,3 para texto, cara y voz respectivamente.

Su relevancia es acotada pero ilustrativa: demuestra como encadenar detectores ligeros (YuNet, Silero VAD) con clasificadores pequenos para construir una capacidad multimodal completa en menos de 125 MB y sin GPU. La contrapartida es que el rendimiento en conversacion natural es bajo (UAR cercano al azar en MELD) y la licencia es mixta y solo para investigacion, lo que limita su uso en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres clasificadores independientes (MobileNetV3-Large, ECAPA-TDNN compacto, BERT-base chino) con fusion tardia log-lineal |
| Parametros totales | No disponible de forma agregada; ECAPA-TDNN: 1,9 M; BERT-base-chinese: ~102 M (aproximado, no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens para la rama de texto; audio en ventanas de 2 s a 16 kHz; imagen 112x112 |
| Tipos de cuantizacion | int8 dinamico (rama de texto); fp32 para cara y voz (el int8 de cara fue descartado por perdida de calidad) |
| Idiomas soportados | zh (chino tradicional, rama de texto), en (voz y cara); etiquetas de salida en siete clases |
| Licencia | mixed-research-use (other), solo investigacion |
| Formato de pesos | ONNX (face/fer_mobilenetv3_fp32.onnx, face/face_detection_yunet_2023mar.onnx, speech/ser_ecapa_v3.onnx, text/text_bert_zh_int8.onnx, asr/silero_vad.onnx) |

## Arquitectura y entrenamiento

La rama facial es una MobileNetV3-Large entrenada sobre imagenes FER2013 con etiquetas suaves FER+, que recibe recortes de cara en escala de grises de 112x112 replicados a RGB y normalizados con estadisticas ImageNet. La deteccion de cara corre a cargo de YuNet (OpenCV Zoo) con un 10 % de padding, valor elegido empiricamente porque con 30 % la precision cae de 59,5 % a 47,0 % en el conjunto EmotionNet6. La rama de voz es un estudiante ECAPA-TDNN compacto destilado, que procesa 2 s de audio a 16 kHz con log-mel de 80 bandas y normalizacion por enunciado. La rama de texto es un fine-tune de bert-base-chinese con cuantizacion int8 dinamica, limitado a 128 tokens.

La fusion es una pooling log-lineal ponderada: cada rama se calibra como softmax(logits / T) con temperaturas T_face = 6,46, T_speech = 1,0 y T_text = 1,0, y la distribucion final es p proporcional a exp(sum w_b log p_b) con pesos 0,9 : 0,5 : 0,3. La fusion se ejecuta una vez por frase detectada por Silero VAD; la cara se promedia sobre los fotogramas vistos durante la frase y las ramas sin evidencia se descartan renormalizando pesos, de modo que una rama ausente nunca se interpreta como "neutral". Los pesos se ajustaron a mano sobre el robot, no sobre un conjunto de validacion independiente, y la temperatura del texto no esta validada por falta de un dataset que alinee las tres modalidades.

## Capacidades

- Clasificacion de emociones faciales en siete clases: neutral, happy, sad, angry, surprise, fear y disgust.
- Reconocimiento de emocion en voz a partir de enunciados cortos de 2 s.
- Clasificacion de emocion en texto escrito en chino tradicional, hasta 128 tokens.
- Deteccion de cara con YuNet y deteccion de actividad de voz con Silero VAD como componentes auxiliares.
- Fusion multimodal por frase con descarte de ramas sin evidencia.
- Ejecucion integra en CPU con ONNX Runtime, sin dependencia de PyTorch.
- Integracion con el robot Reachy Mini Wireless mediante la libreria reachy_mini_multimodal_emotion.
- No soporta generacion de texto, tool calling, agentes, vision general ni audio mas alla de la clasificacion emocional.
- El reconocimiento de voz no esta incluido: la app descarga SenseVoice-Small int8 por separado.

## Casos de uso

- Robot social de escritorio: el paquete se ejecuta en la Raspberry Pi CM4 de un Reachy Mini para modular reacciones (gestos, movimiento de cabeza) segun la emocion detectada en la frase del interlocutor, sin depender de la nube.
- Investigacion en interaccion humano-robot: permite experimentar con fusion multimodal de bajo coste y comparar el efecto de pesos y temperaturas en estudios de percepcion afectiva.
- Prototipado de interfaces empaticas: util para validar rapidamente si una combinacion cara + voz + texto aporta senal util antes de invertir en modelos mayores.
- Analisis de videos de emocion actuada: las ramas de cara y voz rinden razonablemente en corpus como CREMA-D (UAR fusionado de 59,2), utiles para demos y evaluaciones controladas.
- Clasificacion de textos cortos en chino tradicional: la rama de texto alcanza 91,5 % de accuracy y macro-F1 0,903 en su split de evaluacion, suficiente para etiquetado auxiliar de resenas o mensajes breves en ese idioma.
- Educacion y divulgacion: ejemplo didactico completo de pipeline ONNX con VAD, deteccion facial y fusion probabilistica, replicable en hardware de bajo consumo.
- No es adecuado para moderacion de contenido, diagnostico clinico ni analisis de llamadas reales, dado su rendimiento cercano al azar en conversacion natural.

## Benchmarks y rendimiento

| Rama / conjunto | Metrica | Resultado |
|---|---|---|
| Cara, FER+ PublicTest | Accuracy / macro-F1 | 83,6 % / 0,754 |
| Cara, EmotionNet6 (496 recortes reales) | Accuracy / macro-F1 | 59,5 % / 0,607 |
| Cara, EmotionNet6 con padding 30 % | Accuracy | 47,0 % |
| Voz v3, ESD Mandarin (spk 0010) | UAR | 70,1 |
| Voz v3, ESD English (0011-12) | UAR | 56,6 |
| Voz v3, CREMA-D (9 actores) | UAR | 67,0 |
| Voz v3, MELD test (azar 14,3 %) | UAR | 23,5 |
| Texto int8, Chinese-MEDD + fear (n=632) | Accuracy / macro-F1 | 91,5 % / 0,903 |
| Texto fp32, mismo split | Accuracy / macro-F1 | 91,9 % / 0,907 |
| Fusion voz v2 + cara, CREMA-D | UAR voz / cara / fusionado | 55,9 / 30,3 / 59,2 |
| Fusion voz v2 + cara, MELD | UAR voz / cara / fusionado | 15,9 / 16,0 / 17,0 |

No existe evaluacion publicada de las tres ramas combinadas. El resultado de FER+ es ligeramente optimista porque ese split tambien se uso para seleccionar el checkpoint.

## Requisitos de hardware

- VRAM: no aplica; todo el pipeline corre en CPU con ONNX Runtime.
- Huella en disco: aproximadamente 125 MB para los cinco ficheros ONNX, mas el modelo SenseVoice-Small int8 descargado aparte para la transcripcion.
- Hardware objetivo: Raspberry Pi CM4 integrada en Reachy Mini Wireless; funciona tambien en cualquier PC convencional.
- GPU: no necesaria; no se documenta aceleracion por GPU para este paquete.
- Despliegue: ONNX Runtime como unico runtime; la instalacion se hace con pip install del Space reachy_mini_multimodal_emotion (requiere hf auth login por ser privado).
- Latencia y throughput: no disponibles en la model card; el diseno apunta a inferencia en tiempo real por frase sobre CPU de baja potencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto / entrada | Licencia |
|---|---|---|---|---|
| pearlyjam21/multimodal-emotion-zh | Fusion cara + voz + texto ONNX | ~1,9 M (voz) + BERT-base (texto) | 128 tokens, 2 s audio, 112x112 imagen | Solo investigacion |
| HSEmotion / EmoNet (face) | Clasificacion facial afectiva | Decenas de millones | Imagen de cara | MIT o similar (segun variante) |
| SpeechBrain ECAPA-TDNN | Embeddings de hablante y emocion | ~20 M (variante completa) | Audio variable | Apache 2.0 |
| wav2vec2 / HuBERT fine-tune SER | Reconocimiento de emocion en voz | 90-300 M | Audio variable | MIT / Apache 2.0 |
| bert-base-chinese | Codificador de texto | ~102 M | 512 tokens | Apache 2.0 |

La propuesta es singular por su tamano minimo y su ejecucion en CPU, no por precision: los modelos SER basados en wav2vec2 o HuBERT superan ampliamente su UAR en corpus como CREMA-D, a cambio de requerir GPU y cientos de megabytes. La licencia restrictiva del paquete es su principal desventaja frente a alternativas de codigo abierto permisivo.

## Limitaciones y advertencias

- Voces reales calmadas y silenciosas se clasifican a menudo como sad; los clips neutrales de MELD salen como happy con la version v3 de voz.
- En video de personas hablando, la rama facial predice mayoritariamente neutral o happy, porque se entreno con fotos grises posadas de 48x48.
- La rama de texto es exclusivamente chino tradicional; la salida simplificada del ASR se convierte con chinese-converter.
- La rama de texto no se ha probado con transcripciones ASR reales: un error de reconocimiento puede invertir el significado, por ejemplo al eliminar una negacion.
- Los datos suplementarios de la clase fear son generados automaticamente y basados en plantillas.
- Los umbrales de reaccion de la app del robot se calibraron para la version v2 solo de voz, no para salidas fusionadas.
- Ningun componente identifica al hablante: el robot asume que la voz mas fuerte y la cara mas grande pertenecen a la misma persona.
- En conversacion natural (MELD) el rendimiento es practicamente aleatorio; la salida debe tratarse como una senal social suave, nunca como una medicion.
- Licencia mixed-research-use: el uso comercial esta restringido; ademas, el modelo ASR SenseVoice-Small se distribuye bajo la licencia FunASR, independiente de este repositorio.
- El Space de demostracion es privado, lo que complica la reproducion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pearlyjam21/multimodal-emotion-zh
- Space del robot (privado): https://huggingface.co/spaces/pearlyjam21/reachy_mini_multimodal_emotion
- SenseVoice-Small int8 (sherpa-onnx): https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- OpenCV Zoo, YuNet: https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet
- Silero VAD: https://github.com/snakers4/silero-vad
- FER+ / FER2013: https://github.com/microsoft/FERPlus
- CREMA-D: https://github.com/CheyneyComputerScience/CREMA-D
- MELD: https://github.com/declare-lab/MELD
- ESD (Emotional Speech Dataset): https://github.com/HLTSingapore/Emotional-Speech-Data
- bert-base-chinese: https://huggingface.co/bert-base-chinese
