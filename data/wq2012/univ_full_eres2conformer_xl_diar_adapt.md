# wq2012/univ_full_eres2conformer_xl_diar_adapt

## Resumen

`univ_full_eres2conformer_xl_diar_adapt` es un modelo de reconocimiento y verificacion de hablante (extraccion de embeddings de voz) publicado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Implementa una arquitectura ERes2Conformer en su variante XL, con pooling temporal `catp`, entrenada con el objetivo Sub-Center ArcFace (K=3, escala 32, margen 0.32) y puntuada mediante similitud coseno. Devuelve un embedding de 256 dimensiones por audio.

El checkpoint es una reimplementacion desde cero en JAX/Flax basada exclusivamente en papers publicados (GE2E, Dr-Vectors, ATP y PFAS), sin codigo ni datos propietarios, y no es un producto oficialmente soportado por Google. Se presenta como modelo universal entrenado con datos abiertos: 24.110 hablantes y 2.481.542 locuciones limpias procedentes de siete corpus (VoxCeleb1/2, CN-Celeb1/2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome), con aumentacion MUSAN/RIR y perturbacion de velocidad, y sin solapamiento de hablantes frente a los conjuntos de evaluacion.

Su relevancia practica radica en que cubre tanto reconocimiento de hablante en habla limpia como adaptacion a diarizacion en conversaciones con solapamiento (turnos de CallHome sustraidos), y en que ofrece pesos en SafeTensors, Flax Msgpack, TFLite (FP32/INT8) y ONNX (FP32/INT8 con longitud dinamica), lo que permite desplegarlo en entornos sin JAX. El modelo tiene 64.376.300 parametros de inferencia (64.485.852 en los metadatos del Hub), un repositorio de 1,2 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (variante `xl`) con pooling temporal CATP |
| Parametros totales | 64.376.300 de inferencia (encoder + cabeza de scoring; excluye clasificador de entrenamiento). Metadatos del Hub: 64.485.852 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Variable; inferencia JAX con mascara completa hasta 3000 frames (30 s). TFLite con ventana fija sin mascara de 180 frames (1,8 s) |
| Tipos de cuantizacion | FP32 e INT8 (exportaciones TFLite y ONNX) |
| Idiomas soportados | no disponible (modelo de hablante independiente de idioma; corpus de entrenamiento en ingles y chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, Flax Msgpack (`flax_model.msgpack`), TFLite (fp32/int8), ONNX opset-17 (fp32/int8) |
| Dimension del embedding | 256 |
| Frontend de audio | Mel log natural de 80 dimensiones a 16 kHz + VAD por energia a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face) |
| Objetivo de entrenamiento | Sub-Center ArcFace (K=3, scale=32, margin=0.32) |
| Funcion de puntuacion | Similitud coseno |
| Paso de inferencia | `feature-extraction` |
| Biblioteca | flaxspeaker |

## Arquitectura y entrenamiento

El backbone es un ERes2Conformer de tamano XL: un encoder conformer (convolucion + atencion) con pooling temporal atencional CATP que agrega la secuencia de frames en un vector de 256 dimensiones. La perdida de entrenamiento es Sub-Center ArcFace, con K=3 subcentros, escala 32 y margen 0.32; en inferencia la verificacion se realiza por similitud coseno entre embeddings. El frontend no usa extractores de Hugging Face, sino un pipeline propio de Mel log de 80 bandas a 16 kHz con VAD por energia y normalizacion CMVN.

