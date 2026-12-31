# wq2012/univ_conformer_small_ge2e_contrast

## Resumen
`univ_conformer_small_ge2e_contrast` es un modelo de extraccion de embeddings de locutor (speaker embeddings) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion en JAX/Flax escrita desde cero a partir de papers publicados. El modelo combina un backbone Conformer de tamano `small` con pooling temporal atencional (ATP) y se entrena con una funcion de perdida hibrida GE2E de contraste, con similitud coseno como puntuacion de verificacion. Su salida es un vector de 192 dimensiones.

Es relevante ahora porque forma parte del denominado "FlaxSpeaker Ablation Zoo", una coleccion de 55 checkpoints de ablation controlada. No esta pensado como un modelo de estado del arte, sino como un punto de referencia reproducible y convergido sobre un corpus pequeno y controlado (381 locutores, 9.447 enunciados, 4.600 pasos, ~15,58 epocas) para comparaciones relativas dentro de la linea de investigacion de FlaxSpeaker.

Sus cerca de 2,03 millones de parametros de inferencia y su repo de 0,1 GB lo hacen muy ligero para experimentacion y despliegue en entornos con recursos limitados, aunque sus tasas de error absolutas (16,56 % de EER para 1 enunciado) estan lejos de los sistemas entrenados sobre VoxCeleb2-dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (`small`) con pooling temporal atencional (ATP) |
| Parametros totales | 2.029.894 (encoder + head de scoring; excluye pesos clasificadores de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio variable, recortes `U(90, 180)` frames en entrenamiento; 16 kHz, Mel de 80 dimensiones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `flaxspeaker`, backend JAX/Flax) |

## Arquitectura y entrenamiento
El modelo emplea un backbone Conformer de configuracion `small` con pooling temporal atencional (ATP), un mecanismo de pooling adoptado originalmente de un paper de identificacion de idioma y reutilizado aqui para agregar la secuencia temporal en un embedding unico de 192 dimensiones. La verificacion se realiza con similitud coseno. La funcion de perdida es un surrogado hibrido GE2E de contraste: el valor sigue la Eq. 7 de Wan et al., mientras que el gradiente combina 0,25 de la Eq. 7, 0,25 de BCE y 0,50 de cross-entropy GE2E-softmax, con `ge2e_init_b = -1`.

