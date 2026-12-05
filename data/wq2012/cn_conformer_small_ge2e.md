# wq2012/cn_conformer_small_ge2e

## Resumen

`cn_conformer_small_ge2e` es un modelo de verificación e identificación de hablante (speaker verification/recognition) desarrollado por el autor independiente wq2012 dentro del proyecto FlaxSpeaker. No es un modelo generativo de lenguaje, sino un extractor de embeddings de hablante: recibe audio y produce un vector de 192 dimensiones que representa la identidad vocal de la persona que habla, de modo que dos fragmentos del mismo hablante quedan próximos en el espacio de embeddings según similitud coseno.

El modelo combina un backbone Conformer de tamaño pequeño con pooling temporal atento (ATP) y se entrena con la función de pérdida GE2E softmax, siguiendo las recetas de los papers GE2E, Dr-Vectors, ATP y PFAS. Es una reimplementación desde cero en JAX/Flax, sin código ni datos propietarios, y se distribuye con licencia Apache 2.0. Cuenta con 2.029.894 parámetros de inferencia (encoder más cabeza de scoring), un tamaño muy reducido que lo hace apto para entornos con recursos limitados.

Su relevancia es fundamentalmente metodológica y de referencia: se trata de un checkpoint entrenado hasta convergencia sobre un corpus pequeño y abierto (CN-Celeb2, 119 hablantes, 2.909 utterances) para servir como punto de comparación controlado dentro del benchmark FlaxSpeaker, no como un sistema de nivel estado del arte. El autor advierte explícitamente que los EER absolutos están acotados por la diversidad de hablantes del entrenamiento y que no debe compararse con sistemas industriales entrenados sobre VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atento (ATP) |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable; entrenamiento con recortes de 90 a 180 frames) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y msgpack; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (el corpus de entrenamiento es CN-Celeb2, de habla china, pero no se declaran idiomas oficiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El backbone es un Conformer de configuración small, una arquitectura híbrida que combina bloques de autoatención con convoluciones depthwise para capturar dependencias locales y globales en la secuencia de features acústicas. Sobre la salida del encoder se aplica un pooling temporal atento (ATP), tomado de un paper de identificación de idioma y reutilizado aquí como cabeza de agregación. La representación resultante es un embedding de 192 dimensiones, y la verificación se realiza por similitud coseno entre embeddings. El frontend de audio es propio de la librería FlaxSpeaker: Mel logarítmico natural de 80 dimensiones a 16 kHz, VAD a nivel de frame basado en energía y normalización CMVN, y no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento usa la pérdida GE2E softmax (Wan et al. 2018, ecuación 6) con centroides leave-one-out exactos, y se realizó sobre CN-Celeb2 únicamente: 119 hablantes y 2.909 utterances, con mini-batches de 32 utterances (8 hablantes x 4 utterances). Se ejecutaron 1.600 pasos de gradiente (unos 17,60 epochs), con warmup de 160 pasos y semilla 42, sobre una estación de trabajo con CPU. Los recortes de audio en entrenamiento fueron de longitud variable U(90, 180) frames con máscara de validez exacta; el checkpoint publicado se corresponde con esa configuración y reproduce las métricas archivadas. No se documenta RLHF, DPO ni decodificación especulativa, ya que no es un modelo generativo.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio.
- Verificación de hablante (1:1): decidir si dos fragmentos de audio pertenecen al mismo hablante mediante similitud coseno.
- Identificación de hablante (1:N): comparar un embedding contra una galería de referencia.
- Scoring con puntuaciones coseno y cabezas auxiliares GE2E, Dr-Vector y PFAS incluidas en los pesos.
- Funcionamiento con audio de duración variable gracias al pooling atento y a la máscara de validez.
- Evaluación multi-dominio: el repo incluye métricas sobre CN-Celeb2, VoxCeleb y un subconjunto de 10 hablantes de VoxCeleb1-O.
- No soporta generación de texto, tool calling, agentes, visión ni audio-a-texto; no es un modelo de lenguaje.

## Casos de uso

- Verificación biométrica de acceso: comparar el embedding de una frase de voz con el enrolment del usuario para autenticación de baja seguridad, aprovechando el tamaño reducido del modelo (2 M de parámetros) para ejecución en CPU.
- Deduplicación de locutores en archivos de audio: extraer embeddings de segmentos y agrupar por similitud coseno para consolidar voces en un corpus de entrevistas o llamadas.
- Diarización ligera como componente auxiliar: usar los embeddings como feature de hablante dentro de un pipeline de segmentación y clustering.
- Control de calidad de datasets de voz: detectar utterances mal etiquetadas comparando el embedding con el centroide del hablante declarado.
- Benchmark de referencia en investigación: servir como baseline reproducible de 2 M de parámetros para comparar variantes de arquitectura, pooling o pérdida dentro de FlaxSpeaker.
- Prototipado en JAX/Flax: integrar el modelo en flujos de investigación que ya usan JAX, con pesos en safetensors o msgpack y configuración completa en `config.json`.
- Filtrado de locutores en pipelines de ASR: descartar segmentos de hablantes no objetivo antes de transcribir, reduciendo coste computacional.

## Benchmarks y rendimiento

Los datos disponibles son EER (Equal Error Rate) en dominio CN-Celeb2 a lo largo del entrenamiento, con 1 utterance y 3 utterances de enrolment:

| Punto de entrenamiento | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 23,50 % | 19,50 % |
| Paso 1400 (knee) | 22,77 % | 19,00 % |
| Paso 1600 (final) | 21,93 % | 17,50 % |
| Universal Pooled final | 25,68 % | 21,23 % |

El repo incluye además `eval_results.json` con minDCF, ROC-AUC, intervalos de confianza bootstrap al 95 % (8.000 ensayos, semiancho aproximado de 0,8 %) y resultados sobre un subconjunto de 10 hablantes de VoxCeleb1-O, pero los valores concretos no se detallan en la información proporcionada. La desviación estándar entre semillas 0-2 del EER pooled 1-utt es de 0,08 a 0,41 % absoluto. Como referencia externa, el autor cita ECAPA-TDNN sobre VoxCeleb2-dev con ~0,9 % EER en VoxCeleb1-O y sistemas de menos de 1 M de parámetros con ~2 % (EfficientTDNN), sin que sean comparables directamente por la diferencia de corpus.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para los 2,03 M de parámetros; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizó en CPU. Cualquier GPU moderna (RTX 3060 o superior, A100, H100) acelera la inferencia por lotes.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: librería `flaxspeaker >= 0.8.0` (PyPI) sobre JAX/Flax; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos | EER referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cn_conformer_small_ge2e` | 2,03 M | CN-Celeb2 (119 hablantes) | 21,93 % 1-utt (CN-Celeb2) | Apache 2.0 | Hugging Face + PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la ficha | VoxCeleb2-dev (~1,1 M utterances) | ~0,9 % en VoxCeleb1-O | según implementación | implementaciones de terceros |
| EfficientTDNN (Wang et al., 2022) | < 1 M | VoxCeleb2-dev | ~2 % | según implementación | implementaciones de terceros |

La comparación no es directa: los sistemas de referencia se entrenan sobre corpus con miles de hablantes, mientras que este checkpoint lo hace sobre 119. El propio autor indica que está pensado para comparaciones relativas controladas dentro del benchmark FlaxSpeaker.

## Limitaciones y advertencias

- EER absoluto alto (21,93 % en 1-utt sobre CN-Celeb2) por la baja diversidad de hablantes del entrenamiento; no apto como sistema de producción de verificación biométrica.
- Entrenado solo con CN-Celeb2 (119 hablantes, 2.909 utterances); el rendimiento en otros idiomas, acentos o condiciones acústicas no está garantizado.
- No es un producto oficial de Google; es una reimplementación independiente basada en papers publicados.
- El frontend de audio es específico de FlaxSpeaker (Mel 80 dims, VAD por energía, CMVN) y no es compatible con `AutoFeatureExtractor` de Hugging Face; requiere la librería `flaxspeaker`.
- Riesgo de falsos positivos y negativos en verificación; debe calibrarse el umbral de similitud coseno para cada dominio.
- Sesgos demográficos y de canal no evaluados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente presentarlo como estado del arte.
- El checkpoint está entrenado hasta convergencia con margen de seguridad de 2 epochs; cambios en el pipeline de recortes pueden alterar las métricas reproducidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/cn_conformer_small_ge2e
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
