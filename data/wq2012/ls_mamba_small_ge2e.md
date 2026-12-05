# wq2012/ls_mamba_small_ge2e

## Resumen

`ls_mamba_small_ge2e` es un modelo de extracción de embeddings de hablante (speaker verification/recognition) desarrollado por el autor independiente `wq2012` dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos publicados de reconocimiento de hablante. El modelo no genera texto: transforma audio en un vector de 192 dimensiones que representa la identidad vocal del hablante, útil para verificar si dos fragmentos de audio pertenecen a la misma persona.

La arquitectura combina un backbone Mamba de tamano "small" con pooling temporal atencional (`asp`) y un objetivo de entrenamiento GE2E softmax con centroides leave-one-out exactos, puntuando la verificación por similitud coseno. Con solo 1.028.674 parámetros de inferencia, es un modelo extremadamente ligero, pensado como referencia reproducible y no como sistema de producción a gran escala.

Es relevante ahora por su carácter didáctico y reproducible: entrena solo con LibriSpeech (232 hablantes, 5.788 enunciados) durante 2.400 pasos en una estación de trabajo CPU, y publica métricas honestas con intervalos de confianza bootstrap. Su utilidad principal es la comparación relativa controlada dentro del benchmark FlaxSpeaker, no competir con sistemas industriales entrenados sobre VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Mamba (variante `small`) con pooling temporal atencional (`asp`) y cabeza GE2E softmax |
| Parametros totales | 1.028.674 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; entrada de audio con recortes variables de 90 a 180 frames y mascara de validez exacta |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors y msgpack sin variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de audio; entrenado solo con LibriSpeech, corpus en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y flax_model.msgpack (Flax Msgpack) |

## Arquitectura y entrenamiento

El modelo usa un backbone Mamba (modelo de espacio de estados selectivo) en configuracion `small`, sobre el que se aplica un pooling temporal atencional `asp` para agregar la secuencia de frames en un unico embedding de 192 dimensiones. La cabeza de entrenamiento es GE2E softmax (Wan et al. 2018, ecuacion 6) con centroides leave-one-out exactos, y la verificacion en inferencia se realiza por similitud coseno. El frontend de audio es propio de la libreria `flaxspeaker`: Mel logaritmico natural de 80 dimensiones a 16 kHz, VAD a nivel de frame basado en energia y CMVN; no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizo solo con LibriSpeech (232 hablantes, 5.788 enunciados), durante 2.400 pasos de gradiente con mini-batches de 32 enunciados (8 hablantes x 4 enunciados), aproximadamente 13,27 epocas, semilla 42, warmup de 240 pasos y recortes variables de 90 a 180 frames con mascara de validez exacta. Se ejecuto en una estacion de trabajo CPU. El autor documenta una huella de perdida en el paso 0 de 2,0742 con recortes `U(90, 180)`, coincidente con el checkpoint archivado. La reproducibilidad es una innovacion destacable: el autor publica desviaciones estandar entre semillas (0,08-0,41 % absoluto en EER pooled de 1 utterance) y anchura de intervalo bootstrap del 95 % de aproximadamente 0,8 % con 8.000 ensayos.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio.
- Verificacion de hablante (misma persona o no) mediante similitud coseno.
- Reconocimiento e identificacion de hablante por comparacion contra un conjunto de referencia.
- Puntuacion multi-utterance: el autor reporta EER para 1 utterance y para 3 utterances agregadas.
- Entrada de audio variable en longitud (recortes de 90 a 180 frames en entrenamiento, con mascara de validez).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el unico corpus de entrenamiento es LibriSpeech (ingles).
- Capacidades especiales: ninguna modalidad adicional (sin vision ni audio generativo); es exclusivamente un extractor de caracteristicas.

## Casos de uso

