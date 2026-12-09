# Prahaladha/hima-tts-nano-te-mlx-fp16

## Resumen

hima-tts-nano-te-mlx-fp16 es la conversión a MLX en float16 de hima-tts-nano-te, un modelo de síntesis de voz (text-to-speech) para telugu con 61.854.849 parámetros, desarrollado por el usuario Prahaladha. El modelo original está pensado para generar audio a partir de texto en telugu, con soporte secundario de inglés, y esta versión lo reempaqueta para ejecutarse sobre la GPU de equipos Mac con Apple Silicon sin necesidad de PyTorch en el momento de la inferencia.

El problema que resuelve es la falta de motores TTS ligeros y nativos para telugu que puedan correr en hardware de consumo: con solo 62 millones de parámetros y un repositorio de 0,3 GB, el modelo cabe holgadamente en cualquier Mac moderno y alcanza velocidades de 29x tiempo real en un M4 Pro (70x con procesamiento por lotes de 48 textos), frente a 6x en CPU con PyTorch. Incluye seis voces integradas (tres femeninas y tres masculinas) y permite clonar voces a partir de una grabación usando el repositorio principal.

La relevancia actual es doble: por un lado, demuestra que es viable llevar TTS de calidad a idiomas con pocos recursos como el telugu con modelos de tamaño "nano"; por otro, ejemplifica el patrón de conversión a MLX de modelos pequeños para inferencia local en Apple Silicon. La licencia es "other", lo que obliga a revisar los términos del modelo base antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS neuronal; detalles del backbone no publicados en la información disponible) |
| Parámetros totales | 61.854.849 (62M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float16 (esta versión); existe una variante 8-bit del mismo autor |
| Idiomas soportados | telugu (te), inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (MLX, float16) |
| Frecuencia de muestreo de salida | 24 kHz, audio float32 |
| Voces integradas | Bhavana, Lakshmi, Sravani (femeninas); Srinivas, Karthik, Pranay (masculinas) |
| Tamaño del repositorio | 0,3 GB |
| Librería | mlx |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (no se especifica si es un transformer autorregresivo sobre tokens de audio, un modelo tipo diffusion o un esquema híbrido con códec neuronal). Lo que sí se documenta es la estructura de artefactos: un fichero `model.safetensors` con los pesos en float16, un `voices/model.safetensors` con el modelo ajustado para las seis voces, un `codec.safetensors` que convierte la salida del modelo en audio y un tokenizador de texto (`tokenizer.model`) junto con `config.yaml` para los parámetros de muestreo. El módulo `text/` se encarga de normalizar números, fechas y cantidades a palabras antes de la síntesis.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La conversión a MLX en float16 preserva las voces y el sonido del modelo original, y la principal aportación técnica de esta versión es el soporte de inferencia nativa en la GPU de Apple Silicon mediante el paquete `hima_mlx`, con una API `MlxTTS` que expone métodos `say`, `say_many` y `save`.

## Capacidades

- Síntesis de voz en telugu a partir de texto, con salida de audio float32 a 24 kHz.
- Seis voces predefinidas: Bhavana, Lakshmi y Sravani (femeninas); Srinivas, Karthik y Pranay (masculinas).
- Generación de una voz aleatoria si se omite el parámetro `voice`, con posibilidad de fijar la semilla mediante `seed=` para obtener siempre la misma toma.
- Clonación de voz a partir de una grabación (`--from me.wav`) usando el repositorio principal hima-tts-nano-te, que requiere PyTorch; el fichero resultante se usa luego en esta versión MLX.
- Procesamiento por lotes mediante `say_many`, que sintetiza varios textos a la vez con una mejora sustancial de throughput.
- Normalización de texto para números, fechas y cantidades (directorio `text/`).
- Soporte de mezcla de telugu e inglés en una misma frase, como muestra el ejemplo de la model card ("సాయంత్రం free గా ఉన్నారా? ... coffee తాగుదాం").
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio de entrada.

## Casos de uso

- Audiolibros y narración en telugu: el modelo permite convertir textos largos en audio con voces consistentes eligiendo una de las seis voces integradas y fijando la semilla para mantener el timbre entre fragmentos.
- Locución para vídeos y pódcast: con 29x tiempo real en un M4 Pro, la generación de una locución de un minuto se completa en unos dos segundos, lo que hace viable la iteración rápida sobre guiones.
- Síntesis por lotes en pipelines de contenido: `say_many` alcanza 70x tiempo real con 48 textos simultáneos, adecuado para generar catálogos de audio, avisos o versiones en varios idiomas de un mismo texto.
- Accesibilidad y lectura de pantalla: al ser un modelo de 62M parámetros que corre en local en Apple Silicon, puede integrarse en aplicaciones de lectura para usuarios con discapacidad visual sin depender de servicios en la nube.
- Asistentes de voz para telugu en dispositivos: la combinación de tamaño reducido (0,3 GB) y ejecución en GPU de Mac permite prototipar interfaces conversacionales locales con baja latencia.
- Clonación de voz para personalización: a partir de una grabación de referencia se puede generar un fichero de voz propio y reutilizarlo en esta versión MLX para mantener una identidad de marca o una voz personal en contenidos generados.
- Dooblaje y localización de contenido hacia telugu: la mezcla de telugu e inglés en una misma frase facilita adaptar material técnico donde los términos en inglés se mantienen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta métricas de velocidad y una evaluación de precisión de lectura:

| Métrica | Valor | Contexto |
|---|---|---|
| Velocidad, un texto a la vez | 29x tiempo real | Apple M4 Pro, MLX float16 |
| Velocidad, 48 textos con `say_many` | 70x tiempo real | Apple M4 Pro, MLX float16 |
| Velocidad en CPU con PyTorch | 6x tiempo real | Referencia comparativa del autor |
| Evaluación de precisión de lectura | medida sobre 1.202 frases | Resultados en la model card del modelo base |

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio completo ocupa 0,3 GB y los pesos en float16 rondan los 124 MB, por lo que la inferencia cabe en cualquier Mac con Apple Silicon, incluso con 8 GB de memoria unificada.
- GPU recomendadas: Apple M1, M2, M3 y M4 en cualquiera de sus variantes; el autor reporta 29x y 70x tiempo real en un M4 Pro.
- GPU de consumo: al ser un modelo MLX, está orientado a Apple Silicon; no se documenta soporte para GPU NVIDIA o AMD en esta versión.
- Opciones de despliegue: paquete `hima_mlx` sobre MLX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29x tiempo real en modo individual y 70x en lote de 48 textos sobre M4 Pro; la variante 8-bit del mismo autor puede reducir memoria a costa de posible pérdida de calidad, aunque no se publican cifras de velocidad para ella.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de TTS para telugu (parámetros, contexto, rendimiento o licencia). La única comparación documentada por el autor es interna: frente a la ejecución en CPU con PyTorch del modelo base (6x tiempo real), esta versión MLX alcanza 29x en modo individual y 70x en lote sobre un M4 Pro, y existe además una variante 8-bit de la misma conversión.

| Modelo | Parámetros | Idiomas | Licencia | Formato |
|---|---|---|---|---|
| hima-tts-nano-te-mlx-fp16 | 62M | te, en | other | safetensors (MLX fp16) |
| hima-tts-nano-te-mlx-8bit | no disponible | te, en | other | safetensors (MLX 8-bit) |
| hima-tts-nano-te (base) | 62M | te, en | other | PyTorch |

## Limitaciones y advertencias

- La licencia es "other": es imprescindible revisar los términos del modelo base (Prahaladha/hima-tts-nano-te) antes de cualquier uso comercial, ya que no se trata de una licencia estándar como Apache 2.0 o MIT.
- El modelo está especializado en telugu; el inglés solo se soporta de forma secundaria y mezclado con telugu, no como idioma principal de síntesis.
- No se documentan sesgos concretos, pero al ser un modelo entrenado sobre un dataset no descrito, puede reproducir sesgos de acento, género o registro presentes en los datos originales.
- Riesgo de errores de pronunciación en palabras poco frecuentes, nombres propios o terminología técnica; el autor remite a la evaluación sobre 1.202 frases del modelo base, sin que se detallen las tasas de error en esta ficha.
- La clonación de voz requiere el repositorio principal con PyTorch, lo que rompe la promesa de "sin PyTorch" para ese flujo concreto.
- La inferencia está limitada a Apple Silicon mediante MLX; no hay soporte documentado para CUDA, ROCm ni CPU en esta versión.
- No se documenta la longitud máxima de texto por llamada ni el comportamiento con entradas muy largas.
- El modelo tiene 37 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prahaladha/hima-tts-nano-te-mlx-fp16
- Modelo base: https://huggingface.co/Prahaladha/hima-tts-nano-te
- Variante 8-bit: https://huggingface.co/Prahaladha/hima-tts-nano-te-mlx-8bit
