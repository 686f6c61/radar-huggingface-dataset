# pythainlp/MaFaiTTS-v1

## Resumen

MaFaiTTS-v1 (มะไฟ TTS) es un modelo de sintesis de voz (text-to-speech) en tailandes e ingles desarrollado por PyThaiNLP como ajuste fino del modelo base openbmb/VoxCPM2. Se trata de un modelo TTS independiente que opera a 48 kHz, entrenado sobre 29,91 horas de voz tailandesa grabada exclusivamente en estudio, y que incorpora tanto diseno de voz nativo (zero-shot) como clonacion de voz zero-shot y entre idiomas.

Su propuesta diferencial es la generacion de voz sin traductor intermedio: el usuario puede describir la voz en lenguaje natural dentro del propio texto (genero, edad, tono, emociones, estilo locutor de noticias o documental, susurro) y el modelo sintetiza la locucion con esas caracteristicas. Ademas, permite clonar una voz a partir de un audio de referencia, con soporte para hablantes de tailandes, ingles y japones.

El modelo se publica con licencia Apache-2.0, lo que habilita su uso comercial, y cuenta con 2.290.004.544 parametros segun los metadatos del Hub, con un tamano de repositorio de 5,0 GB en formato safetensors y la libreria voxcpm. Su relevancia radica en ser un TTS tailandes nativo de alta calidad que cubre una laguna significativa en herramientas de voz abiertas para ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en difusion, implementado con la libreria voxcpm, ajustado desde openbmb/VoxCPM2 |
| Parametros totales | 2.290.004.544 (~2,29 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | Tailandes e ingles (para diseno de voz); clonacion soportada para hablantes de tailandes, ingles y japones |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo | 48 kHz |
| Dataset de entrenamiento | pythainlp/MaFaiTTS-v1-dataset (29,91 horas de voz tailandesa en estudio) |
| Modelo base | openbmb/VoxCPM2 |
| Tamano del repositorio | 5,0 GB |

## Arquitectura y entrenamiento

MaFaiTTS-v1 es un ajuste fino (finetune) de openbmb/VoxCPM2, por lo que hereda la arquitectura de generacion diffussion del modelo base y se sirve con la libreria voxcpm. El modelo trabaja de forma nativa a 48 kHz y soporta dos modos de control de la voz: diseno de voz mediante descripciones textuales entre parentesis antepuestas al texto a sintetizar, y clonacion de voz zero-shot a partir de una muestra de referencia (`reference_wav_path` o `prompt_wav_path` junto con `prompt_text`).

El entrenamiento especifico del ajuste se realizo sobre 29,91 horas de voz tailandesa grabada integramente en estudio, lo que reduce la presencia de ruido de fondo y variabilidad acustica adversa en la muestra de entrenamiento. La model card no detalla el numero total de tokens, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos no estan disponibles. Los parametros de inferencia mencionados en la documentacion incluyen `cfg_value` (2,0 en los ejemplos) e `inference_timesteps` (10 en los ejemplos), propios de un muestreador de difusion que controla adherencia a la condicion y coste de generacion.

## Capacidades

- Diseno de voz nativo en tailandes e ingles sin traductor intermedio: permite controlar genero, edad, tono de voz, estilo anime, emociones (ira, tristeza, alegria), estilo de locutor de noticias, documental y susurro mediante la sintaxis `(descripcion de voz)texto`.
- Clonacion de voz zero-shot a 48 kHz a partir de un audio de referencia (`reference_wav_path`).
- Clonacion de voz entre idiomas (cross-lingual) usando `prompt_wav_path` junto con `prompt_text`, con cobertura de hablantes de tailandes, ingles y japones.
- Sintesis de voz (text-to-speech) como tarea principal (`pipeline_tag: text-to-speech`).
- Control de la generacion mediante parametros de difusion (`cfg_value` e `inference_timesteps`).
- Capas opcionales de denoising y optimizacion desactivables en la carga (`load_denoiser=False`, `optimize=False`).
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni procesamiento de otra modalidad distinta del audio.

## Casos de uso

- Doblaje y localizacion de contenido audiovisual al tailandes: el modelo sintetiza voz nativa a 48 kHz y permite clonar la voz del locutor original a partir de una muestra, manteniendo el timbre en el idioma destino mediante clonacion cross-lingual.
- Audiolibros y narrativa automatizada: el diseno de voz permite seleccionar perfiles (edad, genero, estilo documental o susurro) y emociones, lo que facilita producir una narracion coherente a lo largo de capitulos sin requerir grabacion humana.
- Generacion de voces para animacion y videojuegos: el estilo anime y el control de emociones permiten crear personajes con voces diferenciadas a partir de descripciones de texto, sin necesidad de contratar actores de voz por personaje.
- Asistentes de voz y atencion al cliente en tailandes: el modelo gestiona sintesis en tailandes nativo con control de tono (por ejemplo, voz de locutor de noticias o de documental), adecuado para mensajes estandarizados o respuestas dinasticas en aplicaciones de servicio.
- Herramientas de accesibilidad: lectura en voz alta de documentos y sitios web para usuarios con discapacidad visual, con la ventaja de una salida a 48 kHz y la posibilidad de elegir la voz mas legible segun el contenido.
- Investigacion en sintesis de voz para idiomas con menos recursos: el modelo, publicado con licencia Apache-2.0 y con su dataset asociado, sirve de punto de partida para estudios comparativos de diseno de voz y clonacion en tailandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, los pesos suman aproximadamente 2,29 mil millones de parametros (unos 4,6 GB en precision fp16 solo para los pesos, mas las activaciones del muestreador de difusion y el codificador de audio).
- GPU recomendadas: no disponible en la documentacion.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por el tamano de pesos (~2,29 mil millones de parametros) y el repositorio de 5,0 GB, es probable que requiera GPUs con capacidad de VRAM suficiente para cargar los pesos mas las activaciones, pero no hay datos oficiales.
- Opciones de despliegue: la model card unicamente documenta el uso mediante la libreria `voxcpm` con `VoxCPM.from_pretrained(...)`. No se mencionan integraciones con vLLM, llama.cpp, Ollama, TGI ni otros motores de inferencia.
- Latencia y throughput: no disponibles. Los ejemplos de la model card usan `inference_timesteps=10`, que sugiere un coste de difusion de 10 pasos por generacion, pero no se reportan tiempos medidos.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada datos de rendimiento que permitan una comparativa numerica con alternativas. Como referencia estructural, el unico modelo directamente relacionado citado es su base:

| Modelo | Parametros | Idiomas | Licencia | Uso comercial | Notas |
|---|---|---|---|---|---|
| pythainlp/MaFaiTTS-v1 | 2.290.004.544 | Tailandes e ingles (clonacion: ta, en, ja) | Apache-2.0 | Si | Ajuste fino de VoxCPM2 con 29,91 h de voz tailandesa en estudio; 48 kHz |
| openbmb/VoxCPM2 | No disponible | No disponible | No disponible | No disponible | Modelo base sobre el que se ajusta MaFaiTTS-v1 |

No se dispone de datos sobre otros TTS comparables (rendimiento, contexto, parametros) en la informacion facilitada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. El entrenamiento se limita a 29,91 horas de voz tailandesa, por lo que la cobertura de acentos, registros y variantes dialectales es acotada.
- Riesgo de alucinacion: no se cuantifica. En el contexto de TTS, cabe esperar degradaciones de inteligibilidad y prosodia en entradas con caracteres poco frecuentes o fuera del dominio de entrenamiento; no hay datos publicados.
- Limitaciones de idioma: el entrenamiento se ha realizado sobre voz tailandesa; la cobertura del ingles y del japones depende del modelo base VoxCPM2 y no se detalla su calidad ni sus datos de entrenamiento.
- Longitud de contexto y de texto de entrada: no disponibles, lo que dificulta planificar generaciones de segmentos muy largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion, con obligacion de incluir la licencia y el aviso de copyright. El autor recomienda, no obstante, realizar pruebas y evaluaciones de seguridad especificas antes de desplegar en produccion.
- Clonacion de voz: la funcionalidad de clonacion zero-shot implica riesgos de suplantacion de identidad y de uso fraudulento; el autor no documenta mecanismos de consentimiento, marcas de agua ni deteccion de voz sintetica.
- Metadatos incompletos: no se publican punto de precision de los pesos, requisitos de hardware, ni benchmarks; estos datos faltan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/pythainlp/MaFaiTTS-v1
- Dataset: https://huggingface.co/datasets/pythainlp/MaFaiTTS-v1-dataset
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
