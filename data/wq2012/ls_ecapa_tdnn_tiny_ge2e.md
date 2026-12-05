# wq2012/ls_ecapa_tdnn_tiny_ge2e

## Resumen

`ls_ecapa_tdnn_tiny_ge2e` es un modelo de extracción de embeddings de locutor (speaker verification) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Implementa una arquitectura ECAPA-TDNN en su variante `tiny`, reimplementada desde cero en JAX/Flax a partir de los artículos publicados (GE2E, Dr-Vectors, ATP y PFAS), sin usar código ni datos propietarios. El modelo genera representaciones de 128 dimensiones por utterance que permiten comparar locutores mediante similitud coseno.

Su relevancia es fundamentalmente metodológica y educativa: se trata de un checkpoint de referencia entrenado hasta convergencia sobre un corpus pequeño y abierto (LibriSpeech, 232 locutores, 5.788 utterances) con solo 2.400 pasos de gradiente. No pretende competir con sistemas industriales entrenados sobre VoxCeleb2-dev (5.994 locutores, ~1,1 M utterances), sino servir como base reproducible para comparaciones relativas controladas dentro del benchmark de FlaxSpeaker.

El modelo es extremadamente ligero (626.722 parámetros en inferencia, excluyendo los pesos del clasificador de entrenamiento) y está pensado para ejecutarse en CPU, lo que lo hace útil para experimentación, docencia y validación de pipelines de reconocimiento de locutor en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (`tiny`) con pooling temporal `asp` (attentive statistical pooling) |
| Parametros totales | 629.600 (safetensors); 626.722 en inferencia (encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa utterances de audio; entrenado con crops de 90-180 frames) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y msgpack; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (entrenado solo con LibriSpeech, inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), Flax msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ECAPA-TDNN en configuración `tiny`: un backbone convolucional 1D con bloques SE-Res2Net y agregación estadística atenta (`asp`) para producir un embedding de locutor de 128 dimensiones. La función de pérdida es GE2E softmax (Wan et al. 2018, Eq. 6, con centroides leave-one-out exactos), y la verificación se realiza por similitud coseno. El frontend de audio es propio de la librería `flaxspeaker`: Mel logarítmico natural de 80 dimensiones a 16 kHz, VAD a nivel de frame basado en energía y CMVN; no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizó desde cero en JAX/Flax con semilla 42, 2.400 pasos de gradiente (warmup de 240 pasos), mini-batches de 32 utterances (8 locutores x 4 utterances) y crops variables de 90 a 180 frames con máscara de validez exacta. Esto equivale a ~13,27 épocas sobre 5.788 utterances de LibriSpeech de 232 locutores, ejecutado en una estación de trabajo CPU. No hubo RLHF ni DPO. El checkpoint incluye cabezas GE2E `w,b`, Dr-Vector y PFAS, además de la cabeza de scoring coseno.

## Capacidades

- Extracción de embeddings de locutor de 128 dimensiones a partir de audio de entrada.
- Verificación de locutor (1:1) mediante similitud coseno entre embeddings.
- Identificación de locutor (1:N) por comparación contra un conjunto de embeddings de referencia.
- Scoring con múltiples cabezas: GE2E softmax, Dr-Vector y PFAS.
- Métricas de evaluación integradas: EER, minDCF y ROC-AUC, con intervalos de confianza bootstrap.
- Soporte de utterances de duración variable (entrenado con crops de 90-180 frames).
- Ejecución en CPU sin GPU (entrenamiento e inferencia documentados en estación de trabajo CPU).
- No soporta tool calling, function calling, agentes, visión, audio generativo ni modo thinking.

## Casos de uso

- Verificación biométrica de locutor en aplicaciones de acceso: el modelo genera un embedding de 128 dimensiones por utterance y se compara por coseno contra la plantilla del usuario registrado; su tamaño inferior a 1 M de parámetros permite ejecutarlo en el propio dispositivo o en servidores modestos.
- Benchmarking reproducible de pipelines de speaker recognition: al ser un checkpoint de convergencia sobre un corpus abierto y pequeño, sirve como referencia controlada para comparar cambios en frontend, pooling o funciones de pérdida dentro de FlaxSpeaker.
- Docencia e investigación en biometría de voz: la implementación JAX/Flax desde cero, con papers de referencia citados (GE2E, Dr-Vectors, ATP, PFAS), permite estudiar cada componente del pipeline de forma aislada.
- Prototipado rápido de diarización o segmentación de hablantes: los embeddings por utterance pueden agruparse por similitud para separar locutores en grabaciones cortas, siempre con validación adicional.
- Experimentación con cabezas de scoring alternativas: el checkpoint incluye pesos de GE2E, Dr-Vector y PFAS, lo que permite comparar estrategias de verificación sobre el mismo encoder.
- Validación de infraestructura de inferencia en CPU: con ~627 K parámetros en inferencia, es adecuado para probar pipelines de despliegue ligero (servicios REST, contenedores pequeños) antes de escalar a modelos mayores.
- Filtrado de datos de audio en investigación: uso como extractor de embeddings para detectar duplicados o agrupar grabaciones por locutor en conjuntos de evaluación pequeños.

