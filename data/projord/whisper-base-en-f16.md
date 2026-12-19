# projord/whisper-base.en-f16

## Resumen

`projord/whisper-base.en-f16` es una conversión a precisión media (FP16) del modelo de reconocimiento automático del habla Whisper base.en de OpenAI. Lo publica el usuario `projord` como artefacto de distribución para su aplicación Panoram, que ejecuta el modelo de forma local en el ordenador del usuario. No introduce ningún cambio algorítmico: los 72.593.408 parámetros almacenados en el fichero `model.safetensors` son exactamente los mismos valores que los del original `openai/whisper-base.en`, simplemente empaquetados como flotantes de 16 bits en lugar de 32.

El interés práctico de esta ficha es acotado pero real: reduce a la mitad el tamaño del repositorio (de unos 290 MB a unos 145 MB, con un repo total de 0,1 GB) sin pérdida numérica verificada, lo que facilita la distribución y la inferencia en CPU o GPU con poca memoria. Se mantienen sin cambios `config.json` y `tokenizer.json`, así como los nombres y formas de los tensores, por lo que es un reemplazo directo del modelo base en cualquier pipeline de `transformers` o `whisper`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder con atención, entrenado para ASR) |
| Parametros totales | 72.593.408 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana de audio de 30 s en Whisper base) |
| Tipos de cuantizacion | FP16 (half precision) en `model.safetensors`; el original es FP32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 16 bits) |

## Arquitectura y entrenamiento

Arquitectura Whisper de OpenAI, descrita en "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022): un transformer encoder-decoder que recibe espectrogramas log-Mel de audio y genera tokens de transcripción, con soporte para tareas de transcripción y traducción y marcas de tiempo. La variante `base.en` es la versión monolingüe inglesa de tamaño base, con 72.593.408 parámetros.

Esta publicación no reentrena ni ajusta el modelo. Según la model card, todos los valores del fichero FP32 original se convirtieron a FP16 y se comprobó que los 72.593.408 valores son exactamente iguales tras la conversión; los pesos de Whisper ya son números de media precisión almacenados como 32 bits en el repositorio original. No se aplicaron RLHF, DPO ni cambios en datos de entrenamiento.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con salida de texto y marcas de tiempo.
- Transcripción de audio de hasta 30 segundos por ventana (comportamiento estándar de Whisper base), con segmentación para audios más largos.
- Tarea de traducción a inglés en la arquitectura Whisper (la variante `.en` está optimizada para inglés).
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agente: es un modelo puramente de transcripción.
- No tiene visión ni audio generativo; solo entrada de audio y salida de texto.
- Multilingüismo: limitado a inglés.

## Casos de uso

- Transcripción local en aplicaciones de escritorio: Panoram lo usa para dictado y notas de voz ejecutándose en el equipo del usuario, sin enviar audio a servidores.
- Subtitulado de vídeos cortos en inglés: el modelo genera texto con marcas de tiempo que se pueden exportar a SRT.
- Búsqueda de contenido en grabaciones: transcripción previa de reuniones o podcasts en inglés para indexar y buscar por texto.
- Accesibilidad en herramientas internas: conversión de audio a texto en aplicaciones de asistencia para personas con discapacidad auditiva.
- Pipelines de análisis de llamadas: transcripción de grabaciones de atención al cliente en inglés para extracción posterior de métricas.
- Prototipado y pruebas de ASR: al ser un reemplazo directo de `openai/whisper-base.en` con la mitad de tamaño, sirve para validar pipelines en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la evaluación del modelo original `openai/whisper-base.en` para métricas de precisión.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,15 GB para los pesos en FP16, más overhead de activaciones y buffers; cabe holgadamente en cualquier GPU con 1 GB o más.
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100; no requiere aceleradores de gama alta.
- Cabe en GPU de consumo y también en CPU: es uno de los modelos ASR más ligeros de la familia Whisper.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), `openai-whisper`, `faster-whisper`, `whisper.cpp`, `vLLM` no aplica (no es un modelo de lenguaje generativo), `Ollama` no aplica directamente.
- Latencia y throughput: no disponible en la informacion proporcionada; al ser FP16 y de tamaño base, la inferencia en CPU es viable y en GPU es muy rápida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `projord/whisper-base.en-f16` | 72,6 M | 30 s por ventana | Ingles | Apache 2.0 | Hugging Face |
| `openai/whisper-base.en` | 72,6 M | 30 s por ventana | Ingles | Apache 2.0 | Hugging Face |
| `openai/whisper-small.en` | 244 M | 30 s por ventana | Ingles | Apache 2.0 | Hugging Face |
| `openai/whisper-tiny.en` | 39 M | 30 s por ventana | Ingles | Apache 2.0 | Hugging Face |

La diferencia frente a `openai/whisper-base.en` es únicamente el formato de pesos (FP16 frente a FP32) y el tamaño en disco. Frente a `whisper-small.en`, esta versión es más rápida y ligera pero con menor precisión; frente a `whisper-tiny.en`, es más precisa a cambio de mayor coste computacional.

## Limitaciones y advertencias

- Solo reconoce inglés; el audio en otros idiomas no está soportado correctamente.
- Riesgo de alucinación en segmentos con ruido, silencios largos o audio de baja calidad, comportamiento heredado del modelo original.
- Sesgos de género, acento y dominio presentes en los datos de entrenamiento de Whisper; pueden afectar a la precisión en determinados hablantes.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución a OpenAI.
- La model card no documenta métricas propias; cualquier evaluación de precisión debe remitirse al modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso ni de mantenimiento.
- No se garantiza compatibilidad futura con versiones de `transformers` más allá de la configuración copiada del original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/projord/whisper-base.en-f16
- Modelo base original: https://huggingface.co/openai/whisper-base.en
- Aplicación Panoram: https://projord.com/panoram
- Paper de Whisper (Radford et al., 2022): no disponible como URL en la informacion proporcionada
