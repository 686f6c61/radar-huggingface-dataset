# sulabhkatiyar/sravaani-p2-k1

## Resumen

Sravaani-p2-k1 es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario sulabhkatiyar en Hugging Face. Está construido sobre la arquitectura FastConformer con decodificación TDT (Token-and-Duration Transducer), una variante de NeMo, la librería de NVIDIA para modelos de voz y lenguaje. El modelo está etiquetado para lenguas índicas e inglés, lo que lo sitúa en la categoría de ASR multilingüe orientado al subcontinente indio.

El repositorio ocupa 11,1 GB y se distribuye bajo licencia MIT, aunque el acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. Acumula 7908 descargas, lo que indica cierto uso pese a la escasa interacción social (un único like). La información pública disponible es muy limitada: no se detallan parámetros, contexto ni composición del dataset de entrenamiento en los metadatos proporcionados.

Por su naturaleza (ASR con FastConformer-TDT), el modelo está pensado para transcribir audio a texto, no para generación de texto libre. La combinación de FastConformer con TDT busca reducir la latencia y mejorar la eficiencia en la decodificación frente a los transductores tradicionales, lo que lo hace relevante para aplicaciones de transcripción en tiempo real o cuasi real en contextos multilingües índicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificación TDT (Token-and-Duration Transducer), NeMo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | lenguas índicas e inglés (según tags; lista exacta no disponible) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio NeMo, 11,1 GB) |

## Arquitectura y entrenamiento

El modelo emplea FastConformer, una variante del encoder Conformer optimizada para reducir el coste computacional mediante downsampling de las secuencias de audio, combinada con una cabeza de decodificación TDT. TDT (Token-and-Duration Transducer) predice conjuntamente el token de salida y su duración, lo que permite saltar frames redundantes durante la decodificación y acelera la inferencia sin sacrificar precisión en comparación con los transductores estándar.

No se dispone de información pública sobre el número de horas de audio utilizadas, la composición exacta del dataset, el uso de aumentación de datos ni si se aplicaron técnicas de adaptación multilingüe o fine-tuning específico. Tampoco se detallan innovaciones adicionales más allá de las propias de la arquitectura FastConformer-TDT de NeMo.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Soporte para lenguas índicas e inglés según las etiquetas del repositorio.
- Decodificación eficiente mediante TDT, adecuada para flujos de baja latencia.
- Integración con la librería NeMo de NVIDIA para entrenamiento, evaluación e inferencia.
- No se documentan capacidades de generación de texto, razonamiento, código, visión ni tool calling, al tratarse de un modelo ASR.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades especiales como modo thinking, audio generativo o diálogo.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede convertir audio de reuniones en texto para generar resúmenes posteriores, aprovechando su naturaleza ASR multilingüe para entornos con hablantes de lenguas índicas e inglés.
- Subtitulado automático de vídeo: integrado en un pipeline de NeMo, permite generar subtítulos para contenido audiovisual en lenguas índicas, reduciendo el trabajo manual de transcripción.
- Atención al cliente por voz: transcripción de llamadas en centros de contacto para su análisis, búsqueda y cumplimiento normativo, con la ventaja de cubrir varios idiomas del subcontinente indio.
- Documentación clínica dictada: conversión de dictados médicos a texto en entornos donde se alternan inglés y lenguas locales, siempre que se valide la precisión en el dominio específico.
- Indexación y búsqueda de archivos de audio: transcripción masiva de grabaciones para hacerlas buscables en sistemas de gestión documental o archivos periodísticos.
- Accesibilidad: generación de transcripciones en directo para personas con discapacidad auditiva en eventos o clases impartidas en lenguas índicas o inglés.
- Análisis de encuestas y entrevistas: transcripción de entrevistas cualitativas para su posterior codificación y análisis temático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 11,1 GB, por lo que se requiere al menos esa cantidad de memoria (o menos con cuantización, no documentada) para cargar los pesos completos.
- GPU recomendadas: al estar basado en NeMo, se recomiendan GPUs NVIDIA (A100, H100, L4, A10) para inferencia por lotes; una RTX 4090 o RTX 3090 con 24 GB de VRAM debería poder alojar los pesos completos, aunque no se confirma oficialmente.
- ¿Cabe en GPU de consumo? Probablemente sí en modelos con 24 GB o más de VRAM, dado el tamaño del repositorio; no confirmado.
- Opciones de despliegue: NeMo (nativo), con posibilidad de exportación a TensorRT o uso de servidores de inferencia compatibles con NeMo; no se documenta soporte directo en vLLM, llama.cpp u Ollama (no aplicables a ASR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| sravaani-p2-k1 | FastConformer-TDT (NeMo) | índicas + inglés | MIT | Hugging Face (gated) |
| Whisper large-v3 (OpenAI) | Transformer encoder-decoder | multilingüe (99 idiomas) | MIT | Abierto |
| NVIDIA Parakeet / Canary (NeMo) | FastConformer / híbrido | inglés y multilingüe según variante | CC-BY-4.0 o similar | Abierto |
| AI4Bharat IndicWav2Vec / IndicConformer | Conformer / wav2vec2 | lenguas índicas | MIT / CC-BY | Abierto |

No se dispone de datos de parámetros ni de rendimiento comparativo del modelo sravaani-p2-k1 frente a estas alternativas, por lo que la comparación se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan parámetros, dataset, idiomas exactos ni métricas, lo que dificulta evaluar su calidad antes de usarlo.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede ralentizar su adopción en pipelines automatizados.
- Riesgo de alucinación y errores de transcripción inherente a todo modelo ASR, especialmente en audio con ruido, acentos marcados o solapamiento de hablantes.
- Cobertura idiomática no confirmada: las etiquetas indican lenguas índicas e inglés, pero no se especifica qué lenguas concretas ni su nivel de precisión.
- Licencia MIT permite uso comercial, pero al ser un modelo gated conviene revisar las condiciones adicionales impuestas por el autor en Hugging Face.
- Sin benchmarks publicados, no es posible garantizar su comportamiento en dominios específicos (médico, legal, técnico) sin una evaluación propia.
- Al depender de NeMo, requiere un stack de NVIDIA y puede presentar fricción en entornos sin GPU NVIDIA o con versiones incompatibles de la librería.

## Enlaces

- Hugging Face: https://huggingface.co/sulabhkatiyar/sravaani-p2-k1
- NeMo (NVIDIA): https://github.com/NVIDIA/NeMo
- Documentación de FastConformer en NeMo: https://docs.nvidia.com/nemo-framework/user-guide/latest/nemotoolkit/asr/models.html
- Paper de FastConformer: https://arxiv.org/abs/2305.05084
- Paper de TDT (Token-and-Duration Transducer): https://arxiv.org/abs/2304.06795
