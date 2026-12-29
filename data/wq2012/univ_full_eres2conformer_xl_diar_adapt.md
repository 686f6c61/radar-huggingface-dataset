# wq2012/univ_full_eres2conformer_xl_diar_adapt

## Resumen

`univ_full_eres2conformer_xl_diar_adapt` es un modelo de extraccion de embeddings de locutor (speaker verification y speaker recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. No es un modelo generativo: su funcion es convertir un fragmento de audio en un vector de 256 dimensiones que representa la identidad del hablante, de modo que dos fragmentos pueden compararse mediante similitud coseno para decidir si pertenecen a la misma persona.

La arquitectura es un backbone `eres2conformer` en variante `xl` con pooling temporal atencional (`catp`) y objetivo de entrenamiento Sub-Center ArcFace (K=3, scale=32, margin=0.32). El checkpoint de inferencia tiene 64.376.300 parametros (el total del repositorio en el Hub es 64.485.852, que incluye pesos de clasificacion solo de entrenamiento) y se distribuye en tres formatos de pesos: safetensors, Flax Msgpack y exportaciones TFLite y ONNX.

Es relevante ahora porque es una reimplementacion desde cero en JAX/Flax basada unicamente en papers publicados, entrenada sobre un pool abierto de siete corpus (VoxCeleb1/2, CN-Celeb1/2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome) con 24.110 locutores y 2.481.542 enunciados limpios, sin solapamiento de locutores con los conjuntos de evaluacion. Ademas incluye una adaptacion especifica a diarizacion conversacional, lo que permite desplegarlo sin dependencias de JAX mediante ONNX o en dispositivos con TFLite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | eres2conformer (variante xl), backbone de reconocimiento de locutor con pooling temporal atencional `catp` |
| Parametros totales | 64.376.300 en inferencia (encoder + cabecera de scoring); 64.485.852 en el repo, incluyendo clasificador solo de entrenamiento |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no es un modelo de contexto de texto; ventana de inferencia JAX hasta 3000 frames (30 s); ventana fija de 180 frames (1,8 s) en TFLite; entrada dinamica `(B, T, 80)` en ONNX |
| Tipos de cuantizacion | FP32 e INT8 (TFLite y ONNX); Msgpack nativo Flax sin cuantizar |
| Idiomas soportados | no disponible (modelo de audio agnostico al idioma; datos de entrenamiento en ingles y chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, Flax Msgpack, TFLite (FP32/INT8), ONNX (FP32/INT8, opset 17) |

## Arquitectura y entrenamiento

El backbone `eres2conformer` combina conformer (self-attention mas convolucion en profundidad) con representaciones de embedding a nivel de locutor, y en esta variante se le anade una cabeza de pooling temporal atencional (`catp`) repurposada del paper de identificacion de idioma ATP. La salida es un embedding de 256 dimensiones. El entrenamiento usa Sub-Center ArcFace con tres subcentros por locutor, escala 32 y margen 0,32, y la verificacion se realiza por similitud coseno.

El checkpoint se entreno durante 78.000 pasos de gradiente con batch de 512 enunciados (unas 15,06 epocas en el pool), semilla 42 y warmup de 1500 pasos, con recortes de longitud variable U(80, 220) frames y mascara de validez exacta. El pool de entrenamiento vertebrador combina VoxCeleb1/2, CN-Celeb1/2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome, con 24.110 locutores base y 2.481.542 enunciados limpios, expandidos mediante perturbacion de velocidad de tres vias y aumentacion con MUSAN/RIR. Los turnos conversacionales de CallHome se procesaron con sustraccion de solapamiento. El frontend es de 80 dimensiones de Mel logaritmico natural a 16 kHz, con VAD a nivel de frame por energia y CMVN, implementado en `flaxspeaker.AudioFrontend` y no como `AutoFeatureExtractor` de Hugging Face.

La reproducibilidad se documenta con una huella de perdida en el paso 0 (14,3797 archivado frente a 14,3801 con el codigo actual y recortes U(80, 220)) y con una desviacion tipica entre semillas del EER pooled de una sola locucion de 0,08-0,41 % absoluto, con un intervalo de confianza bootstrap del 95 % de aproximadamente mas o menos 0,8 % sobre 8.000 ensayos.

## Capacidades

- Extraccion de embeddings de locutor de 256 dimensiones a partir de audio a 16 kHz.
- Verificacion de locutor (misma persona o distinta) mediante similitud coseno con umbrales calibrables.
- Reconocimiento e identificacion de locutor frente a un cohorte de referencia, con centroides de cohorte incluidos.
- Adaptacion especifica a diarizacion conversacional, gracias al entrenamiento con CallHome, AMI, ICSI y Fisher.
- Evaluacion con EER, minDCF y ROC-AUC, reportados para 1 y 3 locuciones.
- Inferencia de longitud variable en JAX hasta 30 s (3000 frames) y en ONNX con tensores dinamicos `(B, T, 80)`.
- Despliegue sin JAX mediante `flaxspeaker.ONNXSpeakerRunner`.
- Exportacion a TFLite con ventana fija de 180 frames (1,8 s) para entornos de recursos limitados.
- No dispone de tool calling, generacion de texto, razonamiento multi-paso ni capacidades de vision o audio generativo.

## Casos de uso

- Verificacion biométrica de acceso por voz: se compara el embedding de una locucion de prueba contra el embedding registrado del usuario con similitud coseno y un umbral derivado de `calib`, util en autenticacion telefonica o control de acceso a aplicaciones.
- Diarizacion de reuniones y llamadas: el modelo esta adaptado a audio conversacional (AMI, ICSI, CallHome) y puede generar embeddings por segmento para agrupar y etiquetar interlocutores en transcripciones de reuniones.
- Enriquecimiento de transcripciones ASR: un pipeline puede asociar cada turno de texto de un sistema de reconocimiento de voz a un identificador de locutor estable, mejorando la atribucion de hablante en actas y subtitulados.
- Deteccion de fraude y suplantacion en atencion telefonica: comparar la voz del llamante contra la del cliente registrado para marcar llamadas sospechosas con una puntuacion continua y auditoria de ROC-AUC y minDCF.
- Indexado y busqueda de archivos de audio por identidad: precalcular embeddings de 256 dimensiones para una base de grabaciones y recuperar todas las intervenciones de un locutor concreto mediante busqueda vectorial.
- Despliegue en dispositivos: los modelos TFLite FP32 e INT8 con ventana de 180 frames permiten ejecutar la extraccion de embeddings en movil o en un procesador embebido sin runtime de JAX, a costa de reducir el EER de 0,47 % (JAX con mascara) a 1,58 % / 1,57 %.
- Control de calidad de datos de entrenamiento: filtrar conjuntos de datos de voz evitando duplicados de locutor entre particiones, comparando embeddings contra centroides de cohorte.
- Analisis de participacion en grabaciones largas: la inferencia JAX con mascara hasta 3000 frames permite procesar segmentos de hasta 30 s, encadenandolos para cubrir episodios de podcasts o programas completos.

## Benchmarks y rendimiento

La model card no incluye la tabla completa de `eval_results.json`, por lo que solo constan los datos explicitamente citados en el texto disponible.

| Evaluacion | Metrica | Valor |
|---|---|---|
| VoxCeleb1-O oficial (37.611 ensayos), TFLite FP32, recorte central 180 frames | EER 1-utt | 1,58 % |
| VoxCeleb1-O oficial, TFLite INT8, recorte central 180 frames | EER 1-utt | 1,57 % |
| VoxCeleb1-O oficial, JAX con mascara y secuencia completa | EER 1-utt | 0,47 % |
| Fidelidad TFLite INT8 frente a FP32 (180 frames) | coseno medio | 0,999639 |
| Fidelidad TFLite frente a JAX (180 frames) | coseno | >= 0,9999 |
| Reproducibilidad entre semillas 0-2 | desviacion tipica del EER pooled 1-utt | 0,08-0,41 % absoluto |
| Incertidumbre bootstrap, 8.000 ensayos | semiancho del IC 95 % | ~0,8 % |

No se han publicado en la informacion disponible resultados completos de EER, minDCF y ROC-AUC por dominio (VoxCeleb2, CN-Celeb, AMI, CallHome, etc.) que permitan construir una comparativa numerica fiable.

## Requisitos de hardware

- Inferencia en JAX/Flax con FP32: alrededor de 258 MB solo en pesos (64,4 M de parametros), con un pico de memoria adicional bajo por activaciones en ventanas de pocos segundos; cabe sin problema en cualquier GPU consumer reciente (RTX 3060 12 GB, RTX 4090 24 GB), en una A100 u H100 y tambien en CPU para audio de hasta 30 s.
- Inferencia ONNX: pesos FP32 similares (unos 258 MB), compatible con GPU u CPU mediante `flaxspeaker.ONNXSpeakerRunner`.
- TFLite FP32/INT8: entorno de pocos cientos de MB en RAM; el modelo INT8 reduce aproximadamente a la mitad el peso de los tensores y esta pensado para moviles y hardware sin JAX.
- No se publican datos de latencia ni throughput (enunciados por segundo) en la informacion disponible.
- Opciones de despliegue documentadas: JAX/Flax (libreria `flaxspeaker`), ONNX Runtime mediante `flaxspeaker[onnx]` y TFLite con `jax2tf`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings de audio.
- El repositorio ocupa 1,2 GB porque incluye los cuatro formatos de exportacion, por lo que conviene seleccionar un unico artefacto en produccion en lugar de descargar todo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| `univ_full_eres2conformer_xl_diar_adapt` | eres2conformer xl + catp, ArcFace | 64,4 M en inferencia | Hasta 30 s en JAX; 1,8 s en TFLite; dinamico en ONNX | Apache-2.0 | Hugging Face, GitHub y PyPI (`flaxspeaker`) | EER 0,47 % en VoxCeleb1-O con JAX con mascara |
| ECAPA-TDNN (SpeechBrain SGD) | TDNN + pooling atencional | no disponible | no disponible | Apache-2.0 | Hugging Face | no disponible en la informacion buscada |
| WavLM / XLSR con cabeza de locutor | transformador de audio auto-supervisado | no disponible | no disponible | variable segun checkpoint | Hugging Face | no disponible en la informacion buscada |
| reimplementaciones publicas de ERes2Net / ERes2Conformer en PyTorch | CNN + conformer | no disponible | no disponible | variable | GitHub | no disponible en la informacion buscada |

La comparativa numerica entre estos modelos no esta disponible en la informacion proporcionada; los datos de terceros habrian de obtenerse de sus respectivas model cards y evaluaciones independientes.

## Limitaciones y advertencias

- Sesgos conocidos: el pool de entrenamiento combina corpus en ingles y chino (VoxCeleb, LibriSpeech, Fisher, CN-Celeb), por lo que el rendimiento puede degradarse en hablantes de otras lenguas o acentos no representados.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si la necesidad de calibrar umbrales: las decisiones de aceptacion dependen de la distribucion del dominio y de `cohort_centroids.npz` y `calib`, cuyos detalles numericos no se recogen en la informacion disponible.
- El checkpoint TFLite usa una ventana fija, sin mascara, de 180 frames y ve un recorte central; su EER en VoxCeleb1-O (1,57-1,58 %) es mas de tres veces peor que el de inferencia JAX completa con mascara (0,47 %). No es un sustituto valido para audio de mas de 1,8 s en aplicaciones sensibles.
- El frontend es un componente propio (`flaxspeaker.AudioFrontend`) con Mel de 80 dimensiones, VAD por energia y CMVN, que no es un `AutoFeatureExtractor` de Hugging Face; reutilizarlo con otro pipeline sin replicar ese preprocesado produce embeddings invalidos.
- El modelo no es un producto oficial de Google: es una reimplementacion desde cero a partir de papers publicados, sin codigo ni datos propietarios.
- Los datos de evaluacion se restringen a los citados en el texto; no hay garantias publicadas para dominios de telefono de banda estrecha, audio fuertemente ruidoso ni locutores no humanos.
- Aunque la licencia Apache-2.0 permite uso comercial, los corpus de entrenamiento (VoxCeleb, CN-Celeb, CallHome, entre otros) tienen sus propias condiciones de uso que deben revisarse antes de emplear el modelo en un producto.
- El semiancho del IC 95 % bootstrap (~0,8 %) indica que las diferencias inferiores a ese margen no deben considerarse significativas.
- El autor reclama unicamente 110 descargas y 0 likes en el Hub; la madurez del ecosistema `flaxspeaker` es baja y conviene auditar el codigo antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- Coleccion FlaxSpeaker Core Flagships (6 modelos): https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (Attentive Temporal Pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Datasets citados en el Hub: https://huggingface.co/datasets/librispeech_asr, https://huggingface.co/datasets/cnceleb, https://huggingface.co/datasets/voxceleb
