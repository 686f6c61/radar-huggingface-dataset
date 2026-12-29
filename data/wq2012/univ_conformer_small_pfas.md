# wq2012/univ_conformer_small_pfas

## Resumen
`univ_conformer_small_pfas` es un modelo de extracción de embeddings de hablante (speaker embeddings) implementado en JAX/Flax y publicado bajo el identificador `wq2012/univ_conformer_small_pfas`. Pertenece a la colección FlaxSpeaker Ablation Zoo y combina un backbone Conformer de tamano pequeno con pooling temporal PFAS y una funcion de perdida Extended-Set Softmax. Su proposito es generar representaciones de 640 dimensiones por segmento de audio que permitan tareas de verificacion e identificacion de hablante.

El modelo tiene 2.162.187 parametros de inferencia (encoder y cabeza de scoring, excluyendo pesos del clasificador de entrenamiento) y fue entrenado hasta convergencia en 4.600 pasos sobre un conjunto controlado de 9.447 enunciados y 381 hablantes procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1. Es relevante como checkpoint de ablacion reproducible en CPU con semilla fija, no como modelo de produccion.

La libreria y los pesos son una reimplementacion desde cero basada en articulos publicados (GE2E, Dr-Vectors, ATP y PFAS), sin codigo ni datos propietarios. El checkpoint esta pensado para comparativas relativas dentro del banco de pruebas FlaxSpeaker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal PFAS y scorer PFAS-SN |
| Parametros totales | 2.162.187 (encoder + cabeza de scoring; excluye clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica como contexto textual; ventana de audio variable de 90 a 180 frames en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/cuantizadas publicadas) |
| Idiomas soportados | no disponible (el modelo opera sobre audio, no sobre texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Flax/JAX) |
| Dimension de salida (embedding) | 640 |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16.000 Hz, VAD por energia a nivel de frame y CMVN |
| Funcion de perdida | Extended-Set Softmax mezclada (0,50 row-softmax + 0,50 extended-set con desplazamiento -log N) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento
El backbone es un Conformer de configuracion `small`. Sobre las representaciones del encoder se aplica pooling temporal PFAS en su variante PFAS-SN: atencion por frame de tipo `shared_nonlinear` con ancla global ATP, cuatro claves de dimensiones 32 y 128, siguiendo las ecuaciones 5 a 7 del articulo de PFAS. El scorer produce un embedding de 640 dimensiones.

El entrenamiento se realizo durante 4.600 pasos con mini-batches de 32 enunciados (8 hablantes x 4 enunciados), lo que equivale a unas 15,58 epocas sobre el conjunto de 9.447 enunciados y 381 hablantes (LibriSpeech, CN-Celeb2 y VoxCeleb1), con semilla 42 y margen de seguridad de 2 epocas. Los recortes de audio fueron variables entre 90 y 180 frames con mascara de validez exacta. La perdida es una variante propia de Extended-Set Softmax que no coincide con la ecuacion 2 del articulo original.

## Capacidades
- Extraccion de embeddings de hablante (feature-extraction) a partir de audio.
- Verificacion de hablante (speaker verification) mediante puntuacion PFAS-SN.
- Identificacion y reconocimiento de hablante (speaker recognition).
- Representaciones invariantes a la duracion del segmento gracias al pooling temporal atencional.
- Funcionamiento sobre audio multilingue de dominio universal (LibriSpeech, CN-Celeb2 y VoxCeleb1 cubren dominios distintos), aunque no se especifican idiomas concretos.
- Soporte de inferencia en JAX/Flax; el modelo no expone tool calling, agentes ni modos de razonamiento textual.

## Casos de uso
- **Verificacion biométrica de locutor en aplicaciones de acceso**: el modelo genera un embedding de 640 dimensiones por segmento y permite comparar con el enrolamiento mediante la puntuacion PFAS-SN, con un coste de 2,16 M de parametros que facilita el despliegue en CPU.
- **Investigacion comparativa de arquitecturas**: sirve como checkpoint de ablacion controlado (backbone `conformer` con pooling `pfas`) para comparar frente a otros checkpoints del FlaxSpeaker Ablation Zoo bajo el mismo presupuesto de entrenamiento.
- **Prototipado en JAX/Flax de pipelines de speaker diarization**: al integrarse con la libreria `flaxspeaker`, puede usarse como extractor de embeddings dentro de un sistema mayor sin salir del ecosistema JAX.
- **Validacion reproducible en CPU**: el entrenamiento se realizo en una estacion de trabajo CPU con semilla fija, lo que permite reproducir resultados de evaluacion EER y min-DCF en entornos sin GPU.
- **Analisis de datos de audio en investigacion lingüistica**: clasificacion y agrupamiento de enunciados por hablante en corpus pequenos para estudios de variacion o control de calidad de grabaciones.
- **Prueba de concepto de verificacion de locutor en dispositivos con recursos limitados**: el tamano de 0,1 GB del repositorio permite integrar los pesos safetensors en entornos con poca memoria frente a modelos ECAPA-TDNN de mayor tamano.

