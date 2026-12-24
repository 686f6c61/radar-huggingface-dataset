# OpenVoiceOS-Model-Exports/dnsmos-pro-onnx

## Resumen

DNSMOS Pro (exportación ONNX) es un conjunto de tres modelos de redes neuronales profundas que predicen la calidad percibida del habla (MOS) de un clip de audio como una distribución gaussiana: devuelven una media y una varianza en lugar de una puntuación puntual. Los modelos originales fueron desarrollados por F. Cumlin, X. Liang y coautores y presentados en Interspeech 2024 bajo el título "DNSMOS Pro: A Reduced-Size DNN for Probabilistic MOS of Speech".

Esta ficha cubre la exportación a ONNX publicada por OpenVoiceOS-Model-Exports (repositorio con licencia MIT, sin descargas ni likes en el momento de la consulta). El repositorio empaqueta tres checkpoints entrenados con datos distintos: NISQA (10 000 clips), BVCC de VoiceMOS Challenge 2022 (4 974 clips) y VCC2018 (13 580 clips). El resultado es un componente ligero y portable para evaluar calidad de voz sintética o grabada dentro de pipelines de audio.

Su relevancia práctica radica en que permite montar una métrica objetiva de calidad de habla en formato ONNX (opset 17), ejecutable en CPU con onnxruntime y con paridad numérica verificada frente a las implementaciones TorchScript originales (diferencias máximas del orden de 1e-6 en media y varianza).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda reducida (DNN) sobre representación STFT; exportada a ONNX (opset 17); detalle de capas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada es espectrograma; al menos 3 frames = 320 muestras; evaluación con clips de hasta 10 s) |
| Tipos de cuantizacion | no disponible (los ficheros son ONNX float32) |
| Idiomas soportados | no disponible (modelo de calidad acústica, independiente del idioma en la información disponible) |
| Licencia | MIT (Copyright (c) 2024 Fredrik Cumlin); no hay declaración separada para los pesos |
| Formato de pesos | ONNX (`dnsmos_pro_nisqa.onnx`, `dnsmos_pro_bvcc.onnx`, `dnsmos_pro_vcc2018.onnx`) |

## Arquitectura y entrenamiento

Los modelos son DNN de tamaño reducido que operan sobre un espectrograma logarítmico de magnitud. La entrada `spec` es float32 con forma `[batch, 1, frames, 161]`, obtenida de audio a 16 kHz mono mediante STFT con `n_fft` 320, ventana Hann periódica de 320 muestras, hop 160 y centrado con padding de ceros (librosa 0.10.2), seguida de magnitud recortada a [1e-7, 1e7] y log10. La salida es `[batch, 2]` representando media y varianza de la predicción MOS (la media no se limita a 1-5).

El exportador toma las capas de `model.py` del autor original y los pesos de los ficheros TorchScript, y reescribe el max pooling global como `ReduceMax`. Los tres modelos se entrenaron por separado: NISQA simulado (10 000 clips), BVCC (4 974 clips) y VCC2018 (13 580 clips). La información disponible no detalla técnicas de regularización, optimización ni composición adicional de los datasets; los conjuntos originales tienen sus propios términos de uso. En evaluación, el autor repite o recorta cada clip a sus primeros 10 s, mientras que el ejemplo de inferencia puntúa el clip completo.

## Capacidades

- Predicción probabilística de MOS (media y varianza) para clips de voz en audio a 16 kHz mono.
- Evaluación de calidad de habla sintética o grabada sin necesidad de escuchas humanas.
- Salida en formato ONNX opset 17, ejecutable con onnxruntime en CPU.
- Tres checkpoints entrenados con dominios distintos (NISQA, BVCC, VCC2018) para cubrir distintos tipos de degradación y fuentes de voz.
- Paridad numérica verificada frente a TorchScript (diferencias máximas de 1,2e-6 en media y 4,8e-7 en varianza sobre 13 clips entre 320 muestras y 30 s).
- No soporta generación de texto, código, visión, tool calling ni agentes; es una métrica, no un modelo generativo.

## Casos de uso

