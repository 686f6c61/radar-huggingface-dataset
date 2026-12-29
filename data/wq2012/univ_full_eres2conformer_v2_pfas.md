# wq2012/univ_full_eres2conformer_v2_pfas

## Resumen

`univ_full_eres2conformer_v2_pfas` es un modelo de reconocimiento y verificacion de hablante (speaker embeddings) desarrollado por el autor de la libreria FlaxSpeaker (`wq2012`). Se trata de una reimplementacion desde cero en JAX/Flax, basada unicamente en articulos publicados (GE2E, Dr-Vectors, ATP y PFAS), del backbone ERes2Conformer en su variante `large`, con pooling temporal hibrido `hybrid_pfas` y objetivo de entrenamiento Extended-Set Softmax.

El modelo genera embeddings de 1280 dimensiones a partir de audio a 16 kHz y sirve tanto para extraccion de caracteristicas como para verificacion de hablante (comparacion uno a uno) y diarizacion. Su relevancia actual radica en que es un checkpoint universal entrenado con datos abiertos y multi-corpus (VoxCeleb1/2, CN-Celeb1/2 y LibriSpeech 960h), sin solapamiento de hablantes con los conjuntos de evaluacion, lo que permite reproducir resultados de forma independiente y sin infraestructura propietaria.

