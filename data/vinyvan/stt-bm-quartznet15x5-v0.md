# VinyVan/stt-bm-quartznet15x5-v0

## Resumen

`stt-bm-quartznet15x5-v0` es un modelo de reconocimiento automatico del habla (ASR) para bambara (`bm`), una lengua mande hablada principalmente en Mali. Lo publica el usuario VinyVan dentro del ecosistema RobotsMali y es un ajuste fino del modelo frances de NVIDIA `stt_fr_quartznet15x5`, entrenado con NVIDIA NeMo y funcion de perdida CTC.

El modelo emplea la arquitectura QuartzNet 15x5, basada en convoluciones separables en canal y tiempo de una dimension, con aproximadamente 18 millones de parametros segun la propia model card. Al ser un modelo CTC de caracteres, transcribe en el conjunto de caracteres visto durante el entrenamiento y no genera puntuacion ni mayusculas.

Su relevancia radica en que cubre un idioma con muy pocos recursos ASR: el ajuste fino se hizo sobre `bam-asr-early`, un corpus de 37 horas derivado en su mayoria del dataset Jeli-ASR (~87%). Se trata de una version v0 de un esfuerzo de investigacion en curso, con un WER del 46,66 % en Bam ASR Early y del 65,42 % en Nyana Eval, ambos sin modelo de lenguaje externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QuartzNet 15x5 (convolucional, convoluciones separables 1D tiempo-canal) con CTC |
| Parametros totales | ~18 M (segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo CTC de audio, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos PyTorch/NeMo; el repo ocupa 0,1 GB) |
| Idiomas soportados | bambara (`bm`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo / PyTorch (`.nemo`), libreria `nemo` |

## Arquitectura y entrenamiento

QuartzNet es una red convolucional disenada para ASR que sustituye las capas recurrentes por convoluciones separables en tiempo y canal de una dimension, lo que reduce drasticamente el numero de parametros manteniendo capacidad expresiva. El modelo decodifica mediante CTC, sin modelo de lenguaje externo en los resultados publicados, y trabaja sobre audio de 16 kHz mono (aunque su preprocesador remuestrea entradas de mayor frecuencia de muestreo).

El ajuste fino se realizo con NVIDIA NeMo durante 25.939 pasos sobre el modelo base `stt_fr_quartznet15x5` de NVIDIA. El corpus de entrenamiento es `bam-asr-early`, con 37 horas de habla bambara transcrita, mayoritariamente procedente del dataset Jeli-ASR (~87 %). Los codigos y configuraciones de ajuste estan en el repositorio `RobotsMali-AI/bambara-asr`. No se documenta en la informacion disponible el uso de RLHF, DPO ni otros esquemas de alineacion, algo esperable en un modelo CTC puro.

## Capacidades

- Transcripcion de voz a texto en bambara a partir de audio de 16 kHz mono (con remuestreo interno para frecuencias superiores).
- Decodificacion CTC por caracteres, sin generacion de puntuacion ni mayusculas.
- Salida como objeto hypothesis con atributo de texto con la transcripcion.
- No soporta tool calling, function calling ni uso como agente: es un modelo ASR puro.
- No dispone de modo de razonamiento, vision ni audio multimodal mas alla de la transcripcion.
- Capacidad multilingue limitada al bambara; el modelo base era frances pero el ajuste fino es especifico de `bm`.
- Integracion nativa con NVIDIA NeMo (`EncDecCTCModel`).

## Casos de uso

- Transcripcion de contenidos en bambara para medios locales: el modelo convierte audio de radio, television o podcast en texto para indexacion y busqueda, aprovechando su bajo coste computacional (~18 M de parametros) para procesar grandes volumenes de audio.
- Subtitulado y archivado de patrimonio oral: grabaciones de tradicion oral y storytellers en bambara pueden transcribirse en lote para crear archivos consultables; aunque el WER es alto, resulta util como primer paso para revision humana.
- Asistentes de voz y atencion ciudadana: integrado en un pipeline que combine ASR con un modelo de lenguaje para responder consultas en bambara en servicios publicos o telefonos de ayuda, con un componente de correccion humana.
- Investigacion linguistica y de recursos: generacion de transcripciones preliminares para nuevos corpus de bambara que alimenten iteraciones futuras del propio modelo.
- Prototipos de educacion y alfabetizacion: aplicaciones que transcriben ejercicios orales de estudiantes para evaluacion asistida, dado el reducido tamano del modelo que permite ejecucion en CPU.
- Validacion de pipelines ASR de bajo recurso: como referencia baseline para comparar nuevas arquitecturas o modelos de lenguaje sobre los mismos conjuntos de evaluacion (Bam ASR Early y Nyana Eval).

## Benchmarks y rendimiento

Los unicos resultados disponibles son los declarados por el autor en la model card, con decodificacion CTC greedy y sin modelo de lenguaje externo. No estan verificados de forma independiente (`verified: false`).

| Benchmark | Decodificacion | WER (%) | CER (%) |
|---|---|---|---|
| Bam ASR Early | CTC | 46,66 | 21,65 |
| Nyana Eval | CTC | 65,42 | 30,66 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparaciones con otros modelos o corpus externos) en la informacion disponible.

