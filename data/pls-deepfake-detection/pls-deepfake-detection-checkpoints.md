# pls-deepfake-detection/pls-deepfake-detection-checkpoints

## Resumen

PLS (Progressive Layer-wise Supervision) es una familia de modelos de deteccion de deepfakes de voz (antispoofing) publicada por el grupo pls-deepfake-detection y presentada en la conferencia NeurIPS 2026. El repositorio agrupa los checkpoints de todos los sistemas evaluados en el articulo, construidos sobre codificadores auto-supervisados de voz (wav2vec2, HuBERT, UniSpeech-SAT, WavLM, XLS-R, MMS y omniASR) con tamanos que van de los 95M a los 1000M de parametros. La tarea es clasificacion binaria de audio: distinguir voz bona fide de voz sintetica o convertida.

La innovacion metodologica es el esquema de supervision progresiva por capas: en lugar de ajustar solo la ultima capa del codificador SSL, se acopla una misma cabeza lineal compartida a cada estado oculto y se aplica un programa de pesos exponenciales que desplaza la supervision desde las capas profundas hacia las superficiales a lo largo del entrenamiento. Esto corrige la debil discriminabilidad de las representaciones superficiales que deja el fine-tuning estandar de ultima capa.

El modelo es relevante para investigadores y equipos de seguridad que necesitan detectar audio generado por IA con codificadores SSL eficientes, y aporta recetas de entrenamiento reproducibles y checkpoints comparables entre arquitecturas. El repositorio ocupa 192,3 GB y esta pensado para inferencia y reentrenamiento con PyTorch y Lightning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificadores SSL de voz (wav2vec2, HuBERT, UniSpeech-SAT, WavLM, XLS-R, MMS, omniASR) con cabeza lineal compartida por capa y supervision progresiva |
| Parametros totales | Variable segun checkpoint: desde 95M (wav2vec2-base, HuBERT-base) hasta 1000M (XLS-R-1B, MMS-1B, omniASR-W2V-1B); familia completa en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de duracion variable; la ventana depende del codificador, tipicamente decenas de segundos) |
| Tipos de cuantizacion | No disponible (checkpoints en precision completa para PyTorch) |
| Idiomas soportados | Ingles (etiqueta de idioma del repo); los codificadores multilingues subyacentes (XLS-R, MMS, mHuBERT-147) amplian cobertura potencial |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Checkpoints PyTorch (carpetas por sistema en `results/`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

Cada sistema es un codificador transformer SSL de voz preentrenado seguido de una cabeza lineal de clasificacion binaria. La contribucion PLS anade la misma cabeza compartida a cada estado oculto del codificador y define, en la epoca \(e\), un peso exponencial \(\rho(e)=M e^{-ke}\) con \(M=1{,}5\) y \(k=0{,}05\) por defecto, de modo que los pesos por capa \(w_l(e)\) favorecen primero las capas profundas y progresivamente las superficiales. La funcion de perdida alterna: en epocas pares solo se supervisa la ultima capa (\(\mathcal L_L\)) y en epocas impares se usa la suma ponderada de perdidas por capa. La entropia cruzada se pondera con \([0{,}1, 0{,}9]\) para spoof (0) y bona fide (1).

El entrenamiento se realiza sobre el dataset ASVspoof 2019 (variante LanceaKing/asvspoof2019) y cubre multiples codificadores base y large, ademas de variantes alineadas con otros conjuntos de entrenamiento que aun no estan publicadas (ASVspoof 5, SpoofCeleb, SpeechFake, correspondientes a la Tabla 8 del articulo). El entrenamiento se ejecuto parcialmente en el supercomputador TSUBAME 4.0 del Institute of Science Tokyo, con PyTorch y Lightning. Los checkpoints publicados son reentrenamientos de los sistemas del paper.

## Capacidades

- Clasificacion binaria de audio: distingue voz bona fide de voz spoof/deepfake.
- Deteccion de ataques de sintesis y conversion de voz sobre audio en ingles.
- Evaluacion comparativa entre arquitecturas SSL (base, large, 1B) bajo un mismo protocolo.
- Inferencia por lotes mediante scripts (`scripts/submit_table_xx.sh infer`) sobre rejilla de GPU.
- Reentrenamiento reproducible con recetas por tabla del articulo (`scripts/submit_table_xx.sh train`).
- Integracion con el ecosistema transformers (pipeline `audio-classification`).
- No soporta generacion de texto, tool calling, agentes ni vision.

## Casos de uso

- Moderacion de contenido en plataformas de audio: clasificar clips subidos por usuarios como bona fide o sinteticos antes de su publicacion, usando los checkpoints base para filtrado de alto rendimiento.
- Verificacion en periodismo y fact-checking: analizar grabaciones sospechosas de voz sintetica con un sistema large o 1B para reducir falsos negativos en material sensible.
- Investigacion en antispoofing: comparar el efecto de la supervision progresiva frente al fine-tuning estandar de ultima capa sobre el mismo codificador, usando los pares `standard` y `aligned` del repositorio.
- Deteccion en centros de atencion telefonica: filtrar llamadas fraudulentas generadas con clonacion de voz antes de derivarlas a agentes humanos.
- Auditoria de datasets de voz: etiquetar automaticamente muestras sinteticas en corpus de entrenamiento para TTS o ASR y evitar contaminacion.
- Benchmark interno de robustez: emplear la familia de checkpoints como linea base reproducible en evaluaciones de nuevos ataques de sintesis y conversion de voz.
- Despliegue en pipelines de ciberseguridad: integrar el clasificador como etapa previa en sistemas de autenticacion por voz para detectar replay o voz sintetica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo referencia tablas (por ejemplo, Tabla 8) con resultados por sistema, pero los valores numericos no se incluyen en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; orientativa segun tamano del codificador (95M a 1000M de parametros) y longitud del audio.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizo en TSUBAME 4.0 y la inferencia se lanza sobre rejilla de GPU mediante scripts.
- GPU de consumo: los checkpoints base (95M) son viables en GPUs de consumo con memoria suficiente; los de 1B requieren GPUs de mayor capacidad.
- Opciones de despliegue: PyTorch con Lightning y transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a clasificacion de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PLS (este repo) | 95M-1000M por checkpoint | No disponible | Antispoofing binario | CC BY-SA 4.0 | Hugging Face + GitHub |
| AASIST | No disponible | No disponible | Antispoofing | No disponible | Codigo publico |
| Wav2Vec2 / HuBERT fine-tuned (linea base) | 95M-1000M | No disponible | Antispoofing | Segun modelo base | Hugging Face |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada; los resultados del articulo no se incluyen en la model card.

## Limitaciones y advertencias

- Entrenado principalmente sobre ASVspoof 2019; el rendimiento en ataques no vistos o en dominios distintos puede degradarse.
- Idioma declarado: ingles; el comportamiento en otras lenguas no esta validado en la model card.
- Riesgo de sesgo hacia las condiciones acusticas y codecs presentes en el conjunto de entrenamiento.
- Licencia CC BY-SA 4.0: obliga a atribucion y a compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial.
- El repositorio pesa 192,3 GB y contiene multiples checkpoints; conviene descargar solo los sistemas necesarios.
- Faltan los checkpoints de la Tabla 8 (ASVspoof 5, SpoofCeleb, SpeechFake) hasta que se complete el reentrenamiento.
- No se documentan umbrales de decision calibrados ni metricas de produccion (EER, t-DCF) en la model card.
- Es un clasificador de audio: no genera texto ni soporta tool calling, agentes o vision.

## Enlaces

- Hugging Face: https://huggingface.co/pls-deepfake-detection/pls-deepfake-detection-checkpoints
- Repositorio GitHub: https://github.com/hoanmyTran/pls-deepfake-detection
- Paper (OpenReview): https://openreview.net/forum?id=kmOSYc5cfb
- NeurIPS 2026: https://neurips.cc/virtual/2026/loc/sydney/poster/150091
- Dataset: https://huggingface.co/datasets/LanceaKing/asvspoof2019
- Modelo base omniASR-W2V-1B: https://huggingface.co/aadel4/omniASR-W2V-1B
- Modelo base omniASR-W2V-300M: https://huggingface.co/aadel4/omniASR-W2V-300M
