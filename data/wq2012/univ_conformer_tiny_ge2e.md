# wq2012/univ_conformer_tiny_ge2e

## Resumen

`univ_conformer_tiny_ge2e` es un modelo de extracción de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo toma audio de 16 kHz y produce un vector de 128 dimensiones que representa la identidad del hablante, pensado para tareas de verificación e identificación de hablante mediante similitud coseno.

Se trata de un checkpoint de ablación de la "Tier 1 Controlled Zoo" del proyecto: está entrenado sobre un subconjunto controlado de 381 hablantes y 9.447 enunciados (LibriSpeech, CN-Celeb2 y VoxCeleb1), no sobre los corpus completos. Es relevante como referencia reproducible y ligera (693.126 parámetros de inferencia) para comparaciones controladas dentro del benchmark FlaxSpeaker, no como modelo de producción.

La arquitectura es un Conformer en configuración "tiny" con pooling temporal atento (ATP) y objetivo de entrenamiento GE2E softmax, distribuido en formato safetensors y utilizable a través de la librería `flaxspeaker`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante tiny) con pooling temporal ATP |
| Parametros totales | 693.126 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio variable; crops de entrenamiento de 90-180 frames) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en safetensors en precisión nativa) |
| Idiomas soportados | No disponible (modelo agnóstico al idioma; entrenado con datos en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye además `flax_model.msgpack` nativo de Flax) |

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer en tamaño "tiny" que procesa características Mel de 80 dimensiones en logaritmo natural a 16 kHz, con VAD por energía a nivel de frame y CMVN aplicado mediante `flaxspeaker.AudioFrontend` (no un `AutoFeatureExtractor` de Hugging Face). Sobre el encoder se aplica un pooling temporal atento (ATP, tomado de un paper de identificación de idioma) que agrega la secuencia en un vector de 128 dimensiones. La verificación se realiza por similitud coseno entre embeddings.

El entrenamiento usa el objetivo GE2E softmax (Wan et al. 2018, Eq. 6, con centroides exactos leave-one-out) durante 4.600 pasos con batches de 32 enunciados (8 hablantes x 4 enunciados), lo que equivale a unas 15,58 épocas sobre 9.447 enunciados de 381 hablantes, con semilla 42 y un margen de seguridad de 2 épocas. Se usaron crops de longitud variable U(90, 180) frames con máscara de validez exacta. El EER agrupado (pooled) pasó de 25,04 % (1 utterance) / 21,43 % (3 utterances) en el paso 400 a 16,93 % / 13,03 % en el paso 4.600, con convergencia alcanzada en el corpus pequeño. No se menciona RLHF ni DPO.

## Capacidades

- Extracción de embeddings de hablante de 128 dimensiones a partir de audio de 16 kHz.
- Verificación de hablante (1:1) mediante similitud coseno entre embeddings.
- Identificación de hablante (1:N) comparando contra un galería de embeddings.
- Agrupación y diarización básica por similitud de embeddings.
- Procesamiento de audio de longitud variable con VAD integrado por energía.
- Inferencia en JAX/Flax mediante la librería `flaxspeaker`.
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües de texto.

## Casos de uso

- Verificación biométrica en aplicaciones de acceso: comparar el embedding del audio de entrada con el embedding de referencia del usuario mediante similitud coseno, útil en prototipos de control de acceso con umbral calibrado.
- Benchmarking reproducible de arquitecturas de speaker recognition: el checkpoint sirve como punto de referencia fijo en tablas de ablación dentro del FlaxSpeaker Zoo, permitiendo comparar variantes (Conformer vs otros backbones, GE2E vs Dr-Vectors vs PFAS) bajo condiciones idénticas.
- Investigación académica sobre funciones de pérdida: al estar entrenado con GE2E softmax y centroides leave-one-out exactos, permite estudiar el efecto de la función de pérdida en el EER con un coste computacional mínimo.
- Experimentos de destilación o inicialización: sus 693.126 parámetros lo hacen adecuado como punto de partida para modelos más pequeños o para estudiar el escalado de parámetros en tareas de hablante.
- Clasificación de segmentos cortos en pipelines de audio: con VAD incorporado, puede preprocesar y generar embeddings de segmentos de voz para tareas downstream de clustering o búsqueda por similitud.
- Validación de infraestructura JAX/Flax: útil para verificar que un entorno de despliegue con `flaxspeaker` reproduce las métricas archivadas en `eval_results.json` antes de pasar a los checkpoints completos.
- Análisis de dominio cruzado: al estar entrenado con datos de tres dominios (LibriSpeech, CN-Celeb2, VoxCeleb1), permite estudiar el comportamiento de embeddings en condiciones acústicas y lingüísticas diversas.

