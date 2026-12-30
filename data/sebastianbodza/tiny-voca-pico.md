# SebastianBodza/tiny-voca-pico

## Resumen

tiny-voca-pico es una version podada y destilada de n4ze3m/tiny-voca, un modelo de sintesis de voz (text-to-speech) en ingles desarrollado originalmente por Muhammed Nazeem. La version pico, publicada por SebastianBodza, reduce el numero de parametros de 4,54 M a 1,69 M (un 62,7 % menos) manteniendo dos voces fijas (F2 y M2), el mismo frontend de fonemizacion y el mismo formato de entrada y salida.

El modelo esta pensado para inferencia en CPU: en ONNX con un solo hilo alcanza 91 veces el tiempo real frente a las 56 del modelo original, un incremento de rendimiento de aproximadamente 1,6x. La calidad medida por WER con Whisper large-v3-turbo es identica (0,6 % en ambos), aunque la distancia de Frechet con WavLM empeora de 8,9 a 12,5, lo que indica que el original sigue estando mas cerca de las grabaciones reales.

Es relevante ahora porque demuestra que un TTS neuronal de dos voces puede ejecutarse en un unico hilo de CPU con un fichero ONNX int8 de 5,7 MB, lo que abre su uso en dispositivos embebidos, navegadores o entornos sin GPU donde el coste de inferencia es el principal cuello de botella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 11 bloques con atencion, prediccion de duraciones, tono, energia y parametros de filtro; sintetizador con oscilador de pitch y filtros |
| Parametros totales | 1.690.315 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (una frase por llamada en ONNX, terminada en signo de puntuacion) |
| Tipos de cuantizacion | float32, fp16 (matrices en mitad de precision, computo en float32), int8 y q4 (`MatMulNBits`) en ONNX |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6,8 MB), PyTorch .pt (6,8 MB), ONNX float32 (10,0 MB), fp16 (7,0 MB), int8 (5,7 MB), q4 (4,9 MB) |

## Arquitectura y entrenamiento

El modelo parte de tiny-voca, un transformer de 11 bloques con 4 cabezas de atencion y 640 neuronas en la capa feed-forward por bloque (4,54 M de parametros en total). Ademas de las matrices del transformer, el pipeline predice duraciones, tono, energia y parametros de filtro, y sintetiza la forma de onda mediante un oscilador de pitch y filtros digitales que se mantienen en float32.

La construccion de la version pico se hizo en dos fases. Primero, poda estructurada: en cada uno de los 11 bloques se conservaron 2 de las 4 cabezas de atencion y 160 de las 640 neuronas feed-forward, seleccionando las de mayor contribucion a la senal medida sobre lotes de entrenamiento; el resto de componentes se copio sin cambios. Segundo, ajuste corto de 5.000 pasos (aproximadamente media hora en una RTX 3090 compartida) en el que el modelo podado aprendio a igualar los estados ocultos, duraciones, pitch, energia y parametros de filtro del original, usando los fonemas y duraciones del conjunto de entrenamiento original. No se empleo entrenamiento adversarial ni funcion de perdida sobre las grabaciones reales. Las estrategias de destilacion, poda y cuantizacion se aplican a los metadatos del repo, pero la model card no detalla hiperparametros adicionales.

## Capacidades

- Sintesis de voz en ingles a 24 kHz con dos voces fijas: F2 (indice 0) y M2 (indice 1).
- Control de velocidad (`speed`), desplazamiento de tono (`pitch_shift`) y rango de tono (`pitch_range`) como parametros de entrada.
- Fonemizacion integrada mediante la libreria dizione (`DIZIONE_DATA=phonemizer`, `TINY_VOCA_FRONTEND=own`).
- Inferencia en PyTorch (carpeta `tiny_voca/` incluida en el repositorio) y en ONNX Runtime.
- Ejecucion en CPU: 91x tiempo real en ONNX con un hilo.
- No soporta clonacion de voz, ni otros idiomas distintos del ingles, ni tool calling, ni razonamiento multimodal.

## Casos de uso

- Locucion de avisos y notificaciones en aplicaciones de escritorio o moviles: con un ONNX int8 de 5,7 MB y 91x tiempo real en un hilo de CPU, el modelo puede sintetizar mensajes cortos sin GPU ni conexion a red.
- Sistemas embebidos y dispositivos IoT con voz: el peso de 1,69 M de parametros y un fichero q4 de 4,9 MB permiten integrar TTS en placas con CPU modestas, enviando una frase terminada en signo de puntuacion por llamada.
- Accesibilidad y lectura de pantalla sin conexion: el modelo puede leer en voz alta texto en ingles en aplicaciones de navegador o lector de pantalla del lado cliente con ONNX Runtime Web, sin servidor.
- Prototipado rapido de interfaces conversacionales: para validar flujos de voz en ingles con dos voces (F2/M2) antes de invertir en un TTS mas grande o en clonacion de voz.
- Generacion de audiolibros o contenidos cortos con dos voces: permite alternar F2 y M2 en guiones o dialogos, con control de velocidad y pitch, en entornos sin GPU.
- Pruebas de regresion de pipelines de audio: el modelo predice duraciones ademas del audio, lo que sirve para validar alineamientos y sincronizacion en herramientas de doblaje o subtitulado sobre texto en ingles.

## Benchmarks y rendimiento

Evaluacion sobre 200 frases del split de test no vistas durante el entrenamiento. Texto de entrada, audio de salida, comparado con las grabaciones originales.

