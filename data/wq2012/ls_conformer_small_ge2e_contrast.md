# wq2012/ls_conformer_small_ge2e_contrast

## Resumen

`ls_conformer_small_ge2e_contrast` es un modelo de extracción de embeddings de locutor (speaker verification y speaker recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. No es un modelo de lenguaje: es un encoder acústico que convierte una grabación de voz en un vector de 192 dimensiones que representa la identidad del hablante, de modo que dos fragmentos del mismo locutor quedan próximos en el espacio de embeddings (similitud coseno) y dos de locutores distintos quedan alejados.

Técnicamente se trata de un backbone Conformer de tamaño "small" con pooling temporal atento (ATP) y una cabeza de scoring basada en similitud coseno, entrenado con una pérdida híbrida GE2E contrastiva. Es una reimplementación desde cero en JAX/Flax, escrita únicamente a partir de los papers publicados (GE2E, Dr-Vectors, ATP y PFAS), sin código ni datos propietarios. Con solo 2.029.894 parámetros de inferencia y un repositorio de 0,1 GB, es un modelo extremadamente ligero pensado para ejecutarse incluso en CPU.

Su relevancia es doble: por un lado, demuestra que es posible reproducir pipelines de verificación de locutor en el ecosistema JAX/Flax con licencia Apache 2.0; por otro, sirve como checkpoint de referencia convergido dentro del benchmark interno de FlaxSpeaker. Conviene subrayar que se entrenó únicamente sobre LibriSpeech (232 locutores, 5.788 enunciados) y que sus EER absolutos están lejos del estado del arte industrial: está pensado para comparaciones relativas controladas, no para producción a gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (tamaño small) con pooling temporal ATP |
| Parámetros totales | 2.029.894 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio variable; entrenado con recortes de 90 a 180 frames) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo acústico independiente del idioma en la práctica, pero no se declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y flax_model.msgpack (Flax Msgpack nativo) |

Otros datos técnicos relevantes: dimensión de embedding de salida 192, frontend de audio de 80 dimensiones Mel logarítmico natural a 16 kHz con VAD de energía por frame y CMVN, objetivo de entrenamiento GE2E hybrid contrast surrogate, scorer de verificación por similitud coseno, librería `flaxspeaker` y pipeline `feature-extraction`.

## Arquitectura y entrenamiento

El modelo combina un backbone Conformer de configuración "small" que procesa representaciones Mel de 80 dimensiones extraídas a 16 kHz, con un frontend propio de `flaxspeaker.AudioFrontend` que incluye VAD de energía a nivel de frame y normalización CMVN (no es un `AutoFeatureExtractor` de Hugging Face). Sobre las representaciones del encoder se aplica un pooling temporal atento (ATP), tomado del paper de identificación de idioma de Wan et al., que agrega la secuencia en un único vector de 192 dimensiones. La verificación se realiza por similitud coseno entre embeddings, y la cabeza de scoring incorpora componentes Dr-Vector y PFAS.

El entrenamiento usó exclusivamente LibriSpeech: 232 locutores y 5.788 enunciados, con recortes de longitud variable U(90, 180) frames y máscara de validez exacta, mini-batches de 32 enunciados (8 locutores x 4 enunciados), 2.400 pasos de gradiente (aproximadamente 13,27 épocas), warmup de 240 pasos y semilla 42, ejecutado en una estación de trabajo CPU. La pérdida es un híbrido GE2E contrastivo: el valor sigue la Eq. 7 de Wan et al., mientras que el gradiente combina 0,25 de esa Eq. 7, 0,25 de BCE y 0,50 de entropía cruzada softmax GE2E, con `ge2e_init_b = -1`. No se menciona RLHF ni DPO, algo esperable en un modelo acústico.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones a partir de audio.
- Verificación de locutor (1:1) mediante similitud coseno entre embeddings.
- Reconocimiento e identificación de locutor (1:N) mediante comparación contra una galería de embeddings.
- Scoring multi-utterance: agrega varias grabaciones de un mismo locutor para mejorar la precisión (métricas reportadas para 1-utt y 3-utt).
- Procesamiento de audio de duración variable gracias a los recortes de 90 a 180 frames usados en entrenamiento.
- VAD integrado en el frontend para descartar frames sin energía de voz.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: no es un modelo generativo.
- No dispone de modo thinking, visión ni audio-a-texto.

## Casos de uso

