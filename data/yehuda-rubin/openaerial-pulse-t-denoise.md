# Yehuda-Rubin/OpenAerial-Pulse-T-Denoise

## Resumen

OpenAerial-Pulse-T-Denoise v1 es un modelo compacto de clasificacion de modulacion intrapulso para senales de radar, desarrollado por Yehuda Rubin bajo el proyecto OpenAerialAI Signals. Se trata de un autoencoder convolutional residual (CDAE) que predice una de 30 clases sinteticas de modulacion intrapulso a partir de vectores I/Q de 1.000 muestras. Es un modelo especifico de senal, no un modelo de lenguaje: opera sobre senales de radar y no sobre texto.

Con 111.811 parametros entrenables (112.523 pesos totales en el Hub), el modelo cabe holgadamente en CPU y no requiere GPU. Internamente calcula una STFT Hann de 64 puntos con hop 32 y potencia logaritmica, tras lo cual una CNN de siete capas de convolucion realiza la clasificacion. Su relevancia radica en que publica un benchmark reproducible sobre el conjunto independiente OpenAerial Pulse IQ, con evaluacion desglosada por nivel de SNR entre -6 y +6 dB, lo que permite evaluar el rendimiento en regimen de baja relacion senal-ruido.

La arquitectura es distinta de OpenAerial-Pulse-T v2, segun el propio autor. La licencia es Apache-2.0 y los pesos se distribuyen en formato PyTorch/safetensors. No se dispone de datos sobre soporte multilingue ni de pipeline de Hugging Face asignado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolutional residual (CDAE) + clasificador CNN de 7 convoluciones |
| Parametros totales | 112.523 pesos; 111.811 parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 1.000 muestras I/Q (forma (2, 1000) o vector complejo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de senal, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch / safetensors (repositorio PyTorch) |

Otros datos: libreria PyTorch; tamano del repositorio en el Hub 0.0 GB; entrada procesada con STFT Hann de 64 puntos, hop 32 y potencia logaritmica interna; requisito de Python 3.11 y PyTorch build para CPU.

## Arquitectura y entrenamiento

El modelo es un autoencoder convolutional residual que reconstruye/denoisa la senal y cuya representacion latente alimenta un clasificador de siete capas de convolucion con 30 clases de salida. Preprocesa la senal internamente: normaliza el RMS de la ventana, calcula la STFT Hann de 64 puntos con hop 32 y la potencia logaritmica, y alimenta esos espectrogramas a la red. El autor indica que esta arquitectura es independiente de OpenAerial-Pulse-T v2.

El entrenamiento se realizo con semilla 42 sobre el conjunto AIMC-Spec v2 (datos de Sebastian Cocks, Salvador Dreo, Brian Ng y Feras Dayoub), con 3.200 ejemplos por clase para entrenamiento y 800 para validacion, optimizador AdamW, lotes de 128 y hasta 24 epocas. La mejor puntuacion media de validacion selecciono la epoca 24. La evaluacion usa semilla 4343, lotes de 256 en CPU y ponderacion igual por SNR. No se emplearon pesos preentrenados externos ni profesor (teacher) en esta version. El modelo no utiliza RLHF ni DPO, por tratarse de una tarea de clasificacion de senales.

## Capacidades

- Clasificacion de modulacion intrapulso de radar en 30 clases sinteticas a partir de senales I/Q de 1.000 muestras.
- Preprocesado interno de senal: normalizacion RMS, STFT Hann de 64 puntos, hop 32 y potencia logaritmica.
- Prediccion top-1 y top-3 (el script `predict.py` imprime las tres puntuaciones softmax mas altas).
- Inferencia en CPU sin requisitos de GPU.
- Evaluacion reproducible mediante scripts de evaluacion y entrenamiento incluidos en el repositorio.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni soporte multilingue, al no ser un modelo de lenguaje.
- Capacidad de denoising integrada en el autoencoder, segun la denominacion del modelo.

## Casos de uso

- Clasificacion automatica de emisiones de radar en laboratorio: el modelo discrimina modulaciones intrapulso con un 74,5 % de exactitud top-1 a 0 dB de SNR, adecuado para experimentos controlados con senales sinteticas AIMC-Spec.
- Investigacion academica en reconocimiento de senales: al incluir scripts de evaluacion y reentrenamiento, permite reproducir y comparar resultados frente a baselines de clasificacion intrapulso.
- Prototipado de clasificadores embebidos en CPU: con 111.811 parametros y soporte solo CPU, puede ejecutarse en hardware modesto sin GPU para validacion temprana de pipelines.
- Benchmarking de robustez a ruido: la evaluacion por SNR entre -6 y +6 dB permite medir la degradacion del modelo a medida que aumenta el ruido.
- Analisis de datos de sensores en receptores controlados: util en prototipos de procesamiento de senal donde se dispone de grabaciones I/Q normalizadas y construccion de espectrogramas controlada.
- Generacion de conjuntos de validacion para pipelines de reconocimiento de radar: las salidas top-3 y las matrices de confusion reproducibles sirven para construir referencias internas de calidad del pipeline.

## Benchmarks y rendimiento

El autor reporta exactitud top-1 ponderada por SNR sobre el conjunto de test independiente OpenAerial Pulse IQ (30.000 pulsos, con 153 casos solo ruido por nivel):

| SNR (dB) | Top-1 accuracy |
|---:|---:|
| -6 | 58,5867 % |
| -3 | 69,2533 % |
| 0 | 74,5333 % |
| 3 | 76,9667 % |
| 6 | 78,2600 % |
| Media | 71,5200 % |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no ser aplicables a este tipo de modelo. El autor senala que la evaluacion es un replay propio y no una replicacion independiente, y que las puntuaciones no estan calibradas.

## Requisitos de hardware

- Inferencia en CPU: el autor especifica explicitamente PyTorch build para CPU y Python 3.11; la evaluacion se ejecuta en CPU con lotes de 256.
- VRAM estimada: no aplicable; el modelo opera en CPU. Con 111.811 parametros entrenables, el consumo de memoria es minimo.
- GPU recomendadas: no se especifican; el modelo cabe en cualquier GPU consumer, aunque no requiere ninguna.
- Cabe en consumer GPU: si, aunque no es necesario; se ejecuta en CPU.
- Opciones de despliegue: scripts propios `predict.py`, `evaluate_iq.py`, `check_result.py` y `baselines/train.py` incluidos en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos comparativos frente a otros modelos de clasificacion de modulacion intrapulso en la informacion disponible. El autor indica que otros experimentos de OpenAerial usaron el mismo split de test publico, pero no se aportan cifras de modelos rivales para construir una tabla comparativa.

## Limitaciones y advertencias

- Validacion limitada al conjunto sintetico AIMC-Spec v2; el rendimiento en receptores reales no esta establecido.
- No validado para familias de senal desconocidas, senales solapadas o condiciones de muestreo diferentes.
- Las puntuaciones no estan calibradas; la exactitud media del 71,52 % es una replay del propio autor, no una replicacion independiente ni un ranking mundial.
- Los resultados numericos pueden variar entre entornos de ejecucion.
- El modelo no procesa texto ni tiene multilingue; no debe esperarse capacidades de generacion, razonamiento o agentes.
- Requiere entrada estricta: vector I/Q complejo de 1.000 muestras o forma (2, 1000), finito y no nulo.
- El dataset AIMC-Spec v2 se obtiene por separado con sus propias condiciones de licencia (ver `dataset-license.json` en el repositorio).
- No dispone de cuantizaciones publicadas ni de optimizaciones de despliegue tipo vLLM/TGI.
- Riesgo de alucinacion: no aplica como tal, pero si el riesgo de clasificaciones erroneas en regimen de bajo SNR (-6 dB), donde la exactitud cae al 58,59 %.

## Enlaces

- Hugging Face: https://huggingface.co/Yehuda-Rubin/OpenAerial-Pulse-T-Denoise
- Dataset OpenAerial Pulse IQ: https://huggingface.co/datasets/Yehuda-Rubin/OpenAerial-Pulse-IQ
- Evidencia agregada (cdae.json): https://huggingface.co/datasets/Yehuda-Rubin/OpenAerial-Pulse-IQ/blob/main/results/cdae.json
- Release en GitHub: https://github.com/yehuda-rubin/OpenAerialAI/releases/tag/pulse-t-denoise-v1
- Paper AIMC-Spec (arXiv): https://arxiv.org/abs/2601.08265v2
- Dataset AIMC-Spec v2 (Kaggle): https://www.kaggle.com/datasets/sebastiancocks/aimc-spec-v2
