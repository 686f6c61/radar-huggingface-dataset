# TalTechNLP/whisper-large-v3-turbo-et-verbatim-2612

## Resumen

Whisper large-v3-turbo-et-verbatim-2612 es un ajuste fino del modelo Whisper large-v3-turbo de OpenAI, desarrollado por el grupo TalTechNLP de la Universidad Tecnológica de Tallin, especializado en transcripción literal (verbatim) de estonio con puntuación y mayúsculas. El modelo conserva el fraseo hablado, incluidas repeticiones y vacilaciones, y suele escribir los números con letras en lugar de dígitos. Con 808.878.080 parámetros, la arquitectura es la del transformer encoder-decoder de Whisper con mecanismo de atención estándar y ventana de audio de 30 segundos por segmento, la misma que el modelo base.

La relevancia de esta versión radica en su especialización: frente al ajuste anterior de la misma familia (versión 2604), reduce el WER de 6,5 a 6,0 en el conjunto de noticias y conversaciones de retransmisión y de 17,9 a 16,5 en un corpus interno de pódcasts con habla conversacional y términos en inglés. El repositorio incluye el modelo en formato Transformers, una exportación FP16 en CTranslate2 para faster-whisper y un checkpoint nativo de OpenAI Whisper, lo que facilita su despliegue tanto en pipelines de Python como en herramientas de línea de comandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de tipo Whisper (audio a texto) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana estándar de Whisper) |
| Tipos de cuantizacion | FP16 (exportación CTranslate2); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Estonio (et) |
| Licencia | no disponible |
| Formato de pesos | safetensors (Transformers), CTranslate2 FP16 (carpeta ct2), whisper.pt (checkpoint nativo) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo, un transformer encoder-decoder con atención de producto escalado escalada, codificador de audio y decodificador de texto con tokens de tarea e idioma. El ajuste fino actualizó el codificador y el decodificador completos durante cuatro épocas (15.204 pasos de optimizador) en una única GPU NVIDIA A100 de 80 GB con precisión mixta FP16. Se empleó el optimizador 8-bit AdamW con decaimiento de peso 0,1, tasa de aprendizaje de 5 × 10⁻⁵ precedida de 128 pasos de calentamiento y decaimiento lineal posterior, y un lote efectivo de 256 segmentos (64 × 4 pasos de acumulación).

El manifiesto de entrenamiento contenía 973.103 segmentos de hasta 30 segundos procedentes de 43.822 grabaciones, con aproximadamente 7.995 horas de audio incluyendo ventanas solapadas. Las fuentes fueron corpus de habla con transcripciones manuales, programas y noticias de la radiotelevisión pública estonia (ERR) y sesiones parlamentarias del Riigikogu. Una parte considerable del audio se transcribió con Gemini usando subtítulos, artículos o actas parlamentarias como contexto y después se alineó con el audio; estas etiquetas generadas pueden contener errores. Como regularización se aplicaron SpecAugment, Deep SpecAugment, suavizado de etiquetas de 0,1, profundidad estocástica de 0,1 y recorte de gradiente con norma máxima 1,0. En cada ejemplo, los objetivos con marcas de tiempo y los prompts de texto previo se activaron con probabilidad del 50 % cada uno.

## Capacidades

- Transcripción de voz a texto en estonio con puntuación y mayúsculas.
- Modo literal (verbatim): preserva repeticiones, vacilaciones y el fraseo hablado original.
- Escritura de números con letras en lugar de dígitos en la mayoría de los casos.
- Detección automática del idioma (con probabilidad, según el ejemplo de uso) y selección explícita mediante `language=et` y `task=transcribe`.
- Marcas de tiempo por segmento (timestamps) cuando se solicita la tarea correspondiente.
- Exportación lista para faster-whisper con soporte de filtro VAD externo (por ejemplo, `--vad_filter True` en whisper-ctranslate2).
- Compatibilidad con la API de transformers y con los endpoints de Hugging Face (endpoints_compatible).

## Casos de uso

- Subtitulado de noticias y programas de la radiotelevisión pública estonia: el modelo está ajustado sobre programas de ERR y logra un WER de 6,0 en el conjunto de noticias y conversaciones de retransmisión, por lo que es adecuado para generar subtítulos con marcas de tiempo de emisiones informativas.
- Transcripción de sesiones parlamentarias: el entrenamiento incluyó actas del Riigikogu, de modo que el modelo reconoce el registro formal y los nombres propios habituales en debates parlamentarios estonios.
- Archivo de pódcasts conversacionales: aunque el WER sube a 16,5 en pódcasts difíciles con habla coloquial y anglicismos, el modelo sigue siendo una opción para indexar y buscar contenido de audio largo mediante faster-whisper con VAD.
- Documentación clínica o administrativa con dictado literal: el modo verbatim conserva repeticiones y muletillas, útil cuando se necesita una transcripción fiel para revisión posterior en lugar de un texto limpio.
- Investigación lingüística sobre habla espontánea: al mantener vacilaciones y repeticiones y escribir los números con letras, sirve para estudios de disfluencias y de variación del estonio hablado.
- Pipeline de transcripción en producción con CTranslate2: la exportación FP16 en `ct2/` permite servir el modelo con faster-whisper en CPU o GPU, con control de hilos y filtro VAD para lotes de grabaciones.
- Evaluación académica de ASR en estonio: los conjuntos de referencia públicos y el script de benchmark de k6net6lke permiten reproducir la comparación entre versiones del modelo.

