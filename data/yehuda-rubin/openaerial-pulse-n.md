# Yehuda-Rubin/OpenAerial-Pulse-N

## Resumen
OpenAerial-Pulse-N v1 es un clasificador compacto de modulacion intrapulso para senales de radar en formato I/Q, desarrollado por Yehuda Rubin dentro del proyecto OpenAerialAI Signals. El modelo recibe una senal compleja de 1.000 muestras (o un tensor real de forma 2x1.000) y devuelve una de 30 clases sinteticas de modulacion intrapulso; internamente calcula una STFT Hann de 64 puntos con salto 32 y potencia logaritmica.

La arquitectura es una CNN "modular": cuatro bloques de convolucion espacial y puntual seguidas de global pooling y una capa lineal de clasificacion. Con apenas 51.406 parametros entrenables (52.078 en los metadatos del Hub), es un modelo muy pequeno, orientado a ejecucion en CPU y a ser reproducible. Se distribuye bajo licencia Apache-2.0 y los pesos van en formato PyTorch safetensors.

Su relevancia es acotada: no es un modelo de lenguaje ni un foundation model, sino un estudio de arquitectura para clasificacion de modulacion que reporta un 70,8313% de precision media top-1 sobre el benchmark comunitario OpenAerial Pulse IQ, con resultados degradados de forma controlada al bajar el SNR. Es interesante para quien trabaja en guerra electronica, reconocimiento de senales o procesado de RF en dispositivos limitados, aunque su validacion es exclusivamente sintetica y autorreportada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CNN modular (4 bloques de convolucion espacial y puntual, global pooling, capa lineal); preprocesado interno con STFT 64 puntos, hop 32 y potencia logaritmica bajo ventana Hann |
| Parametros totales | 51.406 entrenables segun model card; 52.078 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (clasificador de ventana fija de 1.000 muestras I/Q) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch, safetensors |
| Entrada | vector complejo de 1.000 muestras o tensor real de forma (2, 1000) |
| Salida | 30 clases de modulacion intrapulso (etiquetas de modulacion intrapulso) |
| Libreria | pytorch (Python 3.11, build de CPU) |

## Arquitectura y entrenamiento
La red consta de cuatro bloques compuestos por convolucion espacial seguida de convolucion puntual, y termina con global pooling y una cabeza lineal de clasificacion sobre 30 clases. El modelo integra el calculo de la STFT (ventana Hann de 64 puntos, salto 32, potencia logaritmica) dentro del propio flujo de inferencia, de modo que el usuario no tiene que preprocesar la senal salvo pasar un vector I/Q de 1.000 muestras. El cargador normaliza la RMS de la ventana.

El entrenamiento se realizo sobre AIMC-Spec v2, obtenido por separado desde Kaggle, con semilla 42, 3.200 ejemplos por clase para entrenamiento y 800 para validacion, optimizador AdamW, lotes de 128 y un maximo de 24 epocas; la mejor puntuacion media de validacion selecciono la epoca 23. No se usaron pesos preentrenados externos ni modelo teacher. La evaluacion emplea semilla 4343, lotes de CPU de 256 y ponderacion igual por SNR. El autor ejecuto una repeticion en CPU con los mismos pesos y semilla que reprodujo exactamente las matrices de confusion, lo que constituye una replica de autor, no una replicacion independiente.

## Capacidades
- Clasificacion de modulacion intrapulso en 30 clases sinteticas a partir de senales I/Q de 1.000 muestras.
- Preprocesado espectral integrado (STFT Hann 64 puntos, hop 32, potencia logaritmica).
- Normalizacion automatica de la RMS de la ventana en el cargador.
- Ejecucion en CPU con PyTorch en Python 3.11.
- Devuelve las tres etiquetas con mayor probabilidad softmax mediante el script `predict.py`.
- No dispone de generacion de texto, razonamiento en lenguaje natural, codigo, tool calling, agentes ni capacidades multilingues.
- No soporta vision, audio ni modo de pensamiento; el objeto de entrada es una senal RF.

## Casos de uso
- Reconocimiento de emisores en equipos de guerra electronica: integrar el modelo en un pipeline que segmenta pulsos de un receptor y clasifica cada pulso en una de las 30 clases de modulacion intrapulso, aprovechando que solo necesita un vector de 1.000 muestras y corre en CPU.
- Monitorizacion de espectro y analisis de interferencias: como clasificador de ventanas de 1.000 muestras en un sistema de escucha continua, identificando patrones de modulacion antes de decidir si una senal es de interes.
- Prototipado y ensenanza de procesado de senal: la combinacion de STFT integrada y red de 51.406 parametros lo hace util como ejemplo reproducible de clasificacion espectral, con scripts de evaluacion y reentrenamiento incluidos.
- Evaluacion comparativa de arquitecturas: sirve como linea base compacta ("lpi" en el script de entrenamiento) frente a modelos mayores en el mismo benchmark sintetico y misma particion de test.
- Validacion de pipelines de datos I/Q: el script `evaluate_iq.py` permite comprobar en minutos que un flujo de adquisicion, normalizacion y formateo de senales complejas produce predicciones coherentes.
- Despliegue en nodos de borde con recursos minimos: al no requerir GPU y tener pesos de repo practicamente nulos (0,0 GB declarados), encaja en plataformas embebidas donde no cabe un modelo de mayor tamano.
- Analisis de robustez frente a ruido: los resultados por nivel de SNR permiten calibrar umbrales de rechazo en escenarios entre -6 dB y 6 dB.

