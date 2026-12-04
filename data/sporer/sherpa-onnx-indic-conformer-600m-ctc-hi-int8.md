# Sporer/sherpa-onnx-indic-conformer-600m-ctc-hi-int8

## Resumen

El modelo `Sporer/sherpa-onnx-indic-conformer-600m-ctc-hi-int8` es una conversión a ONNX con cuantización dinámica a int8 de la rama CTC del modelo multilingüe `ai4bharat/indic-conformer-600m-multilingual`, desarrollado originalmente por AI4Bharat. Se trata de un sistema de reconocimiento automático del habla (ASR) especializado en hindi, empaquetado específicamente para su uso con la librería sherpa-onnx, que permite inferencia en CPU sin dependencias de PyTorch ni de frameworks de deep learning pesados.

La modificación principal respecto al modelo original consiste en dos cambios: la cuantización dinámica del encoder a int8 y la incorporación de una máscara de vocabulario hindi (257 columnas) directamente en la cabeza CTC. Esto convierte un modelo multilingüe en un modelo CTC monolingüe estándar de NeMo, lo que simplifica su integración en sherpa-onnx sin necesidad de reentrenamiento. El resultado es un artefacto de 0,7 GB con licencia MIT.

Su relevancia radica en que ofrece una alternativa ligera y desplegable en CPU para ASR en hindi, con un WER del 10,9 % en el subconjunto de test de FLEURS hi_in, superando al modelo Omnilingual 1B (18,4 % de WER) con un RTF menor (0,33 frente a 0,63). Es un modelo de nicho, orientado a desarrolladores que necesitan transcripción de voz en hindi en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + cabeza CTC, exportado a ONNX |
| Parametros totales | 600M (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio no especificada) |
| Tipos de cuantizacion | int8 dinámica (encoder); float32 en el modelo original |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx` + `tokens.txt`) |

## Arquitectura y entrenamiento

El modelo base es un Conformer de 600M de parámetros de AI4Bharat, una arquitectura que combina convoluciones y auto-atención para modelar secuencias de audio. La rama utilizada es la CTC (Connectionist Temporal Classification), que permite alineamiento directo entre frames de audio y tokens sin necesidad de un decodificador autorregresivo. La conversión realizada por Sporer aplica cuantización dinámica int8 al encoder y fija la máscara de vocabulario hindi en la cabeza CTC, eliminando la lógica multilingüe y dejando un modelo monolingüe compatible con el decodificador NeMo CTC de sherpa-onnx.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o ajuste fino. El autor advierte que los datos de entrenamiento originales pueden incluir FLEURS, por lo que las métricas de evaluación deben verificarse con audio fuera de dominio. La conversión no implica reentrenamiento: se parte de los ficheros ONNX originales y se aplica cuantización y enmascaramiento del vocabulario mediante el script `bake_ctc.py`.

## Capacidades

- Reconocimiento automático del habla en hindi con salida de texto sin puntuación.
- Decodificación CTC no autorregresiva, lo que permite inferencia rápida y en streaming potencial.
- Ejecución en CPU mediante sherpa-onnx (requiere versión 1.13.5 o superior).
- Modelo monolingüe: no soporta otros idiomas distintos del hindi.
- No soporta tool calling, function calling ni razonamiento multi-step (es un modelo ASR puro).
- No incluye capacidades de visión, audio generativo ni modo thinking.
- Salida sin puntuación ni normalización de mayúsculas más allá de la decodificación de tokens.

## Casos de uso

- Transcripción de audio en hindi en entornos sin GPU: el modelo está cuantizado a int8 y diseñado para sherpa-onnx, por lo que puede ejecutarse en CPU con 4 hilos a un RTF de 0,33, adecuado para servidores modestos o dispositivos edge.
- Subtitulado automático de vídeo o pódcast en hindi: la decodificación CTC permite procesar flujos de audio de forma eficiente, aunque la salida carece de puntuación y requerirá un postprocesado para formato de subtítulos.
- Integración en aplicaciones de voz a texto para atención al cliente en hindi: al ser un modelo ligero y con licencia MIT, puede desplegarse en pipelines de transcripción de llamadas sin coste de licencia.
- Prototipado rápido de ASR en hindi: la API de sherpa-onnx (`OfflineRecognizer.from_nemo_ctc`) permite cargar el modelo con pocas líneas de código, ideal para validar hipótesis antes de invertir en infraestructura mayor.
- Procesamiento por lotes de archivos de audio en hindi: el bajo RTF en CPU permite transcribir lotes de grabaciones en servidores sin acelerador hardware.
- Investigación en ASR de bajos recursos: sirve como referencia monolingüe derivada de un modelo multilingüe, útil para estudiar el efecto de la cuantización int8 y del enmascaramiento de vocabulario en el rendimiento.
- Despliegue en dispositivos con recursos limitados: el tamaño de 0,7 GB y la inferencia en CPU lo hacen viable en entornos donde no se puede instalar PyTorch ni CUDA.

## Benchmarks y rendimiento

Evaluación sobre el subconjunto de test de FLEURS hi_in (102 utterances, sin dígitos, normalización NFKC/minúsculas/sin puntuación, sherpa-onnx 1.13.8):

| Modelo | WER | CER | RTF (CPU, 4 hilos) |
|---|---|---|---|
| Este modelo (int8) | 10,9 % | 3,8 % | 0,33 |
| Omnilingual 1B | 18,4 % | 7,7 % | 0,63 |

El autor advierte que los datos de entrenamiento originales pueden incluir FLEURS, por lo que estos resultados podrían estar inflados y deben verificarse con audio fuera de dominio.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo está pensado para ejecución en CPU. En GPU, el tamaño del artefacto ONNX int8 es de aproximadamente 0,7 GB, por lo que cabría en cualquier GPU consumer con al menos 1-2 GB de memoria libre.
- GPU recomendadas: no especificadas; el modelo está optimizado para CPU. Cualquier GPU consumer (GTX 1060 o superior) podría ejecutarlo, pero no es el caso de uso previsto.
- Cabe en GPU consumer: sí, por tamaño, aunque el diseño apunta a CPU.
- Opciones de despliegue: sherpa-onnx (versión 1.13.5 o superior), mediante `OfflineRecognizer.from_nemo_ctc` con los ficheros `model.int8.onnx` y `tokens.txt`.
- Latencia y throughput: RTF de 0,33 en CPU con 4 hilos (es decir, procesa audio aproximadamente 3 veces más rápido que tiempo real en esas condiciones).
- Nota: en sherpa-onnx 1.13.4 algunas frases decodifican a cadena vacía por un problema de cancelación en float32 durante la normalización por característica; se corrige en 1.13.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (FLEURS hi_in) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (int8) | 600M | no disponible | 10,9 % | MIT | Hugging Face (ONNX) |
| Omnilingual 1B | 1B | no disponible | 18,4 % | no disponible | no disponible |
| Modelo base (indic-conformer-600m-multilingual) | 600M | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks de otros modelos ASR en hindi en la información proporcionada. La comparativa se limita a los dos modelos evaluados por el autor y al modelo base.

## Limitaciones y advertencias

- Modelo monolingüe: solo reconoce hindi; no soporta otros idiomas.
- La salida no incluye puntuación, lo que limita su uso directo en aplicaciones que requieran texto formateado.
- Posible contaminación de benchmarks: los datos de entrenamiento originales pueden incluir FLEURS, por lo que el WER de 10,9 % podría no reflejar el rendimiento en audio real fuera de dominio.
- Requiere sherpa-onnx 1.13.5 o superior; versiones anteriores pueden producir decodificaciones vacías.
- Riesgo de alucinación inherente a los modelos ASR: puede generar transcripciones incorrectas en audio con ruido, acentos marcados o vocabulario especializado.
- No se han documentado sesgos específicos, pero al ser un modelo entrenado con datos de AI4Bharat, puede heredar sesgos de ese corpus.
- Licencia MIT: permite uso comercial, pero se recomienda verificar los términos del modelo base y atribuir a AI4Bharat según indica el autor.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; úsese con cautela en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sporer/sherpa-onnx-indic-conformer-600m-ctc-hi-int8
- Modelo base: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Librería sherpa-onnx: no disponible en la información proporcionada
- Script de conversión `bake_ctc.py`: referenciado en la model card, no disponible como enlace directo