El entrenamiento se executo durante 78.000 pasos con batch de 512 locuciones (aproximadamente 15,06 epocas, semilla 42), sobre un pool de siete corpus (VoxCeleb1/2, CN-Celeb1/2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome) con 24.110 hablantes, 2.481.542 locuciones limpias y aumentacion en tres vias de perturbacion de velocidad mas MUSAN/RIR. Los recortes de entrenamiento fueron de longitud variable `U(80, 220)` frames con mascara de validez exacta. La model card documenta el rastro de reproducibilidad del paso 0: perdida archivada de 14,3797 frente a 14,3801 con recortes variables y 14,4202 con recortes fijos de 220 frames, con una coincidencia etiquetada como `variable_approx`. La desviacion estandar entre semillas 0-2 del EER agrupado a 1-utt es de 0,08-0,41 % absoluto, frente a un intervalo de confianza bootstrap del 95 % de ~0,8 % de semiancho en 8000 ensayos.

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones a partir de audio a 16 kHz.
- Verificacion de hablante 1:1 mediante similitud coseno (EER y minDCF reportados).
- Reconocimiento de hablante 1:N mediante comparacion de embeddings contra un cohorte.
- Adaptacion a diarizacion de hablantes en conversaciones con solapamiento (turnos de CallHome sustraidos del solapamiento).
- Agregacion multi-utterance: la evaluacion incluye 1-utt y 3-utt por hablante.
- Inferencia con secuencias de hasta 30 s en JAX con mascara de validez.
- Despliegue sin JAX mediante ONNX de longitud dinamica `(B, T, 80)` y TFLite de ventana fija de 180 frames.
- Capacidades multilingues: no disponible como dato verificado; el entrenamiento combina corpus en ingles y chino.
- No contempla tool calling, agentes, vision ni audio de otra modalidad.

## Casos de uso

- Verificacion biometrica de acceso por voz: comparar el embedding de una frase corta con el enrolamiento del usuario mediante coseno; el modelo ofrece EER del 0,47 % en VoxCeleb1-O con inferencia JAX enmascarada de secuencia completa.
- Diarizacion de reuniones y llamadas: extraer embeddings por segmento de audio (AMI, ICSI, CallHome) y clusterizarlos para separar hablantes en grabaciones con turnos solapados.
- Autenticacion antifraude en atencion telefonica: usar el embedding como senal de que la voz recibida coincide con el cliente enrolado, complementando otras medidas.
- Deteccion de duplicados y curacion de corpus de audio: calcular embeddings de miles de horas para agrupar locutores y detectar solapamientos entre particiones de entrenamiento y test.
- Etiquetado de hablantes en archivos de podcast o radio: segmentar y agrupar voces para construir transcripciones con atribucion de locutor.
- Despliegue en dispositivos: usar las exportaciones TFLite INT8 con ventana de 180 frames en un dispositivo movil (EER del 1,57 % en VoxCeleb1-O con recorte central, fidelidad coseno media FP32 frente a INT8 de 0,999639).
- Integracion en microservicios sin JAX: servir `model_fp32.onnx` o `model_int8.onnx` con entrada dinamica `(B, T, 80)` mediante `flaxspeaker.ONNXSpeakerRunner` o un runtime ONNX estandar.

## Benchmarks y rendimiento

Los unicos resultados verificables en la informacion disponible son los siguientes; no se proporcionan tablas completas de MMLU, HumanEval ni GSM8K por tratarse de un modelo de hablante, y no se han publicado en la informacion disponible el resto de metricas de `eval_results.json` (EER/minDCF/ROC-AUC por dominio y recortes bootstrap).

