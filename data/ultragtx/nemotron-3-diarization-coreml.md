# ultragtx/nemotron-3-diarization-coreml

## Resumen

Nemotron 3 Diarization Core ML es una exportación a Core ML del paso de streaming del modelo nvidia/Nemotron-3-Diarization, orientada a ejecutarse en la Apple Neural Engine (ANE) de dispositivos Apple. El autor de la conversión es ultragtx, y el modelo base pertenece a NVIDIA. Su función es la diarización de hablantes: identificar quién habla en cada momento de una grabación de audio. La relevancia de esta exportación radica en que traslada un modelo de diarización de NVIDIA a un formato optimizado para hardware de consumo Apple, con un caso de uso declarado por el autor: el modo de reunión de bajo consumo de Voxt.

A diferencia de una exportación completa, esta conversión contiene únicamente un paso de streaming con forma estática de 541 tramas (264 de caché de hablante, 264 de FIFO, 9 de chunk y 4 de look-ahead, correspondiente al modo de baja latencia), en fp16. El host se encarga de calcular las características mel y de mantener la caché de hablantes, mientras que la ANE ejecuta el paso de inferencia. El repositorio ocupa 0,2 GB.

El modelo se distribuye bajo la licencia OpenMDW 1.1, la misma del modelo base de NVIDIA. No se han publicado resultados de benchmarks generales ni especificaciones completas de arquitectura en la información disponible; el único dato de rendimiento es el DER de 8,5 % medido por el autor sobre una reunión de AISHELL-4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Exportación Core ML del paso de streaming de Nemotron-3-Diarization (procesamiento de embeddings de encoder con máscara y caché de hablante) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 541 tramas por paso de streaming (264 caché de hablante + 264 FIFO + 9 chunk + 4 look-ahead), a 10 ms por trama |
| Tipos de cuantizacion | fp16 para el paso de streaming (`diar_step_l541.mlmodelc`); float32 para el embedder y la embedding de silencio |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | Core ML (`mlmodelc`), ficheros binarios `.f32` little-endian |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base nvidia/Nemotron-3-Diarization ni sus datos de entrenamiento. Lo que sí se describe es la estructura de la exportación: un paso de streaming con forma estática de 541 tramas que recibe como entrada los embeddings del encoder y una máscara, y produce logits de hablante con resolución de 10 ms. El embedder proyecta 8 tramas mel apiladas a embeddings de anchura 512 mediante una matriz `[512][1024]` en float32 que se ejecuta en CPU. La embedding de silencio, de dimensión 512, se usa para rellenar los huecos de silencio durante la compresión de la caché de hablante.

El host replica el comportamiento de `Nemotron3DiarizationSpeakerCache` de transformers: calcula las características mel y mantiene la caché de hablantes entre pasos. La exportación se genera con `diar/export_nemotron3.py` del repositorio cohere-transcribe-coreml-ane, y la validación se realiza con `diar/check_nemotron3.py`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Diarización de hablantes en streaming: asigna etiquetas de hablante a cada trama de audio con resolución de 10 ms.
- Ejecución en Apple Neural Engine: el paso de inferencia está compilado para ANE, lo que permite un consumo energético reducido en dispositivos Apple.
- Modo de baja latencia: la ventana de 541 tramas incluye 4 tramas de look-ahead, adecuada para aplicaciones interactivas.
- Integración con host en Python y Swift: el autor valida la exportación con ambos runtimes.
- Gestión de caché de hablante en el host: permite mantener el estado de hablantes a lo largo de una reunión.
- No se han documentado capacidades de tool calling, agentes, visión, audio adicional ni multilingüismo en la información disponible.

## Casos de uso

- Etiquetado de hablantes en reuniones en dispositivos Apple: el paso de streaming se ejecuta en la ANE mientras el host calcula las mel y mantiene la caché, permitiendo identificar hablantes en tiempo real sin enviar audio a la nube, con el modo de bajo consumo descrito por el autor.
- Transcripción con atribución de hablante en apps de notas: combinado con un motor de ASR, el modelo aporta las etiquetas de hablante por trama de 10 ms para producir transcripciones con "quién dijo qué".
- Modo de reunión de bajo consumo en macOS/iOS: el caso de uso declarado por el autor (Voxt) aprovecha la eficiencia energética de la ANE para diarizar durante reuniones largas sin agotar la batería.
- Análisis offline de grabaciones en Mac: el host puede procesar un fichero de audio completo manteniendo la caché de hablante entre pasos, útil para actas y resúmenes de reuniones.
- Investigación en diarización sobre hardware Apple: el modelo sirve como referencia para comparar el rendimiento de la ANE frente a la implementación oficial en transformers, con el script de evaluación de DER incluido.
- Prototipado de pipelines de audio en Swift: el runtime Swift mencionado por el autor facilita integrar la diarización en apps nativas sin depender de Python.

## Benchmarks y rendimiento

| Benchmark | Este export (Core ML) | Modelo oficial en transformers |
|---|---|---|
| DER en reunión AISHELL-4 (38 min, 5 hablantes) | 8,5 % | 8,6 % |

El autor reporta este resultado con host en Python y runtime en Swift. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Neural Engine (dispositivos Apple con chip Neural Engine); el embedder y la embedding de silencio se ejecutan en CPU.
- VRAM estimada: no disponible; el repositorio ocupa 0,2 GB en disco.
- GPU recomendadas: no aplica; el modelo está compilado para ANE, no para GPU NVIDIA o AMD.
- Cabe en hardware de consumo Apple: sí, por diseño (ANE de Apple Silicon).
- Opciones de despliegue: Core ML con host en Python o Swift; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modo de baja latencia usa 4 tramas de look-ahead a 10 ms por trama.

## Comparativa con modelos similares

| Modelo | Formato | Contexto por paso | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron 3 Diarization Core ML (este) | Core ML / ANE | 541 tramas a 10 ms | OpenMDW 1.1 | Hugging Face |
| nvidia/Nemotron-3-Diarization | transformers (oficial) | no disponible | OpenMDW 1.1 | Hugging Face |
| Otras exportaciones Core ML de diarización | no disponible | no disponible | no disponible | no disponible |

La información disponible no permite comparar con alternativas de diarización de otros autores (parámetros, contexto o rendimiento). El único punto de comparación documentado es el modelo oficial de NVIDIA, con un DER de 8,6 % frente al 8,5 % de esta exportación en la misma reunión de AISHELL-4.

## Limitaciones y advertencias

- Solo contiene un paso de streaming con forma estática de 541 tramas; no es un pipeline de diarización completo: el host debe calcular las mel y gestionar la caché de hablante.
- La forma estática limita el uso a la ventana de 541 tramas; no admite entradas de longitud variable sin reexportar.
- No se han documentado sesgos, idiomas soportados ni comportamiento fuera de los datos de validación (una única reunión de AISHELL-4).
- Riesgo de alucinación no evaluado en la información disponible; el modelo produce logits de hablante, no texto.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial; los pesos son de NVIDIA y la conversión hereda la misma licencia.
- Dependencia exclusiva de hardware Apple con Neural Engine; no es desplegable en GPU NVIDIA ni en servidores x86 convencionales.
- El autor no publica métricas de latencia, throughput ni consumo energético.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; validación externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ultragtx/nemotron-3-diarization-coreml
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Repositorio de exportación: https://github.com/ultragtx/cohere-transcribe-coreml-ane
- Licencia OpenMDW 1.1: https://huggingface.co/nvidia/Nemotron-3-Diarization