- Verificacion de identidad por voz en prototipos: dado un audio de enrollment y un audio de prueba, calcular embeddings y decidir con umbral de similitud coseno. Adecuado por su tamano minimo y su licencia permisiva.
- Benchmark reproducible de arquitecturas de speaker recognition: sirve como linea base Mamba dentro del benchmark FlaxSpeaker para comparar variantes de backbone y pooling en igualdad de condiciones.
- Docencia e investigacion en JAX/Flax: el modelo y la libreria permiten estudiar de extremo a extremo el pipeline (frontend, VAD, CMVN, pooling, GE2E) sin dependencias propietarias.
- Segmentacion y diarizacion ligera en entornos con recursos muy limitados: los embeddings de 192 dimensiones y el bajo coste de inferencia permiten agrupar segmentos de audio en un dispositivo modesto.
- Filtrado de locutor en pipelines de transcripcion: descartar o etiquetar segmentos de audio por hablante antes de pasarlos a un ASR, usando el embedding como clave.
- Pruebas de regresion de modelos de audio: integrar el checkpoint en tests automatizados que comprueben que una actualizacion del codigo mantiene las metricas archivadas en `eval_results.json`.
- Experimentos de destilacion o comparacion de cabezas de perdida: sustituir la cabeza GE2E softmax por Dr-Vector o PFAS, ya incluidas en el repo, para medir el efecto en EER.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre el conjunto de validacion LibriSpeech (in-domain), con EER en porcentaje:

| Etapa / configuracion | EER 1-utt | EER 3-utt |
|---|---|---|
| Paso 400 | 21,50 % | 18,20 % |
| Paso 2000 (rodilla) | 14,00 % | 10,50 % |
| Paso 2400 (final) | 14,43 % | 10,40 % |
| Pooling universal (final) | 21,38 % | 17,63 % |

Referencias citadas por el autor (no resultados de este modelo): sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan aproximadamente 0,9 % EER en VoxCeleb1-O completo (Desplanques et al., 2020), y sistemas de menos de 1 M de parametros aproximadamente 2 % (Wang et al., EfficientTDNN, 2022). El autor advierte que este checkpoint esta entrenado sobre un corpus de 232 hablantes y no es comparable a esos sistemas. El repositorio incluye `eval_results.json` con EER 1-utt y 3-utt, minDCF, ROC-AUC, intervalos bootstrap del 95 % y un subconjunto de 10 hablantes de VoxCeleb1-O; los valores concretos de minDCF y ROC-AUC no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 1,03 M de parametros, los pesos en fp32 ocupan aproximadamente 4 MB.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU consumer: si, en cualquier GPU consumer y previsiblemente en CPU con latencia aceptable.
- Entrenamiento: el checkpoint se entreno en una estacion de trabajo CPU, lo que confirma que el coste computacional es muy bajo.
- Opciones de despliegue: libreria `flaxspeaker` (pip install -U flaxspeaker, version >= 0.8.0) sobre JAX/Flax; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ls_mamba_small_ge2e | 1.028.674 | Audio, recortes 90-180 frames | 14,43 % (1-utt) / 10,40 % (3-utt) en LibriSpeech in-domain | apache-2.0 | Hugging Face y GitHub |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la informacion | Audio | ~0,9 % en VoxCeleb1-O completo (VoxCeleb2-dev) | no disponible en la informacion | Referencia bibliografica |
| EfficientTDNN (Wang et al., 2022) | < 1 M | Audio | ~2 % (VoxCeleb, segun el autor) | no disponible en la informacion | Referencia bibliografica |

La comparacion directa no es valida: los sistemas de referencia se entrenan con miles de hablantes y este checkpoint con 232. El propio autor lo indica y situa el modelo como herramienta de comparacion relativa dentro de FlaxSpeaker.

## Limitaciones y advertencias

- No es un producto oficial de Google; es una reimplementacion independiente basada solo en papers publicados.
- Entrenado solo con LibriSpeech (232 hablantes, 5.788 enunciados); la diversidad de hablantes limita el EER absoluto y la generalizacion a dominios y acentos no vistos.
- El EER in-domain de 14,43 % (1-utt) esta muy lejos de sistemas industriales; no debe usarse como sistema de seguridad o control de acceso real.
- El corpus de entrenamiento es en ingles; el comportamiento con otros idiomas no esta documentado.
- Riesgo de sesgo por la composicion del corpus (lectura de audiolibros), que no representa habla espontanea ni condiciones acusticas reales.
- La verificacion depende de un umbral de similitud coseno que el usuario debe calibrar; no se proporciona un umbral recomendado.
- El frontend de audio es propio de `flaxspeaker` y no es un `AutoFeatureExtractor` de Hugging Face; usar otro frontend invalida las metricas.
- Requiere `flaxspeaker >= 0.8.0`; versiones anteriores pueden no cargar los pesos correctamente.
- Licencia apache-2.0: permite uso comercial, pero sin garantias del autor.
- El checkpoint esta pensado para comparaciones relativas controladas, no para despliegues de produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_mamba_small_ge2e
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (pooling atencional): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