- Evaluación automática de TTS y clonación de voz: el modelo puntúa clips generados (por ejemplo, de sistemas TTS) y entrega media y varianza, lo que permite priorizar muestras de baja calidad o detectar colas anómalas en lotes grandes.
- Control de calidad en pipelines de datos de habla: filtrar grabaciones antes de entrenar ASR/TTS, usando la predicción de MOS como criterio de descarte y la varianza como indicador de incertidumbre.
- Selección de variantes en experimentos de conversión de voz: comparar salidas de distintos sistemas VCC2018/VCC con una métrica objetiva reproducible en CPU.
- Monitorización de calidad en producción de asistentes de voz: ejecutar el modelo ONNX sobre audio de usuario o respuestas del sistema para detectar degradación (reverberación, ruido, clipping) sin necesidad de escuchas manuales.
- Integración en suites de verificación de release: los tests de CI pueden puntuar clips de referencia y fallar si la media MOS cae por debajo de un umbral definido por el equipo.
- Investigación reproducible: los pesos ONNX con hashes SHA-256 documentados y la CLI/exportador permiten recodificar y validar resultados en distintos backends sin depender de PyTorch.
- Evaluación de audio grabado en dispositivos periféricos: por su tamaño reducido y ejecución en CPU, es adecuado para pruebas en Raspberry Pi u otros equipos de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta comparativas de paridad numérica del export respecto a TorchScript.

| Modelo | Diferencia máxima media | Diferencia máxima varianza |
|---|---|---|
| NISQA | 4,8e-7 | 4,8e-7 |
| BVCC | 7,2e-7 | 2,4e-7 |
| VCC2018 | 1,2e-6 | 2,4e-7 |

Medido en 13 clips entre 320 muestras y 30 s, enteros y recortados a 10 s, con onnxruntime en CPU, torch 2.1.0 y librosa 0.10.2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publica tamaño del modelo; el repo reporta 0.0 GB en la información de Hugging Face, lo que sugiere pesos muy pequeños, aunque no se confirma).
- GPU recomendadas: no disponible; el autor reporta evaluación en CPU con onnxruntime.
- Cabe en GPU de consumo: no disponible (no hay datos explícitos de memoria); por su naturaleza de DNN reducida es probable que quepa en cualquier GPU consumer, pero no se confirma.
- Opciones de despliegue: onnxruntime (CPU/GPU) con el formato ONNX opset 17; el repositorio de exportación es `TigreGotico/speechonnxmetrics`. Otras opciones como vLLM, llama.cpp o Ollama no aplican porque no es un LLM.
- Latencia y throughput estimados: no disponible. La entrada exige al menos 3 frames (320 muestras) y evaluación a 16 kHz.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Predicción | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DNSMOS Pro (ONNX) | DNN reducida, predicción probabilística | Espectrograma 16 kHz, >=3 frames | Media y varianza MOS | MIT | ONNX en Hugging Face |
| DNSMOS P.835 original | Red neuronal de evaluación DNS | Audio 16 kHz | MOS (puntual, sin varianza) | No disponible en esta ficha | Repositorio de Microsoft |
| NISQA clásico | Regresión CNN sobre espectrograma | Audio 16 kHz | MOS puntual | No disponible en esta ficha | Implementaciones públicas |
| UTMOS | Regresor de MOS (Sakana) | Audio 16 kHz | MOS puntual | No disponible en esta ficha | Hugging Face |

Nota: los modelos de comparación se citan por categoría; los datos de licencia y disponibilidad exactos no están en la información proporcionada y no deben darse por confirmados.

## Limitaciones y advertencias

- La media MOS no está limitada al rango 1-5, por lo que sistemas aguas abajo deben aplicar su propio recorte si asumen esa escala.
- Sensibilidad al filtro de remuestreo: el autor remuestrea con `soxr_hq`; cambiar de resampler puede alterar las predicciones.
- Frecuencia de muestreo fija a 16 kHz; entradas a otras tasas deben remuestrearse antes.
- La varianza modela incertidumbre del predictor, no necesariamente error real de la percepción humana.
- Los datasets originales tienen sus propios términos; BVCC incluye muestras restringidas a uso no comercial. La licencia MIT se aplica a la licencia del repositorio del publicador, sin declaración separada para los pesos.
- No hay información sobre sesgos demográficos, acústicos o de idioma; la evaluación cubierta en la ficha se basa en clips de tres datasets concretos.
- Riesgo de alucinación en el sentido de predicciones poco fiables sobre audio fuera de distribución (por ejemplo, música, ruido extremo o voz clínicamente anómala), no verificado en la información disponible.
- La ficha documenta la exportación ONNX de terceros; la responsabilidad de la exactitud recae en los modelos originales y en el proceso de exportación.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/dnsmos-pro-onnx
- Repositorio del autor: https://github.com/fcumlin/DNSMOSPro (commit `72f0fa4f71a41e70f12718be214665b1bf4fcbec`)
- Paper Interspeech 2024: https://www.isca-archive.org/interspeech_2024/cumlin24_interspeech.html
- Repositorio del exportador: https://github.com/TigreGotico/speechonnxmetrics
