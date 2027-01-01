# wq2012/ls_ecapa_tdnn_tiny_ge2e

## Resumen

`ls_ecapa_tdnn_tiny_ge2e` es un extractor de embeddings de voz (speaker embeddings) de 128 dimensiones implementado en JAX/Flax por el autor wq2012. Utiliza una arquitectura ECAPA-TDNN en su variante "tiny", con pooling temporal ASP (Attentive Statistics Pooling) y un objetivo de entrenamiento GE2E softmax con similitud coseno para la verificación de hablantes. El modelo forma parte del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos publicados de reconocimiento de hablantes (GE2E, Dr-Vectors, ATP y PFAS).

El checkpoint es un modelo de ablación a escala controlada: se entrenó sobre 5.788 enunciados de LibriSpeech correspondientes a 232 hablantes, durante 2.400 pasos (~13,27 épocas) en una estación de trabajo con CPU. No está pensado como modelo de producción ni como reproducción a gran escala de los resultados de los papers originales, sino como punto de referencia controlado para comparativas relativas dentro del zoo de ablación de FlaxSpeaker.

Su relevancia actual reside en que ofrece una implementación reproducible, entrenada y evaluada en un corpus abierto y pequeño, útil para validar infraestructura de entrenamiento JAX/Flax, estudiar la convergencia de ECAPA-TDNN y servir como baseline ligero (~627.000 parámetros de inferencia) en experimentos comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (variante tiny), pooling temporal ASP, cabecera GE2E softmax |
| Parametros totales | 629.600 (metadatos del Hub); 626.722 de inferencia (encoder + cabecera de puntuación, excluye pesos del clasificador de entrenamiento) |
| Parametros activos | No aplica (denso) |
| Longitud de contexto | No disponible (entrada de audio con recortes de 90 a 180 frames; ventana por segmento, sin contexto de largo plazo) |
| Tipos de cuantizacion | No disponible (se publican pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponibles (depende del contenido de LibriSpeech, inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ECAPA-TDNN en configuración tiny, con una dimensión de embedding de salida de 128 y pooling temporal de tipo ASP (Attentive Statistics Pooling, derivado de ATP). El frontend de audio se implementa en `flaxspeaker.AudioFrontend` y no es un `AutoFeatureExtractor` de Hugging Face: usa Mel de 80 dimensiones en escala logarítmica natural a 16.000 Hz, VAD basado en energía a nivel de frame y CMVN. La función de pérdida es GE2E softmax (Wan et al., 2018, Ec. 6, con centroides leave-one-out exactos), y la puntuación de verificación se realiza por similitud coseno. El checkpoint incluye pesos del encoder y de la cabecera GE2E (w, b); existen además cabeceras Dr-Vector y PFAS definidas en el proyecto.

El entrenamiento se realizó durante 2.400 pasos de gradiente (margen de seguridad `S_safe = X + 2 épocas`, warmup de 240 pasos) con mini-lotes de 32 enunciados (8 hablantes x 4 enunciados), lo que equivale a ~13,27 épocas sobre 5.788 enunciados de LibriSpeech procedentes de 232 hablantes (<= 25 enunciados por hablante), con semilla 42 en una estación de trabajo con CPU. Los recortes de entrenamiento fueron de longitud variable `U(90, 180)` frames con máscara de validez exacta (`variable_length_training: true`). La EER en dominio LibriSpeech evolucionó desde step 400 (17,57 % a 1 utt / 14,40 % a 3 utt) hasta step 2000 (11,37 % / 7,00 %) y step 2400 (11,63 % / 6,60 %); el pool universal final registró 20,55 % (1 utt) y 16,13 % (3 utt). La desviación estándar entre semillas 0-2 para EER pooled a 1 utt es de 0,08-0,41 % absoluto, con un intervalo de confianza bootstrap del 95 % (8.000 réplicas) de ~0,8 %.

## Capacidades

- Extracción de embeddings de voz de 128 dimensiones para tareas de verificación e identificación de hablantes (`feature-extraction`).
- Verificación de hablantes mediante similitud coseno entre embeddings.
- Identificación de hablantes (reconocimiento 1:N) usando los embeddings generados.
- Puntuación con cabeceras GE2E softmax; la librería también incluye cabeceras Dr-Vector y PFAS.
- Detección de actividad vocal (VAD) basada en energía de frame integrada en el frontend.
- Procesamiento en JAX/Flax, lo que permite despliegue con JIT y ejecución en CPU o aceleradores compatibles.
- No dispone de generación de texto, razonamiento, tool calling, visión ni capacidades multilingües documentadas.

## Casos de uso

- **Investigación en reconocimiento de hablantes**: el checkpoint sirve como baseline controlado y reproducible para comparar configuraciones de ECAPA-TDNN en el mismo corpus y semilla, gracias a la fijación de semilla 42 y a las métricas publicadas (EER, minDCF, ROC-AUC).
- **Validación de pipelines JAX/Flax**: permite comprobar que una instalación de `flaxspeaker` reproduce métricas esperadas (fingerprints de step-0 y `eval_results.json`) antes de escalar a entrenamientos mayores.
- **Prototipado de verificación biométrica en entornos de pocos recursos**: con ~627.000 parámetros de inferencia, el modelo puede ejecutarse en CPU para experimentos educativos o pruebas de concepto de verificación por voz con embeddings coseno.
- **Estudio de ablación de componentes**: al pertenecer al zoo de ablación, permite aislar el efecto de variaciones de arquitectura, pooling o función de pérdida frente a los flagships de FlaxSpeaker.
- **Generación de datasets etiquetados**: los embeddings permiten agrupar o caracterizar hablantes en conjuntos de audio anotados con LibriSpeech, VoxCeleb o CN-Celeb para validar preprocesamientos.
- **Benchmark de scoring**: con los archivos de resultados incluidos (intervalos bootstrap, variación entre semillas), se puede usar como referencia para calibrar umbrales y métricas en tareas de verificación.

## Benchmarks y rendimiento

| Metrica | Valor | Condicion |
|---|---|---|
| EER LibriSpeech (1 utt) | 11,63 % | step 2400 (final), in-domain |
| EER LibriSpeech (3 utt) | 6,60 % | step 2400 (final), in-domain |
| EER pooled universal (1 utt) | 20,55 % | step 2400 (final) |
| EER pooled universal (3 utt) | 16,13 % | step 2400 (final) |
| EER LibriSpeech (1 utt) | 11,37 % / 7,00 % (3 utt) | step 2000 (knee) |
| EER LibriSpeech (1 utt) | 17,57 % / 14,40 % (3 utt) | step 400 |
| Variacion entre semillas 0-2 (EER pooled 1 utt) | 0,08-0,41 % abs. | converged S_safe |
| IC bootstrap 95 % (8.000 ensayos) | ~0,8 % | half-width |

Como referencia orientativa publicada en la model card, sistemas ECAPA-TDNN entrenados sobre VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O completo (Desplanques et al., 2020), y sistemas sub-1M de parámetros ~2 % (Wang et al., EfficientTDNN, 2022). Este checkpoint no es comparable directamente porque se entrena sobre 232 hablantes de LibriSpeech en lugar de VoxCeleb2-dev (5.994 hablantes, ~1,1M de enunciados). Métricas declaradas: EER, minDCF y ROC-AUC (valores detallados no disponibles en la información proporcionada).

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; con 626.722 parámetros de inferencia en float32 son ~2,5 MB de pesos, y en float16 ~1,25 MB. El cuello de botella será el buffer del frontend de audio, no la memoria de pesos.
- **GPU recomendadas**: cualquier GPU con soporte JAX es suficiente; el modelo cabe en GPU consumer de gama baja (GTX 1650, RTX 3050 o superiores) y también en Apple Silicon (Metal/MPS con JAX) o TPU.
- **CPU**: el autor entrenó en una estación de trabajo con CPU, por lo que la inferencia en CPU es viable; CPU de gama media (4-8 núcleos) es suficiente.
- **Opciones de despliegue**: la librería nativa es `flaxspeaker` (PyPI); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. El despliegue típico es mediante `flaxspeaker` con JAX/JIT y el frontend `AudioFrontend`.
- **Latencia y throughput**: no disponibles. Dado el tamaño y la arquitectura convolucional/temporal, se espera baja latencia por segmento, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/ls_ecapa_tdnn_tiny_ge2e` | 626.722 (inferencia) | Segmentos de audio (recortes 90-180 frames) | 11,63 % (1 utt) / 6,60 % (3 utt) en LibriSpeech in-domain | Apache-2.0 | Hugging Face (FlaxSpeaker Ablation Zoo) |
| ECAPA-TDNN sobre VoxCeleb2-dev (Desplanques et al., 2020) | ~20,8M (referencia publicada) | Segmentos de audio; VoxCeleb1-O completo | ~0,9 % | No disponible en esta informacion | Referencia bibliografica |
| EfficientTDNN sub-1M (Wang et al., 2022) | <1M | No disponible | ~2 % | No disponible en esta informacion | Referencia bibliografica |
| Flagships FlaxSpeaker (6 modelos full-data) | No disponible en esta informacion | No disponible | No disponible | Apache-2.0 (segun coleccion) | Hugging Face (FlaxSpeaker Collection) |

La comparación directa no es equivalente en condiciones: los sistemas publicados usan corpus de entrenamiento con miles de hablantes, mientras que este checkpoint se entrena con 232 hablantes.

## Limitaciones y advertencias

- **No es producto oficial de Google**: la librería FlaxSpeaker y el checkpoint son reimplementaciones independientes basadas solo en papers publicados.
- **EER acotada por diversidad de hablantes**: los 232 hablantes de LibriSpeech limitan el rendimiento frente a sistemas entrenados con miles de hablantes; los EER absolutos no son competitivos con estado del arte industrial.
- **Riesgo de alucinación / falsos positivos**: al ser un modelo de similitud coseno, puede confundir hablantes acústicamente similares; la tasa de error debe calibrarse en el dominio de despliegue.
- **Sesgo de dominio**: entrenado en inglés (LibriSpeech) y VAD por energía; no hay garantía de rendimiento en otros idiomas, ruido de fondo, canales telefónicos o audio de larga duración.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial, pero el autor advierte explícitamente que este checkpoint es de ablación y no debe usarse en producción.
- **Frontend no estándar**: no es un `AutoFeatureExtractor` de Hugging Face; requiere `flaxspeaker.AudioFrontend`, lo que complica la integración directa con `transformers`.
- **Reproducción limitada**: los fingerprints y resultados dependen de recortes `U(90, 180)` y semilla 42; cambios en la configuración alteran las métricas.
- **No hay datos publicados** sobre latencia, throughput, cuantizaciones, soporte multiidioma ni rendimiento fuera de LibriSpeech/VoxCeleb/CN-Celeb.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_ecapa_tdnn_tiny_ge2e
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- arXiv asociado al modelo (referenciado en tags): https://arxiv.org/abs/2612.45261
