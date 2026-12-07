# subthx/pyannote-vad-onnx

## Resumen

pyannote-vad-onnx es una exportación a ONNX del modelo pyannote/segmentation-3.0, desarrollada por el usuario subthx para su integración en la herramienta subthx. Se trata de un modelo de detección de actividad de voz (VAD) con conciencia de hablante (speaker-aware VAD) y segmentación de hablantes, derivado del conocido pipeline de pyannote. La exportación divide el modelo original en dos grafos ONNX estáticos: uno correspondiente a la capa SincNet y otro a la BiLSTM, en versiones fp32 y fp16.

El interés principal de esta ficha es práctico: el autor reporta velocidades de inferencia de aproximadamente 15.000 a 21.700 veces tiempo real en CUDA y de 1.600 a 1.980 veces en CPU, lo que lo convierte en una opción atractiva para despliegues de VAD de baja latencia y alto throughput. El modelo no es un modelo de lenguaje ni un transformer generativo, sino un sistema de segmentación de audio, por lo que las secciones de esta ficha se adaptan a esa naturaleza.

La información disponible es escasa: el repositorio tiene 0 GB de tamaño reportado, cero descargas y cero likes, y la model card es muy breve. Los datos sobre arquitectura interna, datos de entrenamiento y benchmarks no están publicados en la información proporcionada, por lo que se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SincNet + BiLSTM (exportación ONNX en dos grafos separados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio por ventanas) |
| Tipos de cuantizacion | fp32 y fp16 (versiones separadas en el repo) |
| Idiomas soportados | no disponible (el VAD es independiente del idioma en gran medida) |
| Licencia | MIT |
| Formato de pesos | ONNX (sincnet.onnx, sincnet.fp16.onnx, bilstm.onnx, bilstm.fp16.onnx) |

## Arquitectura y entrenamiento

El modelo base, pyannote/segmentation-3.0, es un sistema de segmentación de audio de pyannote (Hervé Bredin) que combina una capa SincNet para la extracción de características directamente sobre la forma de onda con una red recurrente BiLSTM para modelar la secuencia temporal y producir segmentaciones con información de hablante. La exportación de subthx aplica constant folding sobre los nodos `If_117` de SincNet y los nodos dinámicos `Sin/Cos`, fusionándolos en una única convolución estática, con una diferencia máxima absoluta reportada de 0.0000000 respecto al grafo original.

La división en dos grafos ONNX independientes (sincnet y bilstm) permite ejecutar cada etapa por separado y facilita el despliegue en runtimes ONNX. No se dispone de información sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino, ya que la model card no los detalla. La innovación técnica destacable es precisamente la exportación estática con constant folding y la disponibilidad de variantes fp16 para acelerar la inferencia.

## Capacidades

- Detección de actividad de voz (VAD) sobre audio.
- Segmentación de hablantes (speaker segmentation), es decir, identificación de cambios de hablante en el tiempo.
- Ejecución en dos etapas separadas (SincNet y BiLSTM) mediante grafos ONNX independientes.
- Inferencia en fp32 y fp16.
- Alto throughput: aproximadamente 15.000–21.700x tiempo real en CUDA y 1.600–1.980x en CPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step, al no ser un modelo de lenguaje.
- No dispone de capacidades multilingües en el sentido de generación de texto; el VAD es en gran medida independiente del idioma.

## Casos de uso

