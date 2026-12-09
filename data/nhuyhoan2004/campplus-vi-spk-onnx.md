# nhuyhoan2004/campplus-vi-spk-onnx

## Resumen

CAM++ vi spk ONNX es la exportación a formato ONNX del modelo `nhuyhoan2004/campplus-vi-spk`, un sistema de embeddings de locutor basado en la arquitectura CAM++ de la familia 3D-Speaker y ajustado fino para vietnamita. No es un modelo generativo: extrae vectores de 192 dimensiones que representan la identidad vocal de un hablante, lo que permite tareas de verificación de locutor (¿son la misma persona?) y diarización (¿quién habla y cuándo?). Desarrollado por el usuario nhuyhoan2004 y publicado en diciembre de 2026, resuelve un problema práctico: la ausencia de modelos de locutor bien ajustados para vietnamita en el ecosistema abierto.

El modelo parte del checkpoint preentrenado `iic/speech_campplus_sv_zh-cn_16k-common` (ModelScope, 3D-Speaker) y se ajusta con AAM-softmax sobre 450 locutores vietnamitas durante 20 épocas. La exportación ONNX (opset 17, fp32, 28 MB) elimina la dependencia de PyTorch y del código fuente de 3D-Speaker, de modo que la inferencia se ejecuta únicamente con `onnxruntime`. La entrada es un tensor `(batch, frames, 80)` de características fbank de Kaldi y la salida es `(batch, 192)` sin normalizar.

La relevancia actual radica en su perfil de despliegue ligero (6,85 M de parámetros, 28 MB en disco) y en que la exportación ONNX es numéricamente equivalente al modelo PyTorch original (diferencia máxima absoluta 8,5e-6, coseno ≥ 0,9999999), por lo que hereda íntegramente sus resultados de benchmark. Aun así, conviene subrayar que el entrenamiento usó solo 450 locutores y carece de aumentación de ruido o reverberación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAM++ (3D-Speaker), red de embeddings de locutor con atención por canales |
| Parametros totales | 6,85 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana dinámica de frames (validado entre 98 y 3.000 frames) |
| Tipos de cuantizacion | fp32 (único formato publicado); no se han publicado variantes int8 |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | ONNX (opset 17), fichero `campplus_vi.onnx` de 28 MB |

## Arquitectura y entrenamiento

CAM++ es una red neuronal convolucional con mecanismos de atención por canales diseñada específicamente para extracción de embeddings de locutor, no un transformer. El modelo procesa características fbank de Kaldi (80 bins, ventanas de 25 ms con desplazamiento de 10 ms, ventana povey, dither 0, `energy_floor = 1.0`) sobre onda flotante en [-1, 1], aplica normalización de media por enunciado a lo largo del tiempo y produce un vector de 192 dimensiones que no viene normalizado; para comparar locutores hay que aplicar normalización L2 y calcular el producto escalar (coseno).

El ajuste fino se realizó sobre datos privados de vietnamita con 450 locutores, función de pérdida AAM-softmax y 20 épocas, partiendo del checkpoint `iic/speech_campplus_sv_zh-cn_16k-common`. No se aplicó aumentación de ruido ni de reverberación. La exportación a ONNX se hizo con `torch.onnx.export` en opset 17; el script de exportación está en `bench/export_onnx.py` del repositorio PyTorch. La equivalencia numérica con el modelo original está documentada: diferencia absoluta máxima de 8,5e-6 y coseno entre embeddings ≥ 0,9999999 para 98-3.000 frames y lotes de 1 a 4. También se verificó que `kaldi-native-fbank` y `torchaudio.compliance.kaldi.fbank` producen embeddings con coseno 1,000000 (diferencia ≤ 2,4e-4 en las características).

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones a partir de audio de 16 kHz mono.
- Verificación de locutor (1:1): comparación por coseno entre dos embeddings para decidir si pertenecen a la misma persona.
- Identificación de locutor (1:N): comparación contra una galería de embeddings registrados.
- Diarización de hablantes: agrupamiento (clustering) de segmentos por similitud de embedding para segmentar quién habla en cada momento.
- Procesamiento por lotes con batch y número de frames dinámicos en la entrada ONNX.
- Inferencia sin PyTorch ni código de 3D-Speaker, solo con `onnxruntime`.
- No soporta generación de texto, tool calling, agentes, visión, audio a texto ni capacidades multilingües más allá del vietnamita.

## Casos de uso

- Verificación biométrica por voz en aplicaciones vietnamitas: enrolar al usuario con uno o varios audios y comparar el embedding de una nueva grabación mediante coseno con un umbral calibrado sobre datos propios; el modelo es adecuado por su tamaño reducido (28 MB) y su ejecución solo con `onnxruntime`.
- Diarización de reuniones y llamadas en vietnamita: extraer embeddings por segmento (por ejemplo, con VAD previo), agrupar por similitud y asignar etiquetas de hablante; encaja en pipelines ligeros donde no se quiere desplegar PyTorch.
- Transcripción atribuida por hablante: combinar el modelo con un ASR vietnamita para etiquetar cada intervención con su locutor en actas, subtítulos o análisis de conversaciones.
- Control de acceso y antifraude telefónico: comparar la voz de una llamada entrante con la voz registrada del cliente, eligiendo el umbral en el punto de EER o en una tasa de falsa aceptación aceptable para el negocio.
- Indexación y búsqueda de archivos de audio por locutor: generar embeddings de un archivo de medios y buscar coincidencias contra una base de voces conocidas (1:N) para archivística o monitoreo de medios.
- Segmentación de corpus para anotación: preagrupar audios por locutor antes de la revisión humana, reduciendo el coste de etiquetado en proyectos de datos de voz en vietnamita.
- Despliegue en el borde o en contenedores pequeños: al ser un ONNX de 28 MB y 6,85 M de parámetros, puede ejecutarse en CPU en servicios con pocos recursos, siempre que el audio sea limpio y de al menos 3 segundos.

