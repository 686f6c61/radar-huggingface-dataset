# tobiasos/whisper-large-v3-swiss-german-gguf

## Resumen

Voxli Swiss German (GGUF) es una conversión al formato GGUF del modelo de reconocimiento automático del habla `gcoli/whisper-large-v3-swiss-german-mit`, un fine-tune de Whisper large-v3 de OpenAI especializado en dialecto suizo alemán. Lo publica el usuario tobiasos para su uso con transcribe.cpp, el motor de inferencia empleado por la aplicación de dictado Voxli. El modelo resuelve un problema concreto: transcribir audio hablado en suizo alemán (código de idioma `gsw`) y devolver texto en alemán estándar, algo que el Whisper original no cubre con precisión por la gran variabilidad dialectal del suizo alemán.

La relevancia de esta ficha es doble. Por un lado, demuestra el patrón habitual de distribución de modelos ASR en el ecosistema open source: un fine-tune sobre un modelo base grande (Whisper large-v3, 1.543 millones de parámetros) se convierte a GGUF para su despliegue en aplicaciones de escritorio sin depender de PyTorch. Por otro, el modelo está pensado para dictado en tiempo real en una app de consumo, lo que condiciona las decisiones de cuantización (Q8_0 y Q5_K_M) y el runtime (transcribe.cpp).

El repositorio es muy reciente (creado en diciembre de 2026), no tiene descargas ni likes, y su tamaño total es de 2,8 GB, coherente con dos ficheros GGUF de un modelo de 1.500 millones de parámetros. La licencia es MIT tanto para el fine-tune como para la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.516.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | Q8_0 (por defecto), Q5_K_M |
| Idiomas soportados | aleman (`de`), suizo aleman (`gsw`) |
| Licencia | MIT |
| Formato de pesos | GGUF (dos ficheros) |
| Libreria / runtime | transcribe.cpp |
| Modelo base | gcoli/whisper-large-v3-swiss-german-mit |
| Tamano del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3: un transformer encoder-decoder con atención multitarea entrenado originalmente por OpenAI para transcripción y traducción de voz. El modelo base de OpenAI se entrenó con aproximadamente 680.000 horas de audio débilmente supervisado y 5 millones de horas de datos pseudoetiquetados, con una ventana de entrada de 30 segundos por segmento y 128 canales mel. El fine-tune de gcoli adapta ese modelo al suizo alemán, un caso especialmente difícil porque el dialecto no tiene ortografía estandarizada y varía mucho entre cantones.

Sobre el proceso exacto de fine-tune (número de horas de audio suizo, composición del dataset, si hubo LoRA o ajuste completo, hiperparámetros) no hay información disponible en la model card. La conversión a GGUF se realizó con las herramientas `convert-whisper.py` y `transcribe-quantize` de transcribe.cpp, que generan los ficheros Q8_0 y Q5_K_M. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de la cuantización para reducir el peso en disco y memoria.

## Capacidades

- Reconocimiento automático del habla (ASR) en suizo alemán con salida en alemán estándar.
- Transcripción de audio en alemán estándar (el tag `de` está presente en la model card).
- Procesamiento de segmentos de audio de hasta 30 segundos por pasada, como es habitual en Whisper.
- Salida de texto sin marcas de tiempo garantizadas; no se documenta soporte de timestamps en la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de traducción a otros idiomas distintos del par suizo alemán → alemán estándar.
- No se documenta modo thinking ni capacidades de visión o audio más allá de la transcripción.

## Casos de uso

