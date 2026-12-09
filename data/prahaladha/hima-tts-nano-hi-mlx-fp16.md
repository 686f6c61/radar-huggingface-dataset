# Prahaladha/hima-tts-nano-hi-mlx-fp16

## Resumen

hima-tts-nano-hi-mlx-fp16 es la conversion a MLX en float16 de hima-tts-nano-hi, un modelo de sintesis de voz (text-to-speech) para hindi desarrollado por el usuario Prahaladha. Con 61.854.849 parametros (aproximadamente 62 millones), es un modelo compacto disenado para generar audio de forma rapida en la GPU de equipos Mac con Apple silicon, sin necesidad de PyTorch en tiempo de inferencia. El modelo base esta entrenado para hindi (con soporte declarado tambien para ingles) e incluye seis voces integradas: Meera, Sneha, Nandini (femeninas) y Siddharth, Ishaan, Nikhil (masculinas).

La relevancia de esta version radica en su rendimiento en hardware de consumo: segun la model card, alcanza 29 veces tiempo real procesando un texto cada vez y 70 veces tiempo real con `say_many` sobre 48 textos simultaneos en un Apple M4 Pro, frente a 6 veces tiempo real del modelo original en PyTorch sobre CPU. El modelo produce audio float32 a 24 kHz y permite clonar voces a partir de una grabacion, aunque ese proceso requiere el repositorio principal basado en PyTorch.

Se trata de un modelo de nicho, con 36 descargas y sin likes en el momento de la consulta, orientado a desarrolladores que necesiten TTS en hindi de baja latencia sobre Mac. La licencia es "other", lo que obliga a revisar los terminos del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con codec de audio separado; detalles de la arquitectura no especificados) |
| Parametros totales | 61.854.849 (aproximadamente 62 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (esta version); existe una version de 8 bits del mismo autor |
| Idiomas soportados | hindi (hi), ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que se compone de un modelo principal (`model.safetensors`), una variante ajustada para las seis voces (`voices/model.safetensors`) y un codec que convierte la salida del modelo en audio (`codec.safetensors`). El repositorio incluye tambien un tokenizador de texto (`tokenizer.model`), un fichero de configuracion (`config.yaml`) con ajustes de muestreo y un modulo `text/` que normaliza numeros, fechas y cantidades a palabras. El modelo es una conversion del original hima-tts-nano-hi, por lo que conserva sus voces y su calidad de sonido; no se aportan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion principal de esta version es la conversion a MLX float16 para ejecucion nativa en Apple silicon, que elimina la dependencia de PyTorch en inferencia y multiplica el rendimiento respecto a la ejecucion en CPU. El modelo admite control de semilla (`seed=`) para obtener tomas reproducibles y permite guardar voces aleatorias que resulten agradables para reutilizarlas.

## Capacidades

- Sintesis de voz en hindi a partir de texto, con salida float32 a 24 kHz.
- Seis voces integradas con nombre propio (tres femeninas y tres masculinas); si se omite la voz, se genera una voz aleatoria nueva.
- Generacion por lotes mediante `say_many`, que procesa varios textos a la vez con una mejora sustancial de throughput.
- Control de reproducibilidad mediante semilla para obtener siempre la misma toma.
- Clonacion de voz a partir de una grabacion de audio (requiere el repositorio base en PyTorch para extraer el fichero de voz).
- Guardado de voces aleatorias como ficheros safetensors reutilizables.
- Normalizacion de numeros, fechas y cantidades a palabras antes de la sintesis.
- Ejecucion en GPU de Apple silicon mediante MLX, sin PyTorch en inferencia.
- Soporte declarado de ingles, aunque la model card se centra en hindi y no detalla el alcance real de esa capacidad.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por tratarse de un modelo TTS.

## Casos de uso

- Lectura de articulos y noticias en hindi: el modelo convierte texto en audio a 24 kHz con una velocidad de 29 veces tiempo real en un M4 Pro, adecuado para generar versiones habladas de contenido editorial de forma casi instantanea.
- Audiolibros y contenido largo por lotes: con `say_many` y 70 veces tiempo real sobre 48 textos, se puede procesar un manuscrito completo en una sola pasada manteniendo una voz consistente por capitulo.
- Asistentes de voz para aplicaciones en hindi: la baja latencia y la ausencia de PyTorch permiten integrar el modelo en una app de escritorio para Mac que responda hablando en tiempo real.
- Accesibilidad: conversion de texto a voz para usuarios con discapacidad visual que consuman contenido en hindi, con seis voces para adaptar el tono al contexto.
- Localizacion de contenido multimedia: generacion de pistas de voz en hindi para videos o cursos, eligiendo entre voces masculinas y femeninas segun el publico objetivo.
- Prototipado de interfaces conversacionales: la clonacion de voz y las semillas reproducibles permiten crear demos con una voz de marca concreta sin depender de servicios en la nube.
- Pruebas de doblaje y previsualizacion: generar borradores de audio en hindi para validar guiones antes de contratar locutores profesionales.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MOS, WER u otros). El unico dato de rendimiento disponible es la velocidad de inferencia:

