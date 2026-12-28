# wq2012/univ_full_conformer_large_pfas

## Resumen

`univ_full_conformer_large_pfas` es un modelo de extraccion de embeddings de hablante (speaker embeddings) implementado en JAX/Flax y publicado por el usuario wq2012 dentro de la coleccion FlaxSpeaker Ablation Zoo. Su funcion es convertir un fragmento de audio en un vector de 1280 dimensiones que representa la identidad del hablante, lo que permite tareas de verificacion (comparar si dos audios pertenecen a la misma persona) y de reconocimiento (identificar al hablante entre un conjunto cerrado).

El checkpoint usa un backbone Conformer de tamano "large", con pooling temporal PFAS (Parameter-Free Attentive Scoring) y un objetivo de entrenamiento Extended-Set Softmax combinado. Cuenta con 22.582.159 parametros de inferencia (encoder y cabeza de scoring, excluyendo pesos de clasificador usados solo en entrenamiento) y fue entrenado sobre el corpus universal multicorpus VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h: 12.193 hablantes base y 464.557 enunciados limpios, ampliados con speed perturbation, MUSAN y RIR.

Su relevancia actual es doble: por un lado, ofrece una reimplementacion From-scratch en JAX/Flax de algoritmos de reconocimiento de hablante (GE2E, Dr-Vectors, ATP y PFAS) basada solo en papers publicados, sin codigo ni datos propietarios; por otro, el propio autor lo marca como checkpoint legacy de linea base para comparaciones de ablacion, recomendando para produccion los modelos eres2conformer de la coleccion principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (large) con pooling temporal PFAS |
| Parametros totales | 22.582.159 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (crops de entrenamiento de U(140, 200) frames; ventana de inferencia no indicada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (datos de entrenamiento en ingles, chino y multilingue via VoxCeleb/CN-Celeb/LibriSpeech) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y Flax Msgpack (`flax_model.msgpack`) |
| Dimension del embedding de salida | 1280 |
| Frontend de audio | Mel de 80 dimensiones en log natural a 16 kHz + VAD por energia a nivel de frame + CMVN |
| Libreria | flaxspeaker |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer (convolucion + auto-atencion) en variante large. Sobre el encoder se aplica un pooling temporal mediante PFAS-SN, una extension del autor sobre PFAS que combina atencion de frames `shared_nonlinear` con un ancla global ATP (8 claves x (32 + 128)), y se usa el esquema de scoring de las ecuaciones 5-7 del paper de PFAS. El objetivo de entrenamiento es un Extended-Set Softmax mezclado especifico de FlaxSpeaker: 0,50 de row-softmax mas 0,50 de extended-set con un desplazamiento de logit de -log N, distinto de la ecuacion 2 del paper original.

El entrenamiento se realizo durante 24.000 pasos de gradiente con batch de 256 y warmup de 1.000 pasos (semilla 42), lo que equivale a unas 13,23 epocas sobre 464.557 enunciados de 12.193 hablantes base sin solapamiento con los conjuntos de evaluacion. Los datos provienen de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, con augmentacion de speed perturbation ternaria, MUSAN y RIR. Los crops de entrenamiento fueron variables en U(140, 200) frames con mascara de validez exacta. El autor documenta una huella de perdida en step 0 (2,4578) para verificar reproducibilidad, y una desviacion estandar entre semillas del EER agrupado a 1 enunciado de 0,08-0,41 % absoluto, frente a un intervalo bootstrap del 95 % de aproximadamente 0,8 % de semi-anchura.

## Capacidades

- Extraccion de embeddings de hablante de 1280 dimensiones a partir de audio a 16 kHz.
- Verificacion de hablantes (speaker verification): comparar dos audios mediante una metrica de similitud sobre los embeddings.
- Reconocimiento de hablantes (speaker recognition) en conjunto cerrado.
- Scoring de verificacion PFAS-SN con atencion por frames y ancla ATP global.
- Frontend de audio integrado: log-Mel de 80 dimensiones, VAD por energia y CMVN.
- Procesamiento multilingue de facto gracias al entrenamiento combinado en VoxCeleb y CN-Celeb.
- Compatibilidad con el ecosistema Flax/JAX y exportacion en safetensors para portabilidad.
- No es un modelo de generacion de texto ni de vision; no ofrece tool calling, agentes ni modo de razonamiento.

## Casos de uso

- **Control de acceso por voz**: el modelo genera el embedding de 1280 dimensiones de una locucion y se compara con el embedding registrado del usuario; el checkpoint esta entrenado sobre 12.193 hablantes, por lo que discrimina identidades con datos reales de multiples dominios.
- **Verificacion en atencion telefonica**: al disponer de frontend Mel con VAD integrado, permite puntuar segmentos utiles de una llamada y descartar silencios antes de extraer el embedding, reduciendo falsos positivos por audio ruidoso.
- **Diarizacion y segmentacion de reuniones**: los embeddings por ventana se pueden agrupar (clustering) para distinguir participantes; el backbone Conformer con pooling PFAS gestiona ventanas variables de hasta 200 frames.
- **Deduplicacion de audios en corolarios de datos**: para investigadores que deduplican corpus de habla, el modelo permite comparar embeddings y detectar al mismo hablante entre fuentes (VoxCeleb, CN-Celeb, LibriSpeech).
- **Reproduccion de resultados de papers**: al ser una reimplementacion From-scratch en JAX/Flax de GE2E, Dr-Vectors, ATP y PFAS, sirve como linea base reproducible en estudios de comparacion de perdidas y cabezas de pooling.
- **Pipeline de investigacion en JAX/Flax**: la disponibilidad de pesos en `flax_model.msgpack` y `safetensors` facilita integrarlo en entornos JAX existentes, incluyendo ejecucion en TPU o CPU con un probe float32.
- **Auditoria de sesgos y evaluacion multi-dominio**: el repo incluye `eval_results.json` con EER a 1 y 3 enunciados, minDCF, ROC-AUC, intervalos bootstrap y el subconjunto VoxCeleb1-O de 10 hablantes, util como referencia de evaluacion.

## Benchmarks y rendimiento

El repo incluye un archivo `eval_results.json` con metricas multi-dominio (EER a 1 y 3 enunciados, minDCF, ROC-AUC, intervalos bootstrap del 95 % y subconjunto VoxCeleb1-O), pero los valores concretos no se recogen en la informacion proporcionada.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 22,58 millones de parametros, el peso en float32 seria de aproximadamente 90 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no disponible en la informacion; el entrenamiento se realizo en TPU (mencionado en la model card), pero la inferencia puede ejecutarse en GPU o CPU.
- Cabe en GPU consumer: si, por el tamano de los pesos (el repo completo ocupa 0,6 GB): RTX 4090, RTX 3080, incluso graficas de 4-8 GB.
- Opciones de despliegue: `flaxspeaker` (Python API), carga desde Hugging Face Hub o directorio local; el paquete se distribuye via PyPI; safetensors para portabilidad; no consta soporte de vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de audio, no de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Notas |
|---|---|---|---|---|
| `univ_full_conformer_large_pfas` | 22,58 M | crops U(140, 200) frames | Apache 2.0 | Checkpoint legacy de ablation; JAX/Flax; entrenado en 4 corpus |
| `univ_full_eres2conformer_xl_diar_adapt` | No disponible | No disponible | Apache 2.0 (en la coleccion) | Flaghship recomendado por el autor para produccion |
| `univ_full_eres2conformer_xl_vox2_diar` | No disponible | No disponible | Apache 2.0 (en la coleccion) | Flaghship recomendado por el autor para produccion |
| `univ_full_eres2conformer_base_diar` | No disponible | No disponible | Apache 2.0 (en la coleccion) | Version base, version recomendada para produccion |

No se dispone de datos de parametros, contexto ni rendimiento numerico de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Checkpoint legacy**: el propio autor lo marca como linea base archivada para comparaciones de ablacion; para despliegue en produccion recomienda los flagships eres2conformer de la coleccion principal.
- **No es un producto oficial de Google**: es una reimplementacion From-scratch en JAX/Flax basada solo en papers publicados.
- **Idiomas**: la model card no lista idiomas soportados; el entrenamiento es multilingue de facto pero sin garantia explicita por idioma.
- **Alucinacion y falsos positivos**: en tasas bajas de EER, el modelo puede confundir hablantes con voz similar; el intervalo bootstrap del 95 % en EER agrupado a 1 enunciado es de aproximadamente 0,8 %, lo que conviene tener en cuenta en umbrales de operacion.
- **Contexto y longitud de audio**: los crops de entrenamiento son U(140, 200) frames, por lo que el comportamiento fuera de ese rango no esta documentado.
- **Licencia**: Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales.
- **Despliegue**: no es un `AutoFeatureExtractor` de Hugging Face; requiere `flaxspeaker.AudioFrontend` para el preprocesado.
- **Parametros**: los 22.582.159 parametros excluyen los pesos del clasificador de entrenamiento; el total real del checkpoint puede ser mayor.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_conformer_large_pfas
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Flaghship recomendado (diarizacion XL adapt): https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- Flaghship recomendado (Vox2 diarizacion XL): https://huggingface.co/wq2012/univ_full_eres2conformer_xl_vox2_diar
- Flaghship recomendado (base diarizacion): https://huggingface.co/wq2012/univ_full_eres2conformer_base_diar
