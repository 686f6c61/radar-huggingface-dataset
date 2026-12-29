# Yehuda-Rubin/OpenAerial-Pulse-S

## Resumen

OpenAerial-Pulse-S v1 es un modelo compacto de clasificación de señales radar desarrollado por Yehuda Rubin (OpenAerialAI Signals). Su tarea es predecir una de 30 clases sintéticas de modulación intrapulso a partir de una única señal I/Q compleja de 1.000 muestras, incluyendo su transformada STFT y potencia logarítmica. Con 432.747 parámetros entrenables, está pensado para entornos con recursos muy limitados, como CPU o GPUs de gama baja.

La arquitectura es una Dense U-Net autónoma con conexiones residuales de tipo skip que reconstruye el espectrograma, seguida de un clasificador compacto de estilo VGG. El modelo alcanza un 72,8473% de precisión media top-1 en el benchmark independiente OpenAerial Pulse IQ, evaluado en cinco niveles de SNR (-6, -3, 0, 3 y 6 dB) sobre 30.000 pulsos por nivel. No utiliza pesos preentrenados externos ni modelo profesor.

Su interés radica en que combina una tarea de clasificación de radiofrecuencia con un modelo de tamaño muy reducido y con licencia Apache-2.0, lo que permite desplegarlo en equipos modestos y reentrenarlo con el conjunto AIMC-Spec v2. No obstante, las métricas son de ejecución propia del autor y no han sido replicadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense U-Net con skip connections y clasificador VGG compacto; STFT Hann de 64 puntos con hop 32 y potencia logarítmica interna |
| Parametros totales | 432.747 parámetros entrenables según la model card; 434.843 parámetros en metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No aplica; entrada fija de 1.000 muestras I/Q |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificación de señales, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo procesa una señal compleja de 1.000 muestras (vector complejo o representación I/Q de forma `(2, 1000)`) y aplica internamente una STFT Hann de 64 puntos con hop 32, seguida del cálculo de potencia logarítmica. Sobre ese espectrograma actúa una Dense U-Net con codificador y decodificador locales densos y conexiones skip que reconstruyen el espectrograma, antes de pasar por un clasificador compacto de estilo VGG que produce las 30 clases de modulación. El cargador normaliza la RMS de la ventana.

El entrenamiento usó la semilla 42, con 3.200 ejemplos por clase para entrenamiento y 800 para validación, optimizador AdamW, tamaño de lote 128 y hasta 24 épocas. La mejor puntuación media de validación seleccionó la época 24. La evaluación de test usa la semilla 4343 y lotes de 256 en CPU, con ponderación equitativa por SNR. No se emplearon pesos preentrenados externos ni modelo profesor. El conjunto de datos de entrenamiento y evaluación es AIMC-Spec v2, que debe obtenerse por separado.

## Capacidades

- Clasificación de modulación intrapulso en 30 clases sintéticas a partir de señales I/Q de 1.000 muestras.
- Cálculo interno del espectrograma (STFT Hann de 64 puntos, hop 32, potencia logarítmica).
- Funcionamiento en CPU con la versión CPU de PyTorch; no requiere GPU.
- Salida de las tres puntuaciones softmax más altas mediante el script `predict.py`.
- Robustez evaluada en cinco niveles de SNR: -6, -3, 0, 3 y 6 dB.
- Reproducción determinista en ejecución con la misma semilla y pesos (según el autor).
- No ofrece generación de texto, tool calling, agentes, visión ni capacidades multilingües.

## Casos de uso

