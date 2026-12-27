# Vexun/Nemotron-dv

## Resumen

Nemotron-dv es un ajuste fino (finetune) del modelo NVIDIA Nemotron 3.5 ASR Streaming 0.6B, adaptado al idioma divehi (Dhivehi, tambien llamado thaana) por el usuario Vexun. Se trata de un modelo de reconocimiento automatico del habla (ASR) basado en la arquitectura FastConformer con decodificador RNN-T, que incorpora una indicacion de idioma `dv-MV` en el prompt y un tokenizador extendido para escritura thaana.

El modelo parte de un checkpoint de 0,6 mil millones de parametros (en adelante, 0,6B) del base de NVIDIA y ha sido entrenado sobre un conjunto que combina el Dhivehi Audio Dataset 2 (deduplicado, con niveles Gold, Silver y Bronze) y grabaciones de Mozilla Common Voice Scripted Speech 27.0 en divehi, con un total de 75.328 clips unicos y unas 173 horas tras el preprocesado. El checkpoint publicado corresponde al paso de entrenamiento 36.117.

La relevancia de este lanzamiento reside en que el divehi es un idioma de bajos recursos con poca cobertura en sistemas ASR comerciales, y este checkpoint explora el ajuste de un modelo base de NVIDIA con soporte de streaming cache-aware a un idioma nuevo, aunque con limitaciones de precisión claramente documentadas (WER combinado del 61,33%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder cache-aware) + decodificador RNN-T (modelo base: Nemotron 3.5 ASR Streaming 0.6B) |
| Parametros totales | 0,6B (heredados del modelo base; no se indica un conteo propio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de atencion configurable via `att_context_size`, por ejemplo [56, 3] para streaming cache-aware) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Divehi (dv / `dv-MV`) |
| Licencia | OpenMDW-1.1 (etiquetada como `other` en Hugging Face, con enlace a la licencia) |
| Formato de pesos | Archivado `.nemo` (empaqueta configuracion NeMo, pesos y tokenizador) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del base Nemotron 3.5 ASR Streaming 0.6B: un codificador FastConformer con soporte de streaming cache-aware (atencion configurable, por ejemplo [56, 3]) emparejado con un decodificador RNN-T (Recurrent Neural Network Transducer). Sobre esta base se anadio una indicacion de idioma `dv-MV` y se extendio el tokenizador para representar texto en escritura thaana, preservando los signos vocales unicodes en las transcripciones.

El entrenamiento uso un pool de 75.328 clips unicos (unas 173 horas tras el preprocesado) procedente de dos fuentes: el Dhivehi Audio Dataset 2 (clips deduplicados de niveles Gold, Silver y Bronze) y grabaciones validas de Mozilla Common Voice Scripted Speech 27.0 en dvehi. Los lotes de entrenamiento se muestrearon de forma equilibrada entre ambas fuentes. Todo el audio se estandarizo a 16 kHz mono. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales. El checkpoint publicado es la exportacion del paso 36.117, evaluada con decodificacion greedy offline en NeMo.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en divehi (dhivehi/thaana), incluyendo decodificacion offline y streaming cache-aware.
- Soporte de indicacion de idioma mediante el parametro `target_lang="dv-MV"`.
- Tokenizacion de texto en escritura thaana con normalizacion Unicode y preservacion de signos vocales.
- Inferencia por lotes (`transcribe` con `batch_size` configurable) y extraccion de hipotesis con puntuacion WER/CER.
- Funcionamiento con audio mono a 16 kHz.
- No se documentan capacidades de traduccion, vision, audio clasificacion, tool calling ni agentes.

## Casos de uso