| Metrica | hima-tts-nano-hi-mlx-fp16 (M4 Pro) | hima-tts-nano-hi en PyTorch (CPU) |
|---|---|---|
| Velocidad, un texto cada vez | 29x tiempo real | 6x tiempo real |
| Velocidad, `say_many` con 48 textos | 70x tiempo real | no disponible |

Para la precision de lectura, la model card remite a la seccion "How well it reads" del repositorio base, medida sobre 1.202 frases, pero no se incluyen esos numeros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 62 M de parametros en float16, los pesos ocupan aproximadamente 124 MB, y el repositorio completo pesa 0,3 GB; la memoria unificada necesaria es del orden de unos pocos cientos de MB incluyendo el codec y el runtime de MLX.
- GPU recomendadas: GPU de Apple silicon mediante MLX; la model card cita un Apple M4 Pro como referencia de rendimiento.
- Cabe en cualquier Mac con Apple silicon; no esta pensado para GPU NVIDIA ni para ejecucion CUDA.
- Opciones de despliegue: libreria MLX con el paquete `hima_mlx` incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 29x tiempo real en inferencia individual y 70x con lotes de 48 textos en un M4 Pro.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. Como referencia cualitativa, esta version se distingue de su modelo base hima-tts-nano-hi por el backend (MLX frente a PyTorch) y por el rendimiento en Apple silicon, y existe ademas una version de 8 bits del mismo autor con menor huella de memoria.

| Modelo | Parametros | Contexto | Licencia | Backend |
|---|---|---|---|---|
| hima-tts-nano-hi-mlx-fp16 | 62 M | no disponible | other | MLX (float16) |
| hima-tts-nano-hi-mlx-8bit | no disponible | no disponible | other | MLX (8 bits) |
| hima-tts-nano-hi | 62 M | no disponible | other | PyTorch |

## Limitaciones y advertencias

- La licencia es "other": es imprescindible revisar los terminos del modelo base hima-tts-nano-hi antes de cualquier uso comercial.
- El modelo esta orientado al hindi; el soporte de ingles se declara pero no se detalla su calidad ni su alcance.
- No se publican metricas objetivas de calidad de sintesis (MOS, WER) en esta ficha; la model card remite a la seccion correspondiente del repositorio base.
- La clonacion de voz requiere ejecutar el repositorio base con PyTorch, lo que rompe la promesa de "sin PyTorch" para ese flujo concreto.
- La clonacion de voces plantea riesgos de suplantacion y uso indebido; conviene aplicar controles de consentimiento en cualquier producto.
- Dependencia exclusiva de Apple silicon y MLX: no es desplegable en GPU NVIDIA ni en entornos CUDA.
- Proyecto de nicho con muy poca adopcion (36 descargas, 0 likes) y sin garantias de mantenimiento a largo plazo.
- No se documentan sesgos especificos del modelo; al ser un TTS entrenado previsiblemente con datos de habla, puede reproducir sesgos de acento, genero o registro presentes en el corpus original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prahaladha/hima-tts-nano-hi-mlx-fp16
- Modelo base: https://huggingface.co/Prahaladha/hima-tts-nano-hi
- Version de 8 bits: https://huggingface.co/Prahaladha/hima-tts-nano-hi-mlx-8bit
