# sabatb72/class-forcedalign

## Resumen

class-forcedalign es un sistema de alineamiento forzado (forced alignment) de audio con transcripción, diseñado específicamente para grabaciones ruidosas de aulas en las que conviven niños y adultos. Dado un archivo de audio y su transcripción, el modelo devuelve timestamps a nivel de enunciado y de palabra en una única tabla. Lo desarrolla el usuario sabatb72 y se publica bajo licencia Apache 2.0.

El sistema no es un modelo único, sino un ensemble que combina cuatro alineadores: un wav2vec2 ajustado a aulas (aadel4/Wav2vec_Classroom_WSP_FT), NVIDIA Parakeet TDT 0.6B v3, Qwen3-ASR 1.7B con Qwen3-ForcedAligner 0.6B, y WhisperX con Whisper large-v2, además de BEACON. Los tiempos a nivel de enunciado se obtienen por votación entre los modelos, mientras que los tiempos por palabra provienen del alineador de Qwen.

Es relevante para investigación educativa y análisis de habla en entornos reales, donde los alineadores convencionales fallan por ruido, solapamiento de voces y mezcla de hablantes infantiles y adultos. El repositorio es de tamaño 0.0 GB y no incluye pesos propios: actúa como capa de orquestación sobre modelos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de alineadores: wav2vec2, Parakeet TDT, Qwen3-ASR + Qwen3-ForcedAligner, WhisperX (Whisper large-v2) y BEACON |
| Parametros totales | No disponible (depende de los modelos componentes; Parakeet 0.6B, Qwen3-ASR 1.7B, Qwen3-ForcedAligner 0.6B, Whisper large-v2 ~1.55B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio no contiene pesos; los modelos componentes se descargan por separado) |

## Arquitectura y entrenamiento

class-forcedalign es una capa de orquestación escrita como librería de Python (library_name: class-forcedalign) que ejecuta varios alineadores sobre la misma entrada y fusiona sus salidas. Para los timestamps de enunciado aplica una votación entre las predicciones de cada modelo componente; para los timestamps de palabra utiliza la salida de Qwen3-ForcedAligner. El resultado se entrega en una tabla con columnas separadas por modelo (`start_w2v`, `start_parakeet`, `start_qwen`, `start_whisperx`, etc.) además de los tiempos votados.

No se dispone de información sobre el proceso de entrenamiento, volumen de datos, composición del dataset ni técnicas de ajuste (RLHF/DPO), ya que el repositorio no entrena modelos propios. La innovación principal es el enfoque de ensemble y votación orientado a robustez en audio de aula con hablantes infantiles y adultos, un dominio donde los alineadores estándar suelen degradarse.

## Capacidades

- Alineamiento forzado de audio con transcripción, devolviendo timestamps a nivel de enunciado, de palabra o ambos.
- Votación entre cuatro alineadores para los tiempos de enunciado, con columnas individuales por modelo para inspección.
- Timestamps por palabra en formato de diccionario por palabra (por ejemplo, `{"happens",[62.453 62.713]}`).
- Entrada flexible: archivo de audio, array de numpy o diccionario de audio de Hugging Face `datasets`.
- Transcripción en CSV o DataFrame con columna `text`; admite columnas opcionales de `start`/`end` aproximados y texto plano con un enunciado por línea.
- Modo silencioso con registro en archivo de log; opción `quiet=False` para ver la salida completa de cada modelo.
- Diseñado para audio ruidoso de aulas con niños y adultos.
- Solo inglés.

## Casos de uso

- Investigación educativa en aulas: alinear grabaciones de clase con su transcripción para obtener tiempos precisos de intervención de alumnos y docentes, aprovechando la robustez del ensemble frente a ruido y voces infantiles.
- Análisis de interacción en entornos escolares: medir turnos de habla, duraciones y solapamientos a partir de los timestamps por enunciado votados entre modelos.
- Anotación de corpus de habla infantil: generar timestamps por palabra para corpus lingüísticos donde la precisión en habla infantil es crítica y los alineadores estándar fallan.
- Evaluación de sistemas ASR: comparar los tiempos de cada componente (`start_w2v`, `start_parakeet`, `start_qwen`, `start_whisperx`) para diagnosticar discrepancias entre alineadores en un mismo audio.
- Transcripción sincronizada para subtitulado: producir subtítulos con marcas temporales a nivel de palabra a partir de una transcripción existente.
- Auditoría de calidad de transcripciones: detectar enunciados que no se pueden alinear (quedan vacíos en la salida) como señal de errores en la transcripción o de audio problemático.
- Investigación en psicolingüística: extraer latencias y duraciones de producción oral en estudios con población infantil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende de los modelos componentes cargados simultáneamente (Parakeet 0.6B, Qwen3-ASR 1.7B, Qwen3-ForcedAligner 0.6B, Whisper large-v2 ~1.55B y wav2vec2). La carga conjunta de todos ellos requiere una GPU con memoria suficiente para sumar sus pesos; la instalación parcial (`pip install class-forcedalign` sin `[all]`) reduce a wav2vec2 únicamente.
- GPU recomendadas: no especificadas por el autor. El ejemplo de uso emplea `device="cuda"`; para el ensemble completo se recomienda una GPU de datacenter (A100, H100) o una consumer de gama alta con VRAM suficiente para todos los componentes.
- Cabe en GPU consumer: no confirmado; con la instalación mínima (solo wav2vec2) es viable en GPUs consumer modestas.
- Opciones de despliegue: uso como librería de Python (`pip install class-forcedalign` o `class-forcedalign[all]`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| class-forcedalign | Ensemble de alineadores | No disponible (suma de componentes) | en | Apache 2.0 | Alineamiento forzado robusto en aulas ruidosas |
| WhisperX | Alineador sobre Whisper | ~1.55B (large-v2) | Multilingüe | MIT (código) / MIT (pesos Whisper) | Alineamiento por palabra con VAD y diarización |
| Qwen3-ForcedAligner | Alineador dedicado | 0.6B | No disponible | No disponible | Timestamps por palabra |
| NVIDIA Parakeet TDT 0.6B v3 | ASR con timestamps | 0.6B | No disponible | No disponible | Transcripción y alineamiento |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay indicación de soporte multilingüe.
- El repositorio no contiene pesos propios: depende de la disponibilidad y licencias de los modelos de terceros (wav2vec2 de aadel4, Parakeet de NVIDIA, Qwen3-ASR y Qwen3-ForcedAligner de Qwen, Whisper large-v2 de Systran, BEACON).
- Los enunciados que no se pueden alinear quedan vacíos en la salida; no se documenta cómo tratarlos en producción.
- El rendimiento real en aulas ruidosas no está cuantificado con benchmarks publicados.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al depender de modelos ASR, puede heredar sus sesgos y errores.
- Sin descargas ni likes en Hugging Face en el momento de la consulta; proyecto sin validación comunitaria.
- La licencia Apache 2.0 del repositorio no cubre necesariamente los modelos componentes, cuyas licencias deben verificarse por separado antes de uso comercial.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sabatb72/class-forcedalign
- Wav2vec2 de aulas: https://huggingface.co/aadel4/Wav2vec_Classroom_WSP_FT
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Qwen3-ASR 1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Qwen3-ForcedAligner 0.6B: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- WhisperX (repositorio): https://github.com/m-bain/whisperX
- faster-whisper-large-v2: https://huggingface.co/Systran/faster-whisper-large-v2
- BEACON (repositorio): https://github.com/MagicLuke/BEACON
