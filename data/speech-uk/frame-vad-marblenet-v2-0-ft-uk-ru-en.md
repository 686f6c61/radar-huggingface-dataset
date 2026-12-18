# speech-uk/frame-vad-marblenet-v2.0-ft-uk-ru-en

## Resumen

Frame VAD MarbleNet v2.0 fine-tuned es un detector de actividad de voz (VAD) derivado de `nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0`, publicado por el usuario `speech-uk`. Se trata de una red MarbleNet muy pequena (91,4K parametros) que produce una probabilidad de voz cada 20 ms sobre features log-mel de NeMo, y que ha sido ajustada durante 6 epocas con 100 horas de audio de YouTube en ucraniano, ruso e ingles, ademas de musica sin voz y ruido de MUSAN.

El modelo no busca superar a v2.0 en todos los ejes, sino mover el compromiso: conserva mejor la voz, corta y pierde menos palabras y genera menos fragmentos pero mas largos. El precio es una mayor tasa de falsos positivos de habla, especialmente en pausas con musica o aplausos, que v2.0 rechaza mejor.

Es relevante para pipelines de reconocimiento automatico del habla (ASR) en ucraniano, ruso e ingles, donde el chunking previo afecta directamente al WER, y para entornos de telefonia (banda 300-3400 Hz) donde v2.0 pierde mas voz. Se distribuye en tres formatos equivalentes (NumPy `.npz`, ONNX y checkpoint PyTorch) bajo la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarbleNet (red convolucional para VAD, base `nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0`) |
| Parametros totales | 91,4K |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana deslizante con features de 25 ms y hop de 10 ms, salida cada 20 ms |
| Tipos de cuantizacion | no disponible (pesos en `.npz`, `.onnx` y `.pt`; el tag indica `base_model:quantized:nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0`) |
| Idiomas soportados | ucraniano (uk), ruso (ru), ingles (en) |
| Licencia | NVIDIA Open Model License (`license: other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | NumPy `.npz` (BatchNorm plegada), ONNX Runtime `.onnx`, PyTorch `.pt` |

## Arquitectura y entrenamiento

La arquitectura es MarbleNet, una red convolucional ligera de 91,4K parametros que opera sobre espectrogramas log-mel de NeMo: 16 kHz, ventana Hann de 25 ms, hop de 10 ms, FFT de 512 puntos, 80 bandas mel, pre-enfasis 0.97 y sin normalizacion. La entrada ONNX es `features` con forma `[batch, 80, time]` y `length` `[batch]`; la salida es `probs`, una probabilidad de voz por trama de 20 ms. Los tres formatos publicados producen la misma salida (diferencia maxima de 1e-7).

El ajuste fino se realizo durante 6 epocas con SGD (lr 0.001, momentum 0.9, weight decay 0.001, batch 64 x 8 s). Datos de voz: 99,5 h de YODAS v3.1 (33 h por idioma: ucraniano, ruso e ingles), con clips de subtitulos confirmados por un reconocedor independiente y sus marcas de tiempo por palabra; clips de un mismo video se unieron en ficheros de hasta 60 s con 0,3-2 s de silencio entre ellos. Una trama se etiqueta como voz si esta a menos de 0,25 s de una palabra, y las pausas inferiores a 0,5 s se consideran voz. Datos de no-voz: MUSAN, 27 h de musica sin voz y 5,7 h de ruido, mezclados bajo la voz a 0-20 dB SNR con probabilidad 0,6. Aumento de datos: ganancia, ruido blanco, SpecAugment (receta de NeMo) y canal telefonico simulado (300-3400 Hz, μ-law de 8 bits) con probabilidad 0,2.

Una version anterior (commit `a0d9251`) se entreno con etiquetas mas estrictas (palabras ± 0,1 s): reducia falsas alarmas pero cortaba y perdia mas palabras que v2.0, empeorando el ASR sobre sus fragmentos. El checkpoint final se selecciono por los resultados de chunking, no por el error de validacion a nivel de trama, que prefiere segmentos mas ajustados.

## Capacidades

- Deteccion de actividad de voz trama a trama: una probabilidad de voz cada 20 ms.
- Segmentacion de audio en fragmentos de voz mediante post-procesado con umbrales de onset/offset (0,3 en la evaluacion), padding de 0,2 s y duraciones minimas de 0,2 s.
- Multilingue en ucraniano, ruso e ingles, con datos de entrenamiento de los tres idiomas.
- Robustez a musica sin voz, ruido de fondo y mezclas a 0-20 dB SNR.
- Robustez a canal telefonico simulado (300-3400 Hz, μ-law de 8 bits).
- Inferencia en NumPy puro (sin dependencias de framework) u ONNX Runtime.
- No soporta tool calling, agentes, generacion de texto ni capacidades multimodales: es exclusivamente un clasificador de tramas de audio.

## Casos de uso

- Chunking previo a ASR en ucraniano, ruso e ingles: el modelo segmenta audio largo en fragmentos de voz que se transcriben por separado con un reconocedor como `speech-uk/w2v-bert-v6`. En YODAS reduce el WER de 9,01% a 8,07% y las palabras cortadas de 0,44% a 0,35% respecto a v2.0, gracias a fragmentos menos numerosos y mas largos (438 frente a 729).
- Transcripcion de audio telefonico: con canal simulado de 300-3400 Hz, el modelo reduce la voz perdida a nivel de trama de 2,9% a 1,6% en FLEURS y de 1,4% a 1,2% en YODAS frente a v2.0, con AUROC de 0,953 y 0,915 respectivamente.
- Deteccion de voz en contenido de YouTube con musica y aplausos: aunque conserva mas pausas no habladas (39% frente a 22% en YODAS), reduce la voz perdida de 8,39% a 7,23%, util cuando perder habla es mas costoso que incluir silencio.
- Procesado por lotes de bajo coste en CPU: al ser un modelo de 91,4K parametros exportable a ONNX y ejecutable en NumPy puro, puede integrarse en servidores sin GPU para pre-segmentar archivos de audio antes de un ASR mas pesado.
- Filtrado previo en pipelines de datos de entrenamiento ASR: permite descartar segmentos sin voz y conservar fragmentos con habla, con un 1,7% de falsas alarmas sobre 1,9 h de musica y ruido de MUSAN sin voz.
- Deteccion de actividad de voz en aplicaciones de grabacion o reuniones en tiempo real: la salida cada 20 ms con umbrales ajustables (onset/offset) permite activar o cerrar la captura con latencias de decenas de milisegundos.
- Evaluacion y ajuste fino posterior: el checkpoint `.pt` y el codigo `training/model.py` (`load_model`) permiten reentrenar sobre nuevos idiomas o dominios acusticos.

## Benchmarks y rendimiento

Evaluacion sobre audio de prueba en ucraniano sin videos en comun con el entrenamiento: 35 videos de YouTube de YODAS (3 h, con algo de musica) y 30 ficheros de habla leida de FLEURS (2,5 h). Post-procesado comun: umbrales 0,3, padding 0,2 s, duraciones minimas 0,2 s. Cada fragmento detectado se transcribe con `speech-uk/w2v-bert-v6`; una palabra se considera cortada si un limite de fragmento cae dentro de ella y perdida si queda fuera de todos los fragmentos. El WER de FLEURS se mide contra la transcripcion humana (7,92% sin VAD); el de YODAS, contra la salida del reconocedor sobre el fichero completo.

### Chunking para reconocimiento del habla

| Conjunto | Modelo | Voz perdida | Palabras cortadas | Palabras perdidas | WER | Fragmentos | Pausas >= 3 s dentro de fragmentos |
|---|---|---:|---:|---:|---:|---:|---:|
| FLEURS | v2.0 | 0,91% | 0,26% | 0,01% | 7,31% | 814 | 11% |
| FLEURS | este modelo | 0,87% | 0,24% | 0,00% | 7,21% | 760 | 17% |
| YODAS | v2.0 | 8,39% | 0,44% | 1,16% | 9,01% | 729 | 22% |
| YODAS | este modelo | 7,23% | 0,35% | 1,12% | 8,07% | 438 | 39% |

La diferencia de WER en FLEURS (0,1 puntos) esta dentro del ruido. En YODAS la mayoria de pausas largas son musica o aplausos: v2.0 deja un 22% de ese tiempo dentro de los fragmentos y este modelo un 39%.

### Nivel de trama

Voz perdida y falsas alarmas en porcentaje del tiempo de voz y de no-voz, sin puntuar 0,25 s alrededor de los limites de etiqueta; las etiquetas son las palabras del reconocedor ± 0,1 s con pausas inferiores a 0,3 s fusionadas, por lo que un modelo que conserva pausas cortas obtiene una falsa alarma alta. "phone" es el mismo audio a traves de un canal telefonico simulado.

| Conjunto | AUROC v2.0 | AUROC este modelo | Voz perdida / falsa alarma v2.0 | Voz perdida / falsa alarma este modelo |
|---|---:|---:|---:|---:|
| YODAS | 0,928 | 0,930 | 1,7% / 28,0% | 1,4% / 43,9% |
| YODAS, phone | 0,908 | 0,915 | 1,4% / 37,1% | 1,2% / 43,4% |
| FLEURS | 0,962 | 0,968 | 0,6% / 5,0% | 0,6% / 8,0% |
| FLEURS, phone | 0,948 | 0,953 | 2,9% / 6,5% | 1,6% / 7,8% |

Falsas alarmas sobre musica y ruido de MUSAN reservados (1,9 h, sin voz): 1,5% del tiempo para v2.0 y 1,7% para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 91,4K parametros el modelo ocupa del orden de cientos de kilobytes en los tres formatos, por lo que la memoria necesaria es despreciable frente a la del propio audio de entrada.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime o PyTorch es suficiente. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo e incluso en CPU: existe una ruta de inferencia en NumPy puro (`marblenet/numpy_model.py`) y otra en ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (`.onnx`), NumPy (`.npz`) y PyTorch (`.pt`) con el codigo del Space `speech-uk/vad-marblenet`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada / salida | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `speech-uk/frame-vad-marblenet-v2.0-ft-uk-ru-en` (este) | 91,4K | log-mel 80 bandas; probabilidad cada 20 ms | uk, ru, en | NVIDIA Open Model License | Hugging Face, `.npz` / `.onnx` / `.pt` |
| `nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0` | 91,4K | log-mel 80 bandas; probabilidad cada 20 ms | multilingue (segun modelo base) | NVIDIA Open Model License | Hugging Face |
| `speech-uk/w2v-bert-v6` | no disponible | no disponible (reconocedor ASR) | no disponible | no disponible | Hugging Face; usado como ASR de referencia en la evaluacion |

Frente a v2.0, este ajuste gana en AUROC en los cuatro conjuntos evaluados (0,930 frente a 0,928 en YODAS; 0,968 frente a 0,962 en FLEURS), reduce la voz perdida y las palabras cortadas, y baja el WER sobre fragmentos en YODAS de 9,01% a 8,07%, a costa de mas falsas alarmas a nivel de trama (43,9% frente a 28,0% en YODAS) y mas pausas largas dentro de los fragmentos (39% frente a 22%).

## Limitaciones y advertencias

- El modelo prioriza conservar la voz: incrementa notablemente las falsas alarmas a nivel de trama (43,9% frente a 28,0% en YODAS) y retiene mas pausas con musica o aplausos dentro de los fragmentos (39% frente a 22%). Si el objetivo es rechazar no-voz, v2.0 puede ser preferible.
- Las etiquetas de entrenamiento son generadas por un reconocedor independiente, no por transcripcion humana, por lo que heredan sus errores y sesgos.
- La evaluacion se limita a ucraniano, ruso e ingles y a audio de YouTube y FLEURS; no hay datos publicados para otros idiomas, acentos o dominios acusticos.
- En FLEURS la diferencia de WER frente a v2.0 (0,1 puntos) esta dentro del ruido; no debe interpretarse como una mejora significativa en habla leida limpia.
- El modelo se selecciono por resultados de chunking, no por error de validacion a nivel de trama; su rendimiento como detector de tramas independiente es peor en falsas alarmas que el de v2.0.
- La licencia es la NVIDIA Open Model License, no una licencia open source estandar; deben revisarse sus terminos antes de uso comercial.
- El modelo base esta marcado como cuantizado (`base_model:quantized:nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0`), pero no se detalla el esquema de cuantizacion aplicado.
- Es un clasificador de tramas: no transcribe, no genera texto y no incorpora deteccion de hablante ni puntuacion; requiere un ASR posterior para obtener texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speech-uk/frame-vad-marblenet-v2.0-ft-uk-ru-en
- Modelo base: https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0
- Space con demo y codigo de entrenamiento y evaluacion: https://huggingface.co/spaces/speech-uk/vad-marblenet
- Reconocedor usado en la evaluacion: https://huggingface.co/speech-uk/w2v-bert-v6
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- MUSAN (dataset de musica, voz y ruido): https://www.openslr.org/17/