## Benchmarks y rendimiento

Resultados publicados en la model card (EER %, puntuación por coseno, sin normalización de puntuaciones):

| Benchmark | Ensayos | Preentrenado (zh-cn) | Este modelo |
|---|---:|---:|---:|
| Vietnam-Celeb test, todos los pares | 8.551.180 | 11,06 | 9,66 |
| Vietnam-Celeb test, balanceado | 15.652 | 9,23 | 8,84 |
| VIVOS, todos | 19.500 | 2,35 | 1,61 |
| VIVOS, difícil (mismo género) | 19.500 | 3,29 | 2,27 |
| Test interno (100 locutores no vistos) | 38.188 | 6,82 | 1,45 |

Los protocolos de Vietnam-Celeb son autodefinidos sobre el split `test` y no corresponden a las listas oficiales Vietnam-Celeb-E/H. Los detalles de datos, construcción de ensayos, minDCF y scripts de reproducción están en la model card del modelo PyTorch.

## Requisitos de hardware

- VRAM estimada: prácticamente despreciable; el modelo ocupa 28 MB en fp32. Cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU con soporte CUDA para `onnxruntime` acelera el procesamiento por lotes (GTX 1650, RTX 3060, RTX 4090, A100, H100 son todas sobradas).
- Cabe en GPU consumer: sí, en cualquier modelo; también en Raspberry Pi y entornos sin acelerador.
- Opciones de despliegue: `onnxruntime` (CPU o GPU), integrable en servicios Python con `kaldi-native-fbank` o `torchaudio` para la extracción de características. No aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no se han publicado cifras de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | EER vietnamita | Licencia | Formato |
|---|---|---|---|---|---|
| campplus-vi-spk-onnx (este) | 6,85 M | frames x 80 fbank, dinámico | 9,66 (Vietnam-Celeb todos), 1,61 (VIVOS) | no disponible | ONNX |
| iic/speech_campplus_sv_zh-cn_16k-common | 6,85 M (aprox.) | frames x 80 fbank | 11,06 (Vietnam-Celeb todos), 2,35 (VIVOS) | no disponible (ModelScope) | PyTorch |
| 3D-Speaker CAM++ genérico (otros idiomas) | ~7 M | frames x 80 fbank | no disponible | no disponible | PyTorch / ONNX |

La comparación directa más informativa es con el checkpoint preentrenado en chino del que deriva: el ajuste fino reduce el EER de 11,06 a 9,66 en Vietnam-Celeb y de 2,35 a 1,61 en VIVOS. No se dispone de datos de otros modelos de embeddings de locutor específicos para vietnamita en la información proporcionada.

## Limitaciones y advertencias

- Solo 450 locutores de entrenamiento y sin aumentación de ruido ni reverberación: la precisión cae de forma notable en audio real ruidoso.
- Requiere audio de 16 kHz mono; hay que remuestrear otras frecuencias antes de la extracción de características.
- No hay umbral universal: debe calibrarse sobre una lista de ensayos propia (punto de EER o tasa de falsa aceptación aceptable).
- Los audios limpios y de al menos 3 segundos producen puntuaciones más estables.
- Los protocolos de Vietnam-Celeb son autodefinidos y no comparables directamente con las listas oficiales Vietnam-Celeb-E/H.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de sesgo por el conjunto de entrenamiento (450 locutores, datos privados): el rendimiento puede degradarse en acentos, edades o condiciones acústicas poco representadas.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento; cualquier uso conversacional requiere combinarlo con un ASR.
- El embedding de salida no está normalizado; si se omite la normalización L2, las comparaciones por producto escalar no son válidas.

## Enlaces

- Modelo ONNX en Hugging Face: https://huggingface.co/nhuyhoan2004/campplus-vi-spk-onnx
- Modelo PyTorch base: https://huggingface.co/nhuyhoan2004/campplus-vi-spk
- Notebook de demo rápida: https://colab.research.google.com/#fileId=https://huggingface.co/nhuyhoan2004/campplus-vi-spk/blob/main/demo_hf.ipynb
- Notebook tutorial de uso: https://colab.research.google.com/#fileId=https://huggingface.co/nhuyhoan2004/campplus-vi-spk/blob/main/usage_hf.ipynb
- kaldi-native-fbank: https://github.com/csukuangfj/kaldi-native-fbank
- Checkpoint preentrenado de origen (ModelScope): `iic/speech_campplus_sv_zh-cn_16k-common`
