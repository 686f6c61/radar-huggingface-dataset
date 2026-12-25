# prdpx7/talking-bad

## Resumen

Talking Bad es un paquete de modelos para un asistente de voz local orientado a Google TV, desarrollado por el usuario prdpx7. No es un modelo conversacional generalista: el componente principal (`brain/`) es un fine-tune de LiquidAI/LFM2.5-1.2B-Instruct que, ante cada turno de voz, lee el estado de la television y la frase del usuario, y devuelve en una sola pasada una accion JSON para la app de TV mas la respuesta del personaje. El paquete se completa con un modelo de reconocimiento de voz (Moonshine base en ONNX) y no incluye voces TTS publicadas.

El conjunto esta disenado para ejecutarse en la CPU de una Raspberry Pi 5 con 16 GB de RAM, lo que lo convierte en un ejemplo practico de asistente de voz totalmente local sin GPU ni servicios en la nube. El cerebro tiene 1.170.340.608 parametros y se distribuye en GGUF cuantizado (Q4_0 de 0,70 GB y Q8_0 de 1,25 GB), con una ventana de contexto configurada a 32.768 tokens en el servidor de inferencia.

Su relevancia radica en el enfoque: entrenamiento con datos sinteticos generados por un profesor (Qwen3.6-35B-A3B) y verificados contra etiquetas de referencia, inclusion de texto mal transcrito por el pipeline TTS/STT para que el modelo tolere errores de reconocimiento, y una evaluacion publicada sobre hardware real con metricas de latencia y tasa de acierto. Soporta ingles e hinglish (mezcla de hindi e ingles en alfabeto latino).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM2.5 (base LiquidAI/LFM2.5-1.2B-Instruct), afinado con LoRA y cuantizado con llama.cpp |
| Parametros totales | 1.170.340.608 (1,2B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion del servidor (`-c 32768`); longitud de entrenamiento no disponible |
| Tipos de cuantizacion | Q4_0 (0,70 GB) y Q8_0 (1,25 GB) en GGUF; el STT se publica en ONNX |
| Idiomas soportados | Ingles (en) e hinglish, mezcla de hindi e ingles en alfabeto latino (en, hi) |
| Licencia | `lfm1.0-and-mit`: cerebro bajo LFM Open License v1.0 (uso comercial solo para organizaciones con menos de 10 millones de USD de ingresos anuales); STT bajo MIT |
| Formato de pesos | GGUF (cerebro), ONNX (STT) |
| Libreria | gguf / llama.cpp / onnxruntime |
| Tarea | Generacion de acciones de TV y respuestas de personaje (conversacional, no chat generalista) |
| Tamano del repositorio | 2,2 GB |
| Descargas / likes (Hub) | 0 / 0 |

## Arquitectura y entrenamiento

El cerebro parte de LiquidAI/LFM2.5-1.2B-Instruct y se entrena mediante LoRA de rango 64 durante 2 epocas, con perdida final de 0,416. Despues se fusionan los adaptadores y se cuantiza con llama.cpp a Q4_0 y Q8_0. El modelo no funciona como un chatbot al uso: el servidor de borde (`server/onebrain.py`) construye un prompt cerrado que contiene el estado de la TV y la frase del usuario, y el modelo emite una unica linea JSON con la accion a ejecutar y la replica del personaje. El modelo solo puede invocar las acciones que conoce la aplicacion de TV.

Los datos de entrenamiento son texto sintetico: el profesor Qwen3.6-35B-A3B genero 3.626 "veladas" de uso de television, validadas contra etiquetas de referencia basadas en reglas. A esas se anaden 637 veladas enfocadas en huecos conocidos del dominio ("play" sin titulo especificado, nombres de personaje que coinciden con titulos, busqueda, brillo y preguntas sobre lo que el asistente puede hacer); el resto de la mezcla son cadenas de comandos encadenados. En las primeras 213 de esas 637 veladas, alrededor del 28% de las lineas de usuario pasaron por TTS y luego por STT, de modo que el modelo aprende a partir de texto mal reconocido. El ajuste se hizo con el pack de personajes `characters/breaking-bad` (Jesse, Walter, Heisenberg y Saul).

## Capacidades

- Generacion en una sola pasada de la accion de TV (JSON) y de la respuesta del personaje.
- Interpretacion de comandos encadenados y de cadenas de ordenes en una misma velada.
- Tolerancia a errores de transcripcion: entrenado parcialmente con texto degradado por el ciclo TTS/STT.
- Gestion de estado de la TV a lo largo de la conversacion (memoria de la velada).
- Soporte de multiples personajes mediante prompts distintos y ranuras paralelas (`--parallel 4`) en llama-server.
- Conversacion en ingles y hinglish; no se documenta soporte de hindi en escritura devanagari.
- No realiza tool calling generico ni razonamiento multi-paso fuera del dominio de la TV; no hay vision ni audio directo en el cerebro (el audio lo procesa el STT).
- El componente STT (Moonshine base en ONNX) transcribe tramos cortos de audio a 16 kHz con encoder y decoder ONNX, sin cache KV.

## Casos de uso

- Control por voz de Google TV en casa: el modelo traduce frases como "pon algo que empiece por la C" o "sube el brillo" a una accion JSON y da una respuesta con la voz de un personaje, todo en local sobre una Raspberry Pi 5.
- Asistente y entretenimiento con personajes: el fine-tune mantiene una voz de personaje consistente (Jesse, Walter, Heisenberg o Saul) con prompts propios y estado persistente durante la velada.
- Automatizacion de television sin nube y con baja conectividad: el conjunto GGUF + ONNX corre en CPU con llama.cpp y onnxruntime, sin PyTorch, lo que permite desplegarlo en dispositivos de borde.
- Investigacion de fine-tunes en dominio cerrado: el repo documenta scripts de entrenamiento y evaluacion (`train/brain/`, `bench/tvbench.py`, `docs/training.md`) como referencia reproducible para construir asistentes de voz de dominio especifico a partir de datos sinteticos de un profesor.
- Evaluacion de tolerancia a ruido en pipelines de voz: la mezcla de datos incluye texto mal transcrito, de modo que el modelo puede validarse sobre clips reales grabados en casa (89,9% de acierto con transcripciones de STT frente a 96,0% con transcripciones humanas).
- Prototipado de asistentes multilingues english-hinglish en el borde: permite experimentar con preguntas y ordenes mezcladas en hindi e ingles en alfabeto latino sin depender de un modelo grande en servidor.
- Integracion en un servidor HTTP de baja latencia: llama-server expone el cerebro por HTTP en el puerto 8284 con cuatro ranuras paralelas, apto para integrarse en una aplicacion movil o un cliente de TV.

## Benchmarks y rendimiento

Resultados publicados por el autor en Raspberry Pi 5 con 16 GB, fichero Q4_0 y `bench/tvbench.py`:

| Test | Resultado |
|---|---|
| Comandos escritos | 95,5% (98,1% con el parser de comandos cortos del servidor por delante) |
| Comandos hablados, audio grabado | 95,7% |
| Clips en directo de uso real | 89,9% (96,0% con transcripciones humanas) |
| Memoria a lo largo de una velada | 123 de 128 |
| Falsas acciones de "apagar" | 0 |
| Primer audio de una respuesta de chat | mediana 1,77 s, p90 2,27 s |

STT (Moonshine base ONNX, 99 clips reales, 423 palabras):

| Modelo | WER |
|---|---|
| Este modelo (stock Moonshine base) | 35,7% |
| Afinado con turnos del hogar e hinglish sintetico (no publicado) | 22,2% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo esta especializado en un dominio cerrado.

## Requisitos de hardware

- Inferencia del cerebro en CPU: Q4_0 de 0,70 GB, probado en Raspberry Pi 5 de 16 GB; Q8_0 de 1,25 GB para equipos con mas memoria.
- VRAM estimada en GPU: no disponible (el autor solo valida ejecucion en CPU). Los ficheros caben en cualquier GPU consumer con mas de 2 GB, pero no hay mediciones publicadas.
- GPU recomendadas: no disponibles; se puede usar llama.cpp/CUDA en cualquier GPU con >=2 GB, o CPU sin aceleracion.
- STT: ONNX en CPU con onnxruntime (sin PyTorch), encoder y decoder mas ficheros `.onnx.data`.
- Opciones de despliegue: `llama-server` (`-m ... --port 8284 -t 4 --parallel 4 -c 32768`), compatible con el ecosistema llama.cpp; STT con onnxruntime; el script `scripts/download.sh` descarga el paquete a `models/` y `voices/`.
- Latencia publicada: primer audio de una respuesta de chat con mediana 1,77 s y p90 2,27 s en Raspberry Pi 5 con Q4_0.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Talking Bad brain (este modelo) | 1,2B | 32.768 en servidor | Fine-tune de dominio cerrado (LFM2.5-1.2B) | LFM Open License v1.0 | GGUF en Hugging Face (v1, 2026-12-25) |
| LiquidAI/LFM2.5-1.2B-Instruct (base) | 1,2B | no disponible en esta ficha | Modelo generativo generalista | LFM Open License v1.0 | Hugging Face |
| UsefulSensors/moonshine-base | no disponible | no disponible | STT especifico | MIT | Hugging Face |

No se han identificado en la informacion disponible otros asistentes de voz de dominio TV comparables con fine-tune y benchmark publicados sobre Raspberry Pi. La comparativa con modelos generalistas de 1,2B no es directa: Talking Bad solo emite acciones del dominio de la TV y respuestas de personaje, mientras que el base puede conversar de forma abierta. Frente al base, Talking Bad anade el formato de salida JSON encadenado con la accion de TV, la tolerancia a texto mal transcrito y una memoria de la velada medida (123/128).

## Limitaciones y advertencias

- No es un modelo de chat general: el formato de prompt es cerrado y el modelo solo puede usar las acciones que entiende la app de TV. Usarlo fuera de ese dominio produce salidas no validas.
- El STT publicado es Moonshine base solo en ingles; las palabras en hindi e hinglish se transcriben mal hasta que se afine con los turnos propios (35,7% WER frente a 22,2% con el afinado no publicado).
- El hype de personaje se entreno solo con el pack `characters/breaking-bad`; otros personajes funcionan via prompt pero no han sido medidos.
- El pack de personajes es fan-made y no esta afiliado ni respaldado por los titulares de los derechos.
- No se publican voces TTS: las voces del autor estan clonadas de actores reales y requieren permiso; por defecto se usa la voz Piper `en_US-lessac-medium`.
- Riesgo de alucinacion de titulos o acciones: el modelo responde dentro del dominio, pero el autor mide 96,0% de acierto con transcripciones humanas, lo que implica entre un 4% y un 10% de fallos segun la calidad del STT, y las acciones falsas de apagado medidas son 0 en la evaluacion del autor.
- Licencia restrictiva: LFM Open License v1.0 solo permite uso comercial a organizaciones con menos de 10 millones de USD de ingresos anuales. El STT es MIT.
- El modelo tiene 0 descargas y 0 likes en el Hub y se creo el mismo dia de la ficha: es un proyecto personal sin comunidad validada.
- El contexto efectivo en el servidor es 32.768 tokens, pero `--parallel 4` reparte esa ventana entre cuatro ranuras; no se han publicado longitudes de contexto por personaje ni pruebas de saturacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prdpx7/talking-bad
- Repositorio del proyecto: https://github.com/prdpx7/talking-bad
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- STT base (Moonshine): https://huggingface.co/UsefulSensors/moonshine-base
- Voces Piper: https://huggingface.co/rhasspy/piper-voices
- Descarga con Hugging Face CLI: `hf download prdpx7/talking-bad brain/talking-bad-brain-1.2b-q4_0.gguf --revision v1 --local-dir models`
- Ficheros de licencia y scripts de entrenamiento referenciados en la model card: `LICENSE.md`, `docs/training.md`, `docs/improve.md`, `bench/tvbench.py`, `train/brain/`, `characters/breaking-bad`, `server/onebrain.py` (todos en el repositorio de GitHub).
