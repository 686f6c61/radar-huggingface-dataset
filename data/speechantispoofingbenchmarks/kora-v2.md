# SpeechAntiSpoofingBenchmarks/Kora-v2

## Resumen

Kora-v2 es un modelo de clasificacion de audio especializado en deteccion de deepfakes de voz (anti-spoofing), desarrollado por Muhammad Temirbolatov y redistribuido por el espacio SpeechAntiSpoofingBenchmarks como copia empaquetada para su arena de evaluacion. Se construye sobre una arquitectura WavLM de tipo transformer con 94,5 millones de parametros, ajustada para clasificacion binaria de secuencias (humano real frente a audio sintetico generado por IA) y orientada a voz en ruso.

El modelo resuelve un problema concreto y creciente: distinguir grabaciones de voz humana legitima de audio sintetico producido por generadores de texto a voz y clonacion de voz. Su relevancia actual radica en que los sistemas de verificacion de voz, los call centers y las plataformas de contenido necesitan filtros fiables frente a la explosion de deepfakes de audio, y Kora-v2 ofrece un checkpoint pequeno (0,6 GB en el repositorio), con licencia Apache-2.0 y ejecutable con la libreria transformers.

La version publicada por SpeechAntiSpoofingBenchmarks mantiene pesos y configuracion identicos al modelo original e incluye un wrapper (`KoraV2`) y un motor TensorRT opcional (`KoraV2TRT`) para acelerar la inferencia. El protocolo de evaluacion fija audio mono a 16 kHz, sin normalizacion, con una ventana de 64.000 muestras (4,0 segundos) y puntuacion `logit(REAL_HUMAN) - logit(DEEPFAKE_AI)`, donde valores mas altos indican audio bona fide.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM (transformer para audio) con cabeza de clasificacion de secuencias (`WavLMForSequenceClassification`) |
| Parametros totales | 94.579.314 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64.000 muestras de audio (4,0 s a 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | ruso (segun tags de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), acompanado de `config.json` y `preprocessor_config.json` |

## Arquitectura y entrenamiento

Kora-v2 parte de un backbone WavLM, un transformer preentrenado para representaciones de voz que combina enmascaramiento predictivo con modelado discriminativo de habla. Sobre ese backbone se anade una cabeza de clasificacion de secuencias que produce dos logits (REAL_HUMAN y DEEPFAKE_AI) a partir de una ventana fija de 4 segundos. El modelo base declarado es `thetemirbolatov/kora-v2`, y la copia de la arena conserva sin cambios los pesos y las configuraciones del autor original.

La model card no detalla el numero de tokens de audio empleados en el ajuste, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El titulo de la cita bibliografica indica que se trata de un modelo multi-generador de anti-spoofing para voz en ruso, lo que sugiere entrenamiento frente a audio sintetico producido por varios generadores TTS, aunque no se especifica cuales ni en que proporcion. La innovacion practica de esta copia es el empaquetado para evaluacion reproducible: protocolo fijo de muestreo, tiling de clips cortos hasta 64.000 muestras, recorte unico y una implementacion TensorRT opcional para reducir latencia.

## Capacidades

- Clasificacion binaria de audio de voz: distingue voz humana legitima (bona fide) de voz sintetica generada por IA (deepfake).
- Deteccion de deepfakes de audio y anti-spoofing en espanol de aplicacion general a pipelines de verificacion de voz.
- Puntuacion continua mediante la diferencia de logits `logit(REAL_HUMAN) - logit(DEEPFAKE_AI)`, util para umbralizar segun el coste de falsos positivos y falsos negativos.
- Procesamiento de clips de hasta 4,0 segundos; los clips mas cortos se repiten en mosaico (tile) hasta alcanzar las 64.000 muestras.
- Inferencia con la libreria transformers y wrapper propio (`KoraV2`), con opcion de motor TensorRT (`KoraV2TRT`).
- Soporte de procesamiento por lotes (`score_batch`) con arrays numpy de audio a 16 kHz.
- Capacidad multilingue: no disponible; la model card solo declara ruso.
- No es un modelo generativo: no produce texto, codigo ni respuestas conversacionales, y no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Verificacion de voz en banca telefonica: el modelo puntua cada segmento de 4 segundos de la llamada y permite marcar como sospechosas las intervenciones con puntuacion baja (mas cerca de DEEPFAKE_AI), gracias a su ventana fija y a la salida continua de logits.
- Moderacion de contenido en plataformas de audio: integrado en un pipeline de subida, analiza fragmentos de 4 segundos de podcasts, notas de voz o audios virales para detectar voces clonadas antes de su publicacion.
- Filtro previo en sistemas de autenticacion biometrica: actua como capa anti-spoofing antes del reconocimiento de hablante, descartando audios sinteticos que intenten suplantar a un usuario registrado.
- Evaluacion comparativa de generadores TTS: al ser un modelo multi-generador, sirve para medir la detectabilidad de distintos sistemas de sintesis en benchmarks internos de seguridad.
- Analisis forense de grabaciones: los peritos pueden obtener una puntuacion objetiva por ventana de 4 segundos para apoyar el analisis de evidencia audio en ruso.
- Monitorizacion de fraude en call centers: desplegado con TensorRT o transformers en servidores de CPU/GPU, puntua en tiempo real las llamadas entrantes y genera alertas cuando la proporcion de ventanas sinteticas supera un umbral configurable.
- Investigacion en anti-spoofing: la copia de la arena facilita reproducir resultados con un protocolo fijo (16 kHz, mono, sin normalizacion, 64.000 muestras), util para comparar nuevos detectores contra Kora-v2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como EER, AUC ni tasas de error por generador, y la arena de evaluacion no aporta cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 para los 94,6 millones de parametros, mas el overhead de activaciones de WavLM para una ventana de 64.000 muestras; en la practica, entre 1 y 2 GB en fp32 y menos de 1 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sobradamente, y las GPU de gama alta permiten mayor throughput por lotes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: libreria transformers con el wrapper `KoraV2` incluido en el repositorio; motor TensorRT opcional (`KoraV2TRT`, construido localmente, no distribuido); al ser un modelo de audio clasificacion, no aplican vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible; no se publican mediciones. El repo ocupa 0,6 GB, lo que facilita el despliegue en contenedores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kora-v2 (esta ficha) | 94,6 M | 64.000 muestras (4,0 s) | Anti-spoofing de voz en ruso | Apache-2.0 | Hugging Face (copia de arena y original) |
| thetemirbolatov/kora-v2 | no disponible en los datos | no disponible | Anti-spoofing de voz en ruso | Apache-2.0 | Hugging Face (modelo original) |
| Alternativas de anti-spoofing basadas en WavLM | no disponible | no disponible | Deteccion de deepfake de audio | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion entre esta copia y su modelo original.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al estar orientado a ruso su rendimiento en otros idiomas o acentos no esta garantizado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea (falsos positivos de deepfake sobre voz humana o falsos negativos sobre audio sintetico), especialmente con generadores no vistos en entrenamiento.
- Limitaciones de contexto: solo analiza una ventana fija de 4,0 segundos; clips mas largos requieren trocear y agregar puntuaciones, y clips mas cortos se repiten en mosaico, lo que puede distorsionar la decision.
- Protocolo estricto: audio mono a 16 kHz, sin normalizacion; desviarse de este preprocesado puede degradar la puntuacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene conservar avisos de atribucion al autor original y a la arena.
- Caveat de produccion: la copia de la arena es un empaquetado de evaluacion; para produccion se recomienda validar contra el modelo original y fijar umbrales con datos propios.
- El motor TensorRT no se distribuye: hay que construirlo localmente, con la variabilidad de versiones y hardware que ello implica.
- El modelo es solo un clasificador: no debe usarse como unica prueba en decisiones legales o de identidad sin revision humana.

## Enlaces

- Hugging Face (copia de la arena): https://huggingface.co/SpeechAntiSpoofingBenchmarks/Kora-v2
- Modelo original: https://huggingface.co/thetemirbolatov/kora-v2
- Speech Anti-Spoofing Arena: https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena
- Perfil del autor: https://huggingface.co/thetemirbolatov
