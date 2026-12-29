# wq2012/univ_conformer_small_dr_vectors

## Resumen

`univ_conformer_small_dr_vectors` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). Su proposito es transformar fragmentos de audio de voz en vectores de 192 dimensiones que permiten verificar o identificar hablantes mediante comparacion por similitud.

Se trata de un checkpoint de ablacion controlada orientado a reproducir tablas comparativas de articulo cientifico, no un modelo de produccion. El modelo tiene 2.088.007 parametros de inferencia (encoder Conformer de tamano pequeno con pooling atencional temporal ATP y cabeza de scoring Dr-Vector) y fue entrenado sobre un corpus controlado de 381 hablantes con 9.447 enunciados procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1.

Es relevante para investigadores que necesitan checkpoints ligeros, completamente reproducibles y entrenables en CPU para comparar variantes de arquitectura, funcion de perdida y pooling en tareas de verificacion de hablante con metricas controladas (EER, minDCF, ROC-AUC).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal atencional (ATP) y cabeza de scoring Dr-Vector |
| Parametros totales | 2.088.007 (encoder + cabeza de scoring; excluye pesos clasificadores solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de longitud variable; entrenado con recortes de 90 a 180 frames mel a 16 kHz |
| Tipos de cuantizacion | No disponible (pesos en safetensors/Flax; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | No disponible (idioma agnostico para embeddings de hablante; datos de entrenamiento en ingles, chino y multilingue segun VoxCeleb/CN-Celeb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Flax/JAX) |

## Arquitectura y entrenamiento

La arquitectura es un Conformer de tamano pequeno, un modelo hibrido que combina bloques de autoatencion y convoluciones para modelar audio. Sobre el encoder se aplica un pooling temporal atencional (ATP, tomado prestado del articulo de identificacion de idioma arXiv:2202.12163) para agregar la secuencia temporal en una representacion de hablante de 192 dimensiones. La fase de entrenamiento emplea una perdida Blend Extended-Set Softmax variante de FlaxSpeaker (0,50 row-softmax + 0,50 extended-set con un desplazamiento de logit -log N, distinta de la Eq. 2 del articulo original). La verificacion se realiza con un scorer Dr-Vector reducido: sin separacion base/side-info, con capas ocultas (128, 64) ReLU + LayerNorm y peso residual fijo de 0,25. El frontend de audio usa 80 Mel natural-log a 16 kHz, VAD a nivel de frame por energia y CMVN.

El entrenamiento se realizo durante 4.600 pasos con lote de 32 enunciados (8 hablantes x 4 enunciados), equivalentes a unas 15,58 epocas sobre 9.447 enunciados de 381 hablantes, con semilla 42 y en una estacion de trabajo de CPU. El progreso del EER pooled universal fue de 27,12% (1 utterance) / 24,90% (3 utterances) en el paso 400 hasta 19,43% / 15,13% en el paso 4.600. Se documenta una desviacion estandar entre semillas 0-2 de 0,08-0,41% absoluto en EER pooled con 1 utterance y un intervalo bootstrap del 95% de aproximadamente 0,8% (8.000 ensayos).

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio de voz a 16 kHz.
- Verificacion de hablante (speaker verification): comparar similitud entre dos embeddings.
- Identificacion de hablante (speaker recognition): asignar un audio a un conjunto de hablantes de referencia.
- Pooling temporal atencional (ATP) que agrega informacion de frames con ponderacion aprendida.
- Scoring con Dr-Vector para combinar similitud de embeddings con una red residual entrenada.
- Pipeline de evaluacion con metricas EER, minDCF y ROC-AUC.
- Inferencia en JAX/Flax sobre CPU, sin necesidad de GPU.
- No dispone de generacion de texto, vision, tool calling, agentes ni capacidades linguisticas generativas.

## Casos de uso

- Investigacion comparativa de arquitecturas: usar el checkpoint como referencia controlada (semilla fija, presupuesto de pasos fijo) para comparar variantes de encoder, pooling o funcion de perdida en condiciones equivalentes.
- Ablaciones academicas de pooling y perdidas: replicar tablas comparativas del articulo sustituyendo ATP por pooling estadistico o Extended-Set Softmax por Softmax simple, manteniendo identico el split y el presupuesto de entrenamiento.
- Prototipos rapidos de verificacion de hablante en CPU: montar un pipeline minimo de extraccion de embeddings y comparacion por coseno para validar ideas sin acceso a GPU.
- Generacion de datasets etiquetados de speakers embeddings: procesar lotes de audio para almacenar vectores de 192 dimensiones como caracteristicas para tareas posteriores (clustering, analisis forense de voz de baja escala).
- Pruebas de regresion del propio framework FlaxSpeaker: util como checkpoint de referencia para confirmar que el codigo de entrenamiento/evaluacion reproduce los valores archivados (fingerprints de paso 0 y metricas en `eval_results.json`).
- Base para transferencia a dominios concretos: partir de este encoder pequeno y hacer fine-tuning sobre un corpus especifico de 50-500 hablantes cuando los recursos de calculo son limitados.
- Evaluacion de pipelines de audio frontend: comprobar el impacto de cambios en VAD, CMVN o configuracion Mel midiendo la variacion de EER sobre el split controlado.

## Benchmarks y rendimiento

Metricas reportadas en el propio model card del checkpoint (EER pooled universal, en el split controlado de 381 hablantes):

| Metrica | Paso 400 | Paso 4000 | Paso 4600 (final) |
|---|---|---|---|
| EER 1-utterance | 27,12% | 19,49% | 19,43% |
| EER 3-utterance | 24,90% | 14,93% | 15,13% |

Referencias orientativas mencionadas en el model card (no evaluadas con esta implementacion):

| Modelo | Entrenamiento | EER en lista completa VoxCeleb1-O |
|---|---|---|
| ECAPA-TDNN (Desplanques et al., 2020) | VoxCeleb2-dev (~5.994 hablantes, ~1,1M utterances) | ~0,9% |
| EfficientTDNN (Wang et al., 2022), <1M parametros | VoxCeleb2-dev | ~2% |
| `univ_conformer_small_dr_vectors` (este) | 381 hablantes, 9.447 utterances | No comparable directamente (corpus propio) |

No se han publicado resultados de benchmarks adicionales (ROC-AUC, minDCF) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo tiene 2.088.007 parametros en precision completa (unos 8 MB en float32) y el repositorio ocupa 0,1 GB, por lo que cabe en cualquier GPU consumer de los ultimos 10 anos incluso en cuantizacion no aplicada.
- GPU recomendadas: no necesita GPU; fue entrenado y evaluado en CPU. Cualquier GPU (RTX 3060 o superior) acelerara la inferencia si fuese necesario procesar grandes lotes.
- Cabe en GPU consumer sin problemas, y tambien en CPU y en dispositivos embebidos con JAX en modo CPU.
- Opciones de despliegue: la libreria oficial es `flaxspeaker` (PyPI), escrita en JAX/Flax. No se documentan exportaciones a ONNX, vLLM, llama.cpp, Ollama o TGI (estas herramientas orientadas a LLM no aplican a este modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_small_dr_vectors` (este) | 2.088.007 | Audio variable (90-180 frames mel) | EER 19,43% (1-utt) / 15,13% (3-utt) en split controlado 381 hablantes | Apache 2.0 | Hugging Face + PyPI `flaxspeaker` |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la informacion proporcionada | Audio variable | ~0,9% EER en VoxCeleb1-O completo | No disponible en la informacion | Implementaciones en SpeechBrain y repositorios comunitarios |
| EfficientTDNN (Wang et al., 2022) | <1M | Audio variable | ~2% EER en VoxCeleb1-O completo | No disponible en la informacion | Referencia en el articulo |
| Otras variantes en FlaxSpeaker Ablation Zoo | variable (mismo orden) | Audio variable | comparables dentro del split controlado | Apache 2.0 | Coleccion Hugging Face del mismo autor |

Las comparaciones directas con ECAPA-TDNN o EfficientTDNN no son validas por diferencias de escala en el corpus de entrenamiento (381 hablantes frente a VoxCeleb2-dev con 5.994 hablantes).

## Limitaciones y advertencias

- Checkpoint de ablacion con fines de investigacion: no es un modelo de produccion. El autor recomienda usar los 6 modelos insignia del repositorio principal FlaxSpeaker para despliegue.
- Entrenado sobre solo 381 hablantes, por lo que el EER absoluto (~19% en 1 utterance) esta muy lejos de sistemas industriales (~0,9% EER en VoxCeleb1-O completo con ECAPA-TDNN).
- No es un producto oficial de Google; es una reimplementacion independiente basada en articulos publicados.
- La variante de perdida Blend Extended-Set Softmax no coincide con la Eq. 2 del articulo original: los resultados no son comparables 1:1 con la publicacion.
- El scoring Dr-Vector esta reducido (sin separacion base/side-info, con red residual de (128, 64) ReLU y peso fijo 0,25), por lo que sus resultados difieren de la implementacion de los autores del metodo.
- No hay informacion sobre sesgos demograficos, de genero, edad o acento; el corpus es limitado y las conclusiones sobre robustez fuera del split controlado no estan documentadas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden colapsar hacia similitudes altas para hablantes diferentes en condiciones acusticas no vistas (ruido, canales telefonicos) sin validacion previa.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales significativas; no obstante, el autor desaconseja produccion debido a la escala de entrenamiento.
- Idiomas: no disponibles de forma explicita en el model card; util solo para tareas de speaker verification, no de transcripcion.
- En evaluacion, el intervalo de confianza bootstrap del 95% es de aproximadamente 0,8% absoluto, por lo que diferencias por debajo de esa banda no deben interpretarse como mejoras.
- Los recortes de entrenamiento son variables `U(90, 180)` frames; usar recortes fijos de 180 frames cambia ligeramente el fingerprint inicial (2,331 vs 2,2977), aunque las metricas finales son reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_dr_vectors
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI `flaxspeaker`: https://pypi.org/project/flaxspeaker/
- GE2E - Generalized End-to-End Loss for Speaker Verification: https://arxiv.org/abs/1710.10467
- Dr-Vectors - Decision Residual Networks and an Improved Loss for Speaker Recognition: https://arxiv.org/abs/2104.01989
- ATP - Attentive Temporal Pooling for Conformer-based Streaming Language Identification in Long-form Speech: https://arxiv.org/abs/2202.12163
- PFAS - Parameter-Free Attentive Scoring for Speaker Verification: https://arxiv.org/abs/2203.05642
