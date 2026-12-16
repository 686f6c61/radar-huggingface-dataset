# sassongal/ivrit-whisper-large-v3-turbo-ggml-q8_0

## Resumen

`ivrit-whisper-large-v3-turbo-ggml-q8_0` es una cuantización q8_0 en formato GGML del modelo de reconocimiento automático del habla (ASR) en hebreo `ivrit-ai/whisper-large-v3-turbo`, un fine-tune de Whisper large-v3-turbo de OpenAI desarrollado por ivrit.ai. El repositorio lo publica el usuario sassongal y su único propósito es ofrecer una versión más ligera (874 MB frente al archivo GGML de precisión completa) y más rápida en CPU del modelo original, sin cambios funcionales más allá de la cuantización.

El modelo resuelve transcripción de voz en hebreo con la arquitectura encoder-decoder Transformer de Whisper, en su variante "turbo" (destilada de large-v3, con menos capas en el decoder). La relevancia práctica está en que la cuantización q8_0 reduce a la mitad el tamaño del fichero y acelera la inferencia en equipos sin GPU, manteniendo un WER prácticamente idéntico al del original (14,9 % frente a 14,8 % en FLEURS `he_il`).

Es importante señalar que este repositorio no aporta entrenamiento ni fine-tuning propios: todo el crédito del modelo corresponde a ivrit.ai y a OpenAI, y el trabajo aquí es únicamente la cuantización con `whisper-quantize` de whisper.cpp v1.9.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder Transformer, variante turbo de Whisper) |
| Parametros totales | no disponible (el repo base es Whisper large-v3-turbo; la model card no indica cifra exacta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | q8_0 (GGML) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGML (`ggml-model-q8_0.bin`, 874.188.075 bytes, sha256 `123a936e686b06d45b52dc1790251a1418841352ca94079ae643d57893ffc9a6`) |
| Tamano del repo | 0,9 GB |
| Modelo base | ivrit-ai/whisper-large-v3-turbo (vía ivrit-ai/whisper-large-v3-turbo-ggml, commit `2130c78e`) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large-v3-turbo: un Transformer encoder-decoder para ASR que procesa audio en ventanas de 30 segundos y genera texto token a token. La variante turbo reduce el número de capas del decoder respecto a large-v3, lo que disminuye el coste computacional a cambio de una ligera pérdida de precisión general. El fine-tune en hebreo fue realizado por ivrit.ai; esta ficha no dispone de datos sobre el corpus de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO.

La única transformación aplicada en este repositorio es la cuantización: se ejecutó `whisper-quantize ggml-model.bin ggml-model-q8_0.bin q8_0` con whisper.cpp v1.9.5 (commit `d1be6fde`) sobre el archivo GGML de precisión completa de ivrit.ai. Según la model card, no se modificó nada más. El resultado es un binario de 874 MB, aproximadamente la mitad del fichero de precisión completa.

## Capacidades

- Reconocimiento automático del habla (ASR) en hebreo, con salida de texto transcrito.
- Inferencia en CPU mediante whisper.cpp, sin necesidad de GPU.
- Servidor HTTP integrado vía `whisper-server` de whisper.cpp.
- Detección de idioma desactivada en la práctica: el modelo está ajustado a hebreo y debe indicarse explícitamente con `-l he` (la model card de ivrit.ai advierte de que ya no detecta el idioma).
- No dispone de tool calling, capacidades de agente, visión, audio de salida ni modo de razonamiento; es un modelo exclusivamente ASR.
- Capacidad multilingüe limitada al hebreo según la metadata del repositorio (`language: he`).

## Casos de uso

- Transcripción de reuniones y llamadas en hebreo: el modelo convierte audio en texto con un WER del 14,9 % en FLEURS `he_il`, adecuado para actas automáticas y resúmenes posteriores. La model card advierte de que FLEURS es habla leída y que en llamadas reales los números serán distintos.
- Subtitulado y transcripción de contenido audiovisual en hebreo: al ejecutarse en CPU con whisper.cpp, puede integrarse en pipelines de procesado por lotes sin infraestructura GPU.
- Servicio de transcripción on-premise: `whisper-server -m ggml-model-q8_0.bin -l he` expone un endpoint HTTP local, útil en entornos con requisitos de privacidad donde el audio no puede salir de la organización.
- Transcripción en equipos de sobremesa o portátiles sin GPU: con un Intel i7-12700KF y 4 hilos alcanza 1,88x tiempo real (0,85x con 8 hilos en las pruebas del autor), suficiente para procesar grabaciones en diferido.
- Indexación y búsqueda de archivos de audio en hebreo: la transcripción generada puede alimentar motores de búsqueda textual o sistemas RAG sobre grabaciones históricas.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en hebreo, desplegable en servidores modestos.
- Prototipado e investigación en ASR hebreo: al ser un binario GGML ligero y con licencia Apache-2.0, sirve como línea base reproducible para comparar cuantizaciones o fine-tunes.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos con `whisper-server` de whisper.cpp, `language=he`, temperatura 0, sobre 40 clips del split de validación de FLEURS `he_il` (CC BY 4.0), con texto normalizado (sin niqqud ni puntuación) antes de puntuar:

| Modelo | Word error rate | Character error rate |
|---|---|---|
| ivrit.ai turbo, precisión completa | 14,8 % | 7,2 % |
| este archivo, q8_0 | 14,9 % | 7,2 % |

Rendimiento en CPU (Intel i7-12700KF, sin GPU, 12 de esos clips): 1,88x tiempo real con 4 hilos y 0,85x con 8 hilos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el binario pesa 874 MB y está pensado para ejecución en CPU, por lo que puede cargarse en memoria RAM sin GPU.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU (whisper.cpp). Cualquier GPU compatible con whisper.cpp (CUDA, Metal, Vulkan) podría usarse, pero no hay datos de rendimiento GPU en la información disponible.
- Cabe en cualquier equipo consumer: el fichero de 874 MB cabe en RAM de portátiles y sobremesas convencionales; no requiere GPU dedicada.
- Opciones de despliegue: whisper.cpp (`whisper-server`, `whisper-cli`), con el binario GGML directamente; no es compatible con vLLM, TGI ni Ollama en su formato actual.
- Latencia y throughput: 1,88x tiempo real con 4 hilos y 0,85x con 8 hilos en un Intel i7-12700KF (medido por el autor sobre 12 clips de FLEURS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER hebreo (FLEURS) | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (q8_0) | no disponible (base large-v3-turbo) | 30 s por ventana | 14,9 % | Apache-2.0 | GGML q8_0 (874 MB) |
| ivrit-ai/whisper-large-v3-turbo-ggml (precisión completa) | no disponible (base large-v3-turbo) | 30 s por ventana | 14,8 % | Apache-2.0 | GGML (tamaño no disponible) |
| Whisper large-v3-turbo de OpenAI (sin fine-tune hebreo) | no disponible | 30 s por ventana | no disponible | Apache-2.0 (según el modelo base) | safetensors / GGML según distribución |

La comparativa se limita a las variantes del mismo modelo base porque no hay datos de benchmarks de otros modelos ASR en hebreo en la información proporcionada. La diferencia clave frente al GGML de precisión completa es el tamaño (la mitad) y la velocidad en CPU, con una pérdida de WER de 0,1 puntos porcentuales.

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente a hebreo y no detecta el idioma: es obligatorio pasar `-l he`; sin ello el comportamiento no está garantizado.
- Los benchmarks se midieron sobre habla leída (FLEURS); en llamadas, reuniones o audio con ruido los errores serán previsiblemente mayores, como advierte la propia model card.
- Riesgo de alucinación propio de Whisper en segmentos silenciosos o audio degradado; conviene validar transcripciones en producción.
- Sesgos: no hay información sobre sesgos del fine-tune en la documentación disponible.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda conservar la atribución a ivrit.ai y OpenAI, tal como indica la model card.
- Este repositorio no ha sido validado ni mantenido por ivrit.ai; es una cuantización de terceros (sassongal) con 0 descargas y 0 likes en el momento de la consulta, por lo que su fiabilidad de mantenimiento es limitada.
- El formato GGML q8_0 solo es utilizable con whisper.cpp; no es directamente cargable en frameworks como transformers o vLLM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sassongal/ivrit-whisper-large-v3-turbo-ggml-q8_0
- Modelo GGML de precisión completa de ivrit.ai: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo-ggml
- Modelo base ivrit-ai/whisper-large-v3-turbo: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- Sitio de ivrit.ai: https://www.ivrit.ai
- whisper.cpp (repositorio del motor de inferencia): no disponible en la información proporcionada
- Dataset FLEURS (usado para las mediciones): no disponible en la información proporcionada
