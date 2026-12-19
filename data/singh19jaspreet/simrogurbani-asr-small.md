# singh19jaspreet/simrogurbani-asr-small

## Resumen

`simrogurbani-asr-small` es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario de Hugging Face `singh19jaspreet`. Consiste en un ajuste fino mediante LoRA de `openai/whisper-small` para transcribir recitación de Gurbani (Sri Guru Granth Sahib Ji) en escritura Gurmukhi, usando el código de idioma `pa` (punyabí) y la tarea `transcribe`. El modelo se creó para la aplicación Simro Gurbani, que empareja la transcripción con la línea recitada correspondiente (Ang, transliteración y significado en inglés).

El problema que resuelve es específico: el Whisper original tiene un rendimiento muy pobre sobre recitación de Gurbani en Gurmukhi. El ajuste se realizó sobre 61.713 clips del conjunto `Gurbani-AI-sevadaar/gurbani-sehajpath-v2` (CC BY 4.0), eliminando 1.467 clips de entrenamiento cuya línea también aparecía en validación. El resultado declarado es una reducción del CER del 39,0 % al 7,9 % y del WER del 89,6 % al 26,9 % respecto a la versión anterior del autor.

Es relevante porque demuestra que un ajuste LoRA ligero (unos 3,5 M de parámetros entrenables, el 1,4 % del modelo) sobre un modelo base pequeño de 244 M de parámetros puede llevar el reconocimiento de una variedad lingüística y de escritura muy concreta a niveles utilizables en producción, y además se distribuye cuantizado en formato GGML para `whisper.cpp`, lo que permite ejecutarlo en dispositivos modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), con adaptadores LoRA fusionados en el modelo base |
| Parametros totales | No disponible de forma verificada en la información proporcionada (modelo base: `openai/whisper-small`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper; la model card recomienda clips de hasta unos 15 segundos) |
| Tipos de cuantizacion | GGML q5_0 (175 MB) para `whisper.cpp`; pesos originales en safetensors |
| Idiomas soportados | `pa` (punyabí), salida restringida a escritura Gurmukhi |
| Licencia | CC BY 4.0 (modelo base: Apache 2.0) |
| Formato de pesos | safetensors y GGML (`ggml-simrogurbani-ai-q5_0.bin`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder para reconocimiento de voz. El ajuste se realizó con LoRA de rango 16 y alpha 32 aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj` y `out_proj` tanto del encoder como del decoder, lo que supone aproximadamente 3,5 M de parámetros entrenables (el 1,4 % del total). Los adaptadores se fusionaron de vuelta en el modelo base tras el entrenamiento.

Los datos de entrenamiento son 61.713 clips de 16 kHz mono procedentes de `Gurbani-AI-sevadaar/gurbani-sehajpath-v2`, más algunas grabaciones propias del autor. Se eliminaron 1.467 clips de entrenamiento cuya línea aparecía también en el conjunto de validación. El entrenamiento duró 2 épocas desde el modelo base sin ajustar, con tasa de aprendizaje 1e-4, calentamiento y decaimiento coseno, y acumulación de gradiente de 8. Se ejecutó en un Apple M3 Max con MPS. La evolución fue: época 1 con pérdida de entrenamiento 0,445, pérdida de validación 0,129, WER 32,9 % y CER 10,1 %; época 2 con pérdida de entrenamiento 0,225, pérdida de validación 0,105, WER 26,5 % y CER 8,5 % (evaluado sobre 150 clips).

## Capacidades

- Transcripción de voz a texto de recitación de Gurbani en escritura Gurmukhi (`language="pa"`, `task="transcribe"`).
- Reconocimiento optimizado para recitación de estilo Sehaj Path, con clips cortos de una línea (hasta unos 15 segundos como recomendación de la model card).
- Emparejamiento posterior de la transcripción con líneas de Sri Guru Granth Sahib Ji mediante coincidencia difusa; la model card reporta un 85,7 % de acierto de línea correcta en top 1 (cota inferior, ya que algunos clips contienen solo parte de una línea).
- Ejecución en `transformers` (pipeline `automatic-speech-recognition`) y en `whisper.cpp` mediante el archivo GGML cuantizado q5_0.
- Control de repeticiones mediante el límite de `max_new_tokens` (aproximadamente 30 tokens por segundo de audio).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio de entrada más allá de la transcripción ni traducción; la model card indica que la traducción proviene de una base de datos externa de Gurbani.

## Casos de uso

- Aplicación de seguimiento de recitación (Simro Gurbani): el modelo transcribe la recitación del usuario y el sistema empareja la transcripción con la línea correspondiente de Sri Guru Granth Sahib Ji para mostrar Ang, transliteración y significado. Es el caso para el que se diseñó y para el que se reporta un 85,7 % de acierto de línea correcta.
- Verificación de recitación en dispositivos móviles o equipos sin GPU: con la cuantización GGML q5_0 de 175 MB se puede ejecutar en `whisper.cpp` en hardware modesto, incluidos portátiles y dispositivos embebidos.
- Indexación y búsqueda de audio de recitación: transcribir grabaciones de Sehaj Path para construir un índice textual buscable por línea o por Ang.
- Accesibilidad para personas con dificultades de lectura de Gurmukhi: convertir recitación en texto para su lectura o para alimentar lectores de pantalla.
- Herramientas de estudio y aprendizaje: generar transcripciones de práctica del alumno y compararlas con la línea canónica para señalar errores de pronunciación o de signos vocálicos.
- Archivado y documentación de sesiones de recitación: producir transcripciones de referencia de grabaciones de baja duración (una línea por clip) para su revisión posterior.
- Integración en pipelines de procesamiento por lotes: usar el pipeline de `transformers` para transcribir colecciones de clips de 16 kHz mono con `language="pa"` y `task="transcribe"`.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 300 clips de validación reservados de `gurbani-sehajpath-v2`, sin líneas compartidas con el entrenamiento:

| Métrica | Versión anterior (1.563 clips de entrenamiento) | Esta versión |
|---|---|---|
| CER en Gurmukhi | 39,0 % | 7,9 % |
| WER en Gurmukhi | 89,6 % | 26,9 % |
| Línea correcta encontrada (top 1) | 17,3 % | 85,7 % |

Evolución durante el entrenamiento (150 clips de validación):

| Época | Pérdida de entrenamiento | Pérdida de validación | WER | CER |
|---|---|---|---|---|
| 1 | 0,445 | 0,129 | 32,9 % | 10,1 % |
| 2 | 0,225 | 0,105 | 26,5 % | 8,5 % |

No se han publicado resultados de benchmarks en la información disponible para comparaciones con otros modelos ASR (por ejemplo, Whisper original o modelos punyabíes generales).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada en la información proporcionada. El archivo cuantizado q5_0 ocupa 175 MB en disco; el repositorio completo ocupa 1,1 GB.
- GPU recomendadas: no disponibles en la información proporcionada. El autor entrenó en un Apple M3 Max con MPS; el ejemplo de uso de `transformers` selecciona `mps`, `cuda` o `cpu` según disponibilidad.
- Cabe en GPU de consumo: sí, al menos en su versión cuantizada GGML q5_0 de 175 MB, pensada para `whisper.cpp`; no se especifican modelos concretos de GPU.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`) y `whisper.cpp` (`whisper-cli -m ggml-simrogurbani-ai-q5_0.bin -l pa -nt -f audio.wav`). No se mencionan vLLM, Ollama ni TGI (no aplican a un modelo ASR de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `singh19jaspreet/simrogurbani-asr-small` | No disponible de forma verificada (base `whisper-small`) | Clips de hasta ~15 s recomendados | CER 7,9 %, WER 26,9 % en `gurbani-sehajpath-v2` (300 clips) | CC BY 4.0 | Hugging Face, safetensors y GGML q5_0 |
| `openai/whisper-small` (modelo base) | No disponible en la información proporcionada | Ventana de audio de Whisper | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Versión anterior del autor (1.563 clips) | No disponible | No disponible | CER 39,0 %, WER 89,6 %, línea correcta 17,3 % | No disponible | No disponible |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre recitación de estilo Sehaj Path; el kirtan con música, el ruido de fondo intenso y la recitación muy rápida tienen menor precisión.
- Los errores más frecuentes son en signos vocálicos pequeños (sihari, aunkar); el emparejamiento con la línea completa suele corregirlos, pero la transcripción literal puede contener fallos.
- La salida es únicamente en escritura Gurmukhi; no traduce. La traducción depende de una base de datos externa de Gurbani.
- Los clips largos pueden producir texto repetido; la model card recomienda limitar `max_new_tokens` a unos 30 por segundo de audio y usar clips de una línea (hasta ~15 segundos).
- La métrica de "línea correcta encontrada" es una cota inferior, ya que algunos clips contienen solo parte de una línea.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- Licencia CC BY 4.0: permite uso comercial con atribución; el modelo base `openai/whisper-small` es Apache 2.0. Debe mantenerse la atribución al conjunto de datos `Gurbani-AI-sevadaar/gurbani-sehajpath-v2` y al modelo base.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- El modelo tiene un alcance muy específico (un único idioma y un único dominio de recitación); no es adecuado como ASR general de punyabí ni para otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/singh19jaspreet/simrogurbani-asr-small
- Conjunto de datos: https://huggingface.co/datasets/Gurbani-AI-sevadaar/gurbani-sehajpath-v2
- Modelo base: https://huggingface.co/openai/whisper-small
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