## Benchmarks y rendimiento
Precision top-1 sobre el benchmark OpenAerial Pulse IQ (30.000 pulsos por nivel, incluidos 153 casos solo-ruido por nivel), ejecucion del autor en CPU:

| SNR (dB) | Top-1 accuracy |
|---:|---:|
| -6 | 56,8700% |
| -3 | 68,9800% |
| 0 | 74,1400% |
| 3 | 76,6033% |
| 6 | 77,5633% |
| Media (test independiente) | 70,8313% |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks al uso, ya que el modelo no es un LLM. Tampoco se incluyen comparaciones numericas frente a otros clasificadores de modulacion en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: practicamente nula; el autor indica ejecucion en CPU con batches de 256 durante la evaluacion.
- GPU recomendadas: no requeridas. Cualquier CPU con PyTorch 3.11 es suficiente; no se documenta soporte CUDA en los scripts de origen.
- Cabe en GPU de consumo: si, en cualquier GPU consumer por el tamano del modelo (51.406 parametros), aunque no es el escenario previsto.
- Opciones de despliegue: PyTorch en CPU mediante `predict.py` y `evaluate_iq.py`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles. El unico dato operativo es el uso de lotes de CPU de 256 en la evaluacion y de 128 en entrenamiento.

## Comparativa con modelos similares
| Modelo | Parametros | Ventana de entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenAerial-Pulse-N v1 | 51.406 entrenables | 1.000 muestras I/Q | 30 | Apache-2.0 | Hugging Face + release de GitHub |
| Modelos de la publicacion AIMC-Spec | no disponible | no disponible | no disponible | no disponible | checkpoints excluidos de este release |
| Otros experimentos OpenAerial | no disponible | misma particion de test | no disponible | Apache-2.0 | no disponible en la informacion proporcionada |

No hay en la informacion disponible modelos comparables con cifras publicadas frente a los que contrastar directamente; la model card solo menciona que otros experimentos del proyecto usaron la misma particion de test.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgo, pero el entrenamiento se limita a senales sinteticas de una unica fuente (AIMC-Spec v2).
- Riesgo de alucinacion en el sentido clasico no aplica, pero si hay riesgo de clasificacion erronea confiada: las puntuaciones softmax no estan calibradas, segun el propio autor.
- Dominio restringido: solo valido para 30 clases sinteticas de modulacion intrapulso; el uso con familias de senales desconocidas, senales solapadas o condiciones de muestreo distintas no ha sido validado.
- Rendimiento degradado con ruido: 56,8700% top-1 a -6 dB frente a 77,5633% a 6 dB, con 153 casos solo-ruido por nivel que el modelo debe rechazar o clasificar erroneamente.
- Los resultados son una replica del autor con el mismo codigo, pesos y semilla; no constituyen replicacion independiente ni evaluacion sobre receptores reales, y no implican un ranking frente a otros modelos.
- Licencia Apache-2.0 permite uso comercial, pero el dataset AIMC-Spec v2 se distribuye aparte y tiene su propia licencia (ver `dataset-license.json`); los checkpoints y codigo de terceros de la publicacion no se incluyen.
- Pesos y codigo provienen de un proyecto independiente; la model card advierte que los resultados numericos pueden variar entre entornos.
- Los metadatos del Hub (52.078 parametros) y la model card (51.406 entrenables) difieren ligeramente; conviene verificar al cargar los pesos.
- Actividad practicamente nula en el Hub (0 descargas y 0 likes en el momento de la ficha) y republicacion reciente, sin validacion de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Yehuda-Rubin/OpenAerial-Pulse-N
- Dataset del benchmark: https://huggingface.co/datasets/Yehuda-Rubin/OpenAerial-Pulse-IQ
- Evidencia agregada: https://huggingface.co/datasets/Yehuda-Rubin/OpenAerial-Pulse-IQ/blob/main/results/lpi.json
- Release de GitHub: https://github.com/yehuda-rubin/OpenAerialAI/releases/tag/pulse-n-v1
- Dataset AIMC-Spec v2 (Kaggle): https://www.kaggle.com/datasets/sebastiancocks/aimc-spec-v2
- Paper AIMC-Spec: https://arxiv.org/abs/2601.08265v2