El entrenamiento se realizo sobre un pool multi-dominio universal compuesto por LibriSpeech, CN-Celeb2 y VoxCeleb1, con 381 locutores y 9.447 enunciados (hasta 25 enunciados por locutor). Se ejecutaron 4.600 pasos de gradiente con mini-batches de 32 enunciados (8 locutores x 4 enunciados), equivalentes a ~15,58 epocas, con warmup de 460 pasos y margen de seguridad `S_safe = X + 2 epochs`, semilla 42 y en una estacion de trabajo CPU. El frontend de audio usa Mel en logaritmo natural de 80 dimensiones a 16 kHz, VAD por energia a nivel de frame y CMVN, implementado en `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face). El entrenamiento empleo recortes de longitud variable `U(90, 180)` frames con mascara de validez exacta. Los checkpoints publicados son de convergencia sobre este corpus pequeno y controlado, no reproducciones a gran escala de los papers originales.

## Capacidades
- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio.
- Verificacion e identificacion de locutor mediante similitud coseno.
- Aprendizaje metrico con perdida GE2E de contraste para separar locutores.
- Robustez multi-dominio derivada del entrenamiento combinado sobre LibriSpeech, CN-Celeb2 y VoxCeleb1.
- Pooling temporal atencional (ATP) para agregar grabaciones de duracion variable.
- No soporta tool calling, agentes ni capacidades multimodales; no es un modelo generativo de texto.
- Idiomas: no disponible de forma explicita; el corpus de entrenamiento incluye material en ingles y chino, pero no se declaran todos los idiomas soportados.

## Casos de uso
- Verificacion de locutor en demos academicas: el modelo permite comparar rapidamente configuraciones (backbone, pooling, perdida) dentro de una misma linea base reproducible.
- Pruebas de ablation controlada: al estar entrenado con un presupuesto fijo y semilla documentada, sirve para aislar el efecto de un componente arquitectonico frente a otros checkpoints del zoo.
- Integracion en pipelines de investigacion en JAX/Flax: su implementacion pura en `flaxspeaker` facilita su uso como nodo en modelos mas grandes o como referencia de reproduccion en entornos GPU/TPU.
- Prototipado de sistemas de diarizacion o agrupamiento de hablantes: los embeddings de 192 dimensiones pueden alimentar clustering o scoring por similitud coseno en experimentos exploratorios.
- Docencia y formacion: el bajo coste (2 M de parametros, repo de 0,1 GB) permite ejecutar extraccion de embeddings en CPU y explicar el funcionamiento de perdidas metricas GE2E.
- Validacion de frontends de audio: al documentar el uso de Mel log-natural, VAD por energia y CMVN, sirve como referencia para comprobar reproduccion de features en nuevos entornos.
- Benchmark de infraestructura: su tamano reducido permite probar despliegues con librerias compatibles con safetensors y JAX sin consumir grandes recursos.

## Benchmarks y rendimiento
Los datos publicados en la model card son de progresion de entrenamiento sobre el propio pool de 381 locutores (Universal Pooled EER):

| Paso | EER 1-utt | EER 3-utt |
|---|---|---|
| 400 | 28,52 % | 23,20 % |
| 4.000 (rodilla) | 16,73 % | 12,73 % |
| 4.600 (final) | 16,56 % | 12,67 % |

Datos adicionales: la desviacion estandar entre semillas 0-2 para EER pooled 1-utt es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % (8.000 ensayos) tiene una semiancho de ~0,8 %. Como referencia orientativa (no comparable directamente), la model card menciona ~0,9 % EER en VoxCeleb1-O para ECAPA-TDNN sobre VoxCeleb2-dev y ~2 % para sistemas sub-1M en EfficientTDNN (Wang et al., 2022). No se han publicado resultados de benchmarks comparables adicionales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; con 2,03 M de parametros en `safetensors` y repo de 0,1 GB, la inferencia en fp32 requiere del orden de decenas de MB de memoria para pesos, ademas del coste de activaciones de audio.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, cualquier GPU moderna con pocos GB (A100, H100, RTX 4090 o incluso GPUs de gama baja) es sobredimensionada para el checkpoint.
- Cabe en GPU de consumo: si; tambien se entreno en CPU, por lo que funciona sin GPU.
- Opciones de despliegue: libreria `flaxspeaker` (JAX/Flax) y ecosistema compatible con `safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de embeddings de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de comparativas publicadas con modelos de la misma categoria en la informacion proporcionada; los unicos puntos de referencia mencionados son orientativos y de otra escala:

| Modelo | Parametros | Entrenamiento | EER VoxCeleb1-O | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univ_conformer_small_ge2e_contrast | 2,03 M | 381 locutores, 9.447 enunciados | 16,56 % (1-utt) en su propio benchmark | Apache-2.0 | Hugging Face (`wq2012`) |
| ECAPA-TDNN (Desplanques et al., 2020) | ~6-7 M | VoxCeleb2-dev (5.994 locutores) | ~0,9 % | No disponible | Paper |
| EfficientTDNN (Wang et al., 2022) | sub-1 M | VoxCeleb2-dev | ~2 % | No disponible | Paper |

## Limitaciones y advertencias
- No es un modelo de produccion: la propia model card lo describe como checkpoint de ablation para tablas comparativas dentro de un benchmark controlado.
- EER absoluto elevado (16,56 % para 1 enunciado; 12,67 % para 3 enunciados en 3 dominios) como consecuencia de la baja diversidad de locutores de entrenamiento.
- No es una reproduccion oficial a gran escala de los papers originales (GE2E, Dr-Vectors, ATP, PFAS); sus experimentos usaron infraestructura y datos internos de Google.
- No es un producto oficialmente soportado por Google.
- Riesgo de sesgo por dominio e idioma: el entrenamiento se limita a LibriSpeech, CN-Celeb2 y VoxCeleb1, lo que puede degradar el rendimiento en otras condiciones acusticas o idiomas.
- Frontend no estandar: usa `flaxspeaker.AudioFrontend` en lugar de un `AutoFeatureExtractor` de Hugging Face, lo que exige replicar exactamente el preprocesado.
- Licencia Apache-2.0: no se declaran restricciones adicionales, pero no hay garantia de soporte ni mantenimiento.
- Metricas no disponibles explicitas: no se publican ROC-AUC ni min-DCF en la informacion proporcionada, pese a listarse como metricas en los tags.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_ge2e_contrast
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper citado en tags: https://arxiv.org/abs/2612.45261