| Evaluacion | Configuracion | EER 1-utt |
|---|---|---|
| VoxCeleb1-O oficial (37.611 ensayos) | JAX con mascara, secuencia completa | 0,47 % |
| VoxCeleb1-O oficial (37.611 ensayos) | TFLite FP32, recorte central de 180 frames | 1,58 % |
| VoxCeleb1-O oficial (37.611 ensayos) | TFLite INT8, recorte central de 180 frames | 1,57 % |
| Fidelidad coseno FP32 frente a INT8 (180 frames) | Media `cos` | 0,999639 |
| Fidelidad coseno TFLite frente a JAX (180 frames) | Media `cos` | >= 0,9999 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Inferencia en JAX con FP32: el modelo tiene 64,4 M de parametros; en FP32 ocupa aproximadamente 258 MB de pesos, por lo que cabe con holgura en cualquier GPU con 1-2 GB de VRAM libre.
- Cuantizacion INT8 (TFLite/ONNX): alrededor de 65 MB de pesos; ejecutable en CPU y en dispositivos edge.
- GPU recomendadas: no hay recomendaciones especificas en la informacion disponible; el tamano permite usar NVIDIA RTX 4090, A100 o H100, aunque el modelo no requiere GPU de gama alta.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo moderna; tambien en telefonos mediante TFLite INT8.
- Opciones de despliegue: `flaxspeaker` (JAX/Flax), ONNX Runtime mediante `flaxspeaker.ONNXSpeakerRunner` (`pip install flaxspeaker[onnx]`) y TFLite Runtime. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo indica que la sonda CPU FP32 con recortes variables se situa a 0,0004 de la perdida del paso 0 archivada en TPU con bfloat16.

## Comparativa con modelos similares

Dado que la informacion disponible solo describe este checkpoint, las alternativas de la misma categoria se listan como referencia general y sus cifras no estan verificadas en esta busqueda.

| Modelo | Categoria | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `univ_full_eres2conformer_xl_diar_adapt` | ERes2Conformer XL + CATP + Sub-Center ArcFace | 64,4 M de inferencia | Hasta 30 s (3000 frames) en JAX; 1,8 s en TFLite | VoxCeleb1-O: 0,47 % EER (JAX, secuencia completa) | Apache 2.0 | Hugging Face, PyPI, GitHub |
| Alternativas ERes2Conformer / CAM++ de la comunidad | Reconocimiento de hablante | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas basadas en ECAPA-TDNN | Reconocimiento de hablante | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa numerica frente a modelos de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google: el checkpoint y la biblioteca FlaxSpeaker son una reimplementacion en JAX/Flax a partir de papers publicados, sin codigo ni datos propietarios.
- Riesgo de alucinacion: no aplicable en el sentido de generacion de texto; el riesgo equivalente es la confusion de hablantes cuando la calidad del audio es baja o las condiciones de grabacion difieren.
- Las cifras TFLite (1,57-1,58 % EER) son significativamente peores que las de JAX a secuencia completa (0,47 % EER) porque TFLite solo ve un recorte central de 180 frames (1,8 s) sin mascara; no extrapolar metricas TFLite a evaluaciones de secuencia completa.
- El frontend es propio (`flaxspeaker.AudioFrontend`): no se puede usar un `AutoFeatureExtractor` de Hugging Face sin replicar el pipeline de Mel log de 80 bandas, VAD por energia y CMVN.
- Sesgos conocidos: el pool de entrenamiento combina corpus en ingles y chino (VoxCeleb, CN-Celeb, LibriSpeech, Fisher, AMI, ICSI, CallHome); no hay evidencia en la informacion disponible del comportamiento en otros idiomas o en dominios distintos a los siete corpus.
- Solapamiento de hablantes: aunque se uso adaptacion con turnos de CallHome sin solapamiento, la informacion no documenta hasta que grado maneja habla simultanea real.
- Fuente de incertidumbre estadistica relevante: el semiancho del intervalo bootstrap 95 % es de ~0,8 %, mayor que las diferencias entre variantes de exportacion; las comparaciones finas de EER deben interpretarse con esa tolerancia.
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligacion de conservar avisos; no se incluye en la informacion disponible ninguna restriccion adicional por datos de entrenamiento que deba revisarse antes de produccion.
- Produccion: la evaluacion publicada usa ensayos oficiales de VoxCeleb1-O con puntuacion coseno simple; no se describe calibracion de umbrales ni normalizacion de cohorte completa en la informacion disponible (el indice del repo menciona `cohort_cent...` truncado, pero el contenido de la cohorte no esta disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- Coleccion FlaxSpeaker Core Flagships: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Paper de referencia del checkpoint (arXiv:2612.45261): https://arxiv.org/abs/2612.45261
