# Soothsayer-CK/mel-band-roformer-vocals

## Resumen

MelBand RoFormer vocals es una conversión a GGUF en precisión de 16 bits del modelo de separación de fuentes vocales MelBand RoFormer, desarrollado originalmente por Kimberley Jensen (KimberleyJSN). El modelo resuelve la tarea de separación de voces a partir de grabaciones musicales, aislando la pista vocal del resto de instrumentos y ruido, dentro de un pipeline de audio-a-audio.

Esta réplica concreta, publicada por el usuario Soothsayer-CK, no aporta entrenamiento nuevo: se limita a convertir los pesos originales a formato GGUF para que el proyecto Soothsayer Saga pueda descargarlos desde este repositorio. El modelo cuenta con 228.202.788 parámetros y un tamaño de repositorio de aproximadamente 0,5 GB, con un único archivo de pesos de 0,46 GB.

Su relevancia radica en que facilita el despliegue del separador en entornos que ya consumen GGUF (por ejemplo, runtimes de inferencia locales), manteniendo la licencia MIT del modelo original y ofreciendo checksums SHA256 para verificar la integridad de los archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MelBand RoFormer (transformer con atención de bandas Mel; detalles completos en el modelo base) |
| Parametros totales | 228.202.788 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | GGUF en 16 bits (F16) |
| Idiomas soportados | no disponible (tarea de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo `mel-band-roformer-vocals-F16.gguf`, 0,46 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base KimberleyJSN/melbandroformer, un separador de fuentes basado en RoFormer con atención aplicada sobre bandas Mel (MelBand). La información proporcionada no detalla la configuración interna de capas, cabezas ni dimensiones del transformer, ni los datos de entrenamiento empleados por el autor original (número de tokens, composición del dataset, uso de RLHF o DPO). Tampoco se documenta ninguna innovación técnica adicional en esta réplica.

La única modificación documentada por el autor de esta copia es la conversión de los pesos a GGUF en precisión de 16 bits flotantes. No se indica si el proceso de conversión alteró la arquitectura, si se aplicó alguna optimización de atención o si se verificó la equivalencia numérica frente al modelo original más allá de la inclusión de un archivo `SHA256SUMS` con los checksums.

## Capacidades

- Separación de voces a partir de grabaciones musicales: aisla la pista vocal del acompañamiento instrumental y del ruido.
- Procesamiento de audio-a-audio, orientado a tareas de source separation.
- Salida en formato de audio procesado por el pipeline de inferencia correspondiente.
- Compatibilidad con runtimes que cargan pesos GGUF.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo, al tratarse de un modelo de audio.
- No se menciona soporte de modo thinking ni de etiquetas think.

## Casos de uso

- Karaoke y pistas de acompañamiento: el modelo permite extraer la voz principal de una canción para generar versiones instrumentales o pistas para cantar, separando la señal vocal del resto de la mezcla.
- Remezcla y producción musical: en un estudio o flujo de DAW, se usa para obtener stems vocales limpios que luego se procesan con efectos, compresión o reverb sin arrastrar el resto de instrumentos.
- Limpieza de grabaciones con música de fondo: permite recuperar la voz de entrevistas, podcasts o vídeos donde hay música de fondo, mejorando la inteligibilidad antes de transcripción o edición.
- Preprocesado para reconocimiento automático del habla (ASR): al aislar la voz antes de pasar el audio a un sistema ASR, se reduce la interferencia musical y se mejora la precisión en transcripciones de contenido audiovisual.
- Archivado y restauración de material musical: útil para separar capas en grabaciones antiguas o mezclas donde no se conservan los stems originales, facilitando su conservación y reedición.
- Investigación en procesamiento de audio: sirve como punto de partida para experimentos de separación de fuentes, evaluación de métricas (SDR, SIR, SAR) o comparación con otros separadores, al estar disponible en GGUF y con licencia MIT.
- Integración en aplicaciones de escritorio o locales: al distribuirse como GGUF de 0,46 GB, puede cargarse en herramientas de inferencia local sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 0,46 GB en F16; con overhead de activaciones y buffers de audio, se estima un consumo en torno a 1-2 GB de VRAM, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería poder cargar el modelo, incluidas GTX 1650, RTX 3050, RTX 4060 o superiores. GPU de datacenter como A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPU consumer con 4 GB o más de VRAM.
- Opciones de despliegue: runtimes compatibles con GGUF (por ejemplo, llama.cpp y derivados); no se documenta soporte específico para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soothsayer-CK/mel-band-roformer-vocals (esta ficha) | 228.202.788 | no disponible (audio) | Separacion vocal (audio-a-audio) | MIT | GGUF en Hugging Face |
| KimberleyJSN/melbandroformer (modelo base) | no disponible en la informacion | no disponible (audio) | Separacion vocal (audio-a-audio) | no disponible en la informacion | Pesos originales en Hugging Face |
| Otros separadores de fuentes (p. ej. familia Demucs o Spleeter) | no disponible en la informacion | no disponible (audio) | Separacion de fuentes musicales | no disponible en la informacion | no disponible en la informacion |

La comparación se limita al modelo base del que deriva esta réplica; no se dispone de datos suficientes para comparar métricas de rendimiento con alternativas.

## Limitaciones y advertencias

- Es una réplica no oficial: el autor de esta copia (Soothsayer-CK) declara explícitamente que el modelo es obra de Kimberley Jensen y que este no respalda la copia.
- Solo se ofrece una cuantización F16 en GGUF; no hay versiones de menor precisión (Q8, Q4, etc.) documentadas en este repositorio.
- No se documentan métricas de calidad (SDR, SIR, SAR) ni comparaciones frente al modelo original, por lo que no se puede verificar que la conversión a GGUF preserve el rendimiento.
- Al ser un modelo de audio, no ofrece capacidades de texto, razonamiento, código ni tool calling; no debe utilizarse para esas tareas.
- No se especifican sesgos conocidos ni riesgos de alucinación, aunque en separación de fuentes pueden aparecer artefactos o sangrado entre pistas según la mezcla de entrada.
- La licencia MIT permite uso comercial, pero conviene revisar el texto de `LICENSE` incluido y la licencia del modelo base para confirmar compatibilidad.
- El repositorio tiene pocas descargas (267) y ningún like, lo que reduce la evidencia comunitaria sobre su funcionamiento en producción.
- No se indica compatibilidad verificada con runtimes concretos más allá de la etiqueta GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soothsayer-CK/mel-band-roformer-vocals
- Modelo base: https://huggingface.co/KimberleyJSN/melbandroformer
