# wq2012/univ_ecapa_tdnn_base_ge2e

## Resumen

`univ_ecapa_tdnn_base_ge2e` es un modelo de reconocimiento de hablante (speaker verification y speaker recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos publicados de verificación de hablante. El modelo no es un producto oficial de Google: se construye únicamente a partir de los papers de GE2E, Dr-Vectors, ATP y PFAS, sin código ni datos propietarios.

La arquitectura es una ECAPA-TDNN de tamaño "base" con pooling temporal ASP, objetivo de entrenamiento GE2E softmax con centroides leave-one-out exactos y scorer de verificación por similitud coseno. Emite embeddings de hablante de 256 dimensiones y cuenta con 3.190.626 parámetros de inferencia (encoder más cabezas de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento). El repositorio pesa 0,1 GB y se distribuye en safetensors y msgpack nativo de Flax.

Su relevancia es acotada y conviene entenderla bien: se trata de un checkpoint de referencia entrenado hasta convergencia sobre un corpus pequeño y controlado (381 hablantes, 9.447 utterances de LibriSpeech, CN-Celeb2 y VoxCeleb1), no de un modelo de producción a escala industrial. Sirve como línea base reproducible en JAX para comparaciones relativas dentro del benchmark FlaxSpeaker, con resultados de EER documentados y trazabilidad de semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (`ecapa_tdnn`, variante `base`) con pooling temporal ASP |
| Parametros totales | 3.190.626 (encoder + cabezas de scoring; excluye clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre recortes de audio de 90 a 180 frames) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado con corpus multilingue: LibriSpeech en ingles, CN-Celeb2 en chino, VoxCeleb1 multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y msgpack nativo de Flax (`flax_model.msgpack`) |
| Dimension del embedding | 256 |
| Objetivo de entrenamiento | GE2E softmax (Wan et al. 2018, Eq. 6, centroides leave-one-out exactos) |
| Scorer de verificacion | Similitud coseno |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16 kHz, VAD por energia a nivel de frame y CMVN |
| Datos de entrenamiento | LibriSpeech + CN-Celeb2 + VoxCeleb1 (381 hablantes, 9.447 utterances) |
| Presupuesto de entrenamiento | 4.600 pasos x 32 utterances (~15,58 epocas), semilla 42 |

## Arquitectura y entrenamiento

El backbone es una ECAPA-TDNN de configuración base, una red convolucional temporal con módulos de agregación de estadísticas que combina capas TDNN con atención de canal y squeeze-excitation. Sobre ella se aplica un pooling temporal ASP (attentive statistics pooling) y se obtiene un embedding de 256 dimensiones. La verificación se realiza por similitud coseno entre embeddings, mientras que el entrenamiento usa la pérdida GE2E softmax con centroides leave-one-out exactos, tal como se describe en Wan et al. (2018).

El entrenamiento se ejecutó durante 4.600 pasos de gradiente con mini-batches de 32 utterances (8 hablantes x 4 utterances), lo que equivale a unas 15,58 épocas sobre las 9.447 utterances del pool de 381 hablantes, con una semilla fija de 42 y un calentamiento de 460 pasos. Se usaron recortes de longitud variable U(90, 180) frames con máscara de validez exacta. El autor documenta la convergencia: el EER universal agrupado pasó de 27,94 % (1 utterance) y 24,50 % (3 utterances) en el paso 400 a 17,25 % y 14,00 % en el paso 4.600. La desviación estándar entre semillas 0-2 del EER agrupado con 1 utterance es de 0,08 a 0,41 puntos absolutos, y el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene una semianchura de aproximadamente 0,8 puntos.

El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, sino un componente propio de `flaxspeaker.AudioFrontend` que calcula Mel log-natural de 80 dimensiones a 16 kHz, aplica detección de actividad de voz por energía y normalización CMVN. El modelo requiere `flaxspeaker >= 0.8.0` y se carga mediante la API de Python de la librería, desde el Hub o desde un directorio local.

## Capacidades

- Extracción de embeddings de hablante de 256 dimensiones a partir de audio a 16 kHz.
- Verificación de hablante (1:1) mediante similitud coseno entre embeddings.
- Reconocimiento de hablante (1:N) agrupando o comparando embeddings contra un conjunto de referencia.
- Evaluación con métricas estándar del dominio: EER, minDCF y ROC-AUC, con intervalos de confianza bootstrap.
- Funcionamiento en modo multi-utterance (evaluación con 1 y 3 utterances por hablante).
- Entrenamiento multi-dominio (inglés, chino y multilingüe) que le permite generalizar entre dominios de audio distintos.
- Integración nativa en JAX/Flax, lo que facilita su uso en pipelines diferenciables y su ejecución en CPU o aceleradores.
- No soporta tool calling, razonamiento multi-paso, visión, audio generativo ni modo thinking: es exclusivamente un extractor de características de audio.

## Casos de uso

- Verificación biométrica de acceso: el modelo genera un embedding del audio de entrada y lo compara por coseno contra el embedding de referencia del usuario, con un umbral calibrado a partir del EER documentado. Adecuado para prototipos y entornos controlados con pocos usuarios.
- Autenticación por voz en aplicaciones de banca o soporte telefónico: la ventana de 90 a 180 frames permite validar frases cortas, y el VAD por energía descarta segmentos sin habla antes de calcular el embedding.
- Diarización ligera de reuniones: agrupando embeddings de segmentos cortos con clustering por coseno se pueden separar interlocutores en grabaciones de pocos participantes, usando el modelo como extractor de características.
- Detección de locutor en pipelines de transcripción: etiquetar segmentos de audio con el hablante antes de pasarlos a un ASR, aprovechando que el modelo es independiente del idioma del contenido.
- Investigación reproducible en JAX: servir como línea base para comparar variantes de arquitectura, pooling o funciones de pérdida dentro del benchmark FlaxSpeaker, con semillas y presupuestos de entrenamiento documentados.
- Filtrado de datos de entrenamiento para modelos de voz: detectar y descartar utterances con hablantes duplicados o corruptos en un corpus, comparando embeddings contra un catálogo de referencia.
- Pruebas de regresión en CI de sistemas de audio: verificar que los embeddings de un conjunto fijo de audios se mantienen estables tras cambios en el frontend o en el código, usando el fingerprint de pérdida del paso 0 documentado por el autor.

## Benchmarks y rendimiento

Los datos publicados en la model card son de convergencia durante el entrenamiento, no una comparación formal con otros modelos. Se recogen a continuación tal como aparecen:

| Metrica | Paso 400 | Paso 4000 (rodilla) | Paso 4600 (final) |
|---|---|---|---|
| EER universal agrupado, 1 utterance | 27,94 % | 17,57 % | 17,25 % |
| EER universal agrupado, 3 utterances | 24,50 % | 14,50 % | 14,00 % |

Como referencia contextual, el autor cita que los sistemas ECAPA-TDNN publicados entrenados sobre VoxCeleb2-dev alcanzan aproximadamente 0,9 % de EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020), y que los sistemas con menos de un millón de parámetros rondan el 2 % (Wang et al., EfficientTDNN, 2022). Estas cifras no son resultados de este checkpoint, sino orientativas para situar la escala.

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K y similares no aplican a este dominio) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. Con 3,19 millones de parámetros en float32, los pesos ocupan unos 13 MB; el grueso del consumo proviene del frontend de audio y del buffer de frames, no del modelo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente. Una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está claramente sobredimensionado para estas tarjetas.
- Cabe en cualquier GPU de consumo e incluso en CPU: el autor entrenó el checkpoint en una estación de trabajo con CPU, lo que confirma la viabilidad de la inferencia en CPU.
- Opciones de despliegue: la vía nativa es la librería `flaxspeaker >= 0.8.0` sobre JAX/Flax. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de modelo de audio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_ecapa_tdnn_base_ge2e` (este) | 3,19 M | Recortes de 90-180 frames, 16 kHz | 17,25 % (1 utt) / 14,00 % (3 utt) en corpus de 381 hablantes | Apache 2.0 | Hugging Face, PyPI (`flaxspeaker`) |
| ECAPA-TDNN de Desplanques et al. | Del orden de decenas de millones (no disponible con precision) | No disponible | ~0,9 % en VoxCeleb1-O completo | No disponible | Pesos no necesariamente publicos |
| EfficientTDNN de Wang et al. | Menos de 1 M | No disponible | ~2 % (referencia citada por el autor) | No disponible | No disponible |

La comparación debe leerse con cautela: los EER de la literatura corresponden a entrenamiento sobre VoxCeleb2-dev (5.994 hablantes, ~1,1 millones de utterances), mientras que este checkpoint se entrena sobre 381 hablantes y 9.447 utterances. La diferencia de EER refleja principalmente la diversidad de hablantes del corpus, no una deficiencia arquitectónica. No se dispone de datos de otros modelos comparables en JAX/Flax en la información proporcionada.

## Limitaciones y advertencias

- El EER absoluto (17,25 % con 1 utterance) está lejos de los sistemas industriales. El propio autor lo atribuye a la baja diversidad de hablantes del corpus de entrenamiento (381 hablantes, máximo 25 utterances por hablante), no a la arquitectura.
- No es una reproducción a gran escala de los papers: es un checkpoint de referencia sobre corpus pequeño. No debe presentarse como estado del arte.
- No es un producto oficial de Google y no cuenta con soporte oficial.
- El frontend de audio es propietario de la librería (`flaxspeaker.AudioFrontend`), no un `AutoFeatureExtractor` de Hugging Face, lo que complica la integración con pipelines estándar del ecosistema Transformers.
- Requiere `flaxspeaker >= 0.8.0`; versiones anteriores no cargarán el checkpoint correctamente.
- Los idiomas soportados no están documentados formalmente, aunque el entrenamiento cubre inglés, chino y audio multilingüe.
- Riesgo de degradación en condiciones acústicas distintas a las del entrenamiento (ruido, reverberación, micrófonos lejanos) no cuantificado en la información disponible.
- Riesgo de sesgo por desequilibrio de hablantes y acentos en el corpus de entrenamiento; no se documentan análisis de equidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte explícitamente de que el modelo no está pensado para producción a escala industrial.
- No se han publicado datos de cuantización, por lo que no se puede garantizar el comportamiento en precisión reducida.
- El intervalo de confianza bootstrap al 95 % del EER tiene una semianchura de ~0,8 puntos, por lo que diferencias menores entre configuraciones no son significativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_ecapa_tdnn_base_ge2e
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
