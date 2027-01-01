# wq2012/ls_ecapa_tdnn_base_ge2e

## Resumen
`ls_ecapa_tdnn_base_ge2e` es un extractor de embeddings de hablante (speaker embeddings) implementado en JAX/Flax y publicado por el usuario wq2012 dentro de la coleccion FlaxSpeaker Ablation Zoo. Utiliza una arquitectura ECAPA-TDNN de tamano "base" con pooling temporal ASP y un objetivo de entrenamiento GE2E softmax, y produce vectores de 256 dimensiones pensados para tareas de verificacion e identificacion de hablante mediante similitud coseno.

El checkpoint se entrena exclusivamente sobre LibriSpeech (232 hablantes, 5.788 enunciados) durante 2.600 pasos (unas 14,37 epocas), por lo que es un modelo de ablacion controlada y no un modelo de produccion. La libreria FlaxSpeaker es una reimplementacion desde cero, basada solo en papers publicados, de los algoritmos GE2E, Dr-Vectors, ATP y PFAS. Su relevancia radica en ofrecer una referencia reproducible y ligera (3,19 M de parametros de inferencia, unos 0,1 GB de repo) para comparativas controladas en espanol y para validar implementaciones propias de reconocimiento de hablante en JAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (backbone `ecapa_tdnn`, variante `base`) con pooling temporal ASP |
| Parametros totales | 3.199.264 (metadatos del Hub); 3.190.626 parametros de inferencia segun la model card (encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrenado con recortes variables de 90 a 180 frames) |
| Tipos de cuantizacion | no disponible (pesos safetensors de precision completa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (la model card no declara idiomas; los datos de entrenamiento son LibriSpeech, corpus en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos en Flax/JAX) |

## Arquitectura y entrenamiento
La red sigue la familia ECAPA-TDNN (Desplanques et al., 2020) con capas TDNN de convolucion 1D con contextos dilatados y agregacion multicapa, mas un pooling temporal por atencion (`asp`) inspirado en el paper de ATP sobre identificacion de idioma. La representacion de salida es un embedding de hablante de 256 dimensiones. La funcion de perdida es GE2E softmax (Wan et al., 2018, ecuacion 6) con centroides exactos leave-one-out, y la verificacion en inferencia se realiza con similitud coseno.

El entrenamiento se llevo a cabo desde cero sobre LibriSpeech (232 hablantes, 5.788 enunciados, semilla 42), durante 2.600 pasos con lotes de 32 enunciados (8 hablantes x 4 enunciados), lo que equivale a unas 14,37 epocas con warmup de 260 pasos y margen de seguridad de 2 epocas (`S_safe = X + 2`). Se usaron recortes de longitud variable `U(90, 180)` frames con mascara de validez. El frontend de audio es un extractor propio `flaxspeaker.AudioFrontend`: Mel logaritmico natural de 80 dimensiones a 16 kHz, VAD por energia a nivel de frame y CMVN; no es un `AutoFeatureExtractor` de Hugging Face. No se menciona RLHF/DPO (no es un modelo generativo de texto). La model card tambien indica que no es un producto oficialmente soportado por Google.

## Capacidades
- Extraccion de embeddings de hablante de 256 dimensiones para verificacion (mismo/ distinto hablante) mediante similitud coseno.
- Identificacion de hablante (1:N) mediante comparacion contra un banco de embeddings de referencia.
- Puntuacion agrupada de multiples enunciados (pooled scoring): la model card reporta metricas para 1-utt y 3-utt, por lo que soporta fusionar varias grabaciones del mismo hablante.
- Metricas de evaluacion documentadas: EER, minDCF y ROC-AUC.
- Compatible con `flaxspeaker` (JAX/Flax) y su pipeline de `feature-extraction` en el Hub.
- No soporta generacion de texto, codigo, vision ni tool calling; no se documentan capacidades de agentes.

## Casos de uso
- Verificacion de identidad en llamadas o aplicaciones: se extrae el embedding de cada locucion con `flaxspeaker.AudioFrontend` y se compara contra el embedding de referencia; util por su tamano reducido (3,19 M de parametros) para prototipos en CPU.
- Segmentacion de reuniones por hablante (diarizacion) en fase de investigación: los embeddings sirven para agrupar segmentos de audio y validar un pipeline de clustering propio, aunque la model card advierte que los EER absolutos son altos para uso industrial.
- Evaluacion comparativa de librerias: referencia reproducible para comprobar si una implementacion JAX/Flax de ECAPA-TDNN coincide con resultados conocidos en condiciones controladas de pequeños corpus.
- Prototipos academicos con corpus pequenos (hasta 25 enunciados/hablante): entrenar o ajustar sobre datasets propios de baja diversidad de hablantes para comprobar pipelines de GE2E softmax.
- Base de embeddings para busqueda de audio por identidad en aplicaciones internas muy acotadas (mismo usuario, condiciones acusticas controladas).
- Pruebas de robustez y ablacion de funciones de perdida (GE2E vs Dr-Vectors vs PFAS) coordinadas con la Zoo de FlaxSpeaker para experimentos academicos.

## Benchmarks y rendimiento
Los datos publicados en la model card corresponden a LibriSpeech (in-domain) y se refieren a EER (Equal Error Rate); no hay tabla con MMLU/HumanEval/GSM8K porque el modelo no es de texto generativo.

| Metrica | 1-utt | 3-utt |
|---|---:|---:|
| EER, paso 400 | 16,97 % | 13,50 % |
| EER, paso 2200 | 10,73 % | 6,80 % |
| EER, paso 2600 (final) | 10,60 % | 6,20 % |
| EER, Universal Pooled (final) | 20,12 % | 16,47 % |

Referencia orientativa citada en la model card: sistemas ECAPA-TDNN publicados entrenados sobre VoxCeleb2-dev alcanzan ~0,9 % EER en la lista VoxCeleb1-O completa, y sistemas con <1 M de parametros ~2 % (Wang et al., EfficientTDNN, 2022). Estos numeros NO corresponden a este checkpoint. No se han publicado resultados de benchmarks sobre VoxCeleb1-O ni CN-Celeb para `ls_ecapa_tdnn_base_ge2e` en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: muy reducida, en el orden de decenas de MB para los pesos (3,19 M de parametros); cabe holgadamente en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier RTX (por ejemplo RTX 3060 o superior) o incluso un portatil moderno ejecutarian el encoder con gran soltura. El entrenamiento reportado se realizo en una estacion de trabajo con CPU.
- Despliegue: la libreria es `flaxspeaker` (JAX/Flax); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplica al tratarse de un extractor de embeddings de audio).
- Latencia y throughput: no disponible en la informacion proporcionada; al ser un modelo de 3,2 M de parametros se espera muy baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_ecapa_tdnn_base_ge2e` (este) | 3,19 M (inferencia) | Audio; recortes 90-180 frames; 16 kHz | 10,60 % 1-utt / 6,20 % 3-utt en LibriSpeech (subconjunto controlado) | Apache-2.0 | Hugging Face / FlaxSpeaker Zoo |
| ECAPA-TDNN VoxCeleb2-dev (Desplanques et al., 2020) | ~20 M (SE-Res2Net-1024) | Audio | ~0,9 % en VoxCeleb1-O | Modelos publicos con licencias academicas; no disponible en este Hub | Lenguaje de investigacion |
| EfficientTDNN, <1 M params (Wang et al., 2022) | <1 M | Audio | ~2 % en VoxCeleb1-O | No disponible | Paper / codigo segun autores |

Este modelo no es directamente comparable con los sistemas de estado del arte porque ha sido entrenado con 232 hablantes frente a los 5.994 hablantes de VoxCeleb2-dev; la model card indica explicitamente que se utiliza para comparaciones relativas controladas dentro del benchmark FlaxSpeaker.

## Limitaciones y advertencias
- EER absoluto elevado (10,60 % 1-utt y 6,20 % 3-utt en LibriSpeech), muy lejos de sistemas entrenados en corpus de miles de hablantes; no apto para produccion sin reentrenamiento o ajuste con datos mas diversos.
- Es un checkpoint de ablacion (Tier 1 Controlled Zoo), pensado para tablas de ablacion del paper; la model card indica que no es un modelo de produccion.
- Sesgo y cobertura de dominio: solo se entreno con LibriSpeech (ingles, dominio de lectura de libros); su comportamiento en audio espontaneo, ruido real, telefono de banda estrecha o idiomas distintos del ingles no esta documentado.
- Entrenado con recortes de 90 a 180 frames (`U(90, 180)`); grabaciones fuera de ese rango temporal pueden afectar el rendimiento porque no hay informacion de longitud maxima soportada.
- La evaluacion usa un conjunto pequeno (232 hablantes con hasta 25 enunciados por hablante); las cifras tienen intervalos de confianza amplios (model card cita un CI bootstrap de +/-~0,8 % al 95 % con 8.000 ensayos).
- Licencia Apache-2.0: permite uso comercial, pero no implica soporte oficial; la model card indica que no es un producto oficialmente soportado por Google.
- Frontend propietario `flaxspeaker.AudioFrontend` (Mel de 80 dimensiones logarítmicas, VAD y CMVN): quien use el modelo debe replicar exactamente este preprocesado; no es compatible con `AutoFeatureExtractor` de Hugging Face.
- No se documentan cuantizaciones ni recetas de despliegue fuera de FlaxSpeaker; la integracion con otros runtimes exigira conversion de pesos.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/ls_ecapa_tdnn_base_ge2e
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI `flaxspeaker`: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Referencia del commit referenciado en tags (`arxiv:2612.45261`): https://arxiv.org/abs/2612.45261 (no verificado en la informacion disponible)
