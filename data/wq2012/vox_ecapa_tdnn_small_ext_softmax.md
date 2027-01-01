# wq2012/vox_ecapa_tdnn_small_ext_softmax

## Resumen

`vox_ecapa_tdnn_small_ext_softmax` es un modelo de extracción de embeddings de locutor (speaker verification y speaker recognition) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Implementa una arquitectura ECAPA-TDNN en su variante Small, escrita desde cero en JAX/Flax a partir de las publicaciones académicas de referencia (GE2E, Dr-Vectors, ATP y PFAS), y se publica como checkpoint de ablación dentro del FlaxSpeaker Ablation Zoo.

El modelo está entrenado sobre un subconjunto controlado de VoxCeleb1 (30 locutores, 750 enunciados) durante 1.000 pasos de gradiente, con el objetivo de proporcionar comparativas relativas reproducibles dentro del benchmark del proyecto. Genera embeddings de 192 dimensiones y utiliza similitud coseno para la verificación. Su relevancia radica en su reproducibilidad y en su papel como referencia controlada de ablación, no como sistema de producción.

Con 1.684.418 parámetros de inferencia (encoder más cabeza de scoring) y licencia Apache 2.0, es útil para experimentación en entornos CPU, pipelines de comparación de arquitecturas de speaker recognition y validación de implementaciones JAX/Flax. No está pensado para despliegues de producción en verificación de locutor a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (variante Small), backbone `ecapa_tdnn` con pooling temporal `asp` |
| Parametros totales | 1.684.418 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento). Metadatos del Hub: 1.690.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto). Se entrena con recortes variables de 90 a 180 frames |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo agnóstico de idioma; dependiente de los datos de entrenamiento en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Flax/JAX) |

## Arquitectura y entrenamiento

El modelo emplea una ECAPA-TDNN de tamaño Small con pooling temporal `asp` y un objetivo de entrenamiento de softmax extendido mixto (variante FlaxSpeaker: 0,50 row-softmax más 0,50 extended-set con un desplazamiento logit de -log N, distinta de la ecuación 2 del paper original). El frontend de audio está implementado en `flaxspeaker.AudioFrontend` como Mel natural-log de 80 dimensiones a 16 kHz con VAD por energía a nivel de frame y normalización CMVN; no utiliza `AutoFeatureExtractor` de Hugging Face. La salida es un embedding de 192 dimensiones y la verificación se realiza por similitud coseno.

El entrenamiento se ejecutó con 1.000 pasos de gradiente, mini-batches de 32 enunciados (8 locutores x 4 enunciados) y semilla 42, sobre 750 enunciados de 30 locutores extraídos de la partición de test de VoxCeleb1, lo que equivale a aproximadamente 42,67 épocas en una estación de trabajo con CPU. Se usan recortes variables U(90, 180) frames con máscara de validez exacta. El EER en dominio (VoxCeleb1) evoluciona desde 23,10 % (1-utt) / 18,80 % (3-utt) en el paso 400 hasta 22,40 % (1-utt) / 16,80 % (3-utt) en el paso 1000.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones a partir de audio de 16 kHz.
- Verificación de locutor mediante similitud coseno entre embeddings.
- Reconocimiento de locutor (identificación) mediante comparación contra una base de embeddings de referencia.
- Procesamiento compatible con audio mono a 16 kHz con frontend Mel de 80 dimensiones y VAD por energía.
- Entrenamiento con objetivo softmax extendido mixto y pooling temporal `asp`.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes, visión ni audio-a-texto.

## Casos de uso

- Validación reproducible de arquitecturas ECAPA-TDNN: usar el checkpoint como baseline controlado para comparar variantes de pooling, función de pérdida o frontend dentro del mismo benchmark FlaxSpeaker, con la ventaja de que el presupuesto de entrenamiento y los datos están documentados.
- Experimentación educativa con JAX/Flax en speaker verification: sirve para estudiar el pipeline completo (frontend Mel, backbone ECAPA-TDNN, pooling `asp`, scoring coseno) con un modelo pequeño que converge en CPU.
- Prototipado de sistemas de control de acceso por voz en entornos de laboratorio: con 30 locutores de referencia, permite construir demos end-to-end de verificación sin requerir GPU ni infraestructura cloud.
- Investigación sobre funciones de pérdida en speaker recognition: la variante `extended_set_softmax` con desplazamiento -log N permite analizar el efecto de objetivos de clasificación extendidos frente a funciones GE2E o Dr-Vectors.
- Benchmarking de frontends de audio: al incluir un frontend explícito (`flaxspeaker.AudioFrontend`) con VAD y CMVN, resulta adecuado para comparar variantes de preprocesado en condiciones controladas.
- Evaluación de técnicas de pooling temporal: el uso de `asp` permite estudiar el impacto de pooling basado en atención temporal respecto a pooling estadístico (media y varianza) en un régimen de bajos recursos.