- **Clasificación de señales en recepción de bajo coste:** el modelo clasifica modulaciones intrapulso en CPU, por lo que sirve para prototipos o equipos de recepción con recursos mínimos que capturan pulsos radar sintéticos o controlados.
- **Investigación en reconocimiento automático de modulación (AMC):** permite establecer una línea base reproducible de clasificación sobre AIMC-Spec v2 con pocos parámetros y sin pesos externos.
- **Despliegue en dispositivos embebidos o edge:** con 432.747 parámetros y ejecución en CPU, puede integrarse en dispositivos sin GPU para tareas de clasificación de señales de radiofrecuencia.
- **Validación de pipelines de adquisición:** al recibir señales I/Q de 1.000 muestras y normalizar la RMS, sirve para comprobar la cadena STFT, la potencia logarítmica y las puntuaciones softmax antes de pasar a modelos mayores.
- **Evaluación por nivel de SNR:** la tabla de precisión por SNR (-6 a 6 dB) permite estudiar el umbral mínimo de señal detectable en un experimento de laboratorio o banco de pruebas.
- **Estudio de arquitecturas compactas:** la combinación Dense U-Net más clasificador VGG sirve como referencia para comparar arquitecturas pequeñas en clasificación de espectrogramas.
- **Reproducción académica:** los scripts `evaluate_iq.py`, `check_result.py` y `baselines/train.py` permiten reentrenar y reevaluar con semillas fijas sobre datos públicos de AIMC-Spec v2.
- **Filtrado previo en conjuntos grandes:** como clasificador rápido en CPU con significancia muestra a muestra (30.000 pulsos por nivel evaluados), puede usarse como prefiltro en un pipeline de clasificación más amplio.

## Benchmarks y rendimiento

Precisión top-1 del autor sobre 30.000 pulsos por nivel de SNR (incluye 153 casos solo-ruido por nivel):

| SNR (dB) | Top-1 accuracy |
|---:|---:|
| -6 | 60,8433% |
| -3 | 71,2333% |
| 0 | 75,6367% |
| 3 | 77,8433% |
| 6 | 78,6800% |
| Media | 72,8473% |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K, que no aplican a la tarea. La evaluación es una repetición ejecutada por el autor, no una replicación independiente; las puntuaciones no están calibradas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 432.747 parámetros, el modelo ocupa del orden de unos pocos megabytes en precisión de 32 bits, por lo que cabe en cualquier GPU consumer y puede ejecutarse en CPU.
- GPU recomendadas: ninguna imprescindible; el autor ejecuta la evaluación en CPU con lotes de 256.
- Consumer GPU: cabe en cualquier GPU de gama baja o integrada; también en CPU, que es el modo documentado.
- Opciones de despliegue: ejecución directa con PyTorch (versión CPU), mediante los scripts `predict.py`, `evaluate_iq.py` y `baselines/train.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. No se dispone de datos de parámetros, contexto ni rendimiento de alternativas en el material recibido, por lo que la comparativa queda no disponible.

## Limitaciones y advertencias

- Las métricas proceden de una repetición ejecutada por el autor; no constituyen replicación independiente ni un ranking mundial.
- No se ha validado su uso en familias de señal desconocidas, señales solapadas ni condiciones de muestreo distintas.
- Las puntuaciones softmax no están calibradas; deben interpretarse con cautela en producción.
- El rendimiento en receptores reales no está establecido; la evaluación es sobre señales sintéticas de AIMC-Spec v2.
- La evaluación solo cubre SNR de -6 a 6 dB; fuera de ese rango no hay datos.
- Los resultados numéricos pueden variar entre entornos de ejecución (el autor lo indica explícitamente).
- Los datos AIMC-Spec v2 se distribuyen por separado y suyas son las condiciones de uso; el modelo excluye checkpoints, código de terceros y dependencias de la publicación original.
- El modelo unicamente predice 30 clases de modulación intrapulso; no genera texto ni soporta otras tareas.
- La licencia Apache-2.0 rige el código y los pesos del proyecto; debe consultarse `dataset-license.json` para el registro del conjunto de datos.

## Enlaces

- Hugging Face: https://huggingface.co/Yehuda-Rubin/OpenAerial-Pulse-S
- Conjunto de datos OpenAerial Pulse IQ: https://huggingface.co/datasets/Yehuda-Rubin/OpenAerial-Pulse-IQ
- Evidencias agregadas: https://huggingface.co/datasets/Yehuda-Rubin/OpenAerial-Pulse-IQ/blob/main/results/ldc.json
- Repositorio GitHub (release pulse-s-v1): https://github.com/yehuda-rubin/OpenAerialAI/releases/tag/pulse-s-v1
- AIMC-Spec v2 en Kaggle: https://www.kaggle.com/datasets/sebastiancocks/aimc-spec-v2
- Artículo AIMC-Spec (arXiv:2601.08265): https://arxiv.org/abs/2601.08265v2
