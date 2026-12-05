# rajb3/parakeet-tdt-0.6b-v2-ternary

## Resumen

Kea-T es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por Audeo Labs, derivado de nvidia/parakeet-tdt-0.6b-v2. Su particularidad es que las matrices grandes del codificador FastConformer de 24 capas (proyecciones de atencion, feed-forward y convoluciones pointwise, que representan el 98% de los parametros) estan restringidas a tres valores (-1, 0, +1) con una escala FP32 por fila de salida. Se trata, por tanto, de un modelo ternario entrenado con cuantizacion consciente (QAT) y destilacion de conocimiento desde el modelo original.

El modelo resuelve el problema del coste de despliegue de ASR de alta calidad: reduce el fichero de pesos de 2.472 MB a 180,8 MB, rebaja la latencia un 23,2% y el consumo energetico un 17,1% en una RTX 5090, con una degradacion media de WER de solo 0,39 puntos porcentuales (6,84% frente a 6,45% del original en la media de 7 conjuntos de test). Es relevante porque demuestra que la cuantizacion ternaria extrema es viable en produccion para modelos de voz, no solo para LLM.

La arquitectura subyacente es un FastConformer con decodificador TDT (Token-and-Duration Transducer), un modelo de 0,6 mil millones de parametros optimizado para transcripcion en ingles. La ficha cubre la version ternaria publicada en Hugging Face, con licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (24 capas) con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de audio; evaluado en clips de 3 s, 10 s y 30,04 s) |
| Tipos de cuantizacion | Ternaria (-1, 0, +1) en el 98% de parametros del codificador, con escala FP32 por fila; resto en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repositorio de 0,2 GB; runtime propio con load_ternary.py y kea-kernels) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/parakeet-tdt-0.6b-v2, un FastConformer de 24 capas con decodificador TDT. Audeo Labs sustituyo las matrices grandes del codificador (proyecciones de atencion, feed-forward y convoluciones pointwise) por pesos ternarios {-1, 0, +1} con una escala FP32 por fila de salida. Para recuperar la precision perdida aplicaron quantization-aware training (QAT) con destilacion desde el modelo original en FP32.

Los datos de entrenamiento declarados incluyen espnet/yodas-granary, openslr/librispeech_asr, MLCommons/peoples_speech, facebook/voxpopuli y edinburghcstr/ami. No se especifica el numero total de tokens ni la composicion exacta del dataset. La innovacion tecnica principal es la combinacion de ternarizacion extrema con destilacion, que permite una compresion de pesos de aproximadamente 13,7x (2.472 MB a 180,8 MB) manteniendo un WER medio de 6,84% frente a 6,45% del original. El modelo incluye un runtime CUDA propio (kea-kernels) con modos expandido y compacto; el modo compacto usa 1,27 GB de VRAM de proceso, un 41,8% menos que el build BF16 optimizado del original.

## Capacidades

- Reconocimiento automatico del habla en ingles con decodificacion greedy.
- Transcripcion de audio de distintas duraciones (evaluado en clips de 3 s, 10 s y 30,04 s).
- Robusto en dominios variados: lectura limpia (LibriSpeech), reuniones (AMI), discursos financieros (SPGISpeech), podcasts (Earnings-22), YouTube (GigaSpeech), parlamento (VoxPopuli) y voz comunitaria (Common Voice).
- Inferencia de baja latencia (4,46 ms para un clip de 10 s en RTX 5090) y bajo consumo energetico (1,57 J por clip de 10 s).
- No soporta tool calling, agentes, vision ni audio generativo; es exclusivamente ASR.
- No soporta otros idiomas distintos del ingles.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo obtiene un WER de 10,42% en AMI, un conjunto de reuniones multiparticipe, lo que lo hace adecuado para generar actas automaticas con intervencion humana de revision.
- Subtitulado de contenido audiovisual en ingles: con 10,35% de WER en GigaSpeech (dominio YouTube) y 4,20% en LibriSpeech test-other, es util para pipelines de subtitulado con postprocesado.
- Transcripcion de llamadas y atencion al cliente: el bajo coste por inferencia (1,57 J por clip de 10 s) permite procesar grandes volumenes de audio en GPUs de consumo.
- Analisis de discursos financieros y podcasts: 11,72% de WER en Earnings-22 permite indexar y buscar contenido en grabaciones de resultados empresariales.
- Despliegue en dispositivos con VRAM limitada: el modo compacto usa 1,27 GB de VRAM de proceso, lo que habilita ASR en GPUs de consumo y entornos con restricciones de memoria.
- Procesamiento por lotes de archivos de audio de dominio publico: el tamano de 180,8 MB facilita el almacenamiento y la distribucion del modelo en contenedores y edge devices.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible para estudiar QAT ternario y destilacion en modelos de voz.