- Dictado en aplicaciones de escritorio: es el caso de uso principal, ya que el modelo se distribuye para la app Voxli. Un usuario habla en suizo alemán y la app inserta texto en alemán estándar en cualquier campo de texto, gracias al runtime ligero transcribe.cpp y a los ficheros GGUF de 2,8 GB.
- Transcripción de reuniones y notas de voz en entornos laborales suizos: el modelo permite convertir grabaciones de empleados que hablan dialecto en actas en alemán estándar, sin necesidad de un paso manual de traducción.
- Subtitulado de contenido audiovisual regional: para vídeos o pódcasts en suizo alemán, el modelo genera transcripciones en alemán estándar que después pueden revisarse y sincronizarse.
- Accesibilidad y voz a texto en entornos sanitarios o administrativos: profesionales que dictan informes en dialecto obtienen texto estándar listo para el sistema de gestión documental.
- Investigación lingüística y dialectología: permite generar corpus transcritos de habla suizo-alemana de forma automática para estudios de variación dialectal, con la salvedad de que la salida está normalizada al alemán estándar.
- Integración en pipelines de transcripción por lotes: al ser GGUF y funcionar con transcribe.cpp, puede ejecutarse en CPU o GPU modesta dentro de un servicio de procesamiento de audio sin depender de PyTorch ni de CUDA de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q8_0, aproximadamente 1,6-1,8 GB de pesos más overhead de activaciones y buffers de audio; con Q5_K_M, en torno a 1,1-1,3 GB. Cifras estimadas a partir del número de parámetros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q8_0 (GTX 1650, RTX 3050, RTX 4060). Para mayor throughput, RTX 4090, A100 o H100, aunque el modelo es lo bastante pequeño como para no necesitarlas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: transcribe.cpp es el runtime oficial del repositorio. No se documenta compatibilidad con llama.cpp, Ollama, vLLM o TGI en la model card; al ser un modelo Whisper convertido a GGUF, la compatibilidad con otros runtimes GGUF no está garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| tobiasos/whisper-large-v3-swiss-german-gguf | 1.543 M | 30 s por segmento | de, gsw | MIT | GGUF |
| gcoli/whisper-large-v3-swiss-german-mit (modelo base) | 1.543 M | 30 s por segmento | de, gsw | MIT | safetensors (presumiblemente) |
| openai/whisper-large-v3 | 1.543 M | 30 s por segmento | multilingüe (99 idiomas) | MIT | safetensors, GGUF en terceros |
| openai/whisper-large-v3-turbo | 809 M | 30 s por segmento | multilingüe | MIT | safetensors, GGUF en terceros |

La comparación más directa es con el modelo base de gcoli (mismo fine-tune, sin cuantizar) y con Whisper large-v3 original, que cubre muchos más idiomas pero no está especializado en suizo alemán. Whisper large-v3-turbo es una alternativa más ligera (809 M) pero sin fine-tune específico para `gsw`. No hay datos de benchmarks que permitan comparar calidad de transcripción entre ellos.

## Limitaciones y advertencias

- El modelo solo cubre dos idiomas (`de` y `gsw`); no es un modelo multilingüe general.
- El suizo alemán no tiene ortografía estandarizada, por lo que la salida en alemán estándar puede no reflejar exactamente lo dicho y requiere revisión en contextos sensibles.
- Riesgo de alucinación en pasajes de audio con ruido, música o silencios largos, comportamiento conocido de la familia Whisper.
- La ventana de audio es de 30 segundos por segmento; audios más largos deben trocearse, lo que puede introducir errores en las fronteras.
- No hay información sobre el dataset de fine-tune ni sobre sesgos dialectales (por ejemplo, si el modelo funciona mejor con dialectos de Zúrich que con los de Berna o Basilea).
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base de OpenAI y del fine-tune de gcoli, ambas MIT según la model card.
- El repositorio no tiene descargas ni validación comunitaria; la calidad de la cuantización Q5_K_M frente a Q8_0 no está documentada.
- La compatibilidad con runtimes distintos de transcribe.cpp no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tobiasos/whisper-large-v3-swiss-german-gguf
- Modelo base (fine-tune de gcoli): https://huggingface.co/gcoli/whisper-large-v3-swiss-german-mit
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Whisper large-v3 de OpenAI (modelo original): https://huggingface.co/openai/whisper-large-v3