## Benchmarks y rendimiento

Resultados reportados en la model card (EER en dominio LibriSpeech, conjunto de validación abierto de 232 locutores, <= 25 utterances por locutor):

| Metrica | 1-utt | 3-utt |
|---|---|---|
| EER en paso 400 | 17,57 % | 14,40 % |
| EER en paso 2000 (rodilla) | 11,37 % | 7,00 % |
| EER final en paso 2400 | 11,63 % | 6,60 % |
| EER final con Universal Pooled | 20,55 % | 16,13 % |

Datos adicionales de la model card:

| Dato | Valor |
|---|---|
| Desviacion estandar entre semillas 0-2 (EER 1-utt agrupado) | 0,08-0,41 % absoluto |
| Semiancho del IC bootstrap al 95 % (8.000 ensayos) | ~0,8 % |
| Huella de perdida en paso 0 (semilla liberada) | 2,1247 (coincide con crops variables) |
| Referencia externa: ECAPA-TDNN en VoxCeleb2-dev (VoxCeleb1-O) | ~0,9 % EER (Desplanques et al., 2020) |
| Referencia externa: sistemas sub-1M parametros | ~2 % EER (Wang et al., EfficientTDNN, 2022) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por no ser un modelo de lenguaje. Las cifras anteriores son las unicas disponibles y corresponden a evaluacion interna del autor.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es tan pequeño (~627 K parametros en inferencia) que cabe en memoria de cualquier dispositivo, incluida CPU.
- GPU recomendadas: no requiere GPU; el autor documenta entrenamiento e inferencia en estación de trabajo CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo sobradamente.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: librería `flaxspeaker` (>= 0.8.0) con JAX/Flax; pesos en safetensors y msgpack. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos de entrenamiento | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_ecapa_tdnn_tiny_ge2e` (este) | ~627 K (inferencia) | LibriSpeech, 232 locutores, 5.788 utterances | 11,63 % (1-utt) / 6,60 % (3-utt) en dominio | apache-2.0 | Hugging Face + PyPI |
| ECAPA-TDNN original (Desplanques et al., 2020) | ~20 M (referencia tipica) | VoxCeleb2-dev, 5.994 locutores, ~1,1 M utterances | ~0,9 % en VoxCeleb1-O | codigo y pesos no liberados oficialmente en la informacion disponible | no disponible |
| EfficientTDNN sub-1M (Wang et al., 2022) | < 1 M | VoxCeleb2-dev (segun el paper) | ~2 % | no disponible | no disponible |

La comparacion directa no es equitativa: el modelo de este checkpoint esta entrenado sobre un corpus mucho menor (232 frente a 5.994 locutores) y sus EER absolutos estan acotados por la diversidad de locutores de entrenamiento, tal como advierte el autor.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google; es una reimplementacion independiente con fines de benchmark.
- Los EER absolutos (11,63 % 1-utt en dominio) estan muy lejos de sistemas industriales (~0,9 % en VoxCeleb1-O) por la escasa diversidad de locutores del corpus de entrenamiento.
- Entrenado solo con LibriSpeech (inglés, lectura limpia); el rendimiento en otros idiomas, audio ruidoso o conversacional no esta documentado.
- Riesgo de sobreajuste al dominio de LibriSpeech y de degradacion fuera de dominio; el autor reporta EER de 20,55 % (1-utt) con Universal Pooled.
- No debe usarse como sistema de verificación biométrica en produccion sin validacion adicional y sin considerar implicaciones legales y de privacidad.
- Sesgos conocidos: no documentados en la informacion proporcionada; la composicion demografica de LibriSpeech condiciona el comportamiento del modelo.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor desaconseja tratarlo como modelo de referencia de estado del arte.
- Requiere `flaxspeaker >= 0.8.0` y un frontend de audio propio (`AudioFrontend`), no compatible directamente con `AutoFeatureExtractor` de Hugging Face.
- El checkpoint es de convergencia sobre corpus pequeño (2.400 pasos, ~13,27 epocas); no reproduce los resultados a gran escala de los papers citados.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_ecapa_tdnn_tiny_ge2e
- Coleccion FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
