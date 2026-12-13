# R-h/qwen3-tts-russian-reading-lora

## Resumen

El modelo `R-h/qwen3-tts-russian-reading-lora` es un adaptador LoRA de bajo rango (rank 8, alpha 16, 1.605.632 parametros entrenables) disenado para especializar el modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-Base` en la sintesis de voz en ruso para un unico personaje sintetico: un narrador de juegos de lectura infantiles. Lo desarrolla el usuario R-h y resuelve un problema muy concreto: generar replicas cortas de juego en ruso ("Кит! Какой буквы не хватает?") con una voz consistente y controlada, sin necesidad de reentrenar el modelo completo.

El adaptador modifica unicamente las proyecciones query y value de las 28 capas principales del "talker" del modelo base, manteniendo el resto de Qwen congelado. Se distribuye como un adaptador PEFT que requiere la descarga separada de unos 4,54 GB de pesos base, ademas de un fichero de referencia de voz sintetica de 9,28 segundos generado con Qwen3-TTS VoiceDesign. Todo el material de entrenamiento y evaluacion es sintetico, sin grabaciones de voces reales.

Es relevante ahora porque ilustra un patron de bajo coste para adaptar modelos TTS grandes a dominios muy especificos: con 155 lineas sinteticas (273,2 segundos) y 130 actualizaciones en una sola Tesla T4 se consigue una mejora medible en la perdida de validacion (0,9075 a 0,7640). El modelo es de nicho, experimental y no apto para produccion sin supervision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8, alpha 16) sobre transformer TTS Qwen3-TTS 12 Hz; modifica proyecciones query y value en 28 capas del talker |
| Parametros totales | 1.605.632 parametros entrenables en el adaptador (el modelo base Qwen3-TTS-12Hz-1.7B-Base no se distribuye en este repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el ejemplo de inferencia limita la entrada a 60 caracteres y la decodificacion a 70 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ruso (ru) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere pesos base en formato propio de Qwen3-TTS |
| Libreria | peft |
| Tamano del repositorio | 0,0 GB (adaptador y muestras de audio) |
| Modelo base | Qwen/Qwen3-TTS-12Hz-1.7B-Base (revision fijada fd4b254389122332181a7c3db7f27e918eec64e3) |
| Salida de audio | PCM mono a 24 kHz |
| Referencia de voz | FLAC sintetico de 9,28 s generado con Qwen3-TTS VoiceDesign |
| Hardware de entrenamiento | 1x Tesla T4, 130 actualizaciones |
| Fecha de creacion | 2026-12-13 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 16 aplicado sobre el modelo Qwen3-TTS en su variante de 12 Hz y 1.700 millones de parametros. Concretamente, modifica las proyecciones query y value de las 28 capas principales del componente "talker", sumando 112 tensores LoRA en total (1.605.632 parametros aprendidos). El resto de los pesos del modelo base permanece congelado. La carga se realiza mediante un script PEFT (`speak.py`) que verifica la coincidencia de los 112 tensores y utiliza el vector de hablante extraido de la referencia de voz incluida.

El entrenamiento se hizo exclusivamente con datos sinteticos: 155 lineas rusas, 273,2 segundos en total, todas habladas por el mismo personaje sintetico generado con Qwen3-TTS VoiceDesign. Se reservaron 12 lineas para seleccionar el checkpoint y otras 12 para medir el rendimiento final, mas 4 prompts adicionales solo para escucha y transcripcion. El entrenamiento duro 130 actualizaciones en una Tesla T4; el mejor checkpoint fue el de la actualizacion 52 (epoca 2), con perdida de validacion minima. En la epoca 5 la perdida de entrenamiento seguia bajando pero la de validacion subia a 0,8540, indicando sobreajuste. No se menciona RLHF ni DPO; es un ajuste supervisado sobre datos sinteticos.

## Capacidades

- Sintesis de voz en ruso para replicas cortas de juego (frases de menos de 60 caracteres en el ejemplo de inferencia).
- Generacion de un unico personaje de voz consistente, definido por la referencia FLAC sintetica incluida.
- Reproduccion de instrucciones de juego: preguntas sobre letras, silabas, conteo de objetos y saludos.
- Salida de audio PCM mono a 24 kHz.
- Control de decodificacion mediante parametros configurables (semilla por defecto 6714, limite de 70 tokens de decodificacion).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo TTS puro.
- Capacidad multilingue limitada al ruso; el autor no evaluo otros idiomas.
- No dispone de modo thinking, vision ni audio de entrada (solo texto a voz).

## Casos de uso

- Prototipado de narrador para juegos de lectura infantiles: el adaptador genera replicas cortas y consistentes con la voz del personaje, lo que permite iterar sobre guiones de juego sin grabar locuciones. Es adecuado por su bajo coste de adaptacion y su enfoque en frases breves.
- Generacion de prompts de juego en ruso para pruebas internas: se pueden producir decenas de variantes ("Ой, а кто это мяукает?") y escucharlas para validar el flujo antes de contratar una voz humana.
- Evaluacion de pipelines TTS con datos sinteticos: sirve como banco de pruebas para medir perdida de validacion, tasas de transcripcion (Whisper Small, GigaAM v3 CTC) y calidad percibida en un dominio acotado.
- Investigacion sobre LoRA en modelos TTS: permite estudiar como un adaptador de rango 8 sobre proyecciones query/value afecta a la prosodia y la pronunciacion en un idioma concreto.
- Generacion de material de escucha para revisores linguisticos: el autor incluye pares base/adaptador para que un hablante nativo evalue estres, vocales e entonacion antes de usar los clips.
- Demostraciones de adaptacion de voz a un personaje concreto sin datos reales: util para proyectos que no pueden usar grabaciones de personas reales (por ejemplo, por restricciones de privacidad o de licencia).
- No es adecuado para narracion larga, atencion al cliente ni produccion sin supervision: el propio autor advierte de que no se evaluo en esos escenarios.

## Benchmarks y rendimiento

Los datos disponibles son metricas internas del autor sobre 12 lineas de validacion y 12 de confirmacion, no benchmarks estandar.

| Medida | Base con referencia | Adaptador con referencia |
|---|---:|---:|
| Perdida de validacion (12 lineas) | 0,9075 | 0,7640 |
| Perdida de confirmacion (12 lineas) | 0,8565 | 0,7545 |
| Whisper Small, coincidencias normalizadas | 14/16 | 15/16 |
| GigaAM v3 CTC, coincidencias normalizadas | 15/16 | 15/16 |

La perdida es entropia cruzada media por enunciado sobre el primer flujo de tokens acusticos, incluyendo el token de parada. Nueve prompts de confirmacion mejoraron; empeoraron la palabra "черепаха", el saludo y la instruccion de silabas. El autor conserva estos ejemplos en el repositorio. En una prueba de humo en CPU (Mac, Python 3.10, PyTorch 2.9.1, PEFT 0.18.0, qwen-tts 0.1.1) se generaron 2,24 segundos de audio en unos 130 segundos con un pico de memoria de aproximadamente 8,6 GB, incluyendo la carga del modelo desde disco. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor reporta un pico de memoria de proceso de unos 8,6 GB en CPU durante una generacion de 2,24 s, incluyendo carga de modelo. En GPU la huella sera menor en tiempo pero similar en memoria para los pesos base (4,54 GB) mas el adaptador.
- GPU recomendadas: el entrenamiento se hizo en una Tesla T4; para inferencia se recomienda CUDA (el autor indica que CUDA es preferible por velocidad). No se especifican A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: probablemente si, dado el tamano del modelo base (1,7B) y los 4,54 GB de pesos, pero el autor no lo confirma ni indica modelos concretos.
- Opciones de despliegue: script propio `speak.py` con PEFT y qwen-tts 0.1.1; requiere PyTorch y torchaudio compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este TTS).
- Latencia y throughput: en CPU Mac, unos 130 s para 2,24 s de audio (incluyendo carga); no hay datos de latencia en GPU.
- La primera sintesis descarga aproximadamente 4,54 GB de pesos base y assets del tokenizer; se puede usar `--base-dir` para cargarlos desde disco.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros adaptadores TTS en ruso ni con modelos TTS alternativos (por ejemplo, otros adaptadores sobre Qwen3-TTS o modelos TTS multilingues). El unico punto de comparacion documentado es el propio modelo base sin adaptador, cuyos resultados aparecen en la tabla de benchmarks.

## Limitaciones y advertencias

- Entrenado solo con 155 lineas sinteticas de un unico personaje; no se evaluo en narracion larga ni en otros idiomas.
- Riesgo de pronunciacion incorrecta: el autor documenta que "Все собрались" se pronuncio como "Всё собрались"; el script de puntuacion trata е y ё como la misma letra, por lo que una puntuacion perfecta de transcripcion puede ocultar errores.
- Las letras y silabas aisladas son especialmente inciertas: el reconocedor transcribio "тэ" como "ты" en un conjunto separado de grabaciones de juego.
- Recomendacion explicita de que un hablante nativo de ruso escuche las grabaciones antes de usarlas para ensenar pronunciacion.
- No se evaluo la preferencia de oyentes, la edad percibida ni la idoneidad pedagogica.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- El adaptador por si solo no especifica el hablante: requiere la referencia de voz incluida y el modelo base.
- La salida puede variar con la version de libreria o el dispositivo; la semilla por defecto es 6714.
- Frases de mas de 60 caracteres o decodificaciones de mas de 70 tokens pueden cortarse.
- No soporta tool calling, agentes ni razonamiento; es exclusivamente texto a voz.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/R-h/qwen3-tts-russian-reading-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Revision fijada del modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base/tree/fd4b254389122332181a7c3db7f27e918eec64e3
- Modelo de diseno de voz usado para la referencia: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Instalador de PyTorch: https://pytorch.org/get-started/locally/
- Repositorio del proyecto Qwen3-TTS: https://github.c (enlace truncado en la model card; no disponible completo)
- Muestras de audio en el repositorio: samples/fox.wav, samples/narrator.wav, samples/base-then-adapter.wav, samples/timestamps.json
- Evaluacion en el repositorio: evaluation/paired.json, evaluation/epochs.json, evaluation/metrics.json
- Configuracion de decodificacion: decode.json
