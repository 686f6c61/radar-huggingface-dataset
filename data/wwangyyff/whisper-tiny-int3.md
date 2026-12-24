# wwangyyff/whisper-tiny-int3

## Resumen

Whisper Tiny INT3 es una cuantización post-entrenamiento en 3 bits del modelo de reconocimiento automático del habla Whisper Tiny de OpenAI, desarrollada por el proyecto Extreme Quantize Anything y publicada por el usuario wwangyyff. El objetivo es reducir drásticamente el espacio de almacenamiento de los pesos: de 75,572 MB en el checkpoint original a 18,548 MB (variante G16) o 16,200 MB (variante G64), con un incremento moderado de la tasa de error de palabras (WER).

Se distribuyen dos variantes empaquetadas como archivos NPZ: G16, con 16 pesos por grupo de cuantización, prioriza la precisión (WER de 8,315 % en test-clean); G64, con 64 pesos por grupo, prioriza el tamaño (8,954 % en test-clean). Ambas emplean el flujo completo de calibración del proyecto sobre 512 enunciados no etiquetados de LibriSpeech dev-clean y comparten los mismos procedimientos de corrección de errores residuales y ajuste de la última capa de normalización del decodificador.

Es relevante para desarrolladores que necesiten desplegar transcripción de voz en entornos con restricciones severas de almacenamiento o memoria, como dispositivos empotrados o aplicaciones distribuidas por descarga, aceptando una pérdida de precisión controlada. El modelo no es directamente compatible con `from_pretrained` de Transformers: requiere el cargador incluido en el repositorio, que expande los pesos a punto flotante antes de la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny) |
| Parametros totales | 39 millones (modelo base Whisper Tiny; no disponible el detalle de la versión cuantizada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (estándar de Whisper Tiny) |
| Tipos de cuantizacion | INT3 con grupos de 16 o 64 pesos; INT8 en convoluciones y posicionales; sesgos y normalización en punto flotante |
| Idiomas soportados | Multilingüe según el modelo base; validado únicamente en inglés en la model card |
| Licencia | MIT (conserva la licencia del Whisper original de OpenAI) |
| Formato de pesos | NPZ personalizado (paquetes `whisper-tiny-int3-g16.npz` y `whisper-tiny-int3-g64.npz`) |

## Arquitectura y entrenamiento

El modelo base es Whisper Tiny de OpenAI: un transformer encoder-decoder con 39 millones de parámetros aproximadamente, entrenado para reconocimiento automático del habla sobre audio a 16 kHz en ventanas de 30 segundos. Esta versión aplica cuantización post-entrenamiento a las capas lineales del encoder y del decodificador, a la atención cruzada y al vocabulario ligado, todo a INT3 con dos granularidades de grupo (16 y 64 pesos). Las convoluciones y los embeddings posicionales se mantienen en INT8, y los sesgos y operaciones de normalización permanecen en punto flotante.

El proceso de calibración emplea 512 enunciados no etiquetados de LibriSpeech dev-clean, utilizando prefijos generados por el modelo profesor (original). Tras la cuantización se aplican correcciones de errores residuales, se conserva la media del vocabulario y se ajusta la última capa LayerNorm del decodificador frente a diferencias de logits candidatos. El cargador incluido, basado en el paquete OpenAI Whisper, expande los pesos empaquetados a punto flotante en tiempo de carga; no se ha verificado aceleración en la inferencia con pesos de baja precisión.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en inglés con calidad medida; el modelo base de Whisper Tiny es multilingüe.
- Decodificación voraz sin marcas de tiempo según la configuración evaluada.
- Procesamiento de audio a 16 kHz en ventanas de 30 segundos.
- Compatibilidad con dos variantes de compresión (G16 y G64) seleccionables según el equilibrio entre precisión y tamaño.
- No se documentan soporte de tool calling, agentes, razonamiento multi-paso, visión ni otras modalidades.
- Acceso programático mediante `packasr.load_pack`, además de la CLI `transcribe_one.py`.

## Casos de uso

- Transcripción local en dispositivos con almacenamiento limitado: con 16-18 MB de pesos, el modelo cabe en sistemas empotrados o aplicaciones móviles donde el checkpoint original de aproximadamente 75 MB resulta inviable.
- Aplicaciones con distribución por descarga: clientes que descargan el modelo al instalar la aplicación se benefician de una reducción de entre 4 y 4,6 veces en el tamaño descargado.
- Procesamiento por lotes de archivos de voz en servidores CPU: la variante G16 mantiene un WER de 8,315 % en LibriSpeech test-clean, aceptable para transcripción de audio limpio sin necesidad de GPU.
- Prototipado rápido de pipelines ASR: los scripts incluidos (`transcribe_one.py`) permiten evaluar transcripciones sobre archivos WAV o FLAC de 16 kHz con Python 3.12 sin infraestructura adicional.
- Indexación de audio en aplicaciones de segundo plano: el bajo uso de memoria de los pesos empaquetados facilita integrar transcripción en servicios auxiliares donde no hay aceleración dedicada.
- Caché de modelos por múltiples usuarios: la reducción de almacenamiento permite mantener varias copias o versiones del modelo en el mismo nodo sin sobrecoste significativo.

## Benchmarks y rendimiento

Resultados de WER (%) en LibriSpeech (conjuntos completos test-clean, 2.620 enunciados, y test-other, 2.939 enunciados; decodificación voraz en inglés sin marcas de tiempo):

| Modelo | Tamano (MB) | test-clean WER (%) | test-other WER (%) |
|---|---:|---:|---:|
| Original (referencia) | 75,572 | 7,496 | 16,491 |
| `whisper-tiny-int3-g16.npz` | 18,548 | 8,315 | 18,547 |
| `whisper-tiny-int3-g64.npz` | 16,200 | 8,954 | 21,047 |

La degradación respecto al original es de 0,819 y 2,056 puntos de WER para G16, y de 1,458 y 4,556 puntos para G64 en test-clean y test-other respectivamente. No se han publicado resultados de benchmarks en otros conjuntos, idiomas o condiciones en la información disponible.

## Requisitos de hardware

- RAM/VRAM para inferencia: al cargar, los pesos se expanden a punto flotante, por lo que la huella en memoria se aproxima a la del Whisper Tiny original (decenas de megabytes); no se proporcionan cifras exactas medidas.
- GPU recomendadas: no disponible; el autor indica que CUDA es opcional y el ejemplo de inferencia se ejecuta en CPU.
- Caben en cualquier GPU de consumo e incluso en CPU; el tamaño empaquetado (16-18 MB) es inferior al checkpoint original (75,5 MB).
- Opciones de despliegue: cargador propio sobre el paquete OpenAI Whisper (`transcribe_one.py`, `packasr.load_pack`). No compatible con `from_pretrained` de Transformers; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor señala explícitamente que no se ha verificado aceleración en la inferencia de baja precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto (audio) | WER test-clean (%) | Licencia |
|---|---|---|---|---|---|
| Whisper Tiny original (OpenAI) | ~39 M | 75,572 MB | 30 s | 7,496 | MIT |
| Whisper Tiny INT3 G16 (este) | ~39 M | 18,548 MB | 30 s | 8,315 | MIT |
| Whisper Tiny INT3 G64 (este) | ~39 M | 16,200 MB | 30 s | 8,954 | MIT |
| Otras cuantizaciones de Whisper Tiny | No disponible | No disponible | 30 s | No disponible | No disponible |

No se han publicado en la información disponible resultados de otros esquemas de cuantización comparables (por ejemplo, INT8 o INT4) para establecer una comparativa adicional.

## Limitaciones y advertencias

- La evaluación se limita a inglés con audio limpio de LibriSpeech; el rendimiento en otros idiomas, audio ruidoso en vivo y grabaciones largas no está establecido.
- La cuantización eleva el WER en test-other hasta 18,547 % (G16) y 21,047 % (G64) frente al 16,491 % del original, con mayor degradación en audio difícil.
- Los pesos se expanden a punto flotante al cargarse; la reducción de tamaño solo describe el almacenamiento y no implica ganancias de velocidad de inferencia verificadas.
- No es compatible directamente con Transformers `from_pretrained`; requiere el cargador y los scripts del repositorio.
- Solo se admiten archivos de audio a 16 kHz en formato WAV o FLAC con los scripts de ejemplo; no se documenta soporte para otros formatos o frecuencias de muestreo.
- La licencia MIT del Whisper original se conserva en los pesos modificados; el código del cargador tiene su propio aviso MIT.
- El repositorio tiene tamaño declarado de 0,0 GB y cero descargas en el momento de la consulta; no hay evidencia de adopción o mantenimiento continuado.
- No se han validado marcas de tiempo ni otras funcionalidades del decodificador de Whisper más allá de la transcripción voraz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wwangyyff/whisper-tiny-int3
- Repositorio GitHub Extreme Quantize Anything: https://github.com/WWangyyff/Extreme-Quantize-Anything
- Modelo base OpenAI Whisper Tiny: https://huggingface.co/openai/whisper-tiny
- Repositorio OpenAI Whisper: https://github.com/openai/whisper
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Paper Qronos (arXiv:2505.11695): https://arxiv.org/abs/2505.11695
- Conjunto de datos LibriSpeech: https://www.openslr.org/12/
