# Younicorn/distil-small.en-CT2

## Resumen

`Younicorn/distil-small.en-CT2` es una conversión a CTranslate2 del modelo de reconocimiento automático del habla (ASR) `distil-whisper/distil-small.en`, una versión destilada de Whisper small orientada exclusivamente al inglés. El modelo original lo desarrolla el equipo Distil-Whisper (Hugging Face, con colaboración de OpenAI y otros), y esta variante la publica el usuario Younicorn como artefacto listo para servir con CTranslate2, la librería de inferencia optimizada que se usa habitualmente detrás de servidores como faster-whisper.

La relevancia práctica de esta conversión es el rendimiento en hardware modesto: el repositorio ocupa 0,5 GB y contiene dos carpetas de pesos (`float16/` de 337 MB e `int8_float16/` de 174 MB) que se cargan con distintos tipos de cómputo en tiempo de carga. Según las mediciones del autor en una RTX 4070 Ti (12 GB), el modelo transcribe a 73,4 veces tiempo real en float16 y 63,2 veces en int8_float16, con un WER de 8,33 % y 8,28 % respectivamente sobre fleurs-en.

Es, por tanto, una pieza de infraestructura más que un modelo nuevo: permite desplegar ASR en inglés con latencia baja y huella de memoria reducida (541-637 MB en carga ligera) en GPU de consumo o en CPU, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper destilado, distil-small.en) |
| Parametros totales | no disponible (repo de 0,5 GB con dos carpetas de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper small, no especificada en la informacion) |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (este ultimo para CPU Intel) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo base es `distil-whisper/distil-small.en`, una destilación de Whisper small que reduce el número de capas del decoder (de 12 a 2 en la familia distil-whisper) manteniendo el encoder y el esquema encoder-decoder de Whisper. La destilación se realiza sobre pseudo-etiquetas generadas por el modelo grande, con el objetivo de conservar la calidad de transcripción en inglés reduciendo el coste computacional. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

Esta variante concreta no reentrena el modelo: aplica una conversión a CTranslate2 con cuantización a 8 bits (int8) y almacena dos precisiones. La innovación práctica está en el formato de despliegue: cada carpeta se carga con el tipo de cómputo elegido en el momento de la carga, de modo que `float16/` puede ejecutarse como float16, bfloat16, int8 o float32, mientras que `int8_float16/` ocupa la mitad de disco y se carga con los tipos int8. No se mencionan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en inglés.
- Inferencia acelerada con CTranslate2 y CUDA, o en CPU.
- Ejecución con múltiples precisiones sin cambiar de carpeta de pesos en la mayoría de casos (float16, bfloat16, int8, float32).
- Cuantización int8 para reducir el tamaño de descarga a la mitad (174 MB frente a 337 MB).
- No dispone de traducción, detección de idioma ni transcripción multilingüe, al estar entrenado solo en inglés.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas en inglés: el modelo procesa audio a más de 60 veces tiempo real en GPU, por lo que una hora de audio se transcribe en menos de un minuto, adecuado para pipelines de actas automáticas.
- Subtitulado de vídeo en lote: con CTranslate2 y decodificación por lotes se pueden generar subtítulos en inglés para archivos de vídeo en servidores con GPU de consumo.
- Asistentes de voz en tiempo real: la huella de memoria de 541-637 MB en carga ligera permite convivir con otros servicios en una misma GPU de 12 GB.
- Servicios de transcripción en CPU: la carpeta `int8_float16/` y el soporte de int16 para CPU Intel permiten desplegar en servidores sin GPU con un consumo de disco de 174 MB.
- Búsqueda y análisis de contenido hablado: transcripción de archivos de audio para indexarlos y permitir búsqueda por texto en inglés.
- Dictado y entrada de voz en aplicaciones: integración en aplicaciones de escritorio o móviles mediante CTranslate2 o faster-whisper, con baja latencia en clips cortos.
- Evaluación comparativa de cuantizaciones: el repositorio incluye dos precisiones con métricas de WER y velocidad medidas, útil para elegir entre calidad y tamaño en un despliegue.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, sobre fleurs-en (WER, %):

| Carpeta | Tamano | Calidad (WER fleurs-en) | Velocidad (GPU) | Memoria en carga ligera |
|---|---|---|---|---|
| `float16/` | 337 MB | 8,33 % | 73,4x tiempo real | 637 MB |
| `int8_float16/` | 174 MB | 8,28 % | 63,2x tiempo real | 541 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo es de ASR y no de texto generativo.

## Requisitos de hardware

- VRAM estimada: 541 MB (int8_float16) y 637 MB (float16) en carga ligera; un batch mayor incrementa el consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el autor midió en una RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más de VRAM; también se ejecuta en CPU.
- Opciones de despliegue: CTranslate2 (librería nativa), faster-whisper (que usa CTranslate2 por debajo) y servidores propios basados en CTranslate2.
- Latencia y throughput estimados: 73,4x tiempo real en float16 y 63,2x en int8_float16 en GPU (RTX 4070 Ti), según el autor. No hay cifras publicadas para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distil-small.en-CT2 | no disponible (repo 0,5 GB) | no disponible | WER 8,28-8,33 % en fleurs-en; 63-73x tiempo real en RTX 4070 Ti | MIT | Hugging Face (CTranslate2) |
| distil-whisper/distil-small.en (modelo base) | ~166 M (Whisper small destilado, dato no confirmado en la informacion) | no disponible | no disponible en la informacion | MIT | Hugging Face (Transformers) |
| Whisper small (openai/whisper-small) | ~244 M (dato no confirmado en la informacion) | no disponible | no disponible en la informacion | MIT | Hugging Face (Transformers) |

La ventaja de esta variante frente al modelo base es el formato CTranslate2 con cuantización int8 y las métricas de velocidad publicadas; frente a Whisper small, la destilación reduce el coste computacional a cambio de una calidad ligeramente inferior y de limitarse al inglés. No se dispone de datos comparativos de benchmarks entre los tres modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no detecta idioma ni transcribe otros idiomas.
- Al ser una destilación de Whisper small, la precisión en acentos marcados, ruido de fondo, audio musical o habla solapada puede degradarse respecto a modelos mayores.
- Riesgo de alucinación en segmentos de silencio o audio ininteligible, comportamiento conocido en la familia Whisper.
- Las mediciones de WER y velocidad provienen de un único entorno (RTX 4070 Ti, CTranslate2, CUDA) y de un único conjunto (fleurs-en); no hay validación en CPU ni en otros datasets.
- La cuantización int8 puede introducir pequeñas variaciones de calidad según el hardware y el tipo de cómputo elegido.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales de Whisper.
- El repositorio tiene muy pocas descargas (56) y ningún like, por lo que no cuenta con validación de la comunidad.
- No hay información sobre la longitud máxima de audio soportada ni sobre el comportamiento con batches grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/distil-small.en-CT2
- Modelo base: https://huggingface.co/distil-whisper/distil-small.en
- CTranslate2 (librería de inferencia): https://github.com/OpenNMT/CTranslate2
- faster-whisper (implementación basada en CTranslate2): https://github.com/SYSTRAN/faster-whisper
- Whisper (OpenAI): https://github.com/openai/whisper
