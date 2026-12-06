# wq2012/ls_conformer_small_sphereface

## Resumen

`ls_conformer_small_sphereface` es un modelo de extracción de embeddings de locutor (speaker verification/recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de reconocimiento de locutor publicados en la literatura. El modelo convierte audio de voz en un vector de 192 dimensiones que captura la identidad del hablante, permitiendo tareas de verificación (¿son la misma persona?) e identificación (¿quién habla?).

La arquitectura combina un backbone Conformer de tamano "small" con pooling temporal atento (ATP, tomado de un paper de identificación de idioma) y un objetivo de entrenamiento SphereFace con puntuación por similitud coseno. Con solo 2.029.892 parámetros de inferencia, es un modelo extremadamente ligero disenado para servir como checkpoint de referencia dentro de un benchmark controlado, no como un sistema de producción a gran escala.

Es relevante ahora porque ofrece una implementación reproducible y abierta (Apache 2.0) en el ecosistema JAX/Flax, un ecosistema menos poblado que PyTorch para tareas de audio. El autor advierte explícitamente que se entrenó sobre un corpus pequeno (232 hablantes de LibriSpeech, 5.788 enunciados) y que sus tasas de error absolutas no son comparables con sistemas industriales entrenados sobre miles de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal ATP (Attentive Temporal Pooling) |
| Parametros totales | 2.029.892 (encoder + cabeza de puntuación; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa segmentos de audio de longitud variable; entrenado con recortes de 90-180 frames) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y msgpack; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (el modelo es independiente del idioma en la practica, pero no se declara soporte multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El modelo usa un backbone Conformer de configuracion "small", una arquitectura que combina convoluciones y auto-atencion para capturar dependencias locales y globales en secuencias de audio. Sobre las representaciones del encoder se aplica ATP (Attentive Temporal Pooling), un mecanismo de agregacion temporal repurpuesto de un paper de identificación de idioma (arXiv:2202.12163), que produce un embedding de 192 dimensiones por enunciado. La funcion de perdida es SphereFace, una variante de margen angular de la softmax, y la verificación se realiza por similitud coseno entre embeddings. El frontend de audio es un Mel logarítmico natural de 80 dimensiones a 16 kHz con VAD a nivel de frame y CMVN, implementado en la libreria `flaxspeaker` y no como un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizo exclusivamente sobre LibriSpeech (232 hablantes, 5.788 enunciados) durante 2.400 pasos de gradiente con batches de 64 enunciados (8 hablantes x 4 enunciados), lo que equivale a unas 26,54 epocas, con semilla 42 y sobre una estacion de trabajo con CPU. Se usaron recortes de longitud variable U(90, 180) frames con mascara de validez exacta. El autor documenta que el EER in-domain en LibriSpeech paso de 25,03% (1 utterance) en el paso 400 a 8,40% (1 utterance) y 4,10% (3 utterances) en el paso final 2400. No se menciona RLHF, DPO ni datos de VoxCeleb o CNCeleb en el entrenamiento, aunque estos aparecen como datasets de evaluacion en las etiquetas.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones a partir de audio de voz.
- Verificacion de locutor (speaker verification): decidir si dos segmentos de audio pertenecen al mismo hablante mediante similitud coseno.
- Identificacion de locutor (speaker recognition): asignar un audio a un hablante registrado comparando embeddings.
- Agregacion multi-utterance: el autor reporta evaluaciones con 1 y 3 utterances por locutor, lo que indica soporte para combinar evidencias de varios segmentos.
- Puntuacion PFAS (Parameter-Free Attentive Scoring) incluida como cabeza de verificacion.
- Funcionamiento sobre audio de 16 kHz con VAD integrado en el frontend.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso; es un modelo puramente discriminativo de audio.

## Casos de uso

- Verificacion biométrica de voz en prototipos: el modelo genera embeddings de 192 dimensiones que se comparan por coseno, lo que permite montar un sistema de autenticacion por voz en minutos con la libreria `flaxspeaker`, aunque su EER absoluto lo limita a entornos controlados.
- Benchmarking de arquitecturas en JAX/Flax: sirve como checkpoint de referencia reproducible (semilla fija, fingerprint de perdida en paso 0) para comparar variantes de Conformer, pooling y funciones de perdida dentro del ecosistema FlaxSpeaker.
- Investigacion academica sobre perdidas metricas: al implementar SphereFace y PFAS desde cero, es util para estudiar el efecto de margenes angulares en corpus pequenos sin depender de codigo propietario.
- Segmentacion y diarizacion en entornos de bajos recursos: sus 2 millones de parametros permiten ejecutarlo en CPU o dispositivos embebidos para agrupar segmentos de audio por locutor en grabaciones de reuniones o entrevistas.
- Filtrado de calidad de datasets de voz: los embeddings permiten detectar duplicados o inconsistencias de locutor en corpus de entrenamiento antes de usarlos en modelos mayores.
- Educacion y docencia: su tamano reducido y su entrenamiento documentado paso a paso lo hacen adecuado para explicar pipelines de speaker verification (frontend, pooling, perdida, scoring) en cursos de procesamiento de voz.
- Pruebas de integracion en pipelines de audio: como dependencia ligera de `flaxspeaker`, se puede usar para validar el correcto funcionamiento de un pipeline de extraccion de caracteristicas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del propio autor sobre LibriSpeech (in-domain) y un subconjunto de 10 hablantes de VoxCeleb1-O:

| Metrica | 1 utterance | 3 utterances |
|---|---|---|
| EER LibriSpeech (paso 400) | 25,03% | 19,80% |
| EER LibriSpeech (paso 2000, knee) | 8,93% | 4,30% |
| EER LibriSpeech (paso 2400, final) | 8,40% | 4,10% |
| EER Universal Pooled final | 16,60% | 12,13% |

El autor indica ademas que la desviacion estandar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41% absoluto y que el intervalo de confianza bootstrap del 95% con 8.000 pruebas tiene una semi-amplitud de ~0,8%. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, ya que el modelo no realiza esas tareas. Para contexto, el autor cita que sistemas ECAPA-TDNN entrenados en VoxCeleb2-dev alcanzan ~0,9% EER en VoxCeleb1-O y sistemas de menos de 1M de parametros ~2%, pero advierte que su checkpoint no es comparable por la diferencia de corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 2,03 millones de parametros en fp32 los pesos ocupan ~8 MB, y el grueso del consumo proviene de activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor entreno en CPU, por lo que no se requieren aceleradores dedicados.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: la libreria oficial `flaxspeaker` (JAX/Flax) es la via documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ls_conformer_small_sphereface | 2,03 M | audio 16 kHz, recortes 90-180 frames | 8,40% (1-utt) / 4,10% (3-utt) en LibriSpeech | Apache 2.0 | Hugging Face, JAX/Flax |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20 M (tipico) | audio 16 kHz | ~0,9% en VoxCeleb1-O completo | codigo abierto (varia) | implementaciones multiples, PyTorch |
| EfficientTDNN (Wang et al., 2022) | <1 M | audio 16 kHz | ~2% en VoxCeleb1-O | no disponible | no disponible |

La comparacion es orientativa: el checkpoint de FlaxSpeaker se entreno sobre 232 hablantes de LibriSpeech, mientras que los sistemas citados se entrenaron sobre VoxCeleb2-dev (5.994 hablantes, ~1,1M enunciados), por lo que las cifras de EER no son directamente comparables.

## Limitaciones y advertencias

- Corpus de entrenamiento muy pequeno (232 hablantes, 5.788 enunciados): el EER absoluto esta acotado por la diversidad de hablantes y no debe interpretarse como rendimiento de produccion.
- El propio autor advierte que es un checkpoint de benchmark de corpus pequeno, no una reproduccion a gran escala de los papers originales.
- Riesgo de sesgo demografico: al entrenar solo con LibriSpeech, la cobertura de acentos, edades, generos y condiciones acusticas es limitada.
- No se documentan evaluaciones fuera de dominio mas alla del subconjunto de 10 hablantes de VoxCeleb1-O, por lo que el comportamiento en audio real (telefonia, ruido, microfonos lejanos) es incierto.
- El frontend de audio es propio de `flaxspeaker` y no es un `AutoFeatureExtractor` de Hugging Face, lo que complica la integracion con pipelines estandar.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte oficial ("not an officially supported Google product").
- El modelo no genera texto ni realiza tareas de lenguaje; usarlo fuera de tareas de locutor no tiene sentido.
- No se documentan cuantizaciones ni formatos GGUF/ONNX, lo que limita el despliegue fuera del ecosistema JAX/Flax.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_sphereface
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (Attentive Temporal Pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
