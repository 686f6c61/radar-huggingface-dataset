# Saystroke/multitalker-parakeet-streaming-0.6b-v1-gguf

## Resumen

Saystroke/multitalker-parakeet-streaming-0.6b-v1-gguf es la conversion a GGUF (cuantizacion Q8_0) del modelo NVIDIA `multitalker-parakeet-streaming-0.6b-v1`, un sistema de reconocimiento automatico del habla (ASR) en ingles disenado para transcripcion en streaming, es decir, con salida parcial mientras el usuario habla. El modelo original lo desarrolla NVIDIA y esta redistribuido por Saystroke sin modificaciones, con la conversion realizada por Handy. Cuenta con 740 millones de parametros y un unico archivo de pesos de 873,4 MB en disco.

La relevancia de esta variante reside en el formato: al estar en GGUF y en formato Q8_0, puede ejecutarse con el runtime transcribe.cpp en local, incluso en equipos sin GPU dedicada, lo que facilita su integracion en aplicaciones de escritorio con transcripcion en vivo. El modelo incluye marca de tiempos y diarizacion de hablantes, capacidades poco frecuentes en modelos ASR de este tamano.

La ficha se centra en la version cuantizada; los datos de arquitectura y entrenamiento proceden de la model card del repositorio, que no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de reconocimiento automatico del habla en streaming (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 739.989.513 (740M segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo ASR con ventana de audio en streaming, no aplica como contexto de texto) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | Ingles (codigo `en`) |
| Licencia | nvidia-open-model-license (license_type: other) |
| Formato de pesos | GGUF |
| Tamano del archivo | 873,4 MB (Q8_0) |
| Runtime | transcribe.cpp |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `nvidia/multitalker-parakeet-streaming-0.6b-v1`, ni el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas. Lo que si indica el nombre y la model card es que se trata de un modelo de la familia Parakeet de NVIDIA, orientado a ASR en modo streaming, con soporte de marca de tiempos y diarizacion de hablantes, y con nombre "multitalker", lo que indica que esta disenado para transcribir audio con multiples hablantes.

La contribucion de este repositorio concreto es la cuantizacion a Q8_0 en formato GGUF realizada por Handy y redistribuida sin cambios por Saystroke, con el objetivo de que el modelo se ejecute en el runtime transcribe.cpp. La model card indica que Saystroke no ha reproducido de forma independiente las metricas de calidad publicadas.

## Capacidades

- Transcripcion de voz en ingles en modo streaming, con salida de texto parcial mientras se habla.
- Reconocimiento automatico del habla (ASR) con marca de tiempos.
- Diarizacion de hablantes, es decir, identificacion de quien habla en cada segmento.
- Ejecucion local mediante transcribe.cpp, sin necesidad de servicio en la nube.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, tool calling ni vision.

## Casos de uso

- Transcripcion en vivo en aplicaciones de escritorio: el modelo puede integrarse en una app local tipo Saystroke que muestre texto parcial mientras el usuario dicta, gracias a que el GGUF Q8_0 pesa 873,4 MB y se ejecuta con transcribe.cpp en el ordenador del usuario.
- Actas de reuniones con varios participantes: la diarizacion de hablantes y las marcas de tiempo permiten generar transcripciones atribuidas a cada interlocutor, utiles para notas de reunion o registro de llamadas.
- Subtitulado de audio en directo o grabaciones en ingles: la salida en streaming con timestamps facilita alinear el texto con el audio para generar subtitulos.
- Dictado por voz en herramientas de productividad: el modelo puede alimentar funciones de escritura por voz en editores o formularios en entornos donde no se permite enviar audio a servicios externos.
- Sistemas de accesibilidad para personas con dificultades de escritura: transcripcion de voz a texto en local, sin dependencia de internet, con la privacidad que implican los datos procesados en el equipo.
- Analisis de grabaciones con multiples interlocutores para investigacion cualitativa: la diarizacion permite segmentar entrevistas o grupos de discusion en ingles y revisar la transcripcion con marcas temporales.

## Benchmarks y rendimiento

Las metricas publicadas en la model card corresponden a la cuantizacion Q8_0 (mediciones del repositorio de Handy, no reproducidas independientemente por Saystroke):

| Evaluacion | Word error rate |
|---|---:|
| FLEURS (ingles) | 6,52 % |
| LibriSpeech test-clean | 2,18 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM o RAM necesaria: aproximadamente 0,9 GB para los pesos en Q8_0 (873,4 MB en disco), mas memoria adicional para el motor transcribe.cpp y los buffers de audio, segun indica la model card.
- GPU recomendadas: no disponible; la model card no especifica GPU.
- Cabe en GPU de consumo: si, al ocupar menos de 1 GB de memoria, cabe holgadamente en cualquier GPU de consumo reciente; tambien esta pensado para inferencia en CPU local.
- Opciones de despliegue: transcribe.cpp (runtime soportado por la model card); aplicacion de escritorio Saystroke.
- Latencia y throughput estimados: no disponible; la model card no ofrece cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/multitalker-parakeet-streaming-0.6b-v1-gguf | 740M | no disponible (streaming) | WER 6,52 % FLEURS en; 2,18 % LibriSpeech test-clean | nvidia-open-model-license | GGUF en Hugging Face |
| nvidia/multitalker-parakeet-streaming-0.6b-v1 | 740M | no disponible (streaming) | no disponible | nvidia-open-model-license | Pesos originales en Hugging Face |
| handy-computer/multitalker-parakeet-streaming-0.6b-v1-gguf | 740M | no disponible (streaming) | mismas mediciones Q8_0 citadas | nvidia-open-model-license | GGUF en Hugging Face |

No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; la model card no indica otros idiomas.
- La licencia es la NVIDIA Open Model License, distinta de la licencia MIT de la aplicacion Saystroke; para uso comercial deben revisarse los terminos del archivo LICENSE del repositorio.
- Que el repo tenga 0 descargas y 0 likes y fecha de creacion 2027-01-01 indica que es una publicacion reciente y poco contrastada; conviene validar el archivo contra el SHA-256 publicado (`cf83cedc6777d2528a4d2a8a4bf476174ef7e5c65b86bc6c955f4cc9f5951ac5`).
- Las metricas de calidad no han sido reproducidas de forma independiente por Saystroke.
- No se documentan sesgos concretos, riesgos de alucinacion lingueistica ni limitaciones adicionales del modelo base en la informacion disponible.
- La cuantizacion Q8_0 puede introducir degradaciones frente a los pesos originales, aunque no se cuantifican en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Saystroke/multitalker-parakeet-streaming-0.6b-v1-gguf
- Descarga del archivo Q8_0: https://huggingface.co/Saystroke/multitalker-parakeet-streaming-0.6b-v1-gguf/resolve/main/multitalker-parakeet-streaming-0.6b-v1-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/multitalker-parakeet-streaming-0.6b-v1-gguf/blob/main/LICENSE
- Avisos de atribucion: https://huggingface.co/Saystroke/multitalker-parakeet-streaming-0.6b-v1-gguf/blob/main/NOTICE
- Modelo base original: https://huggingface.co/nvidia/multitalker-parakeet-streaming-0.6b-v1
- Conversion GGUF de Handy: https://huggingface.co/handy-computer/multitalker-parakeet-streaming-0.6b-v1-gguf
- Autor Saystroke: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