El checkpoint contiene 46,5 millones de parametros en inferencia (encoder mas cabeza de scoring, excluyendo los pesos del clasificador de entrenamiento), un tamano de repositorio de 0,4 GB y licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (`large`) con pooling temporal hibrido `hybrid_pfas` |
| Parametros totales | 46.547.210 (metadatos del Hub); 46.469.194 en inferencia (encoder + cabeza de scoring) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrenamiento con recortes variables U(168, 240) frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo independiente del idioma; entrenado con corpus en ingles y chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El backbone es ERes2Conformer en variante `large`, una arquitectura conformer (combinacion de auto-atencion y convoluciones) orientada a representaciones de hablante. El pooling temporal es `hybrid_pfas`, que combina un mecanismo de atencion sin parametros (PFAS) con agregacion temporal. La representacion de salida tiene 1280 dimensiones. El frontend de audio es un Mel log-natural de 80 dimensiones a 16 kHz, con VAD a nivel de frame basado en energia y normalizacion CMVN, implementado en `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face).

El objetivo de entrenamiento es un Blended Extended-Set Softmax, variante de FlaxSpeaker con 0,50 de row-softmax y 0,50 de extended-set con un desplazamiento de logit de -log N (no es la ecuacion 2 del articulo original). El scorer de verificacion es un hibrido Cosine + PFAS-SN con alpha=0,4368 (coseno de 256 dimensiones mas 8 claves de (32 + 96)). El entrenamiento se realizo durante 24.000 pasos de gradiente con warmup de 400 pasos, tamano de batch 512 y semilla 42, aproximadamente 7,19 epocas sobre 12.193 hablantes base y 1.708.852 enunciados limpios, expandidos mediante perturbacion de velocidad en 3 vias y aumentacion MUSAN/RIR. Los datos provienen de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, con cero solapamiento de hablantes frente a los conjuntos de evaluacion. El entrenamiento se realizo con recortes variables U(168, 240) frames y mascara de validez exacta, en TPU con bfloat16.

## Capacidades

- Extraccion de embeddings de hablante de 1280 dimensiones a partir de audio a 16 kHz.
- Verificacion de hablante uno a uno mediante scoring hibrido coseno + PFAS-SN, con calibracion opcional.
- Reconocimiento de hablante (identificacion sobre un conjunto de hablantes enrolados).
- Diarizacion de hablantes sobre audio de reuniones, con salida en formato RTTM.
- Deteccion de actividad de voz (VAD) a nivel de frame integrada en el frontend.
- Funcionamiento independiente del idioma en la practica, aunque entrenado con corpus en ingles y chino.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de vision o audio generativo: es un modelo discriminativo de embeddings, no un modelo generativo.

## Casos de uso

- Verificacion biometrica de voz en control de acceso: el modelo compara un audio de enrolamiento con un audio de prueba y devuelve una puntuacion calibrada; su EER bajo en multiples dominios lo hace adecuado para autenticacion de baja friccion.
- Diarizacion de reuniones y transcripciones: con la CLI `flaxspeaker diarize` se obtiene un RTTM con segmentos por hablante, util para separar intervenciones antes de pasar el audio a un sistema ASR.
- Indexado y busqueda por voz en archivos: los embeddings de 1280 dimensiones permiten construir indices vectoriales para recuperar fragmentos de un mismo hablante en grandes volumenes de grabaciones.
- Deteccion de fraude y suplantacion telefonica: la verificacion uno a uno con calibracion permite marcar llamadas donde la voz no coincide con el cliente enrolado.
- Analisis de audiencia y medicion de participacion: el reconocimiento de hablante sobre un conjunto enrolado permite cuantificar tiempo de habla por participante en encuestas, focus groups o llamadas de atencion al cliente.
- Control de calidad de datasets de audio: el modelo puede detectar solapamiento de hablantes o etiquetas erroneas en corpus de entrenamiento antes de usarlos en pipelines de ASR o TTS.
- Personalizacion de experiencias por usuario: los embeddings permiten reconocer al hablante en dispositivos locales (asistentes, altavoces) sin enviar audio a la nube, al ser un modelo pequeno (0,4 GB) y de licencia permisiva.

## Benchmarks y rendimiento

La model card menciona la existencia de `eval_results.json` con metricas multi-dominio (EER 1-utt y 3-utt, minDCF, ROC-AUC, intervalos de confianza bootstrap al 95 % y subconjunto de 10 hablantes de VoxCeleb1-O), pero los valores numericos no aparecen en la informacion proporcionada. Tampoco se incluyen cifras de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo.

No se han publicado resultados de benchmarks numericos en la informacion disponible. Los unicos datos cuantitativos presentes son la desviacion estandar entre semillas del EER agrupado 1-utt (0,08-0,41 % absoluto) y la semianchura del intervalo bootstrap al 95 % con 8.000 ensayos (aproximadamente 0,8 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,4 GB en el repositorio; en fp32 los 46,5 M de parametros ocupan aproximadamente 186 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU de datacenter; funciona en CPU, en GPUs consumer como RTX 3060, RTX 4090 o superiores, y en aceleradores TPU (el entrenamiento se hizo en TPU con bfloat16).
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, y tambien en CPU para cargas moderadas.
- Opciones de despliegue: libreria `flaxspeaker` (>= 0.9.0) con API Python (`load_pretrained`, `extract_embedding`, `verify`) y CLI (`flaxspeaker verify`, `flaxspeaker diarize`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_v2_pfas` | 46,5 M (46,47 M en inferencia) | no aplica (audio) | metricas en `eval_results.json`, valores no disponibles | Apache 2.0 | Hugging Face Hub, PyPI `flaxspeaker` |
| ERes2Conformer original (paper) | no disponible | no aplica | no disponible en la informacion | no disponible | no disponible |
| ECAPA-TDNN (referencia habitual en speaker verification) | no disponible | no aplica | no disponible en la informacion | no disponible | no disponible |
| WavLM-based speaker models | no disponible | no aplica | no disponible en la informacion | no disponible | no disponible |

No se dispone de datos comparativos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el entrenamiento con VoxCeleb, CN-Celeb y LibriSpeech puede reflejar sesgos de dominio, genero y acento presentes en esos corpus.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la verificacion, dependiente del umbral y de la calibracion.
- Limitaciones de contexto o idioma: el modelo opera sobre audio a 16 kHz con frontend Mel de 80 dimensiones y VAD por energia; no se documentan limites de duracion maxima de audio. Los idiomas soportados no estan declarados, aunque el entrenamiento cubre ingles y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el aviso del autor indica que no es un producto oficialmente soportado por Google.
- Caveats para produccion: el checkpoint es una reimplementacion desde cero basada solo en papers, no el modelo original de Google; el scorer hibrido depende de hiperparametros fijos (alpha=0,4368) y de la configuracion incluida en `config.json`; la evaluacion con el codigo actual reproduce las metricas archivadas, pero cambios en el pipeline de recortes o en el frontend pueden alterar los resultados; la varianza entre semillas del EER (0,08-0,41 % absoluto) y la semianchura bootstrap (~0,8 %) deben tenerse en cuenta al fijar umbrales.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_v2_pfas
- Coleccion FlaxSpeaker Core Flagships: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
