# Oulasong/MossFormer2_SE_48K-ONNX

## Resumen

MossFormer2_SE_48K-ONNX es una exportación a formato ONNX del modelo de mejora de voz MossFormer2_SE_48K desarrollado por Alibaba Speech Lab dentro del proyecto ClearerVoice-Studio. El modelo original elimina ruido de fondo de grabaciones de voz muestreadas a 48 kHz preservando la voz, y esta versión lo reempaqueta para que pueda ejecutarse con onnxruntime sin depender de PyTorch, lo que simplifica su integración en aplicaciones de escritorio y pipelines ligeros.

La exportación la firma el usuario Oulasong (realAllenSong), autor de Wemute, una herramienta offline para macOS. La adaptación técnica más relevante es la reescritura de la atención agrupada para que el número de frames permanezca simbólico en el grafo ONNX, permitiendo procesar audio de cualquier duración; el modelo original calculaba el padding en Python, algo que el exportador congela. La fidelidad respecto al original es alta: error relativo de 6 × 10⁻⁵ entre 100 y 2.496 frames.

El modelo trabaja en el dominio espectral: recibe características fbank de Kaldi y devuelve una máscara que se aplica a la STFT antes de la transformada inversa. Con licencia Apache-2.0 y un repositorio de 0,3 GB, está pensado para tareas de denoising de voz en producción con requisitos moderados de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MossFormer2 (transformer con atención agrupada) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de frames variable (cualquier duración de audio) |
| Tipos de cuantizacion | no disponible (el repo indica "quantized" respecto al base, sin detallar el esquema) |
| Idiomas soportados | no disponible (procesamiento de señal independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

MossFormer2 es una arquitectura basada en transformer con atención agrupada, diseñada específicamente para separación y mejora de voz. El modelo opera sobre representaciones fbank (60 mel, ventanas de 1920/384 muestras a 48 kHz, ventana hamming, dither 1.0) enriquecidas con primeras y segundas deltas, sobre audio escalado a int16. La salida es una máscara de 961 dimensiones por frame que se aplica a la STFT (1920/384, hamming simétrica, `center=False`) y se reconstruye mediante STFT inversa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden al modelo original de Alibaba y no se detallan en la información proporcionada. La innovación técnica de esta exportación concreta es la reescritura de la atención agrupada para mantener el conteo de frames simbólico en el grafo ONNX, lo que permite inferencia con longitud dinámica sin recálculo de padding en Python.

## Capacidades

- Eliminación de ruido de fondo en voz muestreada a 48 kHz, preservando la señal vocal.
- Procesamiento de audio de duración arbitraria gracias al grafo ONNX con frames simbólicos.
- Inferencia sin PyTorch: funciona únicamente con onnxruntime y NumPy.
- Preprocesamiento y postprocesamiento implementados en Python puro (fbank de Kaldi y STFT/inversa).
- Integración como acción "Denoise voice" en la aplicación Wemute para macOS.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un modelo puramente de audio-a-audio.
- No se documentan capacidades multilingües específicas; el procesamiento es acústico y agnóstico al idioma.

## Casos de uso

- Limpieza de grabaciones de podcast y entrevistas: el modelo elimina ruido de fondo en audio a 48 kHz manteniendo la inteligibilidad de la voz, adecuado para postproducción de contenido hablado.
- Preprocesamiento para sistemas de reconocimiento automático de voz (ASR): aplicar el denoising antes de la transcripción mejora la relación señal-ruido y puede reducir errores en entornos ruidosos.
- Herramientas de escritorio offline: al ejecutarse con onnxruntime sin PyTorch, encaja en aplicaciones nativas como Wemute para Mac, con un consumo de 0,19 s por segundo de audio en CPU M3 Max.
- Videollamadas y teleconferencia: integración en pipelines de comunicación en tiempo real para limpiar la señal del micrófono antes de la codificación.
- Restauración de archivos de audio históricos o de campo: grabaciones con ruido ambiental constante pueden procesarse en lote gracias a la longitud dinámica del grafo.
- Pipelines de datos para entrenamiento de modelos de voz: limpieza de datasets de audio ruidosos antes de usarlos en entrenamiento de TTS o ASR.
- Herramientas de accesibilidad: mejora de audio para personas con dificultades auditivas en grabaciones domésticas o de baja calidad.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación del autor sobre 11 grabaciones ruidosas reales, comparando el pipeline completo en NumPy + onnxruntime frente a ClearerVoice original:

| Metrica | ONNX (NumPy + onnxruntime) | ClearerVoice original |
|---|---|---|
| STOI | 0.875 | 0.874 |
| PESQ | 2.40 | 2.40 |
| DNSMOS | 3.00 | 3.00 |

Rendimiento: 0,19 s por segundo de audio en CPU M3 Max. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de audio; no disponible para otras métricas.

## Requisitos de hardware

- Inferencia en CPU: viable y recomendada; el autor reporta 0,19 s por segundo de audio en un Apple M3 Max.
- VRAM estimada: no disponible con precisión; el modelo es pequeño (repo de 0,3 GB) y probablemente quepa en GPUs de gama baja, pero no se documenta.
- GPU recomendadas: no especificadas; al ejecutarse con onnxruntime puede usar CPU o GPU según el proveedor de ejecución configurado.
- Cabe en GPU de consumo: muy probablemente sí, dado el tamaño del repositorio, aunque no se confirma en la información disponible.
- Opciones de despliegue: onnxruntime (principal), con pre/postprocesamiento en NumPy; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia: 0,19 s de cómputo por segundo de audio en CPU M3 Max; throughput no documentado para otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Muestreo | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MossFormer2_SE_48K-ONNX | Mejora de voz | 48 kHz | Apache-2.0 | ONNX | Exportación sin PyTorch, longitud dinámica |
| MossFormer2_SE_48K (original) | Mejora de voz | 48 kHz | Apache-2.0 | PyTorch | Requiere PyTorch y ClearerVoice-Studio |
| Otros modelos de denoising (p. ej. Demucs, FRCRN) | Separación/mejora | variable | variable | variable | No comparados en la información disponible |

No se dispone de comparativas cuantitativas con otros modelos de denoising en la información proporcionada; los únicos datos comparativos son frente al original de Alibaba.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en mejora de voz; no procesa música ni otros tipos de audio de forma fiable.
- No se documentan sesgos específicos, pero al ser un modelo de señal puede degradar voces con características acústicas poco representadas en su entrenamiento (no disponible el dataset).
- Riesgo de artefactos o sobre-suavizado en grabaciones con ruido no estacionario o con voz solapada.
- La licencia Apache-2.0 permite uso comercial, pero se exige atribución a ClearerVoice-Studio (Alibaba Speech Lab) y al exportador ("MossFormer2_SE_48K ONNX by realAllenSong (Wemute)").
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es una exportación reciente y poco validada por la comunidad.
- Depende de un preprocesamiento muy específico (fbank de Kaldi con parámetros concretos); un uso incorrecto de la configuración de STFT o del escalado int16 produce resultados erróneos.
- No hay información sobre el esquema de cuantización aplicado, lo que impide evaluar posibles pérdidas de calidad frente al original.

## Enlaces

- Hugging Face: https://huggingface.co/Oulasong/MossFormer2_SE_48K-ONNX
- Modelo base: https://huggingface.co/alibabasglab/MossFormer2_SE_48K
- ClearerVoice-Studio (Alibaba Speech Lab): https://github.com/modelscope/ClearerVoice-Studio
- Wemute (aplicación que integra el modelo): https://github.com/realAllenSong/wemute
- Código de pre/postprocesamiento: https://github.com/realAllenSong/wemute/blob/main/src/wemute/engines/voice_denoise.py
