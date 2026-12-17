# Pharex/ayoka-stt-b-llm7b-fon

## Resumen

ayoka-stt-b-llm7b-fon es un modelo de reconocimiento automatico del habla (ASR) especializado en fon, una lengua tonal de la familia gbe hablada principalmente en Benin, y derivado del modelo base facebook/omniASR_LLM_7B_v2 de Meta. Lo desarrolla el usuario Pharex y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face. El modelo aborda el problema de la transcripcion de voz en lenguas africanas de bajos recursos, un ambito donde los sistemas ASR comerciales suelen tener un rendimiento muy pobre.

La arquitectura subyacente es la de omniASR (Omnilingual ASR), un sistema basado en fairseq2 que combina un codificador de audio con un modelo de lenguaje de 7.000 millones de parametros, lo que permite aprovechar el conocimiento linguistico del LLM para mejorar la transcripcion en idiomas con pocos datos. El ajuste se ha realizado sobre el conjunto de datos JaimeMaLangue/JML-fon-speech-v1 y presta atencion especial a la preservacion de los tonos, un rasgo fonologico critico en fon que muchas veces se pierde en transcripciones automaticas.

Su relevancia radica en que demuestra que el ajuste fino de modelos omniASR de gran tamano puede llevar el ASR a lenguas de bajos recursos con metricas competitivas: un WER del 13,86 % con tonos y del 8,71 % sin tonos en el conjunto de test. El repositorio ocupa 31,2 GB, coherente con pesos de un modelo de 7B en precision completa o semi-precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | omniASR (codificador de audio + LLM de 7B, framework fairseq2) |
| Parametros totales | 7.000 millones (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fon |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio fairseq2, 31,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de facebook/omniASR_LLM_7B_v2, un sistema de reconocimiento del habla omnilingue que acopla un codificador de audio con un modelo de lenguaje de 7.000 millones de parametros. Esta combinacion permite que el LLM actue como decodificador linguistico, aportando contexto y regularizacion en lenguas con corpus limitados. El framework de ejecucion es fairseq2, la libreria de Meta para modelos de secuencia.

El ajuste especifico para fon se ha realizado sobre el dataset JaimeMaLangue/JML-fon-speech-v1, orientado a voz en fon. La model card destaca el tratamiento de los tonos como rasgo central: el modelo se evalua tanto con tonos preservados como con tonos eliminados, lo que indica que el entrenamiento y la evaluacion han considerado explicitamente la informacion tonal. No se dispone de datos sobre el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en ASR).

## Capacidades

- Reconocimiento automatico del habla en fon, incluyendo la preservacion de tonos.
- Transcripcion de audio a texto en una lengua tonal de bajos recursos.
- Evaluacion dual: el modelo reporta metricas con tonos y sin tonos, lo que permite usar la salida con o sin diacriticos tonales segun la necesidad.
- Integracion con el ecosistema fairseq2 para inferencia y ajuste.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio generation u otras capacidades multimodales.
- Capacidad multilingue limitada al fon (el modelo base omniASR es omnilingue, pero este ajuste esta especializado en fon).

## Casos de uso

- Transcripcion de entrevistas y grabaciones de campo en fon: el modelo puede convertir audio de hablantes nativos en texto con tonos preservados, util para linguistas y antropologos que documentan la lengua.
- Subtitulado y accesibilidad para contenido audiovisual en fon: permite generar subtitulos automaticos en medios locales, radios comunitarias o videos educativos.
- Asistentes de voz para servicios publicos en Benin: integrado en un pipeline de ASR + traduccion, puede facilitar la atencion en fon en administraciones o servicios de salud.
- Archivado y busqueda de patrimonio oral: transcripcion de cuentos, cantos y tradicion oral para crear corpus indexables y consultables.
- Educacion y alfabetizacion: generacion de transcripciones de material didactico en fon para escuelas y programas de lengua materna.
- Investigacion linguistica tonal: el modelo permite estudiar la realizacion de tonos en habla espontanea gracias a su evaluacion especifica con y sin tonos.
- Evaluacion comparativa de ASR en lenguas africanas: sirve como referencia para medir el rendimiento de otros sistemas en fon con el dataset JML-fon-speech-v1.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Dataset / split |
|---|---|---|
| WER (con tonos) | 13,86 % | JML-fon-speech-v1 (split_v1, test) |
| CER (con tonos) | 5,25 % | JML-fon-speech-v1 (split_v1, test) |
| WER (sin tonos) | 8,71 % | JML-fon-speech-v1 (split_v1, test) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 7.000 millones de parametros, la inferencia en precision completa (fp32) requeriria del orden de 28 GB solo para pesos, y en fp16/bf16 unos 14 GB, mas el coste del codificador de audio y las activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria esperar GPU de datacenter como A100 (40/80 GB) o H100 para precision completa, y GPU consumer de gama alta (RTX 4090, 24 GB) en fp16.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en fp16, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: fairseq2 (libreria oficial del modelo). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ayoka-stt-b-llm7b-fon | 7B | no disponible | WER 13,86 % con tonos / 8,71 % sin tonos (JML-fon-speech-v1 test) | Apache 2.0 | Gated en Hugging Face |
| facebook/omniASR_LLM_7B_v2 (modelo base) | 7B | no disponible | no disponible | no disponible | Hugging Face |
| Otros ASR para fon | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables especificos para fon en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Especializacion exclusiva en fon: no es un modelo multilingue utilizable para otros idiomas, aunque el modelo base sea omnilingue.
- Riesgo de alucinacion del componente LLM: al tratarse de un ASR acoplado a un LLM de 7B, existe riesgo de que el decodificador linguistico genere texto no presente en el audio, especialmente en segmentos ruidosos o silencios.
- Dependencia de tonos: el rendimiento cambia notablemente segun se preserve o no la informacion tonal (13,86 % vs 8,71 % de WER), lo que afecta a la evaluacion y al uso segun el objetivo.
- Metricas no verificadas: los resultados del model-index estan marcados como "verified: false", por lo que deben tomarse como declaraciones del autor.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso gated y las condiciones del modelo base (facebook/omniASR_LLM_7B_v2) deben revisarse antes de produccion.
- Caveats de produccion: no se dispone de informacion sobre latencia, throughput ni requisitos de despliegue en produccion; el repositorio de 31,2 GB implica una descarga considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pharex/ayoka-stt-b-llm7b-fon
- Modelo base: https://huggingface.co/facebook/omniASR_LLM_7B_v2
- Dataset: https://huggingface.co/datasets/JaimeMaLangue/JML-fon-speech-v1
- Paper de referencia (arxiv:2511.09690): https://arxiv.org/abs/2511.09690
- Libreria fairseq2: https://github.com/facebookresearch/fairseq2
