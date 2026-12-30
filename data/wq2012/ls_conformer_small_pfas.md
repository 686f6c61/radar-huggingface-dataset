# wq2012/ls_conformer_small_pfas

## Resumen
`wq2012/ls_conformer_small_pfas` es un modelo de extraccion de embeddings de hablante (speaker embeddings) con backbone Conformer de tamano "small", desarrollado por el usuario `wq2012` e implementado en JAX/Flax mediante la libreria `flaxspeaker`. No es un producto oficial de Google, sino una reimplementacion desde cero a partir de papers publicados (GE2E, Dr-Vectors, ATP y PFAS) orientada a verificar altavoces y reconocimiento de hablante mediante similitud de embeddings. Es un checkpoint de ablacion (Tier 1 Controlled Zoo) entrenado sobre un corpus reducido y controlado de LibriSpeech (232 hablantes, 5.788 enunciados) durante 2.400 pasos (~13,27 epocas), con un presupuesto de 2.162.187 parametros de inferencia y una dimension de salida de 640.

El modelo combina un Conformer encoder con pooling temporal PFAS (Parameter-Free Attentive Scoring) y un clasificador de entrenamiento basado en Extended-Set Softmax fusionado. Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible y convergida para tablas comparativas dentro del zoo de ablaciones de FlaxSpeaker, no como un sistema state-of-the-art para produccion. El autor advierte explicitamente que no reproduce los resultados a gran escala de los papers originales y que, para uso real, deben emplearse los seis flagship de la coleccion principal.

Con 49 descargas al cierre de la fecha de esta ficha y licencia Apache 2.0, es un recurso util para investigadores que quieran validar pipelines de speaker verification en JAX o reproducir ablaciones con bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (backbone `conformer`, tamano `small`) con pooling temporal PFAS |
| Parametros totales | 2.162.187 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio; crops de entrenamiento variables U(90, 180) fotogramas) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (datos de entrenamiento en ingles: LibriSpeech) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via libreria `flaxspeaker`, framework JAX/Flax) |
| Dimension de embedding | 640 |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16 kHz + VAD por energia a nivel de fotograma + CMVN |
| Objetivo de entrenamiento | Blended Extended-Set Softmax (0,50 row-softmax + 0,50 extended-set con desplazamiento -log N) |
| Scorer de verificacion | PFAS-SN (`shared_nonlinear`, 4 claves x (32 + 128) + ancla global ATP) |
| Datasets | LibriSpeech (`librispeech_asr`); tags mencionan tambien `cnceleb` y `voxceleb` |
| Pipeline | feature-extraction |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento
El modelo usa un encoder Conformer en configuracion "small" seguido de un pooling temporal parametrizado por PFAS (Parameter-Free Attentive Scoring, arXiv:2203.05642), con una extension propia denotada PFAS-SN que añade atencion de fotogramas `shared_nonlinear` y un ancla ATP (Attentive Temporal Pooling, tomada de un paper de identificacion de idioma, arXiv:2202.12163). El scoring de verificacion sigue las ecuaciones 5-7 del paper de PFAS. El entrenamiento emplea un objetivo Blended Extended-Set Softmax, una variante de FlaxSpeaker que combina 0,50 row-softmax y 0,50 extended-set con un desplazamiento de logits de -log N, distinta de la Eq. 2 del paper original. La salida es un embedding de 640 dimensiones.

El presupuesto de entrenamiento fue de 2.400 pasos de gradiente con mini-batches de 32 enunciados (8 hablantes x 4 enunciados), equivalente a unas 13,27 epocas sobre 5.788 enunciados de 232 hablantes de LibriSpeech, ejecutado en estacion de trabajo CPU con semilla 42, warmup de 240 pasos y un margen de seguridad de S_safe = X + 2 epocas. El frontend procesa audio a 16 kHz con Mel log-natural de 80 dimensiones, VAD por energia y CMVN. La convergencia se documento con EER in-domain: 21,53 % (1 utterance) y 19,50 % (3 utterances) en el paso 400; 11,80 % / 8,10 % en el paso 2000; y 11,20 % / 7,80 % en el paso 2400 (Universal Pooled final: 20,43 % / 16,67 %). La desviacion estandar entre semillas 0-2 es de 0,08-0,41 % absoluto en EER pooled 1-utt, con un intervalo bootstrap del 95 % de ~0,8 %.

## Capacidades
- Extraccion de embeddings de hablante de 640 dimensiones para tareas de speaker verification y speaker recognition.
- Verificacion por similitud entre embeddings (1 utterance y 3 utterances), con scorer PFAS-SN.
- Pooling temporal atencional con ancla global ATP, adaptado a audio de duracion variable.
- Entrenado con crops variables U(90, 180) fotogramas y mascara de validez exacta.
- Evaluacion con metricas EER, min-DCF y ROC-AUC (declaradas en la model card).
- Procesamiento de audio en ingles exclusivamente (LibriSpeech); no se declaran capacidades multilingues.
- No soporta tool calling, agentes, vision ni generacion de texto: es un modelo de feature extraction, no un LLM.

