# wq2012/cn_conformer_small_pfas

## Resumen

`cn_conformer_small_pfas` es un extractor de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de verificación de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo recibe audio y devuelve un vector de 640 dimensiones que representa la identidad del hablante, pensado para tareas de verificación e identificación biométrica por voz.

Arquitectura Conformer de tamaño "small" con pooling temporal PFAS (Parameter-Free Attentive Scoring) y objetivo de entrenamiento Extended-Set Softmax combinado. Con solo 2.162.187 parámetros de inferencia (encoder más cabeza de scoring), es un modelo extremadamente compacto que cabe en cualquier hardware, incluso CPU. Se entrenó únicamente sobre CN-Celeb2 (119 hablantes, 2.909 utterances) durante 1.600 pasos, por lo que es un checkpoint de referencia para comparaciones controladas dentro del benchmark FlaxSpeaker, no un modelo de producción a gran escala.

Su relevancia es metodológica: demuestra que es posible reproducir recetas de speaker verification con herramientas open source (JAX/Flax) y publicar pesos en safetensors y msgpack, sirviendo como línea base reproducible y como ejemplo didáctico de arquitecturas Conformer aplicadas a audio. Los EER absolutos (22,20% en 1-utt sobre CN-Celeb2) reflejan la limitación de diversidad de hablantes del corpus de entrenamiento, no una debilidad del diseño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (small) con pooling temporal PFAS |
| Parametros totales | 2.162.187 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana fija; entrenado con recortes variables U(90, 180) frames y máscara de validez exacta |
| Tipos de cuantizacion | no disponible (pesos en safetensors y msgpack; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | no disponible (el modelo procesa audio; el corpus de entrenamiento es CN-Celeb2, en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax msgpack (`flax_model.msgpack`) |
| Dimension del embedding | 640 |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16 kHz, VAD por energía a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face) |
| Objetivo de entrenamiento | Extended-Set Softmax combinado (0,50 row-softmax + 0,50 extended-set con desplazamiento -log N; variante FlaxSpeaker, no la Eq. 2 del paper) |
| Scorer de verificación | PFAS-SN (atención de frames `shared_nonlinear` + ancla ATP global; 4 claves x (32 + 128)) |
| Datos de entrenamiento | CN-Celeb2 (119 hablantes, 2.909 utterances) |
| Presupuesto de entrenamiento | 1.600 pasos x 32 utterances (~17,60 épocas), semilla 42 |
| Libreria | flaxspeaker |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El backbone es un Conformer de configuración "small", una arquitectura híbrida que combina bloques de autoatención con convoluciones, adecuada para modelar dependencias locales y globales en secuencias de audio. Sobre el encoder se aplica un pooling temporal PFAS, que agrega los frames en un único embedding de 640 dimensiones mediante atención sin parámetros adicionales (4 claves de 32 y 128 dimensiones) y un ancla ATP global. La verificación se realiza con el scorer PFAS-SN, una extensión del PFAS original que añade atención de frames no lineal compartida.

El entrenamiento usa el objetivo Extended-Set Softmax combinado (mitad row-softmax, mitad extended-set con desplazamiento -log N), una variante propia de FlaxSpeaker respecto a la formulación del paper, e incorpora recortes de longitud variable U(90, 180) frames con máscara de validez exacta. Se entrenó durante 1.600 pasos (32 utterances por lote, 8 hablantes x 4 utterances) sobre CN-Celeb2, alcanzando convergencia en un corpus pequeño. El fingerprint de pérdida en el paso 0 (2,0584) coincide con el checkpoint archivado, lo que permite reproducibilidad exacta con el código actual. No se documenta uso de RLHF ni DPO, algo esperable en un modelo de embeddings y no generativo.

## Capacidades

- Extracción de embeddings de hablante de 640 dimensiones a partir de audio a 16 kHz.
- Verificación de hablante (1:1): comparación de dos utterances mediante el scorer PFAS-SN.
- Identificación de hablante (1:N): búsqueda del hablante más probable en un conjunto de referencia.
- Evaluación con métricas estándar de la tarea: EER, minDCF y ROC-AUC.
- Soporte de evaluación con múltiples utterances por hablante (1-utt y 3-utt), con mejora de EER al agregar más muestras.
- Compatible con los datasets de referencia LibriSpeech, CN-Celeb y VoxCeleb para evaluación cruzada.
- No soporta generación de texto, tool calling, agentes, visión ni audio generativo: es un modelo de feature extraction puro.
- Capacidades multilingües: no documentadas formalmente; el entrenamiento es exclusivamente en chino (CN-Celeb2).

## Casos de uso

- Verificación biométrica por voz en aplicaciones de control de acceso: el modelo genera un embedding de 640 dimensiones por utterance y el scorer PFAS-SN compara la muestra contra el perfil registrado; su tamaño de 2,16 M parámetros permite ejecutarlo en dispositivos con recursos limitados.
- Identificación de hablante en grabaciones de reuniones o llamadas: indexar embeddings de cada segmento y buscar el hablante más cercano en una base de referencia, útil para diarización asistida o etiquetado de transcripciones.
- Detección de locutor en pipelines de atención al cliente: verificar que quien llama es el titular registrado antes de dar acceso a información sensible, con coste computacional mínimo en CPU.
- Benchmark y validación de recetas de entrenamiento: servir como línea base reproducible (semilla 42, fingerprint de pérdida documentado) para comparar variantes de arquitectura, pooling u objetivos de pérdida dentro del ecosistema FlaxSpeaker.
- Investigación en JAX/Flax: ejemplo funcional de implementación de Conformer y PFAS en JAX, reutilizable como punto de partida para experimentos de speaker recognition sin depender de frameworks propietarios.
- Evaluación cruzada de dominio: medir la degradación de EER al pasar de CN-Celeb2 a VoxCeleb o LibriSpeech, lo que permite estudiar robustez y sesgos de dominio en corpus pequeños.
- Prototipado educativo: demostrar el flujo completo de un sistema de verificación de hablante (frontend de audio, encoder, pooling, scoring) con pesos abiertos y licencia permisiva.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre CN-Celeb2 (in-domain), a lo largo del entrenamiento:

| Punto de entrenamiento | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 25,10% | 23,50% |
| Paso 1400 (knee) | 23,43% | 22,40% |
| Paso 1600 (final) | 22,20% | 20,70% |
| Universal Pooled final | 27,65% | 25,47% |

Notas de fiabilidad: la desviación estándar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41% absoluto, y el intervalo de confianza bootstrap al 95% con 8.000 ensayos tiene una semianchura de ~0,8%. Como referencia externa, la model card cita ECAPA-TDNN sobre VoxCeleb2-dev con ~0,9% EER en VoxCeleb1-O y sistemas sub-1M con ~2%, pero advierte que no son comparables por la diferencia de corpus de entrenamiento (119 hablantes frente a 5.994).

No se han publicado resultados de benchmarks adicionales (minDCF, ROC-AUC) en la información disponible más allá de la mención en `eval_results.json`.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en FP32; el checkpoint completo ocupa 0,1 GB en el repositorio.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo se entrenó en una estación de trabajo con CPU, por lo que la inferencia en CPU es viable.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050, RTX 4090, e incluso en Raspberry Pi o dispositivos embebidos con JAX.
- Opciones de despliegue: JAX/Flax nativo a través de la librería `flaxspeaker` (PyPI); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño (2,16 M parámetros) y el frontend de 80 Mel a 16 kHz, se espera latencia de milisegundos por utterance en CPU moderna, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cn_conformer_small_pfas | 2,16 M | recortes U(90, 180) frames | 22,20% (1-utt, CN-Celeb2) | Apache 2.0 | Hugging Face, PyPI |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20 M (típico) | utterances completas | ~0,9% (VoxCeleb1-O) | varía según implementación | diversas implementaciones |
| EfficientTDNN (Wang et al., 2022) | <1 M | utterances completas | ~2% (VoxCeleb1-O) | varía según implementación | paper |

La comparación directa no es equitativa: los sistemas de referencia se entrenan sobre VoxCeleb2-dev (5.994 hablantes, ~1,1 M utterances), mientras que este checkpoint usa 119 hablantes y 2.909 utterances. La model card lo advierte explícitamente y sitúa el modelo como referencia relativa dentro del benchmark FlaxSpeaker.

## Limitaciones y advertencias

- EER absoluto elevado (22,20% en 1-utt) por la baja diversidad de hablantes del corpus de entrenamiento; no es apto como sistema de producción sin reentrenamiento a mayor escala.
- Entrenado exclusivamente con CN-Celeb2 (chino); el comportamiento en otros idiomas o acentos no está documentado.
- Sesgos potenciales derivados del corpus: desequilibrio de género, edad y condiciones de grabación de los 119 hablantes de CN-Celeb2.
- Riesgo de falsos positivos/negativos en verificación biométrica; no debe usarse como único factor de autenticación en entornos de seguridad crítica.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face: requiere usar `flaxspeaker.AudioFrontend` con los parámetros exactos de VAD y CMVN del `config.json`.
- La variante de pérdida Extended-Set Softmax no reproduce la Eq. 2 del paper original, lo que complica la comparación directa con resultados publicados.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que no es un producto oficial de Google y no ofrece garantías.
- El modelo no genera texto ni soporta tool calling; cualquier intento de usarlo como LLM fallará.
- El checkpoint está entrenado para convergencia en un corpus pequeño; los resultados no escalan automáticamente a otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/cn_conformer_small_pfas
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
