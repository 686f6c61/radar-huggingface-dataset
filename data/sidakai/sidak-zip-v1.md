# SidakAI/sidak-zip-v1

## Resumen

SidakAI/sidak-zip-v1 es un modelo de reconocimiento automático del habla (ASR) para panyabí en escritura gurmukhi, desarrollado por SidakAI como una cuantización ONNX del modelo base Gurbani-AI-sevadaar/sttm-asr-zipformer-v1. Está orientado a la transcripción de recitación sij (paath) y cánticos devocionales (kirtan), un nicho con muy poca cobertura en los sistemas ASR generalistas.

Técnicamente es un Zipformer entrenado con el framework k2/icefall, una arquitectura de tipo conformer optimizada para secuencias de audio largas, con cabecera CTC y entrenado originalmente por Gurbani-AI-sevadaar. SidakAI publica esta variante en formato ONNX en un repositorio de unos 0,5 GB, lo que facilita su despliegue en entornos sin GPU y en aplicaciones de transcripción de bajo coste.

Su relevancia es doble: por un lado, cubre un caso de uso cultural muy específico (transcripción de Gurbani con pronunciación y vocabulario propios); por otro, sirve como ejemplo de adaptación de un modelo Zipformer a un formato portable. El acceso está restringido (gated) y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer con cabecera CTC (framework k2/icefall) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo ASR por ventanas de audio) |
| Tipos de cuantizacion | ONNX cuantizado; nivel de cuantizacion no especificado |
| Idiomas soportados | panyabí (pa), escritura gurmukhi |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Gurbani-AI-sevadaar/sttm-asr-zipformer-v1: un encoder Zipformer entrenado con la librería k2 y el recetario icefall, con decodificación por CTC. Este tipo de encoder reduce el coste computacional del self-attention frente a un conformer estándar mediante downsampling por etapas y atención lineal aproximada, lo que permite procesar audios largos con menor huella de memoria.

SidakAI no documenta en la información disponible la composición del dataset de entrenamiento, el número de horas de audio, ni si hubo etapas de ajuste fino adicionales sobre el modelo base. Tampoco consta el uso de técnicas de decodificación especulativa ni de decodificación por haz con modelo de lenguaje externo. La aportación declarada de esta versión es la conversión a ONNX y su cuantización, no un reentrenamiento con nuevos datos.

## Capacidades

- Reconocimiento automático del habla en panyabí (gurmukhi) para audio de recitación religiosa sij.
- Transcripción de paath y kirtan, con vocabulario específico de Gurbani.
- Inferencia con cabecera CTC, apta para transcripción de secuencias de audio continuas.
- Ejecución en formato ONNX, compatible con runtimes de CPU y aceleradores ligeros.
- No consta soporte de tool calling, function calling ni comportamiento de agente.
- No consta modo de razonamiento, capacitación multimodal (visión o audio adicional) ni salida en otros idiomas.
- Capacidad multilingüe: limitada al pulsa "pa" (panyabí); no se declaran otros idiomas.

## Casos de uso

- Transcripción de paath diario en aplicaciones devocionales: el modelo convierte grabaciones de recitaciones largas de Gurbani en texto gurmukhi, aprovechando su entrenamiento sobre vocabulario y pronunciación específicos del corpus sij.
- Archivo digital de kirtan: transcripción masiva de grabaciones de cánticos en gurudwaras para generar subtítulos o índices de búsqueda, uso viable en CPU gracias al formato ONNX.
- Búsqueda semántica sobre audio religioso: indexar horas de audio en un motor de texto para localizar versos concretos mediante transcripción automática.
- Aplicaciones móviles educativas de aprendizaje de lectura de Gurbani: modelo embebido de bajo peso para mostrar texto sincronizado durante la escucha.
- Generación de subtítulos accesibles en retransmisiones de servicios sij.
- Verificación o alineación de transcripciones existentes: comparar texto de referencia con transcripción automática para detectar discrepancias en ediciones de Gurbani.
- Investigación lingüística sobre el panyabí religioso: corpus transcrito de forma automatizada para análisis de frecuencia y pronunciación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No constan métricas WER/CER, ni comparaciones con modelos ASR generalistas (Whisper, wav2vec2) sobre el dominio Gurbani.

## Requisitos de hardware

- Repositorio de 0,5 GB en ONNX: la inferencia en CPU es viable para audios de minutos, aunque sin cifras de latencia publicadas.
- VRAM estimada en GPU: no disponible; al ser ONNX cuantizado de pequeño tamaño, es esperable que quepa en cualquier GPU consumer con 4 GB o menos, pero no se confirma.
- GPU recomendadas: no especificadas; el formato ONNX permite ejecución en NVIDIA (CUDA/TensorRT), Intel y ARM.
- Despliegue: ONNX Runtime (CPU o GPU), posible conversión a otros runtimes; no se declara integración con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR CTC de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SidakAI/sidak-zip-v1 | no disponible | no disponible (ASR) | Apache 2.0 | Gated en Hugging Face | Zipformer CTC en ONNX para gurmukhi |
| Gurbani-AI-sevadaar/sttm-asr-zipformer-v1 | no disponible | no disponible | no disponible en la info | Modelo base | Origen del que deriva |
| Whisper (OpenAI) | no disponible en la info | no disponible | MIT | Público | ASR multilingüe generalista; incluye panyabí pero sin especialización en Gurbani |
| wav2vec 2.0 (Meta) | no disponible en la info | no disponible | Apache 2.0 | Público | Necesita ajuste fino para panyabí religioso |

La información disponible no permite comparar directamente parámetros ni WER con las alternativas.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera del dominio de Gurbani/kirtan (conversación general en panyabí, otros dialectos) no está documentado.
- Riesgo de alucinación y errores de transcripción en CTC, especialmente con audio con ruido, música de fondo o pronunciación no estándar; no hay métricas para cuantificarlo.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, lo que complica el uso automatizado en pipelines de CI.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso; conviene revisar también las condiciones del modelo base Gurbani-AI-sevadaar.
- No consta documentación sobre sesgos, composición del dataset ni evaluación ética; al entrenarse sobre textos religiosos, puede presentar sesgos de dominio.
- La cuantización puede degradar la precisión frente al modelo base; no se publican comparativas de WER entre ambos.
- Sin datos de benchmarks ni de latencia, su idoneidad para producción a gran escala debe validarse con una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SidakAI/sidak-zip-v1
- Modelo base: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-zipformer-v1
- Framework k2: https://github.com/k2-fsa/k2
- Recetario icefall: https://github.com/k2-fsa/icefall