- Diarización de reuniones: el modelo permite detectar qué tramos contienen voz y dónde cambia el hablante, lo que sirve como paso previo a la transcripción y atribución de intervenciones en herramientas de actas automáticas.
- Preprocesado de pipelines de ASR: al eliminar silencios y segmentar por hablante antes de enviar audio a un sistema de reconocimiento de voz, se reduce el cómputo y se mejora la precisión en entornos con múltiples interlocutores.
- Atención al cliente con grabaciones: permite separar las intervenciones del agente y del cliente en llamadas grabadas, facilitando el análisis de calidad y la extracción de métricas por participante.
- Filtrado de audio en producción de contenido: en la edición de pódcast o vídeo, el VAD con segmentación de hablante ayuda a detectar automáticamente cortes y turnos de palabra para agilizar el montaje.
- Sistemas de subtitulado en directo: la baja latencia y el alto throughput en CPU permiten ejecutar el VAD en servidores modestos o en el borde, alimentando un motor de subtítulos con segmentos limpios y etiquetados por hablante.
- Investigación en procesamiento de audio: al ser una exportación ONNX ligera y con licencia MIT, resulta adecuada para experimentos reproducibles de diarización y para integrarse en frameworks que consumen ONNX Runtime.
- Moderación y análisis de reuniones: la detección de turnos de habla permite calcular tiempos de participación y detectar solapamientos, útil en análisis organizacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la velocidad de inferencia: aproximadamente 15.000–21.700x tiempo real en CUDA y 1.600–1.980x en CPU, además de una diferencia máxima absoluta de 0.0000000 tras el constant folding respecto al grafo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de audio pequeño en dos grafos ONNX, la huella debería ser reducida, pero no se publica una cifra concreta.
- GPU recomendadas: no disponible; el autor reporta velocidades en CUDA sin especificar el modelo de GPU empleado.
- Compatibilidad con GPU de consumo: probable, dado el tamaño reducido del modelo base y la disponibilidad de variantes fp16, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA), integración en la herramienta subthx; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 15.000–21.700x tiempo real en CUDA y 1.600–1.980x en CPU según el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Contexto / ventana | Notas |
|---|---|---|---|---|---|
| subthx/pyannote-vad-onnx | VAD + segmentación de hablante (ONNX) | ONNX fp32/fp16 | MIT | no disponible | Exportación estática con constant folding; alto throughput reportado |
| pyannote/segmentation-3.0 | Segmentación de audio (modelo base) | PyTorch | MIT | no disponible | Modelo original del que deriva la exportación |
| Silero VAD | VAD | ONNX / PyTorch | MIT | no disponible | VAD ligero sin segmentación de hablante |
| WebRTC VAD | VAD | C / integrable | BSD | no aplica | VAD clásico basado en energía, sin información de hablante |

La comparativa con Silero VAD y WebRTC VAD es orientativa: ambos son detectores de voz sin capacidad de segmentación de hablante, por lo que la propuesta de subthx cubre un caso de uso más amplio. No se dispone de datos de benchmarks comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- La información publicada es muy escasa: no hay datos de entrenamiento, benchmarks ni métricas de precisión (DER, FA, MISS) en la model card.
- El repositorio reporta 0 GB de tamaño y cero descargas, lo que sugiere que los pesos podrían no estar subidos o que el proyecto es muy reciente; conviene verificar la disponibilidad real de los archivos antes de integrarlo.
- Al derivar de pyannote/segmentation-3.0, hereda las limitaciones del modelo base en cuanto a condiciones acústicas adversas, solapamiento de hablantes y ruido de fondo, aunque no se detallan en la información disponible.
- La licencia MIT permite uso comercial, pero se recomienda conservar la atribución a pyannote / Hervé Bredin indicada por el autor.
- El modelo no genera texto ni razona; cualquier expectativa de uso como LLM es incorrecta.
- No se especifican sesgos conocidos ni tasas de alucinación, conceptos que además no aplican directamente a un modelo de segmentación de audio.
- La exportación en dos grafos separados requiere orquestar la salida de SincNet como entrada de BiLSTM, lo que añade complejidad de integración frente a un modelo monolítico.

## Enlaces

- Hugging Face: https://huggingface.co/subthx/pyannote-vad-onnx
- Modelo base: https://huggingface.co/pyannote/segmentation-3.0
- Repositorio de la herramienta subthx: https://github.com/kputuhuk/subthx
- pyannote (organización): https://huggingface.co/pyannote
