# VinyVan/soloba-tdt-0.6b-v1.5

## Resumen

`soloba-tdt-0.6b-v1.5` es un modelo de reconocimiento automatico del habla (ASR) para bambara (`bm`) desarrollado por VinyVan como ajuste fino de `RobotsMali/soloba-tdt-0.6b-v0.5` sobre el subconjunto revisado por humanos del corpus Kunkado (unas 40 horas de audio transcrito). El modelo emplea una arquitectura FastConformer con decodificador Transducer TDT (Token-and-Duration Transducer), una variante de RNN-T que predice de forma conjunta el token y su duracion, y cuenta con aproximadamente 0,6 mil millones de parametros.

El modelo resuelve la transcripcion de voz en un idioma de bajos recursos como el bambara, donde las opciones comerciales de ASR tienen una cobertura muy limitada. Su relevancia radica en que se publica bajo licencia CC-BY-4.0 con pesos en formato NeMo/PyTorch, lo que permite reutilizarlo y adaptarlo en proyectos de investigacion y productos locales.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + Token-and-Duration Transducer (TDT, decoder autorregresivo) |
| Parametros totales | ~0,6 B (indicado en el nombre y en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch/NeMo en el repo, tamano 2,5 GB) |
| Idiomas soportados | Bambara (`bm`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch/NeMo (checkpoint `.nemo`), libreria `nemo` |

## Arquitectura y entrenamiento

El modelo combina un encoder FastConformer —version optimizada de Conformer con downsampling convolucional separable en profundidad de factor 8— con un decodificador TDT, variante de RNN-T que predice conjuntamente el token y su duracion. El tokenizer se entreno sobre las transcripciones del conjunto de entrenamiento de `RobotsMali/kunkado` mediante el script oficial de tokenizacion de NeMo.

El ajuste fino se realizo con NVIDIA NeMo durante 40.000 pasos sobre `RobotsMali/soloba-tdt-0.6b-v0.5`, con tamano de lote 32, usando el subconjunto revisado por humanos de Kunkado (~40 horas de habla bambara). El texto se normalizo con `bambara-normalizer` antes del entrenamiento (normalizacion de numeros, eliminacion de puntuacion y de etiquetas). No se documenta el uso de RLHF ni de DPO, ni el numero total de tokens de audio vistos en el preentrenamiento del modelo base. Los codigos y configuraciones de ajuste estan disponibles en el repositorio `RobotsMali-AI/bambara-asr`.

## Capacidades

- Transcripcion de voz a texto en bambara a partir de audio mono (WAV), con remuestreo interno a 16 kHz.
- Decodificacion TDT con prediccion conjunta de token y duracion, lo que reduce el numero de pasos de decodificacion frente a RNN-T clasico.
- Salida como objeto hypothesis con atributo `text` (NeMo >= 2.3).
- No genera mayusculas ni puntuacion de forma consistente.
- No produce etiquetas de eventos acusticos presentes en las transcripciones de Kunkado.
- No dispone de soporte de tool calling, agentes, vision ni audio generativo: es un modelo exclusivamente ASR.
- Compatibilidad documentada con NeMo 2.5.0; en versiones 2.7.x requiere un parche de configuracion (`key_phrase_items_list`).

## Casos de uso

- Transcripcion de audios de campo en proyectos de documentacion linguistica del bambara: el modelo acepta WAV mono a 16 kHz y devuelve texto plano, adecuado para procesar grabaciones etnograficas con un pipeline NeMo.
- Subtitulado y transcripcion de contenidos en bambara para medios locales: con ~40 horas de entrenamiento especifico en el idioma, ofrece una base funcional que puede postprocesarse para restaurar puntuacion.
- Sistemas de atencion al ciudadano en Mali: integrado en un backend NeMo, puede convertir consultas de voz en texto para un sistema de clasificacion o enrutamiento posterior.
- Investigacion en ASR de bajos recursos: sirve como punto de partida (fine-tuning) para otros idiomas mande o para adaptacion a dialectos, dado su licencia CC-BY-4.0 y codigo de entrenamiento publico.
- Evaluacion comparativa de arquitecturas TDT frente a RNN-T o CTC en idiomas con poca disponibilidad de datos.
- Prototipos de asistencia por voz en aplicaciones educativas o sanitarias en zonas con baja alfabetizacion, donde la entrada por voz en lengua local es critica.
- Generacion de corpus pseudo-etiquetados: transcribir grandes volumenes de audio sin anotar y filtrar por confianza para ampliar datasets de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Decoding | WER (%) | CER (%) |
|---|---|---|---|
| Kunkado (test, bm) | TDT | 39,79 | 23,22 |
| Nyana Eval (test, bm) | TDT | 39,81 | 22,91 |

No se han publicado otros resultados de benchmarks en la informacion disponible. No hay comparaciones con modelos alternativos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~0,6 B de parametros en fp32 (repo de 2,5 GB) se situa en el rango de 2-4 GB, aunque no se documenta el consumo real.
- GPU recomendadas: no disponible; al ser un modelo NeMo/PyTorch, cualquier GPU CUDA compatible con PyTorch y NeMo deberia poder ejecutarlo.
- Cabe en GPU de consumo: previsiblemente si (p. ej. RTX 3060/4090), aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: NVIDIA NeMo (`nemo.collections.asr`), con transcripcion por lotes mediante `ASRModel.transcribe`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican al ser un modelo ASR NeMo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (bm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `soloba-tdt-0.6b-v1.5` | ~0,6 B | no disponible | 39,79 (Kunkado) / 39,81 (Nyana) | CC-BY-4.0 | Hugging Face |
| `RobotsMali/soloba-tdt-0.6b-v0.5` (modelo base) | ~0,6 B | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos ASR en bambara | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de benchmarks comparativos con otros modelos en la informacion proporcionada; la unica referencia directa es el modelo base del que deriva.

## Limitaciones y advertencias

- El modelo es parte de un esfuerzo de investigacion en curso y puede no generalizar bien en todas las condiciones de habla y dialectos.
- No produce mayusculas ni puntuacion de forma consistente.
- No genera etiquetas de eventos acusticos presentes en las transcripciones originales de Kunkado.
- Riesgo de alucinacion en segmentos de audio ruidoso o con hablantes fuera de la distribucion del corpus de entrenamiento; no hay metricas especificas.
- Solo soporta bambara (`bm`); no hay evidencia de transferencia a otros idiomas.
- Los resultados de WER (~40 %) indican una tasa de error alta que exige revision humana en aplicaciones sensibles.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar los terminos del dataset Kunkado y del modelo base.
- Requiere NeMo 2.5.0 para una carga fiable; con NeMo 2.7.x es necesario aplicar el parche documentado.
- La model card indica que el modelo se publica principalmente con fines de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/VinyVan/soloba-tdt-0.6b-v1.5
- Modelo base: https://huggingface.co/RobotsMali/soloba-tdt-0.6b-v0.5
- Dataset Kunkado: https://huggingface.co/datasets/RobotsMali/kunkado
- Repositorio de entrenamiento: https://github.com/RobotsMali-AI/bambara-asr/
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Documentacion FastConformer: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Script de tokenizer: https://github.com/NVIDIA/NeMo/blob/main/scripts/tokenizers/process_asr_text_tokenizer.py
- Normalizador de bambara: https://pypi.org/project/bambara-normalizer/
- Issue de compatibilidad NeMo: https://github.com/NVIDIA-NeMo/Speech/issues/15658