## Benchmarks y rendimiento
Los datos de evaluacion publicados en la model card son:

| Metrica | Valor |
|---|---|
| EER universal pooled 1-utt (paso 4600, final) | 17,60 % |
| EER universal pooled 3-utt (paso 4600, final) | 14,70 % |
| EER universal pooled 1-utt (paso 4000, rodilla) | 17,85 % |
| EER universal pooled 3-utt (paso 4000, rodilla) | 14,87 % |
| Desviacion estandar entre semillas 0-2 (1-utt) | 0,08-0,41 % absoluto |
| Intervalo de confianza bootstrap del 95 % (8.000 ensayos) | ~0,8 % de semiancho |

Como referencia de la propia model card, sistemas ECAPA-TDNN entrenados con VoxCeleb2-dev alcanzan aproximadamente 0,9 % EER en VoxCeleb1-O y sistemas de menos de 1 M de parametros alrededor del 2 %. Los checkpoints FlaxSpeaker aqui publicados estan entrenados sobre 381 hablantes, por lo que no son comparables en cifras absolutas.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; con 2,16 M de parametros en float32 el modelo ocupa aproximadamente 8,6 MB, y en float16 unos 4,3 MB (sin contar buffers de audio y el runtime JAX).
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU cualquier modelo consumer (RTX 3090/4090, A100, H100) es mas que suficiente.
- Cabe en GPU consumer: si, en cualquier GPU consumer con JAX/Flax instalado.
- Opciones de despliegue: JAX/Flax junto con la libreria `flaxspeaker` (PyPI) y el repositorio GitHub del autor. No hay publicadas variantes GGUF, vLLM, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | EER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_conformer_small_pfas` | 2,16 M | Recortes de 90-180 frames | 17,60 % / 14,70 % (pooled 1-utt/3-utt en su corpus) | Apache 2.0 | Hugging Face, JAX/Flax |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20,8 M | No aplica (audio) | ~0,9 % en VoxCeleb1-O | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| EfficientTDNN (Wang et al., 2022) | <1 M | No aplica (audio) | ~2 % en VoxCeleb1-O | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| Otros checkpoints FlaxSpeaker Ablation Zoo | Variable | Variable | Variable segun ablation | Apache 2.0 | Coleccion en Hugging Face |

## Limitaciones y advertencias
- No es un producto soportado oficialmente por Google; la reimplementacion proviene de articulos publicados y no reproduce los datos internos usados por los autores originales.
- Los resultados EER son de un checkpoint de ablacion entrenado sobre solo 381 hablantes (<=25 enunciados por hablante); las cifras absolutas no son comparables con sistemas de estado del arte entrenados sobre miles de hablantes.
- La perdida Extended-Set Softmax implementada es una variante propia (0,50 + 0,50 con desplazamiento -log N) que no coincide con la ecuacion 2 del articulo original; igualmente el pooling PFAS usa una extension PFAS-SN con ancla ATP global.
- El frontend de audio implementado no es el mismo que el del paper original (segun la model card, el frontal es Mel log-natural de 80 dimensiones con VAD por energia y CMVN, "not a Hug[gerFace frontend]"; el texto queda truncado en la informacion disponible).
- Discrepancia documentada en la provenance del crop de entrenamiento: el config.json describe recortes variables y la variante actual reproduce la huella de paso 0 de 2,1066; usar recortes fijos de 180 frames produce 2,2174.
- El modelo esta orientado a investigacion y comparativas controladas; no debe usarse como sistema de verificacion biometrica en produccion sin evaluacion adicional.
- Riesgo de alucinacion no aplicable como modelo generativo, pero el embedding puede degradarse en dominios de audio distintos a los de entrenamiento (LibriSpeech, CN-Celeb2, VoxCeleb1).
- La licencia Apache 2.0 permite uso comercial, pero la model card advierte que no se trata de un sistema listo para produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_pfas
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion FlaxSpeaker principal: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