## Benchmarks y rendimiento

| Modelo | Noticias y conversaciones de retransmisión (WER) | Pódcasts (WER) |
|---|---:|---:|
| TalTechNLP/whisper-large-v3-turbo-et-verbatim-2604 | 6,5 | 17,9 |
| whisper-large-v3-turbo-et-verbatim-2612 (actual) | 6,0 | 16,5 |

Los valores de WER corresponden al benchmark público de k6net6lke (noticias y conversaciones) y a un conjunto interno de pódcasts difíciles con habla conversacional y términos en inglés. Los conjuntos de evaluación son pequeños y el rendimiento varía entre hablantes y condiciones de grabación. No se han publicado resultados en MMLU, HumanEval, GSM8K ni en otros benchmarks estándar de texto en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: alrededor de 2 GB para los pesos del modelo (808 millones de parámetros), más la memoria de activaciones y el procesamiento de audio, que en la práctica sitúan el consumo en torno a 3-4 GB en GPU.
- GPU recomendadas: A100 80 GB para entrenamiento; para inferencia bastan GPU de consumo como RTX 4090, RTX 3090 o RTX 4070, e incluso tarjetas con 6 GB o más de VRAM.
- Cabe en GPU de consumo: sí, con la exportación FP16 de CTranslate2 o con Transformers en FP32/FP16 según la memoria disponible.
- Opciones de despliegue: faster-whisper (carpeta `ct2/`), whisper-ctranslate2 (línea de comandos), Transformers con el modelo de la raíz del repositorio y el checkpoint nativo `native/whisper.pt` para el código original de OpenAI Whisper.
- Latencia y throughput estimados: no disponibles; dependen del hardware, del número de hilos (`--threads`) y del uso de filtro VAD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Rendimiento en estonio | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| TalTechNLP/whisper-large-v3-turbo-et-verbatim-2612 | 808.878.080 | 30 s por segmento | WER 6,0 / 16,5 (actual) | no disponible | Hugging Face (Transformers, CTranslate2, whisper.pt) |
| TalTechNLP/whisper-large-v3-turbo-et-verbatim-2604 | no disponible | 30 s por segmento | WER 6,5 / 17,9 | no disponible | Hugging Face |
| openai/whisper-large-v3-turbo (base) | 809 M aprox. | 30 s por segmento | no disponible en esta información | no disponible en esta información | Hugging Face y OpenAI |

La comparación directa disponible es con la versión 2604 de la misma familia, que el modelo actual supera en ambos conjuntos de evaluación. Frente a openai/whisper-large-v3-turbo, el ajuste específico para estonio literal debería mejorar en este idioma, pero no se han proporcionado cifras de WER del base en la información disponible.

## Limitaciones y advertencias

- Los conjuntos de evaluación son pequeños; el rendimiento cambia según el hablante y las condiciones de grabación, especialmente en audio conversacional.
- Parte de las etiquetas de entrenamiento se generaron con Gemini y pueden contener errores, lo que puede propagarse a las transcripciones.
- Riesgo de alucinación típico de Whisper en segmentos silenciosos, ruidosos o con habla solapada; se recomienda revisar nombres, números y pasajes con solapamiento contra la grabación.
- Protocolo de entrada restringido al estonio: el uso con otros idiomas no está soportado y la detección de idioma del modelo puede fallar en audio muy corto.
- La licencia no está indicada en la información del repositorio; es imprescindible verificarla antes de cualquier uso comercial o redistribución.
- El formato verbatim puede no adaptarse a flujos que esperan texto limpio sin repeticiones ni muletillas.
- La escritura de números con letras puede complicar el postprocesado y la extracción de entidades numéricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TalTechNLP/whisper-large-v3-turbo-et-verbatim-2612
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Versión anterior (2604): https://huggingface.co/TalTechNLP/whisper-large-v3-turbo-et-verbatim-2604
- Benchmark k6net6lke: https://github.com/alumae/k6net6lke-benchmark
- Herramienta whisper-ctranslate2: https://github.com/Softcatala/whisper-ctranslate2
- Documentación de faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Página del proyecto Whisper en OpenAI: https://github.com/openai/whisper