## Benchmarks y rendimiento

Resultados reportados en la model card (EER agrupado en el conjunto de validación del corpus controlado de 381 hablantes):

| Metrica | Paso 400 | Paso 4000 (rodilla) | Paso 4600 (final) |
|---|---|---|---|
| EER pooled 1-utt | 25,04 % | 17,34 % | 16,93 % |
| EER pooled 3-utt | 21,43 % | 13,07 % | 13,03 % |

Notas de estabilidad: la desviación estándar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap del 95 % con 8.000 ensayos tiene una semianchura de ~0,8 %. Como referencia orientativa, la model card cita ~0,9 % EER para ECAPA-TDNN entrenado en VoxCeleb2-dev y ~2 % para sistemas sub-1M parámetros (EfficientTDNN), pero estos no son resultados de este checkpoint. El resto de métricas declaradas en los tags (min_dcf, roc_auc) no tienen valores publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 500 MB en precisión nativa, dado el tamaño de 693.126 parámetros; dominada por el audio de entrada y los buffers de activación.
- GPU recomendadas: cualquier GPU con soporte JAX, incluidas RTX 3090/4090, A100, H100; también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en CPU; el autor entrenó el checkpoint en una estación de trabajo CPU.
- Opciones de despliegue: librería `flaxspeaker` (JAX/Flax); no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de audio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_tiny_ge2e` | 693.126 | Audio variable; 381 hablantes, 9.447 enunciados | EER pooled 16,93 % (1-utt) / 13,03 % (3-utt) en corpus controlado | Apache 2.0 | Hugging Face, JAX/Flax |
| ECAPA-TDNN (referencia citada) | No disponible | VoxCeleb2-dev (5.994 hablantes, ~1,1M enunciados) | ~0,9 % EER en VoxCeleb1-O | No disponible | No disponible |
| EfficientTDNN (Wang et al., 2022) | Sub-1M | No disponible | ~2 % EER | No disponible | No disponible |
| Otros checkpoints de FlaxSpeaker Ablation Zoo | Varios (colección de 55 modelos) | Mismo corpus controlado | Variables según configuración | Apache 2.0 | Hugging Face |

Los dos últimos son referencias citadas en la model card, no modelos directamente comparables en condiciones idénticas; la comparativa relevante es dentro de la colección FlaxSpeaker.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google; es una reimplementación independiente en JAX/Flax.
- Entrenado solo con 381 hablantes (≤25 enunciados por hablante), por lo que el EER absoluto está acotado por la diversidad de hablantes y no es competitivo con sistemas industriales entrenados con miles de hablantes.
- Diseñado para comparaciones relativas controladas, no para uso en producción según la propia model card.
- El frontend de audio es `flaxspeaker.AudioFrontend`, no un `AutoFeatureExtractor` estándar de Hugging Face; esto complica la integración con pipelines estándar.
- Los crops de longitud variable U(90, 180) y la máscara de validez afectan a la reproducibilidad; la model card documenta que solo con crops U(90, 180) se reproduce la huella de pérdida archivada.
- Riesgo de sesgo por los dominios de entrenamiento (inglés y chino, tres corpus concretos) y posible degradación en otras lenguas o condiciones acústicas.
- El intervalo de confianza bootstrap del EER (~0,8 % de semianchura) limita la granularidad de las conclusiones comparativas.
- Licencia Apache 2.0 permite uso comercial con atribución, pero la naturaleza de checkpoint de ablación desaconseja su uso en producción.
- Los idiomas soportados no están documentados formalmente.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_conformer_tiny_ge2e
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección FlaxSpeaker principal: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