## Benchmarks y rendimiento

WER de test (%), decodificacion greedy, segun los datos declarados por el autor:

| Modelo | LS clean | LS other | AMI | Earnings-22 | GigaSpeech | SPGISpeech | VoxPopuli | Media de 7 | Common Voice |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Original FP32 (puntuado por el autor) | 1,70 | 3,19 | 11,15 | 11,24 | 9,78 | 2,14 | 5,94 | 6,45 | 8,50 |
| Kea-T (este modelo) | 2,05 | 4,20 | 10,42 | 11,72 | 10,35 | 2,94 | 6,19 | 6,84 | 12,56 |

Metricas de eficiencia declaradas (clip de 10 s, batch uno, RTX 5090 a 400 W):

| Metrica | Kea-T | Original (build BF16 optimizado) |
|---|---:|---:|
| Fichero de pesos | 180,8 MB | 2.472 MB |
| Latencia | 4,46 ms (-23,2%) | 5,81 ms |
| Energia GPU | 1,57 J (-17,1%) | 1,90 J |
| VRAM de proceso | 1,89 GB (-13,5%) | 2,18 GB |

Los resultados de WER estan marcados como no verificados en el model-index. El runtime de investigacion con activaciones INT8 de dos partes alcanza 4,30 ms y aproximadamente 1,33 J en el clip de 10 s, segun el autor.

## Requisitos de hardware

- VRAM estimada: 1,89 GB de proceso en modo expandido y 1,27 GB en modo compacto para clips de 10 s.
- GPU recomendadas: RTX 5090 para las cifras de latencia declaradas; cualquier GPU con al menos 2 GB de VRAM libre deberia poder ejecutar el modelo, aunque no se han publicado mediciones en otras GPU.
- Cabe en GPU de consumo: si, con margen amplio (menos de 2 GB de VRAM de proceso).
- Opciones de despliegue: NeMo (libreria declarada), load_ternary.py para carga de pesos ternarios y el runtime CUDA propio kea-kernels para las cifras de velocidad. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,46 ms por clip de 10 s en RTX 5090 a 400 W; no se publica throughput agregado ni latencia en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio (7 sets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kea-T (este modelo) | 0,6 mil millones (ternario) | no disponible | 6,84% | CC-BY-4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v2 (original) | 0,6 mil millones (FP32) | no disponible | 6,45% (puntuado por el autor) | no disponible en la informacion | Hugging Face |
| Kea-B (hermano 1-bit de Audeo Labs) | no disponible | no disponible | 7,05% | no disponible en la informacion | Hugging Face (audeolabs/kea-b) |

No se dispone de datos de otros modelos ASR comparables (por ejemplo, Whisper) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- La degradacion de WER es desigual: mejora en AMI (10,42% frente a 11,15%) pero empeora notablemente en Common Voice (12,56% frente a 8,50%) y en LibriSpeech test-other (4,20% frente a 3,19%).
- Los resultados de benchmarks estan marcados como no verificados por un tercero.
- Las cifras de latencia y energia dependen del runtime CUDA propietario kea-kernels y de una RTX 5090 a 400 W; no son extrapolables a otros entornos sin medicion.
- El modelo no soporta tool calling, agentes, vision ni generacion de texto; es exclusivamente ASR.
- Riesgo de alucinacion en audio con ruido, acentos no representados en el entrenamiento o solapamiento de hablantes, especialmente en dominios con WER alto (Common Voice, Earnings-22).
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base de NVIDIA.
- El repositorio tiene solo 123 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/rajb3/parakeet-tdt-0.6b-v2-ternary
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Modelo hermano 1-bit: https://huggingface.co/audeolabs/kea-b
- Runtime CUDA: https://github.com/audeolabs/kea-kernels
- Web de Audeo Labs: https://audeolabs.com
- Documentacion del runtime: RUNTIME.md (referenciado en la model card, sin URL directa disponible)
