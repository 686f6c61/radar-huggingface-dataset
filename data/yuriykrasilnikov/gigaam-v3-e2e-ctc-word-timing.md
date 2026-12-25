# YuriyKrasilnikov/GigaAM-v3-E2E-CTC-Word-Timing

## Resumen

GigaAM v3 E2E CTC Word Timing es un checkpoint de investigación derivado del modelo de reconocimiento automático del habla (ASR) GigaAM v3 del proyecto ai-sage, centrado en la obtención de marcas temporales por palabra (word timing) en ruso. Lo publica YuriyKrasilnikov en Hugging Face como una versión con pesos ajustados a partir de una instantánea concreta del código fuente original, con el objetivo de que desarrolladores e investigadores puedan comparar transcripciones en ruso y los intervalos por palabra producidos por un decodificador CTC.

El modelo emplea una arquitectura Conformer con 16 bloques, 64 bandas mel de entrada y una cabeza CTC de 257 clases (incluyendo el blank en el índice 256), con 220.889.985 parámetros en FP32 y un tamaño de repositorio de 1,3 GB. Está pensado para grabaciones cortas de hasta 400.000 muestras decodificadas (25 segundos a 16 kHz); para audio más largo se ofrece una ruta de transcripción de formato largo que requiere dependencias externas de detección de actividad de voz y acceso al modelo de segmentación.

Su relevancia actual es acotada pero técnica: el autor advierte explícitamente de que no se ha demostrado una mejora general en los límites audibles de palabra y de que la tasa de error de palabra (WER) aumentó en ambos conjuntos de evaluación respecto al original. Por tanto, debe tratarse como una referencia reproducible para experimentar con el alineado temporal, no como un sustituto validado del checkpoint upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (16 bloques, 257 clases en cabeza CTC, 64 bandas mel) |
| Parametros totales | 220.889.985 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; límite de entrada de 400.000 muestras decodificadas (25 s a 16 kHz) en la ruta corta |
| Tipos de cuantizacion | FP32 en el checkpoint publicado; no se documentan otras cuantizaciones (no disponible) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32), con archivos auxiliares config.json, modeling_gigaam.py y tokenizer.model |

## Arquitectura y entrenamiento

El modelo es un Conformer de 16 bloques con entrada de 64 bandas mel y una cabeza CTC de 257 clases, donde el índice 256 corresponde al token blank. La inferencia se realiza con código propio del repositorio (`modeling_gigaam.py`) que requiere `trust_remote_code=True` y el extra `custom_code` de Transformers. Para obtener las marcas temporales se usa un decodificador greedy CTC externo (`CTCGreedyDecoding` del repositorio GigaAM en una revisión concreta) junto con utilidades `compute_frame_shift` y `frames_to_words`; el método `model.transcribe()` devuelve únicamente texto y no acepta el argumento `word_timestamps`.

Los pesos provienen de una instantánea histórica del repositorio original (`ai-sage/GigaAM-v3`, commit `cec030b4c4f35d928e4a9044a3bdb29ebd499fac`) y se ajustaron con dos pasos de actualización guiados por gradiente sobre ejemplos, además de un ajuste repetido de filas de salida CTC a trayectorias de tokens objetivo bajo una restricción de margen. Respecto al original, en la misma precisión, se modifican 1.767.669 valores en las proyecciones de clave (*key projections*) de atención de los bloques 14 a 16 (contados desde uno) y 13.842 valores en 18 filas de salida CTC, incluidas las bias. La arquitectura, el código del modelo, la configuración y el tokenizador no cambian. No se documenta el conjunto de entrenamiento completo, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en ruso con transcripción de texto y normalización con puntuación en la ruta corta.
- Obtención de intervalos por palabra (texto, inicio y fin en segundos desde el comienzo del archivo) mediante decodificador CTC greedy externo.
- Procesamiento de audio mono a 16 kHz cuyos canales, si importan, deben separarse previamente en archivos distintos con FFmpeg.
- Transcripción de formato largo con `transcribe_longform()` (segmentos de varias palabras), sujeta a dependencias separadas de detección de actividad de voz y al modelo de segmentación.
- Verificación de integridad de la descarga mediante sumas SHA-256 para los cuatro archivos de inferencia.
- Solo idioma ruso; no se documentan capacidades multilingües, de tool calling, de agentes ni de visión o audio como modalidad de entrada distinta del propio audio ASR.

## Casos de uso

