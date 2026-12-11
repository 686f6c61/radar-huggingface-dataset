# pantafive/gigaam-v4-ctc-mlx

## Resumen

GigaAM v4 CTC MLX es una conversión de los pesos del modelo de reconocimiento automático del habla (ASR) GigaAM-v4, desarrollado originalmente por el equipo de Salute Developers (ai-sage), al formato MLX para su ejecución nativa en Apple Silicon. Esta versión concreta la publica el usuario pantafive y está pensada para consumirse a través de la librería gigaam-swift, que gestiona la descarga, verificación de integridad (SHA-256) y carga de los tensores en el framework MLX de Apple.

El modelo resuelve transcripción de voz a texto en ruso e inglés, con decodificadores CTC que ofrecen salida en texto formateado y texto en bruto, además de soporte de transcripción en streaming. Incluye también el detector de actividad de voz (VAD) de GigaAM empaquetado en el subdirectorio `vad/`. Con 235,95 millones de parámetros y un repositorio de 0,5 GB, es un modelo compacto orientado a inferencia local en equipos Mac con chip de la serie M.

Su relevancia radica en que permite ejecutar un ASR bilingüe ruso-inglés de forma totalmente local en hardware de consumo Apple, sin depender de servicios en la nube, manteniendo la licencia MIT del modelo original. No obstante, se trata de una conversión de pesos, no de un modelo entrenado desde cero: las capacidades y limitaciones son las del GigaAM-v4 original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GigaAM-v4; decodificador CTC) |
| Parámetros totales | 235.950.824 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los tensores conservan el dtype del checkpoint original) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base GigaAM-v4 más allá de que emplea decodificadores CTC para la transcripción. El modelo original procede del repositorio de Salute Developers (GigaAM), y esta conversión se genera a partir del checkpoint `v4_ctc.ckpt`. No se especifican en la documentación proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o ajuste por preferencias.

La innovación técnica de esta publicación no reside en el entrenamiento, sino en la conversión: cada tensor mantiene el dtype del checkpoint original y se verifica bit a bit contra él, garantizando equivalencia numérica con el modelo de referencia. El conversor empleado es `gigaam-convert` de gigaam-swift en el commit 667746a, y el código de referencia corresponde a GigaAM en el commit 323ca69. El paquete incluye además el detector de actividad de voz (VAD) original de GigaAM.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso e inglés.
- Decodificación CTC con salida en texto formateado y texto en bruto.
- Transcripción en streaming, adecuada para audio en tiempo real.
- Detección de actividad de voz (VAD) incluida en el subdirectorio `vad/`.
- Ejecución local en Apple Silicon mediante el framework MLX.
- Verificación de integridad de los pesos (tamaño y SHA-256 por archivo) al cargar a través de gigaam-swift.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local de reuniones en Mac: cargando los pesos con gigaam-swift, se puede transcribir audio de reuniones en ruso o inglés sin enviar datos a la nube, aprovechando el VAD incluido para segmentar intervenciones.
- Subtitulado de vídeo en streaming: el soporte de transcripción en streaming permite generar subtítulos conforme se reproduce el audio, útil en herramientas de accesibilidad o edición de vídeo.
- Dictado por voz en aplicaciones de escritorio para macOS: el modelo, con 235,95 millones de parámetros y 0,5 GB de repositorio, cabe holgadamente en memoria unificada de un Mac y permite dictado con baja latencia.
- Procesamiento por lotes de archivos de audio: la salida CTC en texto formateado y en bruto facilita generar transcripciones limpias o preservar la salida literal del modelo según el pipeline posterior.
- Investigación en ASR bilingüe ruso-inglés: al ser una conversión fiel bit a bit del checkpoint original, sirve para reproducir resultados de GigaAM-v4 en entornos Apple sin GPU dedicada.
- Prototipado de asistentes de voz: combinando el VAD con la transcripción en streaming se puede construir un pipeline de detección de habla y transcripción incremental en aplicaciones nativas de macOS.
- Preprocesado de datos para entrenamiento de modelos de lenguaje: transcripción masiva de corpus de audio en ruso o inglés en equipos locales antes de su uso en pipelines de NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al tratarse de un modelo de 235,95 millones de parámetros con pesos en safetensors y un repositorio de 0,5 GB, la inferencia requiere del orden de 1 GB de memoria o menos, aunque no se proporciona una cifra oficial.
- Hardware objetivo: Apple Silicon (serie M1, M2, M3, M4 y posteriores), ya que los pesos están en formato MLX.
- No está pensado para GPU NVIDIA ni para ejecución en CPU x86 a través de este repositorio.
- Despliegue: mediante la librería gigaam-swift, que descarga la revisión fijada y verifica el tamaño y SHA-256 de cada archivo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pantafive/gigaam-v4-ctc-mlx | 235.950.824 | ru, en | safetensors MLX | MIT | Hugging Face, vía gigaam-swift |
| ai-sage/GigaAM-v4 (original) | no disponible | ru, en | checkpoint original | MIT | Repositorio GigaAM de Salute Developers |
| Whisper (variantes de tamaños pequeños/medianos) | no disponible en la información | multilingüe | múltiples formatos | no disponible en la información | no disponible en la información |

La comparación con alternativas como Whisper no puede completarse con datos verificados en la información proporcionada; se indica "no disponible" para los campos que no constan.

## Limitaciones y advertencias

- Solo cubre ruso e inglés; no se documenta soporte de otros idiomas.
- Al ser una conversión de pesos, hereda cualquier sesgo o limitación del GigaAM-v4 original, que no se detalla en la información disponible.
- Riesgo de alucinación en la transcripción: los modelos CTC pueden producir salidas incorrectas en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento; no se aportan tasas de error.
- Requiere Apple Silicon y la librería gigaam-swift; no es portable directamente a otros frameworks sin reconversión.
- La licencia MIT permite uso comercial, pero conviene revisar la licencia del modelo base ai-sage/GigaAM-v4 para confirmar condiciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria independiente.
- No se especifican la longitud máxima de audio procesable ni el contexto temporal soportado.
- El autor de la conversión es un usuario individual (pantafive), no el equipo original de GigaAM; la responsabilidad del mantenimiento recae en ese repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pantafive/gigaam-v4-ctc-mlx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Librería gigaam-swift: https://github.com/pantafive/gigaam-swift
- Conversor (commit): https://github.com/pantafive/gigaam-swift/tree/667746ae7020385d3a0591089fe2ea8bc5a8962f
- Repositorio GigaAM original: https://github.com/salute-developers/GigaAM
- Código de referencia (commit): https://github.com/salute-developers/GigaAM/tree/323ca6982c2238f9a7dd728e769dce09e1bcb908
