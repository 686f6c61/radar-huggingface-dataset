# VinyVan/st-soloni-114m-tdt-ctc

## Resumen

`st-soloni-114m-tdt-ctc` es un modelo de traducción automática del habla (speech translation, ST) de extremo a extremo desarrollado por VinyVan a partir del modelo base `RobotsMali/soloni-114m-tdt-ctc-v1`. Su tarea concreta es traducir audio en bambara (bm) directamente a texto en francés (fr), sin pasar por una transcripción intermedia intermedia explícita. Está pensado como línea base para investigación en traducción del habla en escenarios de bajos recursos.

El modelo tiene 114 millones de parámetros y se apoya en un encoder FastConformer con downsampling convolucional 8x y una cabecera híbrida RNNT-CTC adaptada a traducción. Se ha afinado sobre Jeli-ASR, un corpus de unas 30 horas de habla en bambara con traducciones al francés hechas por hablantes nativos, aunque solo 10 horas provienen de lingüistas profesionales. La relevancia actual radica en que cubre un par lingüístico poco representado (bambara-francés) con un modelo pequeño, desplegable en hardware modesto.

Su licencia es CC-BY-4.0, el repo ocupa 0,5 GB y la librería de referencia es NVIDIA NeMo. Los resultados declarados son modestos (BLEU 24,18 y WER 70,43 en decodificación TDT sobre Jeli-ASR test), lo que refleja tanto la dificultad del par como la calidad heterogénea de las traducciones de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder con downsampling convolucional 8x) + decoder híbrido RNNT-CTC adaptado a ST |
| Parametros totales | 114M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Bambara (bm) como entrada de audio, francés (fr) como salida de texto |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (.nemo / PyTorch), repo de 0,5 GB |

## Arquitectura y entrenamiento

El modelo emplea el encoder FastConformer, una variante de Conformer con downsampling convolucional separable en profundidad de factor 8x para reducir la secuencia de entrada. Aunque la arquitectura original es de reconocimiento automático del habla (ASR), aquí el decoder predice directamente tokens de texto en francés a partir de las características acústicas del audio en bambara, configurando un sistema E2E-ST con estructura híbrida RNNT-CTC (`EncDecHybridRNNTCTCBPEModel`).

El entrenamiento siguió un proceso en dos fases: primero, inicialización desde el checkpoint preentrenado `RobotsMali/soloni-114m-tdt-ctc-v1`, entrenado para ASR sobre Jeli-ASR y Kunkado; después, afinamiento sobre Jeli-ASR (30 horas de audio) con pares audio-francés. Se optimizó con AdamW, scheduler Noam, learning rate pico de 0,001 y 1.000 pasos de warmup. No se menciona uso de RLHF ni DPO. El código de afinamiento y las configuraciones están en `RobotsMali-AI/bambara-asr`.

## Capacidades

- Traducción automática del habla de bambara (audio) a francés (texto) de extremo a extremo.
- Reconocimiento del habla implícito como parte del pipeline ST (los pares de entrenamiento son audio-francés).
- Decodificación híbrida: modo CTC y modo TDT (Token-and-Duration Transducer).
- Inferencia mediante NeMo (`transcribe(...)`), con soporte de boosting de frases clave en la configuración.
- No dispone de tool calling, soporte de agentes, visión ni capacidades multimodales adicionales según la información disponible.
- Solo cubre los idiomas declarados (bm y fr); no hay soporte multilingüe más allá de ese par.

## Casos de uso

- Atención al público en servicios administrativos de Malí: conversión de audio en bambara a francés escrito para que el personal francófono atienda solicitudes sin intérprete.
- Subtitulado y traducción de contenidos divulgativos: generar subtítulos en francés para vídeos, charlas o podcasts en bambara.
- Investigación en ST de bajos recursos: servir de línea base reproducible para comparar técnicas en pares africanos, dado que incluye códigos y configuraciones de entrenamiento públicos.
- Evaluación de calidad de traducciones: uso como pre-anotador en corpus de habla en bambara con destino francés, revisando después por hablantes nativos.
- Sistemas de consulta acústica en educación: traducir grabaciones de aula en bambara a francés para su indexación y búsqueda textual.
- Exploración en dispositivos modestos: al ser de 114 M de parámetros y repo de 0,5 GB, es viable ejecutarlo en una GPU consumer para pruebas y prototipos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre Jeli-ASR test (par bm-fr):

| Benchmark | Decodificación | WER (%) ↓ | CER (%) ↓ | BLEU ↑ |
|---|---|---|---|---|
| Jeli-ASR Test | CTC | 73,90 | 55,98 | 17,28 |
| Jeli-ASR Test | TDT | 70,43 | 58,17 | 24,18 |

El autor no ha publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en GPU: al tratarse de un modelo de 114 M de parámetros, la VRAM estimada para fp32 es de aproximadamente 1-2 GB, y de menos de 1 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 3060, RTX 4090, A100, H100); las profesionales son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en modelos con 2 GB o más, dejando margen para audio y buffers.
- Despliegue: librería NVIDIA NeMo (`pip install nemo-toolkit['asr']`); no se documentan integraciones con Ollama, llama.cpp, vLLM o TGI. Requiere NeMo 2.5.0; con NeMo 2.7.x puede fallar por una incompatibilidad del esquema de decodificación (issue NVIDIA-NeMo/Speech#15658) y existe un parche publicado en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas por el autor. Como referencia contextual, el modelo base `RobotsMali/soloni-114m-tdt-ctc-v1` es el punto de partida y su preentrenamiento ASR, pero no hay datos de rendimiento comparados en la información disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VinyVan/st-soloni-114m-tdt-ctc | 114M | no disponible | bm → fr | CC-BY-4.0 | Hugging Face |
| RobotsMali/soloni-114m-tdt-ctc-v1 | 114M | no disponible | bm (ASR) | no disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- Es una línea base de investigación con traducciones de calidad heterogénea: solo 10 de las 30 horas provienen de lingüistas formados, lo que introduce ruido y varianza en el etiquetado.
- El propio autor advierte de que las traducciones son "amateur" y de alta varianza.
- Riesgo elevado de alucinación en segmentos largos o con ruido acústico, agravado por el tamaño reducido del modelo.
- Los valores de WER (70,43 %) y CER (55,98 %) son altos; la calidad de la salida en francés debe validarse en el caso de uso concreto.
- Restricción de idioma: solo bambara audio como entrada y francés texto como salida; no cubre otras variantes ni idiomas relacionados.
- La licencia CC-BY-4.0 permite uso comercial, pero obliga a atribución; conviene revisar las condiciones del dataset Jeli-ASR para usos derivados.
- Incompatibilidad conocida con NeMo 2.7.x al cargar el checkpoint; es necesario aplicar el parche descrito o fijar NeMo 2.5.0.
- No hay datos de evaluación fuera de Jeli-ASR, por lo que la generalización a otros dominios o acentos no está verificada.

## Enlaces

- Hugging Face: https://huggingface.co/VinyVan/st-soloni-114m-tdt-ctc
- Modelo base: https://huggingface.co/RobotsMali/soloni-114m-tdt-ctc-v1
- Dataset: https://huggingface.co/datasets/RobotsMali/jeli-asr
- Repositorio de entrenamiento: https://github.com/RobotsMali-AI/bambara-asr/
- Issue de compatibilidad NeMo: https://github.com/NVIDIA-NeMo/Speech/issues/15658