- Alineado forzado de subtítulos en ruso: dado un archivo WAV corto (≤25 s), obtener intervalos por palabra para generar subtítulos con marcas temporales y comprobar visualmente los límites antes de exportar.
- Verificación de revisiones en investigación: comparar mediante `transcribe()` y el decodificador CTC la coincidencia entre el texto devuelto y la suma de palabras con tiempos (el ejemplo del autor lanza `ValueError` si no coinciden).
- Construcción de conjuntos de datos de word timing: procesar recortes de audio en lote con el mismo decodificador y añadir el desplazamiento del fragmento para recuperar tiempos absolutos en la grabación completa.
- Auditoría de calidad de cortes: revisar si los límites temporales caen en silencio añadido y evaluar los intervalos contra anotaciones independientes de habla audible.
- Prototipado de bases de datos de habla indexadas temporalmente: almacenar palabra, inicio y fin en segundos para localizar fragmentos en un archivo de audio ruso.
- Generación de transcripciones con puntuación y normalización: usar la ruta corta para obtener una cadena de texto limpia antes de alimentar un pipeline de análisis de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica, sin cifras concretas, que la tasa de error de palabra (WER) aumentó en ambos conjuntos de evaluación respecto al original y que no se ha establecido una mejora general en los límites audibles de palabra.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint FP32 ocupa un repositorio de 1,3 GB (pesos de 220.889.985 parámetros), por lo que la inferencia requiere al menos el espacio de pesos más estados intermedios.
- GPU recomendadas: no disponible; los ejemplos oficiales usan CUDA (entorno verificado con PyTorch 2.15.0+cu132 y torchaudio 2.11.1+cu132), sin modelo de GPU concreto.
- Encaje en GPU de consumo: no disponible; el autor no indica GPUs de consumo concretas.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y safetensors (ruta de ejemplo del autor), más el repositorio GigaAM en la revisión con decodificador de word timing para los intervalos. No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuriyKrasilnikov/GigaAM-v3-E2E-CTC-Word-Timing | 220.889.985 | Entrada corta ≤25 s (400.000 muestras) | ruso | MIT | Hugging Face (55 descargas, 0 likes) |
| GigaAM v3 E2E CTC original (`ai-sage/GigaAM-v3`) | no disponible | no disponible | ruso | no disponible | Hugging Face, rama por defecto distinta y snapshot concreto enlazado |
| Otros modelos ASR en ruso de la misma categoría | no disponible | no disponible | ruso | no disponible | no disponible |

El checkpoint derivado no modifica arquitectura, configuración ni tokenizador respecto al original; las diferencias relevantes son el ajuste de pesos en los bloques 14–16 y en 18 filas de la cabeza CTC, el empaquetado en safetensors y la documentación del flujo de word timing con verificación SHA-256.

## Limitaciones y advertencias

- Es un checkpoint de investigación con pesos ajustados: el autor declara que no se ha establecido una mejora general en los límites audibles de palabra y que el WER aumentó en ambos conjuntos de evaluación.
- Los límites de palabra pueden caer en silencio añadido, y la falta de palabras o de puntuación puede acortar un intervalo.
- La ruta corta rechaza entradas de más de 400.000 muestras decodificadas (25 s a 16 kHz) lanzando `ValueError`; la ruta de formato largo requiere dependencias adicionales y acceso al modelo de segmentación.
- Solo soporta ruso; no se documentan otros idiomas.
- El modelo utiliza código personalizado (`trust_remote_code=True`) y la configuración sin cambios contiene identificadores de recursos upstream; el autor recomienda revisar el código descargado antes de permitir su ejecución y detenerse si alguna suma SHA-256 difiere.
- La interfaz de word timing depende de una revisión concreta del repositorio GigaAM (declara versión 0.2.0); otras builds pueden exponer interfaces distintas.
- Los ejemplos se validaron en un entorno Linux concreto (Python 3.14.4, PyTorch 2.15.0+cu132, Transformers 4.57.1, entre otros) y con `pyannote.core==6.1.0` para el espaço de nombres durante la importación; no se garantiza compatibilidad con otras versiones.
- Licencia MIT, sin restricciones adicionales documentadas para uso comercial, aunque la calidad del checkpoint no está validada en producción.

## Enlaces

- Hugging Face: https://huggingface.co/YuriyKrasilnikov/GigaAM-v3-E2E-CTC-Word-Timing
- Organización y repositorio upstream en Hugging Face: https://huggingface.co/ai-sage/GigaAM-v3
- Snapshot original de los pesos: https://huggingface.co/ai-sage/GigaAM-v3/tree/cec030b4c4f35d928e4a9044a3bdb29ebd499fac
- Repositorio GigaAM con decodificador de word timing (revisión concreta): https://github.com/salute-developers/GigaAM/tree/7447938d791c4f3e643386ee22c33777004293a5