## Benchmarks y rendimiento

Métricas reportadas por el autor en el entrenamiento (EER en dominio, VoxCeleb1 sobre el split de 30 locutores):

| Paso | EER 1-utt | EER 3-utt |
|---|---|---|
| 400 | 23,10 % | 18,80 % |
| 900 (knee) | 22,30 % | 17,20 % |
| 1000 (final) | 22,40 % | 16,80 % |

Pooling universal (Universal Pooled final): 25,10 % (1-utt) / 21,73 % (3-utt).

Para orientación, el autor cita valores de la literatura: ECAPA-TDNN en VoxCeleb2-dev alcanza aproximadamente 0,9 % de EER en la lista completa VoxCeleb1-O (Desplanques et al., 2020), y sistemas de menos de 1M de parámetros alrededor de 2 % (Wang et al., EfficientTDNN, 2022).

La desviación estándar entre semillas (0-2) del EER pooled 1-utt es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap del 95 % con 8.000 ensayos es de aproximadamente 0,8 %. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, del orden de decenas de megabytes para los pesos (1.684.418 parámetros en precisión estándar). No disponible dato exacto de memoria pico reportado.
- GPU recomendadas: no requiere GPU; el propio autor entrenó el checkpoint en una estación de trabajo con CPU. Cualquier GPU moderna ejecuta la inferencia sin problems.
- Cabida en GPU de consumo: sí, en cualquier GPU de consumo e incluso integrada, dado el tamaño del modelo.
- Opciones de despliegue: el modelo usa JAX/Flax vía la librería `flaxspeaker` (PyPI). No está confirmada la exportación a llama.cpp, Ollama, vLLM ni TGI, que no son aplicables a un modelo de audio de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vox_ecapa_tdnn_small_ext_softmax` | 1.684.418 | No aplica (audio) | 22,40 % EER 1-utt en dominio (30 locutores) | Apache 2.0 | Hugging Face `wq2012/vox_ecapa_tdnn_small_ext_softmax` |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la información | No aplica (audio) | ~0,9 % EER en VoxCeleb1-O completo | Licencia del paper no disponible | Reproducción en VoxCeleb2-dev, no este checkpoint |
| EfficientTDNN (Wang et al., 2022) | <1M | No aplica (audio) | ~2 % EER | No disponible | No disponible |

La diferencia de EER entre este checkpoint y los sistemas de referencia de la literatura se explica por la diversidad de locutores del entrenamiento (30 frente a 5.994 en VoxCeleb2-dev) y por el tamaño del corpus (750 enunciados frente a ~1,1M). El autor indica explícitamente que estos checkpoints no son modelos estado del arte.

## Limitaciones y advertencias

- Checkpoint de ablación entrenado sobre un subconjunto muy pequeño (30 locutores, 750 enunciados), no adecuado para producción en verificación de locutor.
- EER en dominio de 22,40 % (1-utt) y 16,80 % (3-utt), muy por encima de sistemas industriales (~0,9 % a 2 %).
- Sesgos potenciales derivados de la distribución de VoxCeleb1 y de sus 30 locutores de entrenamiento; el modelo puede degradarse significativamente con otros dominios, idiomas o condiciones acústicas.
- Riesgo de falsos positivos y falsos negativos elevado en entornos abiertos por la baja diversidad de locutores de entrenamiento.
- No es un producto soportado oficialmente por Google, pese a reimplementar algoritmos publicados por esa organización.
- No se ha reproducido a gran escala ninguno de los papers de referencia: el entrenamiento es sobre datos propios y su uso debe limitarse a comparaciones relativas dentro del benchmark FlaxSpeaker.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda no destinar pesos a producción en virtud de las limitaciones anteriores.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face; requiere `flaxspeaker.AudioFrontend` y el runtime JAX/Flax.
- No hay información sobre idiomas cubiertos ni sobre robustez frente a ruido, música o canales telefónicos.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/vox_ecapa_tdnn_small_ext_softmax
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección FlaxSpeaker principal: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub del proyecto: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper de referencia del checkpoint: https://arxiv.org/abs/2612.45261
