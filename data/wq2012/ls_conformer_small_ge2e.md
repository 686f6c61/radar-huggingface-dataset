# wq2012/ls_conformer_small_ge2e

## Resumen

`ls_conformer_small_ge2e` es un modelo de extraccion de embeddings de locutor (speaker verification y speaker recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una implementacion desde cero en JAX/Flax de algoritmos publicados de reconocimiento de locutor (GE2E, Dr-Vectors, ATP y PFAS). El modelo produce vectores de 192 dimensiones por audio y se evalua mediante similitud coseno, con una arquitectura backbone Conformer de tamano "small" y pooling temporal atento (ATP).

Con 2.029.894 parametros de inferencia, es un modelo muy ligero orientado a inferencia en CPU y dispositivos con recursos limitados. No obstante, su proposito declarado no es la produccion: se trata de un checkpoint de ablacion ("Tier 1 Controlled Zoo") entrenado sobre un subconjunto controlado y pequeno de LibriSpeech (232 locutores, 5.788 enunciados) para comparaciones relativas dentro del benchmark de FlaxSpeaker, no de un modelo estado del arte entrenado sobre corpus de miles de locutores.

Su relevancia actual es metodologica: ofrece pesos abiertos bajo licencia Apache 2.0, con trazabilidad completa del presupuesto de entrenamiento (2.400 pasos, ~13,27 epocas, semilla 42), reproducibilidad verificada mediante huellas de perdida en el paso 0 y resultados de evaluacion publicados en el repositorio. Es util para研究者 y desarrolladores que necesitan un punto de partida ligero, auditable y ejecutable en JAX o TFLite para tareas de identificacion de locutor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante `small`) con pooling temporal atento ATP |
| Parametros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio variable; entrenado con recortes de 90 a 180 frames) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; exportacion a TFLite disponible) |
| Idiomas soportados | No disponible (el modelo opera sobre caracteristicas acusticas, no sobre texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors, TFLite, Flax/JAX |
| Dimension de embedding | 192 |
| Objetivo de entrenamiento | GE2E softmax (centroides leave-one-out exactos) |
| Funcion de verificacion | Similitud coseno |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16 kHz + VAD por energia a nivel de frame + CMVN |
| Biblioteca | flaxspeaker (JAX/Flax) |
| Pipeline de Hugging Face | feature-extraction |

## Arquitectura y entrenamiento

El modelo combina un backbone Conformer de tamano reducido con un modulo de pooling temporal atento (ATP, Attentive Temporal Pooling), una tecnica originalmente propuesta para identificacion de idioma en streaming y reutilizada aqui como cabeza de agregacion temporal. La salida es un embedding de locutor de 192 dimensiones, que se compara mediante similitud coseno para decidir si dos segmentos de audio pertenecen al mismo hablante. El objetivo de entrenamiento es GE2E softmax con centroides leave-one-out exactos, siguiendo la formulacion de Wan et al. (2018). El frontend acustico no es un `AutoFeatureExtractor` de Hugging Face, sino un componente propio de `flaxspeaker.AudioFrontend` que calcula 80 bandas Mel en escala logaritmica natural a 16 kHz, aplica VAD por energia a nivel de frame y normalizacion CMVN.

El entrenamiento se realizo unicamente con LibriSpeech (232 locutores, 5.788 enunciados) durante 2.400 pasos de gradiente con lotes de 32 enunciados (8 locutores x 4 enunciados), lo que equivale a unas 13,27 epocas, con semilla 42 y en una estacion de trabajo de CPU. Los recortes de audio fueron variables, entre 90 y 180 frames, con mascara de validez exacta. La convergencia se verifico con un margen de seguridad de dos epocas: el EER en LibriSpeech paso de 19,50 % (1 enunciado) y 14,80 % (3 enunciados) en el paso 400 a 12,07 % y 7,50 % respectivamente en el paso 2400. La desviacion tipica entre semillas del EER agrupado a 1 enunciado es de 0,08 a 0,41 puntos absolutos, con un intervalo de confianza bootstrap del 95 % de aproximadamente 0,8 % a 8.000 ensayos. El modelo es una reimplementacion desde cero basada en articulos publicados, sin codigo ni datos propietarios, y no es un producto oficial de Google.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio de 16 kHz.
- Verificacion de locutor (speaker verification) mediante similitud coseno entre embeddings.
- Identificacion y agrupamiento de locutores (speaker recognition / diarizacion a nivel de embedding).
- Procesamiento de audio de longitud variable gracias al masking de validez y al pooling atento.
- VAD integrado por energia a nivel de frame en el frontend.
- Exportacion a TFLite para despliegue en dispositivos.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling.
- No dispone de modo de pensamiento ni capacidades multimodales mas alla del audio.

## Casos de uso

- Verificacion biométrica de voz en aplicaciones locales: el modelo puede comparar el embedding de una frase de acceso con el perfil registrado del usuario mediante similitud coseno, con un coste computacional de 2 millones de parametros apto para CPU.
- Control de acceso en dispositivos empotrados: la exportacion a TFLite y el tamano del repositorio (0,1 GB) permiten integrar la verificacion en moviles, Raspberry Pi o sistemas sin GPU.
- Diarizacion ligera de reuniones: extrayendo embeddings por segmentos y agrupandolos por similitud coseno se pueden separar intervenciones de distintos participantes en grabaciones de baja complejidad.
- Deteccion de segmentos asignados al locutor en pipelines de transcripcion: el embedding puede servir como caracteristica auxiliar para etiquetar quien habla antes o despues de un sistema ASR.
- Evaluacion comparativa de arquitecturas en investigacion: al ser un checkpoint de ablacion con presupuesto documentado, sirve como linea base reproducible frente a otros backbones del zoo de FlaxSpeaker.
- Prototipado de sistemas de identificacion de locutor en JAX: la libreria `flaxspeaker` permite reentrenar o ajustar el modelo con nuevos conjuntos manteniendo el mismo pipeline de frontend y evaluacion.
- Pruebas de regresion de modelos de audio: con metricas publicadas (EER, minDCF, ROC-AUC) y huellas de paso 0, se puede integrar en pipelines de CI para detectar cambios numericos en la implementacion.

## Benchmarks y rendimiento

| Evaluacion (LibriSpeech, in-domain) | Paso 400 | Paso 2000 | Paso 2400 (final) |
|---|---|---|---|
| EER 1 enunciado | 19,50 % | 12,40 % | 12,07 % |
| EER 3 enunciados | 14,80 % | 7,50 % | 7,50 % |
| EER Universal Pooled, 1 enunciado | No disponible | No disponible | 20,20 % |
| EER Universal Pooled, 3 enunciados | No disponible | No disponible | 16,93 % |

Metricas registradas en la model card del repositorio: EER, minDCF y ROC-AUC (solo se publican valores numericos de EER en la informacion disponible). Como referencia externa, el autor cita que los sistemas ECAPA-TDNN entrenados sobre VoxCeleb2-dev alcanzan aproximadamente 0,9 % de EER en VoxCeleb1-O, y los sistemas de menos de 1 millon de parametros alrededor del 2 %, si bien este checkpoint esta entrenado sobre un corpus mucho menor (232 locutores frente a 5.994) y no es comparable en terminos absolutos.

## Requisitos de hardware

- Memoria para pesos: aproximadamente 8 MB en precision completa (2.029.894 parametros); inferencia viable en CPU con menos de 1 GB de RAM para el proceso completo.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (T4, RTX 3060, A100, H100) acelera la extraccion en lotes, aunque el cuello de botella sera el frontend de audio en CPU.
- Compatibilidad con GPU consumer: cabe holgadamente en cualquier GPU consumer, incluso integradas; el modelo esta disenado para ejecutarse en CPU.
- Opciones de despliegue: `flaxspeaker` (JAX/Flax), runtime de TFLite, y cualquier servidor que cargue SafeTensors con JAX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al ser un modelo de embeddings de audio y no de generacion de texto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor indica que el entrenamiento completo (2.400 pasos) se ejecuto en una estacion de trabajo de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/ls_conformer_small_ge2e` | 2.029.894 | Audio variable; entrenado con recortes de 90 a 180 frames | EER 12,07 % (1 utt) / 7,50 % (3 utt) en LibriSpeech in-domain | Apache 2.0 | Hugging Face, PyPI (flaxspeaker) |
| ECAPA-TDNN (Desplanques et al., 2020) | No disponible en la informacion | No disponible | ~0,9 % EER en VoxCeleb1-O completo | No especificada en la informacion | Articulo publicado; peso no citado aqui |
| EfficientTDNN (<1M parametros, Wang et al., 2022) | Menos de 1 millon | No disponible | ~2 % EER | No especificada en la informacion | Articulo publicado; peso no citado aqui |
| Otros checkpoints del FlaxSpeaker Ablation Zoo (55 modelos) | Variable | Similar al presente | Comparables dentro del benchmark controlado | Apache 2.0 | Coleccion en Hugging Face |

La comparacion con sistemas industriales no es directa: los datos del autor indican que este checkpoint usa 232 locutores frente a los 5.994 de VoxCeleb2-dev, por lo que sirve para comparaciones relativas dentro del zoo de FlaxSpeaker mas que para comparar con el estado del arte.

## Limitaciones y advertencias

- No es un producto oficial de Google; es una reimplementacion independiente basada en articulos publicados.
- Entrenado sobre un corpus pequeno (232 locutores, 5.788 enunciados); la diversidad de locutores es baja y el EER absoluto esta acotado por esa limitacion.
- El EER Universal Pooled (20,20 % a 1 enunciado) indica un rendimiento degradado fuera del emparejamiento por locutor del conjunto de entrenamiento.
- Riesgo de sobreajuste al dominio de LibriSpeech (lectura de audiolibros en ingles); no hay datos sobre idiomas distintos del ingles ni sobre audio conversacional o con ruido.
- No hay informacion disponible sobre sesgos por genero, edad o acento.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion y sin garantia; revisar los terminos de los datasets de origen (LibriSpeech) si se redistribuyen derivados.
- El frontend acustico (`flaxspeaker.AudioFrontend`) no es compatible con `AutoFeatureExtractor` de Hugging Face, por lo que no se puede usar directamente con pipelines genericos de la libreria `transformers`.
- Las metricas citadas se evaluan con intervalos de confianza bootstrap de ~0,8 % a 8.000 ensayos; diferencias menores a ese margen pueden no ser significativas.
- El checkpoint no esta destinado a produccion segun la propia model card; para uso en produccion el autor recomienda los seis modelos insignia entrenados con el corpus completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion FlaxSpeaker principal: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Referencia adicional citada en etiquetas: https://arxiv.org/abs/2612.45261
