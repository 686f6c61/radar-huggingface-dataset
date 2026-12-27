# wq2012/univ_conformer_small_pfas_ge2e

## Resumen

`univ_conformer_small_pfas_ge2e` es un modelo de extraccion de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo combina un backbone Conformer de tamano "small" con un cabezal de pooling temporal PFAS y se entrena con una funcion de perdida GE2E softmax para producir representaciones de 640 dimensiones utiles en tareas de verificacion e identificacion de hablante.

El checkpoint tiene 2.162.187 parametros de inferencia (encoder mas cabezal de scoring) y un repositorio de aproximadamente 0,1 GB. Se entreno durante 4.600 pasos sobre un corpus controlado de 9.447 utterances y 381 hablantes procedente de LibriSpeech, CN-Celeb2 y VoxCeleb1. Es relevante porque ofrece un punto de comparacion reproducible y ligero, ejecutable incluso en CPU, dentro de un benchmark controlado; no obstante, sus prestaciones absolutas no son comparables a sistemas industriales entrenados sobre miles de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante small) con pooling temporal PFAS y perdida GE2E softmax |
| Parametros totales | 2.162.187 (encoder + cabezal de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada basada en ventanas de audio; entrenado con recortes variables de 90 a 180 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de audio, no texto; entrenado con corpus en varios idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y Flax Msgpack (`flax_model.msgpack`) |
| Dimension de salida (embedding) | 640 |
| Frontend de audio | Mel logarithmico natural de 80 dimensiones a 16.000 Hz, VAD por energia a nivel de frame y CMVN |
| Libreria | flaxspeaker (JAX/Flax) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer de tamano pequeno, entrenado con la perdida GE2E softmax sobre la matriz de test-vs-enrollment de split-batch par/impar (no con centroides leave-one-out, dado que el scoring no es coseno). El cabezal de verificacion es PFAS-SN, una extension de PFAS del propio proyecto que combina atencion de frames `shared_nonlinear` con un ancla ATP global (4 claves por 32 + 128, siguiendo las ecuaciones 5-7 del paper de PFAS). El frontend procesa audio a 16.000 Hz con 80 coeficientes Mel y aplica VAD y CMVN, gestionado por `flaxspeaker.AudioFrontend` y no por un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizo durante 4.600 pasos con lotes de 32 utterances (8 hablantes x 4 utterances), aproximadamente 15,58 epocas sobre 9.447 utterances de 381 hablantes (LibriSpeech + CN-Celeb2 + VoxCeleb1), con semilla 42, en una estacion de trabajo con CPU. Se usaron recortes de longitud variable U(90, 180) frames con mascara de validez exacta. El EER universal pooled evoluciono de 24,41 % (1 utterance) / 21,37 % (3 utterances) en el paso 400 a 19,20 % / 16,00 % en el paso 4000 y 18,31 % / 15,53 % en el paso 4600. La desviacion estandar entre semillas 0-2 de EER pooled a 1 utterance es de 0,08-0,41 puntos absolutos, con un intervalo de confianza bootstrap al 95 % de ~0,8 %.

## Capacidades

- Extraccion de embeddings de hablante de 640 dimensiones a partir de audio.
- Verificacion de hablante (comparacion de pares de utterances).
- Identificacion de hablante (comparacion frente a un conjunto de enrollments).
- Scoring con PFAS-SN, que combina atencion de frames y un ancla temporal global.
- Entrenado sobre dominios multiples (LibriSpeech, CN-Celeb2 y VoxCeleb1), lo que aporta robustez entre dominios.
- Inferencia en JAX/Flax, portable a CPU y GPU.
- No soporta tool calling, agentes, vision ni generacion de texto: es un modelo de feature extraction de audio.

## Casos de uso

- Verificacion biometrica ligera en dispositivos: el modelo (2,16 M de parametros) puede extraer embeddings de 640 dimensiones en tiempo real para validar la identidad de un hablante en entornos embebidos sin GPU dedicada.
- Enrolamiento y reconocimiento en asistentes de voz: permite construir un indice de embeddings por usuario y resolver consultas de identificacion comparando distancias o puntuaciones PFAS-SN.
- Benchmark reproducible de investigacion: sirve como referencia controlada en experimentos comparativos (distintos backbones, cabezales o funciones de perdida) dentro del propio marco FlaxSpeaker.
- Diarizacion de hablante en grabaciones cortas: los embeddings pueden agruparse por similitud para separar intervenciones en reuniones o entrevistas de duracion moderada.
- Control de acceso en linea telefónica: integrable en tuberias de atencion al cliente para comprobar de forma rapida que quien llama es el titular registrado.
- Analisis forense de audio preliminar: util como primer filtro para comparar muestras y priorizar las que requieren revision humana experta.
- Prototipos de deteccion de anomalias en audio: al ser un modelo pequeno y con licencia permisiva, permite experimentar rapidamente en pipelines de investigacion con presupuestos limitados.

## Benchmarks y rendimiento

Datos disponibles de la model card (EER universal pooled durante el entrenamiento):

| Momento | EER pooled 1-utt | EER pooled 3-utt |
|---|---|---|
| Paso 400 | 24,41 % | 21,37 % |
| Paso 4000 (rodilla) | 19,20 % | 16,00 % |
| Paso 4600 (final) | 18,31 % | 15,53 % |

Referencias del propio autor: sistemas ECAPA-TDNN publicados entrenados en VoxCeleb2-dev alcanzan ~0,9 % EER en VoxCeleb1-O completo (Desplanques et al., 2020), y sistemas de menos de 1 M de parametros ~2 % (Wang et al., EfficientTDNN, 2022). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de texto, dado que el modelo no es textual. El archivo `eval_results.json` del repositorio contiene las metricas EER (1-utt y 3-utt), minDCF y ROC-AUC por dominio.

## Requisitos de hardware

- VRAM estimada: muy baja (modelo de 2,16 M de parametros, ~0,1 GB en disco); cabe en cualquier GPU consumer, integrada y tambien en CPU.
- GPU recomendadas: ninguna en particular; funciona en cualquier acelerador compatible con JAX (CUDA, ROCm) o en CPU.
- Cabe en GPU consumer: si, en todas las gamas (incluso MX250 / iGPU).
- Opciones de despliegue: JAX/Flax mediante la libreria `flaxspeaker` (PyPI `flaxspeaker`); no hay versiones GGUF ni integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que el entrenamiento se ejecuto en CPU, sin cifras de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (EER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_conformer_small_pfas_ge2e` | 2,16 M | Audio variable 90-180 frames | 18,31 % (1-utt) / 15,53 % (3-utt) en corpus controlado de 381 hablantes | Apache 2.0 | HF (wq2012) |
| ECAPA-TDNN (referencia paper) | ~20 M (tipico) | Segmentos de audio | ~0,9 % en VoxCeleb1-O | Diversas, segun implementacion | Implementaciones abiertas (SpeechBrain, etc.) |
| EfficientTDNN (Wang et al., 2022) | <1 M | Segmentos de audio | ~2 % en VoxCeleb1 | Segun implementacion original | No disponible como checkpoint de JAX/Flax |

Es importante tener en cuenta que las cifras no son comparables directamente: el modelo de este ficha se entrena sobre 381 hablantes (<=25 utterances cada uno) mientras que los sistemas de referencia usan VoxCeleb2-dev con 5.994 hablantes y ~1,1 M de utterances. La comparativa es util como referencia orientativa, no como medida equivalente.

## Limitaciones y advertencias

- No es un producto oficial de Google: es una reimplementacion didactica de los papers (GE2E, Dr-Vectors, ATP y PFAS) dentro de FlaxSpeaker.
- No es una reproduccion a gran escala: 381 hablantes y 9.447 utterances frente a los miles de hablantes de los benchmarks industriales; el EER absoluto esta acotado por la diversidad de hablantes del corpus de entrenamiento.
- El EER (18,31 % con 1 utterance) es muy superior al de sistemas de referencia (~0,9 % en VoxCeleb1-O) y no debe usarse en produccion para autenticacion biometrica.
- No dispone de frontend de Hugging Face (`AutoFeatureExtractor`): es necesario usar `flaxspeaker.AudioFrontend` con Mel a 16 kHz, VAD y CMVN.
- Riesgo de alucinacion no aplicable (no es un modelo generativo de texto); sin embargo, las puntuaciones de similitud pueden degradarse con ruido, reverberacion o dominios alejados del corpus de entrenamiento.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales conocidas para uso comercial, siempre que se cumpla la atribucion y se respete el aviso de no ser un producto oficial de Google.
- La ventana de entrada esta acotada a recortes variables de 90-180 frames en entrenamiento; no esta documentado el comportamiento optimo para audios mas largos.
- Uso en produccion: se recomienda tratarlo como referencia de investigacion o componente auxiliar, no como sistema de verificacion primario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wq2012/univ_conformer_small_pfas_ge2e
- Coleccion FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub del proyecto: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
