# SpeechAntiSpoofingBenchmarks/Kora-v2

## Resumen

Kora-v2 es un modelo de clasificacion de audio basado en WavLM, desarrollado originalmente por Muhammad Temirbolatov y empaquetado por SpeechAntiSpoofingBenchmarks para el Speech Anti-Spoofing Arena. Su tarea concreta es la deteccion de voz sintetica (anti-spoofing) en ruso: distingue entre audio de voz humana real y audio generado por sistemas de deepfake de voz (TTS y voice conversion de multiples generadores).

El modelo parte del checkpoint `thetemirbolatov/kora-v2` (Apache-2.0) y se publica como una copia de arena con pesos y configuraciones sin modificar, mas un wrapper de codigo (`KoraV2`) que expone una API de puntuacion por lotes. Con 94,6 millones de parametros y un tamaño de repositorio de 0,4 GB, es un modelo compacto orientado a inferencia en produccion y a evaluacion comparativa dentro de benchmarks de anti-spoofing.

Su relevancia actual radica en el auge de los deepfakes de voz y en la necesidad de sistemas de deteccion abiertos y reproducibles. Kora-v2 sigue un protocolo de evaluacion estricto (16 kHz mono, primeros 64.000 muestras, es decir, 4 segundos, sin normalizacion ni padding) y devuelve una puntuacion con signo: la diferencia entre el logit de `REAL_HUMAN` y el de `DEEPFAKE_AI`, donde valores mas altos indican audio genuino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM (`WavLMForSequenceClassification` de transformers) |
| Parametros totales | 94.579.314 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio fija: primeros 64.000 muestras a 16 kHz, 4,0 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | ruso (segun tags de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json` y `preprocessor_config.json` |

## Arquitectura y entrenamiento

Kora-v2 es un clasificador de secuencia construido sobre el backbone WavLM, un modelo transformer preentrenado para representaciones de voz que combina modelado de audio enmascarado con prediccion de hablante y tareas de denoising. Sobre ese backbone se anade una cabeza de clasificacion binaria con dos etiquetas: `REAL_HUMAN` y `DEEPFAKE_AI`. El wrapper del Arena (`KoraV2`, en `kora.py`) carga el checkpoint y expone `score_batch` para calcular la puntuacion por lotes.

El modelo se describe en su citacion como un "Multi-Generator Russian Speech Anti-Spoofing Model", lo que indica que fue entrenado para detectar audio falso producido por varios generadores distintos, no por un unico sistema TTS. No se han publicado en la informacion disponible el numero de tokens o horas de audio de entrenamiento, la composicion exacta del dataset, ni si se aplico RLHF, DPO o alguna tecnica de ajuste especifica. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal; se trata de un fine-tuning estandar de WavLM para clasificacion.

## Capacidades

- Clasificacion binaria de audio de voz: distingue voz humana real (`REAL_HUMAN`) de voz sintetica o manipulada (`DEEPFAKE_AI`).
- Deteccion de deepfakes de voz generados por multiples sistemas (TTS y voice conversion), segun la descripcion del modelo.
- Puntuacion calibrada con signo: `logit(REAL_HUMAN) - logit(DEEPFAKE_AI)`, con valores mas altos indicando mayor probabilidad de audio genuino.
- Procesamiento por lotes mediante `score_batch` en el wrapper del Arena.
- Entrada de audio con protocolo fijo: 16 kHz mono, primeros 64.000 muestras (4,0 s), sin normalizacion ni padding.
- Especializacion en ruso como idioma de trabajo.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio generativo.

## Casos de uso

- Moderacion de contenido en plataformas de audio: integrar el modelo en un pipeline que puntue cada clip subido y marque como sospechosos aquellos con puntuacion baja (cercana al logit de `DEEPFAKE_AI`), permitiendo revision humana posterior.
- Verificacion de locuciones en medios de comunicacion: analizar declaraciones o entrevistas de 4 segundos o mas para detectar ediciones sinteticas antes de su publicacion.
- Autenticacion de voz en call centers: complementar sistemas de verificacion de identidad con una capa de deteccion de audio sintetico, usando el score como senal adicional de riesgo.
- Analisis forense de audio en investigaciones: procesar grabaciones sospechosas por lotes con `score_batch` para priorizar muestras que requieran peritaje humano detallado.
- Evaluacion comparativa de generadores TTS: usar el modelo como detector de referencia en benchmarks internos para medir la detectabilidad de nuevos sistemas de sintesis de voz en ruso.
- Filtrado de datasets de entrenamiento: descartar muestras sinteticas de corpus de voz en ruso antes de usarlos para entrenar modelos ASR o de hablante.
- Monitorizacion de campanas de fraude telefonico: clasificar llamadas o mensajes de voz grabados para identificar intentos de suplantacion con audio generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB en precision completa (los pesos ocupan unos 0,4 GB en safetensors), mas el overhead de activaciones para clips de 4 segundos, que es reducido dado el tamaño del modelo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o mas de VRAM, como RTX 3050, RTX 3060, RTX 4060 o superiores. Para inferencia por lotes de alto volumen se pueden usar A100, H100 o L4, aunque el modelo es pequeno y no las aprovecha al maximo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (via `KoraV2` o `WavLMForSequenceClassification`), y servidores de inferencia compatibles con transformers como TGI. No se documentan conversiones a GGUF, ONNX ni soporte en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kora-v2 | 94,6 M | Audio fijo de 4,0 s a 16 kHz | Anti-spoofing de voz en ruso | Apache-2.0 | Hugging Face (copia de arena y original) |
| WavLM base (upstream) | ~94,6 M | Audio variable | Backbone de representaciones de voz | MIT (segun el checkpoint original de Microsoft) | Hugging Face |
| AASIST | no disponible | Audio variable | Anti-spoofing generico | no disponible | Repositorio de investigacion |
| RawNet2 | no disponible | Audio variable | Anti-spoofing generico | no disponible | Repositorio de investigacion |

Kora-v2 se diferencia de los backbones WavLM genericos en que esta ajustado especificamente para clasificacion binaria de anti-spoofing en ruso con multiples generadores. Frente a detectores clasicos como AASIST o RawNet2, su ventaja documentada es el empaquetado reproducible y el protocolo fijo del Arena, aunque no se dispone de cifras comparativas de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion linguistica: el modelo esta orientado al ruso; su rendimiento en otros idiomas no esta documentado y no deberia asumirse.
- Ventana fija de 4 segundos: el protocolo descarta todo audio mas alla de las primeras 64.000 muestras, por lo que clips mas largos solo se evaluan parcialmente y los clips mas cortos no se rellenan con padding.
- Sin normalizacion: el protocolo exige no normalizar la amplitud, lo que hace sensible el resultado a diferencias de nivel de grabacion si no se respeta el formato de entrada.
- Riesgo de falsos positivos y negativos: como cualquier detector de deepfakes, puede fallar ante generadores nuevos no vistos durante el entrenamiento (generalizacion a generadores desconocidos no documentada).
- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse sobre un corpus concreto puede degradarse con acentos, ruido de fondo, canales telefonicos o codecs distintos a los del entrenamiento.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo se distribuye sin garantias.
- Uso responsable: la salida es una puntuacion, no una prueba forense definitiva; en produccion conviene combinarla con revision humana y umbrales calibrados por dominio.
- Repositorio de arena: esta copia existe para el Speech Anti-Spoofing Arena; para produccion se recomienda verificar la revision y considerar el checkpoint original del autor.

## Enlaces

- Hugging Face (copia del Arena): https://huggingface.co/SpeechAntiSpoofingBenchmarks/Kora-v2
- Modelo original: https://huggingface.co/thetemirbolatov/kora-v2
- Speech Anti-Spoofing Arena: https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena
- Perfil del autor: https://huggingface.co/thetemirbolatov