## Casos de uso
- Linea base reproducible para ablaciones: usar este checkpoint como referencia convergida en tablas comparativas dentro del zoo de FlaxSpeaker, permitiendo medir el efecto de variantes de backbone, pooling o funcion de perdida con presupuesto controlado.
- Validacion de pipelines en JAX/Flax: probar el flujo completo de entrenamiento, inferencia y evaluacion con la libreria `flaxspeaker` en entornos donde no se dispone de GPUs intermedios.
- Prototipado de verificacion de hablante en aplicaciones de investigacion: emplear los embeddings de 640 dimensiones para construir sistemas de comparacion por similitud coseno en estudios academicos.
- Test de integracion de frontend de audio: validar implementaciones propias del frontend (Mel 80 dims, VAD por energia, CMVN) comparando resultados con este checkpoint de referencia.
- Ensenanza de tecnicas de speaker recognition: material didactico para mostrar Conformer, PFAS y Extended-Set Softmax con pesos pequenos (2,16 M parametros) y entrenamiento de bajo coste en CPU.
- Benchmark interno de reproducibilidad: usar los fingerprints de paso 0 documentados (2,1508 con crops variables) para comprobar que una reimplementacion produce trazas coherentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible para tareas externas (VoxCeleb1-O, CN-Celeb). La unica metrica documentada es la EER in-domain sobre LibriSpeech con el presupuesto de entrenamiento indicado:

| Metrica | Paso 400 | Paso 2000 | Paso 2400 |
|---|---|---|---|
| EER 1-utt (in-domain) | 21,53 % | 11,80 % | 11,20 % |
| EER 3-utt (in-domain) | 19,50 % | 8,10 % | 7,80 % |
| EER Universal Pooled 1-utt | no disponible | no disponible | 20,43 % |
| EER Universal Pooled 3-utt | no disponible | no disponible | 16,67 % |

Referencias de orientacion citadas por el autor: ECAPA-TDNN en VoxCeleb2-dev alcanza ~0,9 % EER en VoxCeleb1-O y sistemas sub-1M alcanzan ~2 % (Wang et al., EfficientTDNN, 2022). Estos numeros NO son comparables directamente con este checkpoint, que se entrena sobre 232-381 hablantes.

## Requisitos de hardware
- VRAM estimada para inferencia: minima; el checkpoint ocupa 0,1 GB en disco y tiene 2,16 M parametros, por lo que cabe holgadamente en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) ejecutaria inferencia sin limitacion de memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: JAX/Flax mediante `flaxspeaker` (libreria oficial en PyPI). No se documenta exportacion a vLLM, llama.cpp, Ollama ni TGI (no aplicables: es un modelo de audio, no un LLM).
- Latencia y throughput: no disponible; el autor indica entrenamiento en estacion de trabajo CPU, sin cifras de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/ls_conformer_small_pfas` | 2,16 M | no aplica (audio variable) | EER in-domain 11,20 % (1-utt) / 7,80 % (3-utt) | Apache 2.0 | Hugging Face + PyPI |
| ECAPA-TDNN (referencia en paper) | ~20 M | no aplica | ~0,9 % EER VoxCeleb1-O | no disponible | implementaciones abiertas |
| EfficientTDNN (Wang et al., 2022) | <1 M | no aplica | ~2 % EER (VoxCeleb1-O) | no disponible | paper |
| Otros checkpoints del FlaxSpeaker Ablation Zoo | diversos | no aplica | no disponible | Apache 2.0 | Hugging Face Collection |

Nota: las cifras de ECAPA-TDNN y EfficientTDNN provienen de datasets y presupuestos de entrenamiento muy distintos (VoxCeleb2-dev, 5.994 hablantes y ~1,1 M de enunciados), por lo que la comparacion solo es orientativa.

## Limitaciones y advertencias
- Checkpoint de ablation (Tier 1 Controlled Zoo), no disenado para produccion; el autor recomienda usar los 6 modelos flagship de la coleccion principal para uso real.
- Entrenado sobre un corpus reducido: 232 hablantes y 5.788 enunciados de LibriSpeech; la diversidad de hablantes limita la precision absoluta frente a sistemas industriales.
- EER in-domain de ~11 % (1 utterance) muy lejos de los sistemas state-of-the-art (~1-2 % en VoxCeleb1-O); no apto para aplicaciones sensibles de seguridad.
- No es un producto oficial de Google y no reproduce los resultados a gran escala de los papers GE2E, Dr-Vectors, ATP y PFAS.
- Solo audio en ingles (LibriSpeech); no se declaran idiomas soportados. Riesgo de sesgo hacia acentos, generos y condiciones acusticas representadas en LibriSpeech.
- Riesgo de sobreajuste al dominio: las cifras de EER son in-domain; el rendimiento fuera de dominio (por ejemplo, VoxCeleb1-O o CN-Celeb) no esta documentado.
- La evaluacion con bootstrap tiene un intervalo del 95 % de ~0,8 %, por lo que diferencias pequenas entre checkpoints pueden no ser significativas.
- Requiere la libreria `flaxspeaker` (JAX/Flax) para cargar los pesos; no hay formato GGUF ni ONNX publicado.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte que este checkpoint no es adecuado para ello por sus limitaciones.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_pfas
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