- Verificación biométrica de voz en aplicaciones de acceso: se compara el embedding de una grabación entrante con el template almacenado del usuario mediante similitud coseno; el tamaño reducido del modelo permite ejecutarlo en el dispositivo o en servidores modestos.
- Autenticación por voz en atención telefónica: el modelo puede confirmar la identidad del cliente en llamadas de soporte comparando varios fragmentos (modo 3-utt) para reducir falsos rechazos.
- Diarización ligera y agrupamiento de hablantes: al generar embeddings por segmento, se pueden agrupar intervenciones de una reunión o podcast por locutor usando clustering sobre los vectores de 192 dimensiones.
- Detección de locutor en grabaciones largas: el frontend con VAD y el pooling ATP permiten procesar audio con silencios y fragmentos variables, filtrando frames sin voz antes del encoder.
- Investigación y docencia en ecosistema JAX/Flax: sirve como referencia reproducible y ligera para estudiar pérdidas GE2E, pooling ATP y scoring coseno sin depender de frameworks propietarios.
- Benchmark comparativo de arquitecturas de speaker verification: al estar entrenado a convergencia sobre un corpus pequeño y controlado, permite comparaciones relativas entre variantes de backbone, pooling y pérdida dentro de FlaxSpeaker.
- Preprocesado en pipelines de datos de audio: generar embeddings de locutor para enriquecer datasets (por ejemplo, etiquetar o filtrar hablantes) antes de tareas posteriores de ASR o análisis.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de evaluación LibriSpeech in-domain (EER, menor es mejor):

| Checkpoint | 1-utt EER | 3-utt EER |
|---|---|---|
| Paso 400 | 19,43 % | 13,50 % |
| Paso 2000 (knee) | 9,73 % | 5,20 % |
| Paso 2400 (final) | 9,47 % | 5,60 % |
| Universal Pooled final | 18,65 % | 14,27 % |

Datos adicionales de estabilidad: la desviación típica entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap del 95 % con 8.000 ensayos tiene una semianchura de aproximadamente 0,8 %. El repositorio incluye `eval_results.json` con métricas multi-dominio (EER 1-utt y 3-utt, minDCF, ROC-AUC, intervalos bootstrap y un subconjunto de 10 locutores de VoxCeleb1-O), pero los valores concretos de minDCF y ROC-AUC no se detallan en la información disponible.

Como referencia externa citada por el autor (no son resultados de este checkpoint): ECAPA-TDNN entrenado en VoxCeleb2-dev alcanza aproximadamente 0,9 % EER en VoxCeleb1-O completo, y sistemas de menos de 1M de parámetros alrededor del 2 %. La comparación directa no es válida porque este modelo se entrenó sobre 232 locutores frente a los 5.994 de VoxCeleb2-dev.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 2,03M de parámetros en fp32 los pesos ocupan aproximadamente 8 MB, y el grueso del consumo vendrá de buffers de audio y activaciones.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es viable en CPU. Para lotes grandes, una T4, L4 o RTX 4090 aportan margen de sobra.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de memoria, e incluso en CPU.
- Opciones de despliegue: la librería nativa `flaxspeaker` (PyPI) con JAX/Flax; los pesos safetensors pueden cargarse con safetensors y el msgpack con Flax. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento se ejecutó en CPU, lo que sugiere que la inferencia en CPU es práctica para audio corto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / datos de entrenamiento | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_ge2e_contrast` | 2,03M | LibriSpeech, 232 locutores | 9,47 % (1-utt) / 5,60 % (3-utt) in-domain | Apache 2.0 | Hugging Face, JAX/Flax |
| ECAPA-TDNN (referencia del paper) | no disponible | VoxCeleb2-dev, 5.994 locutores | ~0,9 % en VoxCeleb1-O | varía según implementación | múltiples implementaciones |
| EfficientTDNN (Wang et al., 2022) | < 1M | VoxCeleb2-dev | ~2 % | varía según implementación | publicación académica |
| Otros checkpoints FlaxSpeaker | no disponible | mismo corpus de 232-381 locutores | variable según backbone y pérdida | Apache 2.0 | colección FlaxSpeaker en Hugging Face |

La comparación con ECAPA-TDNN y EfficientTDNN no es homogénea: aquellos se entrenaron sobre corpus miles de veces mayores, por lo que la diferencia de EER refleja principalmente la diversidad de locutores del entrenamiento, no una deficiencia arquitectónica del Conformer small.

## Limitaciones y advertencias

- EER absoluto alto (9,47 % en 1-utt in-domain): no es adecuado como sistema de verificación de producción sin un corpus de entrenamiento mucho mayor.
- Entrenado solo con 232 locutores de LibriSpeech: probable sesgo hacia voces y condiciones acústicas de lectura de audiolibros en inglés; el rendimiento en otros idiomas, acentos, ruido o telefonía no está caracterizado.
- Riesgo de falsos positivos y negativos elevado en escenarios adversariales o con audio de baja calidad; el VAD de energía puede fallar con ruido de fondo.
- No es un producto oficial de Google; es una reimplementación independiente y el autor lo declara explícitamente.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar las licencias de los datasets de entrenamiento (LibriSpeech tiene sus propios términos).
- El frontend de audio no es un `AutoFeatureExtractor` estándar de Hugging Face, lo que complica la integración con pipelines genéricos; es necesario usar `flaxspeaker.AudioFrontend`.
- El checkpoint está pensado para comparaciones relativas dentro del benchmark FlaxSpeaker; no debe presentarse como reproducción a gran escala de los resultados de los papers citados.
- No dispone de métricas publicadas de robustez ante ruido, reverberación ni cambios de canal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_ge2e_contrast
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
