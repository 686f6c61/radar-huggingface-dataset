# thomaseibner/whisper-large-v3-turbo-us-atc-v2

## Resumen

El modelo `thomaseibner/whisper-large-v3-turbo-us-atc-v2` es un adaptador LoRA de 13 MB que ajusta el modelo base `openai/whisper-large-v3-turbo` de OpenAI para el reconocimiento de voz en comunicaciones radiofónicas de control de tráfico aéreo de Estados Unidos. Lo desarrolla thomaseibner y se publica bajo licencia MIT. No se trata de un modelo completo: los pesos originales del turbo (~1,6 GB) se descargan de Hugging Face y el adaptador se aplica encima mediante PEFT.

El problema que resuelve es concreto: el Whisper original obtiene un error de palabra (WER) del 56 % en audio ATC real, lo que lo hace inutilizable en producción. Con este adaptador, el WER baja al 32 % y la recuperación de identificadores (matrículas, nombres de aerolíneas, lados de pista) sube del 53 % al 83 %. Es relevante para cualquier sistema de transcripción de tráfico aéreo, análisis de incidentes o asistencia a controladores.

La arquitectura subyacente es el transformer encoder-decoder de Whisper large-v3-turbo, con 809 millones de parámetros totales y una ventana de contexto de audio de 30 segundos. El adaptador añade un conjunto reducido de parámetros entrenables sobre las capas de atención, manteniendo el resto congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) con adaptador LoRA |
| Parametros totales | 809 M (modelo base) + ~13 MB de adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana |
| Tipos de cuantizacion | fp16 para inferencia; int8 desaconsejado por el autor |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/whisper-large-v3-turbo`, un modelo de reconocimiento automático del habla con arquitectura transformer encoder-decoder. El encoder procesa ventanas de 30 segundos de audio convertidas a espectrogramas Mel, y el decoder genera la transcripción de forma autorregresiva. El turbo reduce el número de capas del decoder respecto a large-v3, lo que baja el coste de inferencia manteniendo calidad cercana.

El entrenamiento del adaptador LoRA se realizó sobre clips de radio ATC de EE. UU. con sus transcripciones humanas. El autor no detalla el número de tokens ni la composición exacta del dataset, pero sí describe la cadena de audio empleada: audio AM de banda aérea a 8 kHz remuestreado a 16 kHz mono, filtro paso banda de 6.º orden entre 300 y 3400 Hz, y normalización de sonoridad EBU R128 a −16 LUFS. La evaluación se hizo sobre 156 clips de días completamente excluidos del entrenamiento, con tres subconjuntos (control, difícil y fallo) para medir el comportamiento en casos problemáticos.

Una innovación práctica es el tratamiento explícito de los bucles de repetición: el autor documenta una regla de detección (8 o más palabras y bien una secuencia de 5 palabras idénticas o menos del 40 % de palabras únicas) que su pipeline de producción usa para descartar salidas degeneradas. También recomienda no usar `initial_prompt` ni `prompt_ids`, ya que en sus pruebas empeoraron los resultados.

## Capacidades

- Transcripción de voz a texto especializada en fraseología ATC estadounidense: llamadas, niveles de vuelo, rumbos, pistas y categorías de estela.
- Reconocimiento de identificadores: dígitos de matrícula, nombres de aerolíneas, lados de pista (left/right/center) y categorías heavy/super.
- Normalización numérica: los números salen en dígitos agrupados como se pronunciaron (`Delta 2261`, `flight level 380`, `12 right`).
- Aplicación como adaptador PEFT estándar: una línea adicional sobre código Whisper convencional.
- Ejecución en CUDA, Apple MPS o CPU.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo puramente ASR.
- Capacidad multilingüe limitada al inglés; el autor recomienda forzar `language="en"`.

## Casos de uso

- Transcripción de comunicaciones ATC en tiempo real: el adaptador reduce el WER al 32 % en audio real de banda aérea, lo que permite generar transcripciones utilizables para supervisión y registro. Se alimenta un clip por transmisión, cortado por squelch o VAD.
- Análisis post-incidente: convertir grabaciones de torre y aproximación en texto buscable para investigaciones de seguridad, con recuperación de identificadores del 83 % que permite cruzar transmisiones con aeronaves concretas.
- Asistencia a controladores: mostrar la transcripción de la última transmisión para confirmar instrucciones (nivel de vuelo, pista asignada) sin que el controlador tenga que rebobinar el audio.
- Monitorización de calidad de fraseología: detectar desviaciones de la fraseología estándar comparando la transcripción con plantillas esperadas, usando la normalización numérica del modelo.
- Integración en pipelines de datos de aviación: procesar archivos históricos de audio con `transcribe.py` o con el código Python de ejemplo, aplicando el filtro de radio por defecto para homogeneizar la cadena de audio.
- Despliegue en estaciones de trabajo sin GPU dedicada: al ser un adaptador de 13 MB sobre un modelo de 809 M, cabe en CPU o en GPUs de consumo, lo que permite transcripción local en entornos con requisitos de privacidad.
- Pre-filtrado de audio para otros runtimes: el autor documenta el comando `ffmpeg` exacto para aplicar la cadena de filtrado antes de pasar el audio a otro motor ASR.

## Benchmarks y rendimiento

Resultados sobre 156 clips de días excluidos del entrenamiento, comparados con Whisper large-v3-turbo original:

| Metrica | Whisper turbo original | Con adaptador |
|---|---|---|
| Word error rate (WER) | 56,2 % | 32,3 % |
| Recuperación de identificadores | 52,8 % | 82,8 % |

Desglose por subconjunto de evaluación:

| Subconjunto | Clips | Contenido | WER original | WER adaptador |
|---|---|---|---|---|
| Control | 63 | clips que el pipeline previo manejaba bien | 41,9 % | 24,6 % |
| Difícil | 68 | transcripción previa de baja confianza o sin matrícula extraíble | 60,8 % | 38,0 % |
| Fallo | 25 | el pipeline previo devolvía 10 caracteres o menos | 92,9 % | 39,3 % |

La métrica de WER se calcula tras normalizar ambos lados: minúsculas, puntuación eliminada (puntos decimales conservados), `30L` → `30 left`, `FL380` → `flight level 380`, y códigos de aerolínea ICAO convertidos a nombres hablados. La recuperación de identificadores cuenta como bolsa (sin orden) los grupos de dígitos, nombres de aerolíneas, lado de pista y categoría de estela presentes en la transcripción.

## Requisitos de hardware

- VRAM estimada: el modelo base en fp16 ocupa aproximadamente 1,6 GB; con el adaptador fusionado, la inferencia cabe en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor ejecuta en producción con fp16. Funciona en A100, H100, RTX 4090 y GPUs de consumo como RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 2 GB o más. También en Apple MPS y CPU.
- Opciones de despliegue: `transformers` + `peft` (documentado por el autor), `transcribe.py` incluido en el repo. El autor desaconseja int8, lo que limita el uso de `faster-whisper` con cuantización.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que fp16 es suficiente para producción y que se debe mantener cada clip corto (una transmisión por archivo) en lugar de usar decodificación de formato largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER en ATC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-us-atc-v2 (este) | 809 M + LoRA 13 MB | 30 s audio | 32,3 % | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | 30 s audio | 56,2 % | MIT | Hugging Face |
| openai/whisper-large-v3 | 1,55 B | 30 s audio | no disponible | MIT | Hugging Face |

La comparación con whisper-large-v3 no incluye WER en ATC porque el autor no lo reporta. El modelo base sin adaptador es la referencia directa y la única alternativa cuantificada en la información disponible.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para ATC de Estados Unidos y en inglés; su uso en otras regiones, acentos o idiomas no está validado.
- WER del 32 % sigue siendo alto para muchas aplicaciones: uno de cada tres palabras falla en promedio, con peor comportamiento en el subconjunto difícil (38 %) y en el de fallo (39,3 %).
- El modelo puede entrar en bucles de repetición con silencio o estática (`Point Point Point…`); el autor recomienda descartar salidas con 8 o más palabras y una secuencia de 5 idénticas o menos del 40 % de palabras únicas.
- No se debe usar `initial_prompt` ni `prompt_ids`: en las pruebas del autor, un prompt estático de fraseología ATC costó 16,7 puntos de WER, y un prompt con matrículas elevó los bucles de repetición del 1,7 % al 13,3 %.
- La cuantización int8 está desaconsejada explícitamente; los pesos en bf16 no se han probado en inferencia (en entrenamiento produjeron bucles).
- El modelo espera un clip por transmisión, cortado por squelch o VAD; la decodificación de formato largo no es fiable.
- La cadena de audio importa: sin el filtro de radio, el rendimiento puede degradarse si el audio difiere del de entrenamiento.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al evaluado.
- Riesgo de alucinación en audio ruidoso o con habla solapada; no hay evaluación publicada de sesgos demográficos o de acento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomaseibner/whisper-large-v3-turbo-us-atc-v2
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Documentación de PEFT: https://huggingface.co/docs/peft
