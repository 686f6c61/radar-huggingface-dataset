# smdesai/Nemotron-3-Diarization-CoreML

## Resumen

Nemotron 3 Diarization Core ML es una conversión a Core ML del modelo de diarización de hablantes en streaming desarrollado por NVIDIA, Nemotron 3 Diarization, publicada por el usuario smdesai. La diarización de hablantes consiste en identificar quién habla y cuándo en una señal de audio, y este modelo lo hace en streaming con hasta ocho hablantes simultáneos y una resolución de salida de 10 ms. La conversión está pensada para ejecutarse en iOS 18+ y macOS 15+, aprovechando el Apple Neural Engine.

El modelo original se basa en la arquitectura Streaming Sortformer, que combina un preencoder de características Mel con un encoder y cabeza de clasificación que gestiona una caché de hablantes en orden de llegada (Arrival-Order Speaker Cache) y una cola FIFO. La conversión no reentrena, cuantiza ni poda los pesos: se limita a dividir el modelo en dos grafos Core ML (preencoder y encoder/head) y a reorganizar las operaciones para el Neural Engine, con disposiciones channel-first BC1S y proyecciones Conv2d pointwise.

Es relevante porque permite ejecutar diarización de hablantes de calidad de producción directamente en dispositivos Apple, sin depender de servidores externos ni de conectividad, lo que habilita aplicaciones de transcripción con etiquetado de hablantes, reuniones y asistentes de voz en tiempo real. El repositorio ocupa 1,0 GB e incluye dos perfiles de producción: uno de baja latencia (1,04 s) y otro offline para análisis de ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer (preencoder Mel + encoder/head con speaker cache y FIFO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | chunk de 9 frames de encoder (0,72 s) con contexto izquierdo de 1 frame y derecho de 4 frames en perfil de baja latencia; perfil offline con contexto central 340, izquierdo 1 y derecho 40 |
| Tipos de cuantizacion | FP16 (preencoder y encoder/head en perfil de baja latencia); FP32 en preencoder offline y FP16 en encoder/head offline |
| Idiomas soportados | no disponible (modelo acústico independiente del idioma) |
| Licencia | openmdw-1.1 |
| Formato de pesos | `.mlmodelc` compilados (Core ML), assets auxiliares `.f32le` y JSON de pipeline |

## Arquitectura y entrenamiento

La arquitectura es Streaming Sortformer, una variante de Sortformer orientada a streaming que procesa audio en chunks y mantiene estado entre pasos. El modelo se divide en dos grafos: un preencoder que transforma características Mel en embeddings de frame de 80 ms (512 dimensiones), y un encoder/head que recibe un paquete de embeddings compuesto por la caché de hablantes, la cola FIFO y los embeddings del chunk actual, y produce probabilidades de actividad por hablante. La lógica de Arrival-Order Speaker Cache, la FIFO y el chunking se ejecutan en el host, no dentro de los grafos Core ML.

El frontend aplica pre-énfasis de 0,97, STFT centrada con FFT de 512, ventana Hann de 400 muestras, hop de 160 y 128 bins Mel Slaney, seguido de log(x + 2^-24). No hay dither ni normalización de características. La ventana y el filterbank son los buffers originales del checkpoint, almacenados en bfloat16 por NVIDIA, por lo que difieren ligeramente de valores float32 recalculados; la model card advierte de que proyectar el espectro de potencia sobre el filterbank debe hacerse frame a frame para evitar divergencias en streams largos.

No se ha reentrenado ni ajustado el modelo: la conversión parte del checkpoint `Nemotron-3-Diarization.nemo` con revisión `a435e9867d79e789e90053f9b6d6834053af564a`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Diarización de hablantes en streaming con hasta ocho hablantes simultáneos.
- Salida de actividad por hablante con resolución de 10 ms (8× upsampled desde frames de 80 ms).
- Detección de actividad de voz (voice activity detection) integrada en las probabilidades de hablante.
- Funcionamiento en tiempo real con perfil de baja latencia de 1,04 s y chunks de 0,72 s.
- Perfil offline para análisis de ficheros completos con mayor contexto.
- Ejecución en dispositivo con Apple Neural Engine, sin necesidad de servidor.
- Compatibilidad con iOS 18+ y macOS 15+.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un modelo puramente acústico de diarización.

## Casos de uso

- Transcripción de reuniones con etiquetado de hablantes: el modelo asigna cada segmento de 10 ms a uno de hasta ocho hablantes, lo que permite generar actas con intervenciones atribuidas correctamente en apps de iOS y macOS.
- Asistentes de voz en dispositivo: al ejecutarse en el Neural Engine sin conexión, puede integrarse en apps de notas de voz que distinguen al usuario de otras personas en la sala.
- Análisis de llamadas de atención al cliente: el perfil offline procesa ficheros completos y separa agente y cliente para métricas de tiempo de habla y turnos.
- Subtitulado en directo: el perfil de baja latencia (1,04 s) permite etiquetar hablantes en una emisión o videollamada con retardo mínimo.
- Investigación en lingüística y ciencias sociales: diarización local de corpus de entrevistas sin enviar audio sensible a la nube.
- Herramientas de accesibilidad: identificación de quién habla en tiempo real para personas con discapacidad auditiva, mostrando etiquetas de hablante junto a la transcripción.
- Indexación y búsqueda de archivos de audio: el perfil offline permite segmentar podcasts o grabaciones largas por hablante antes de indexar el contenido.

## Benchmarks y rendimiento

La model card no publica métricas de error de diarización (DER) ni comparaciones con otros modelos. Sí documenta validación de equivalencia numérica frente al modelo NeMo FP32 original con el mismo perfil de streaming:

| Prueba | Resultado |
|---|---|
| FP32 frente a NeMo FP32 | Acuerdo estricto (2e-6 absoluto + 2e-5 relativo) en 305 comprobaciones teacher-forced |
| Stream cerrado de 30 s | Acuerdo estricto en CPU de Mac y iPhone 17 Pro |
| Stream de estrés de 120 s | Acuerdo estricto cruzando actualizaciones de caché |

No se han publicado resultados de benchmarks de calidad de diarización en la información disponible.

## Requisitos de hardware

- Ejecución exclusiva en dispositivos Apple con Core ML: iPhone, iPad y Mac con iOS 18+ o macOS 15+.
- El encoder BC1S requiere una compilación de aproximadamente 35 s en el Neural Engine en la primera carga, cacheada por ubicación del modelo; conviene mantener los `.mlmodelc` en una ruta estable.
- Tamaño del repositorio: 1,0 GB, lo que condiciona el espacio de almacenamiento en dispositivos móviles.
- No se especifican requisitos de VRAM ni de memoria unificada; el modelo está pensado para el Neural Engine y la CPU/GPU de Apple.
- No aplica despliegue con vLLM, llama.cpp, Ollama o TGI: el formato es Core ML y se carga con `MLModel(contentsOf:)` sin recompilar.
- No se documentan latencia ni throughput medidos más allá de la ventana de baja latencia de 1,04 s.

## Comparativa con modelos similares

| Modelo | Arquitectura | Hablantes | Latencia | Plataforma | Licencia |
|---|---|---|---|---|---|
| Nemotron 3 Diarization Core ML | Streaming Sortformer | hasta 8 | 1,04 s (perfil bajo) | Apple Core ML | openmdw-1.1 |
| Nemotron 3 Diarization (NVIDIA) | Streaming Sortformer | hasta 8 | misma configuración | NeMo / GPU | openmdw-1.1 |
| pyannote speaker diarization | pipelines variados | variable | no streaming nativo | Python / GPU | según versión |

La comparativa con alternativas de terceros no está respaldada por datos de rendimiento en la información disponible; los datos de la tabla se limitan a lo documentado en la model card y en el repositorio base.

## Limitaciones y advertencias

- Máximo de ocho hablantes simultáneos; no se documenta comportamiento con solapamientos superiores.
- Solo se incluyen dos pipelines de producción (baja latencia y offline); no hay manifiestos de precisión alternativos ni variantes del modelo.
- Los grafos de baja latencia y offline tienen formas fijas distintas: usar las formas live con grafos offline produce resultados incorrectos.
- La lógica de caché, FIFO y chunking debe implementarse en el host siguiendo Streaming Sortformer de NeMo; los grafos no la incluyen.
- El frontend debe replicar exactamente los buffers del checkpoint en bfloat16 y proyectar frame a frame; un producto matricial por lotes altera el redondeo y hace divergir streams largos.
- La primera carga del encoder implica una compilación de ~35 s en el Neural Engine.
- Licencia openmdw-1.1: deben revisarse sus términos para uso comercial y redistribución.
- No se documentan sesgos, tasas de alucinación ni rendimiento multilingüe; al ser un modelo acústico, el idioma no debería afectar a la diarización, pero no hay validación publicada.
- El repositorio tiene muy pocas descargas y ningún like, por lo que la validación comunitaria es prácticamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smdesai/Nemotron-3-Diarization-CoreML
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Documentación de Core ML: https://developer.apple.com/documentation/coreml
- NeMo Streaming Sortformer (referencia de la lógica de streaming): no disponible en la información proporcionada