| Metrica | Grabaciones | tiny-voca | pico |
|---|---:|---:|---:|
| Parametros | — | 4.537.291 | 1.690.315 |
| WER (Whisper large-v3-turbo) | 1,1 % | 0,6 % | 0,6 % |
| Distancia mel a la grabacion (DTW), menor es mejor | 0 | 0,722 | 0,723 |
| Distancia de Frechet WavLM, menor es mejor | 0 | 8,9 | 12,5 |
| Similitud de voz (WavLM) | 1 | 0,938 | 0,931 |
| UTMOS | 4,44 | 4,34 | 4,35 |
| Velocidad ONNX, un hilo de CPU | — | 56x tiempo real | 91x tiempo real |

Rendimiento por fichero ONNX:

| Fichero | Tamano | WER | Distancia de Frechet |
|---|---:|---:|---:|
| `model.safetensors` | 6,8 MB | 0,6 % | 12,5 |
| `tiny-voca-pico.pt` | 6,8 MB | mismos pesos | — |
| `onnx/model.onnx` (float32) | 10,0 MB | 0,6 % | 12,4 |
| `onnx/model_fp16.onnx` | 7,0 MB | 0,6 % | 12,4 |
| `onnx/model_int8.onnx` | 5,7 MB | 0,6 % | 12,5 |
| `onnx/model_q4.onnx` | 4,9 MB | 0,8 % | 13,0 |

Las diferencias de WER entre original y pico estan dentro del ruido. La distancia de Frechet empeora de forma apreciable en pico (12,5 frente a 8,9). No se ha realizado test de escucha formal.

## Requisitos de hardware

- Inferencia en CPU: viable y es el modo de referencia; 91x tiempo real en ONNX con un solo hilo.
- VRAM estimada: no aplica en el modo CPU; el mayor artefacto ONNX ocupa 10,0 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (incluidas GTX 1060 o inferiores) ejecuta el modelo, ya que el peso en memoria es inferior a 10 MB; la RTX 3090 se menciona como hardware de entrenamiento, no de inferencia.
- Cabe en GPU consumer: si, sin restricciones practicas.
- Despliegue: ONNX Runtime (`onnx/model_int8.onnx` o `onnx/model_q4.onnx`, siendo q4 el que exige una version reciente de onnxruntime por usar `MatMulNBits`) y Python con `tiny_voca/` para PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 91x tiempo real en ONNX con un hilo de CPU; no se publican medidas de latencia por frase ni de throughput en GPU.
- Notas de cuantizacion: solo se cuantizan las matrices de los bloques transformer; el oscilador de pitch y los filtros permanecen en float32. `model_fp16.onnx` ahorra espacio pero no tiempo, porque el calculo se hace en float32.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Voces | Licencia | Motor / formato | Notas |
|---|---:|---|---|---|---|---|
| tiny-voca-pico | 1,69 M | en | 2 fijas (F2, M2) | Apache-2.0 | ONNX y PyTorch | 91x tiempo real en CPU |
| tiny-voca | 4,54 M | en | 2 fijas (F2, M2) | Apache-2.0 | ONNX y PyTorch | 56x tiempo real en CPU, mejor distancia de Frechet (8,9 frente a 12,5) |
| Piper (rhasspy) | no disponible | varios | por modelo | MIT | ONNX | TTS de CPU con repertorio de voces por idioma, no directamente comparable en parametros |
| Otros TTS grandes tipo XTTS v2 | no disponible | multilingue | clonacion | no disponible | PyTorch | Soporta clonacion de voz, con mayor huella y coste de inferencia |

Las cifras de modelos no presentes en la informacion proporcionada no se incluyen por no estar verificadas; se recomienda consultar sus respectivas model cards antes de comparar.

## Limitaciones y advertencias

- Solo ingles: no dispone de soporte multilingue.
- Dos voces fijas (F2, M2) y sin clonacion de voz.
- Datos de entrenamiento sinteticos: se hereda la advertencia del modelo original sobre nombres poco comunes mal pronunciados.
- Una frase por llamada ONNX, terminada en signo de puntuacion; no esta pensado para entradas largas sin segmentar.
- Mayor distancia de Frechet frente a las grabaciones (12,5 frente a 8,9 en el original) y no existe test de escucha formal, por lo que la calidad percibida esta menos verificada.
- `model_q4.onnx` usa `MatMulNBits` y requiere una version reciente de onnxruntime; su WER empeora a 0,8 %.
- `model_fp16.onnx` no reduce latencia porque el computo sigue en float32.
- El paquete original de tiny-voca no carga los pesos podados: hay que usar la carpeta `tiny_voca/` incluida en este repositorio, que modifica la atencion para el numero reducido de cabezas.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones de los datos del fonemizador hay que consultarlas en `phonemizer/`; el conjunto de datos original es CC BY 4.0.
- No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) porque el modelo no es de texto generativo ni de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SebastianBodza/tiny-voca-pico
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Codigo original: https://github.com/n4ze3m/tiny-voca
- Dataset original: https://huggingface.co/datasets/n4ze3m/tiny-voca
- Fonemizador dizione: https://github.com/n4ze3m/dizione
- Muestras de audio: https://huggingface.co/SebastianBodza/tiny-voca-pico/resolve/main/samples/F2-1.wav y https://huggingface.co/SebastianBodza/tiny-voca-pico/resolve/main/samples/M2-4.wav
