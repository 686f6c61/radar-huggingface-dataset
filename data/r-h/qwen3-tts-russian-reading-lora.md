# R-h/qwen3-tts-russian-reading-lora

## Resumen

`qwen3-tts-russian-reading-lora` es un adaptador LoRA de rango 8 publicado por el usuario R-h sobre el modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-Base`, un sistema de síntesis de voz (text-to-speech) de 1.700 millones de parámetros desarrollado por el equipo Qwen. El adaptador especializa al modelo base en la locución de instrucciones cortas en ruso con una única voz sintética diseñada para un juego de lectura infantil: frases como «Кит! Какой буквы не хватает?» o «Лисичка! Давай играть!».

El problema que resuelve es acotado pero concreto: adaptar un TTS multilingüe genérico a un personaje y un registro específicos (narrador de juego de lectura en ruso) sin reentrenar el modelo completo, mediante un LoRA de 1.605.632 parámetros entrenados sobre 155 líneas sintéticas (273,2 segundos de audio). La relevancia es metodológica: demuestra un flujo completo de especialización de voz con datos 100 % sintéticos, evaluación con reconocedores automáticos (Whisper Small y GigaAM v3 CTC) y publicación reproducible del adaptador con su script de carga PEFT.

El repositorio es pequeño (0,0 GB según Hugging Face, ya que solo contiene el adaptador y los ficheros auxiliares) y requiere descargar aparte los pesos base, unos 4,54 GB. La licencia del adaptador no está declarada explícitamente en la ficha de Hugging Face, aunque la model card indica que el modelo base y el modelo VoiceDesign upstream se distribuyen bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-TTS-12Hz-1.7B-Base; LoRA de rango 8 con alpha 16 aplicado a las proyecciones query y value de las 28 capas principales del "talker" |
| Parametros totales | 1.605.632 parámetros entrenables en el adaptador; el modelo base tiene 1.700 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la model card limita la entrada a 60 caracteres y la decodificación a 70 tokens por línea |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones del adaptador ni del base) |
| Idiomas soportados | Ruso (ru) |
| Licencia | No disponible en la ficha del adaptador; el modelo base se declara Apache-2.0 según la model card |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base se descarga por separado (~4,54 GB) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-TTS-12Hz-1.7B-Base, un modelo de síntesis de voz con representación acústica a 12 Hz y salida PCM mono a 24 kHz. El LoRA tiene rango 8, alpha 16 y 1.605.632 parámetros aprendidos, y modifica únicamente las proyecciones query y value de las 28 capas principales del módulo "talker"; el resto de los pesos de Qwen permanece congelado. El repositorio incluye un cargador PEFT (`speak.py`) que adjunta el adaptador al modelo completo y verifica los 112 tensores LoRA. La voz del personaje no está codificada en el adaptador: se aporta mediante una referencia de altavoz FLAC a 24 kHz generada con Qwen3-TTS VoiceDesign, de 9,28 segundos de duración, sin grabaciones de niños reales.

El entrenamiento se realizó sobre un conjunto de 155 líneas sintéticas en ruso (273,2 segundos en total), todas con la misma voz sintética en todos los splits. Se reservaron 12 líneas para seleccionar el checkpoint, 12 para medir el rendimiento tras la selección y 4 adicionales solo para escucha y transcripción. El ajuste corrió en una única Tesla T4 durante 130 actualizaciones; la época 2 (actualización 52) obtuvo la menor pérdida media de validación. En la época 5 la pérdida de entrenamiento siguió bajando mientras la de validación subió a 0,8540, lo que indica sobreajuste a partir de ese punto. El checkpoint seleccionado se recargó y reprodujo su puntuación de validación. No se documenta RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Síntesis de voz (text-to-speech) en ruso para frases cortas, con una voz sintética de personaje infantil generada por VoiceDesign.
- Locución de instrucciones de juego de lectura: preguntas sobre letras, formación de sílabas, conteo de objetos y saludos.
- Salida de audio PCM mono a 24 kHz.
- Carga mediante PEFT sobre el modelo base Qwen3-TTS completo, con verificación de los 112 tensores del adaptador.
- Decodificación reproducible con semilla por defecto 6714 y ajustes de decodificación incluidos en `decode.json`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al ruso: la model card indica explícitamente que el modelo no se evaluó en otros idiomas.

## Casos de uso

- Narración de un juego de lectura infantil: el adaptador genera las locuciones de las rondas («Кит! Какой буквы не хватает?») con una voz de personaje coherente, usando el modelo base congelado y solo el LoRA, lo que abarata el despliegue frente a un ajuste completo.
- Generación de pistas de audio para prototipos de aplicaciones educativas: con 155 líneas de entrenamiento y un script de síntesis de una sola línea (`speak.py`), se pueden producir clips cortos para maquetas antes de contratar locución humana.
- Creación de datos sintéticos de voz en ruso: el propio repositorio se etiqueta como `synthetic-data`; el adaptador sirve para generar corpus de audio etiquetado con una voz consistente para entrenar o evaluar otros sistemas.
- Evaluación comparativa de adaptadores LoRA en TTS: el repositorio incluye pares base/adaptador (`samples/base-then-adapter.wav`), puntuaciones por línea y resultados de reconocedores, lo que lo convierte en un banco de pruebas reproducible de especialización de voz.
- Integración en pipelines de audio bajo demanda: el script acepta `--text` y `--output`, de modo que puede invocarse desde un backend para sintetizar frases cortas generadas dinámicamente por un motor de juego.
- Investigación sobre personalización de voz con datos sintéticos: permite estudiar cómo un LoRA de rango 8 sobre 28 capas afecta a la prosodia y la pronunciación sin tocar los pesos base, con un coste de entrenamiento de 130 actualizaciones en una T4.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a métricas internas de validación y a tasas de coincidencia de transcripción automática, no a benchmarks estándar de TTS como MOS o WER sobre corpus públicos.

| Medida | Base con referencia | Adaptador con referencia |
|---|---:|---:|
| Pérdida de validación, 12 líneas | 0,9075 | 0,7640 |
| Pérdida de confirmación, 12 líneas | 0,8565 | 0,7545 |
| Whisper Small, coincidencias normalizadas | 14/16 | 15/16 |
| GigaAM v3 CTC, coincidencias normalizadas | 15/16 | 15/16 |

La pérdida es la entropía cruzada media por enunciado del primer flujo de tokens acústicos, incluido el token de parada. Nueve de las doce indicaciones de confirmación mejoraron; empeoraron la palabra «черепаха», el saludo y la instrucción de sílabas. En la prueba de humo en CPU (Mac, Python 3.10, PyTorch 2.9.1, PEFT 0.18.0, qwen-tts 0.1.1) se tardaron unos 130 segundos y un pico de memoria de proceso de unos 8,6 GB para generar 2,24 segundos de audio, incluyendo la carga del modelo desde disco. No se han publicado resultados de benchmarks estándar (MOS, CMOS, WER sobre conjuntos públicos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos base ocupan unos 4,54 GB en disco y en la prueba en CPU el pico de memoria del proceso fue de unos 8,6 GB.
- GPU recomendadas: la model card indica que CUDA es preferible por velocidad; el entrenamiento se hizo en una Tesla T4. No se especifican GPU concretas para inferencia.
- Cabe en GPU de consumo: no se confirma en la documentación; por tamaño de pesos (1,7B) es plausible en tarjetas con 8-12 GB de VRAM, pero no hay dato publicado.
- Opciones de despliegue: el repositorio proporciona `speak.py` con PEFT y qwen-tts 0.1.1; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU Mac, unos 130 segundos para 2,24 segundos de audio con carga incluida; no hay cifras de latencia en GPU publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-tts-russian-reading-lora (este) | LoRA de 1,6 M sobre base de 1,7 B | Líneas de hasta 60 caracteres, 70 tokens de decodificación | Pérdida de validación 0,7640; Whisper Small 15/16 | No disponible en el adaptador; base Apache-2.0 según model card | Hugging Face, 51 descargas |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7 B | No disponible | Pérdida de validación 0,9075 en el mismo conjunto | Apache-2.0 según model card | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign | 1,7 B | No disponible | No disponible | Apache-2.0 según model card | Hugging Face |

No se dispone de datos de otros modelos TTS en ruso en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El adaptador está entrenado solo para ruso y para una única voz sintética; no se evaluó en otros idiomas ni en narración larga.
- Las frases largas pueden cortarse: la model card limita la entrada a 60 caracteres y la decodificación a 70 tokens.
- Riesgo de errores de pronunciación: en una indicación de juego el modelo pronunció «Все собрались» como «Всё собрались»; el script de puntuación trata е y ё como la misma letra, por lo que una transcripción perfecta puede ocultar el error.
- Las letras y sílabas aisladas son especialmente inciertas: el reconocedor transcribió un «тэ» aislado como «ты».
- Los tests son pequeños (12 líneas de validación, 12 de confirmación, 4 de escucha) y no permiten establecer preferencia de oyentes, edad percibida ni idoneidad pedagógica; se recomienda que un hablante nativo de ruso escuche las locuciones antes de usarlas para enseñar pronunciación.
- La licencia del adaptador no está declarada en la ficha de Hugging Face; conviene verificar los términos antes de un uso comercial, aunque el modelo base se declara Apache-2.0.
- El resultado puede variar con otra GPU, otra versión de librería o distinta semilla; la semilla por defecto es 6714.
- El adaptador por sí solo no define la voz: requiere la referencia de altavoz FLAC de 9,28 segundos incluida en el repositorio.
- La model card marca `inference: false` en los metadatos, por lo que la inferencia automática desde el Hub no está habilitada.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/R-h/qwen3-tts-russian-reading-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Modelo VoiceDesign usado para la referencia de voz: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Proyecto Qwen3-TTS en GitHub: https://github.com/QwenLM/Qwen3-TTS
- Guía de formato de checkpoint PEFT: https://huggingface.co/docs/peft/en/developer_guides/checkpoint
- Instalador de PyTorch: https://pytorch.org/get-started/locally/
- Árbol de ficheros del modelo base en la revisión fijada: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base/tree/fd4b254389122332181a7c3db7f27e918eec64e3