- Transcripcion de grabaciones en divehi para investigacion linguistica: el modelo permite generar transcripciones automaticas de corpus de audio en un idioma de bajos recursos, utiles para estudios foneticos o de normalizacion ortografica.
- Pre-etiquetado de datos para entrenar modelos ASR en divehi: aunque el WER es alto, las transcripciones pueden servir como borradores a revisar por anotadores humanos, acelerando la creacion de corpus etiquetados.
- Investigacion en streaming ASR: el soporte cache-aware del encoder permite experimentar con decodificacion en tiempo real bajo restricciones de latencia en un idioma no cubierto por modelos comerciales.
- Evaluacion comparativa de modelos base multilingues: sirve como caso de estudio de hasta donde llega el ajuste de un base de 0,6B a un idioma de bajos recursos con ~173 horas de datos.
- Integracion en prototipos de asistentes de voz en dvehi dentro de entornos de investigacion, siempre con revision humana de las transcripciones.
- Analisis de accesibilidad y subtitulado experimental: permite generar subtitulos preliminares para contenido en dvehi en contextos donde no existe alternativa ASR disponible.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy offline en NeMo, sobre una auditoria retenida de 512 clips repartidos al 50% entre fuentes (excluida de la seleccion de checkpoint; el conjunto de test final reservado no se uso). Cuanto mas bajo, mejor.

| Fuente de auditoria | Clips | CER | WER |
|---|---:|---:|---:|
| Dhivehi Audio Dataset 2 | 256 | 33,09% | 57,47% |
| Mozilla Common Voice | 256 | 35,41% | 72,05% |
| Combinado | 512 | 33,72% | 61,33% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,6B de parametros el modelo es pequeno y cabe con holgura en GPUs de consumo, aunque el autor no publica cifras de memoria.
- GPU recomendadas: el autor menciona ejecucion con CUDA-enabled PyTorch (version de runtime evaluada: PyTorch 2.8.0+cu128). No se especifica una GPU concreta; por tamano, cualquier GPU NVIDIA con 8 GB o mas deberia ser suficiente, aunque no hay datos confirmados.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,6B, sin cifras publicadas.
- Opciones de despliegue: NVIDIA NeMo 3.1.0 (revision 9b092de) con `EncDecRNNTBPEModelWithPrompt`; el autor muestra carga via `hf_hub_download` y `restore_from`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-dv (este) | 0,6B | No disponible (ventana configurable [56, 3]) | WER 61,33% combinado en auditoria propia | OpenMDW-1.1 | Hugging Face (0 descargas, 0 likes) |
| NVIDIA Nemotron 3.5 ASR Streaming 0.6B | 0,6B | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Otros modelos ASR en dvehi | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un checkpoint experimental para transcripcion en divehi e investigacion ASR; el propio autor recomienda revision humana de las transcripciones generadas automaticamente.
- La precision varia notablemente segun la fuente: el WER es del 57,47% en Dhivehi Audio Dataset 2 frente al 72,05% en Mozilla Common Voice.
- La cobertura de dialectos, el habla conversacional y el rendimiento multilingue tras el ajuste no se han medido.
- No se pudo establecer independencia de hablante para la porcion de la auditoria procedente de DS2.
- Riesgo de alucinacion no cuantificado, pero previsiblemente alto dado el nivel de WER/CER reportado.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; el modelo hereda las condiciones del base de NVIDIA y se distribuye bajo `other` con licencia nombrada.
- El repositorio muestra 0 descargas y 0 likes y fue creado el 27 de diciembre de 2026, por lo que no hay validacion externa de la comunidad.
- El codigo de ejemplo depende de NeMo 3.1.0 (revision especifica 9b092de) y PyTorch 2.8.0+cu128; versiones distintas pueden requerir adaptaciones.
- El checkpoint corresponde al paso 36.117 y no se documenta si es el mejor checkpoint frente a otros no publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vexun/Nemotron-dv
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Dataset de entrenamiento: https://huggingface.co/datasets/alakxender/dhivehi-audios-ds2
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio NeMo (revision 9b092de): https://github.com/NVIDIA-NeMo/NeMo/tree/9b092dedbe3c5cb9a18fc90592712ed364de93fd
- Ejemplo de streaming cache-aware en NeMo: https://github.com/NVIDIA-NeMo/NeMo/blob/9b092dedbe3c5cb9a18fc90592712ed364de93fd/examples/asr/asr_cache_aware_streaming/speech_to_text_cache_aware_streaming_infer.py