## Requisitos de hardware

- Memoria estimada para inferencia: el modelo tiene ~18 M de parametros y el repositorio ocupa 0,1 GB; en precision completa requiere del orden de decenas de MB de memoria de pesos, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no es necesario hardware de datacenter; funciona en cualquier GPU NVIDIA (incluso T4, RTX 3060 o inferiores) y en CPU con latencias aceptables para audio corto.
- Cabe en GPU consumer: si, en practicamente cualquier GPU actual y en equipos sin GPU dedicada.
- Opciones de despliegue: NVIDIA NeMo (`nemo_toolkit['asr']`) es la via oficial; no se documentan exportaciones a llama.cpp, Ollama, vLLM ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible; no se proporcionan mediciones de velocidad en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / tipo | WER declarado | Licencia |
|---|---|---|---|---|---|
| `VinyVan/stt-bm-quartznet15x5-v0` | ~18 M | bambara (`bm`) | ASR convolucional CTC | 46,66 % (Bam ASR Early), 65,42 % (Nyana Eval) | CC-BY-4.0 |
| `stt_fr_quartznet15x5` (NVIDIA) | ~18 M | frances | ASR convolucional CTC | no disponible en esta ficha | licencia NVIDIA (catalogo NGC) |
| Otros modelos ASR para bambara | no disponible | bambara | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos ASR comparables para bambara con metricas publicadas que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo es parte de un esfuerzo de investigacion en curso y que puede no generalizar bien entre condiciones de habla y dialectos distintos.
- El WER es alto (46,66 % en Bam ASR Early y 65,42 % en Nyana Eval), por lo que las transcripciones requieren revision humana en la mayoria de aplicaciones.
- No genera puntuacion ni mayusculas; el texto de salida esta en el conjunto de caracteres visto durante el entrenamiento.
- Fuerte riesgo de alucinacion o sustitucion de palabras en audio ruidoso o con acentos no representados, dado el bajo tamano del modelo y la ausencia de un modelo de lenguaje en la decodificacion publicada.
- Sesgos potenciales derivados de la composicion del corpus (mayoritariamente Jeli-ASR) y de la distribucion de hablantes, no documentados en detalle.
- Licencia CC-BY-4.0: permite uso comercial y derivados con atribucion; hay que cumplir los terminos de atribucion de la licencia.
- Los resultados de benchmarks no estan verificados de forma independiente.
- No hay cuantizaciones publicadas ni soporte documentado en runtimes distintos de NeMo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VinyVan/stt-bm-quartznet15x5-v0
- Modelo base en NVIDIA NGC: https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo/models/stt_fr_quartznet15x5
- Dataset de entrenamiento: https://huggingface.co/datasets/RobotsMali/bam-asr-early
- Repositorio de codigo de ajuste fino: https://github.com/RobotsMali-AI/bambara-asr
- Repositorio de issues: https://github.com/RobotsMali-AI/bambara-asr/issues
- Documentacion de QuartzNet en NeMo: https://docs.nvidia.com/nemo-framework/user-guide/latest/nemotoolkit/asr/models.html#quartznet
- Repositorio de NVIDIA NeMo: https://github.com/NVIDIA/NeMo
