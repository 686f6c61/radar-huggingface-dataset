# PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-GGUF

## Resumen

Qwen3-ASR-0.6B-ko-dysarthria-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria, un ajuste fino por LoRA del modelo Qwen/Qwen3-ASR-0.6B-hf de Alibaba, especializado en coreano y optimizado conjuntamente para habla disartrica (trastorno neurologico del habla) y habla tipica. Lo desarrolla PL-HFT y se publica bajo licencia Apache 2.0. El problema que resuelve es el deterioro cruzado de dominio: un ajuste fino solo sobre habla disartrica degrada gravemente el rendimiento sobre habla tipica (de 4,63 % a 15,01 % de CER en ajuste completo), mientras que el entrenamiento conjunto sobre ambos dominios reduce el CER simultaneamente en disartria (4,26 % a 0,79 %) y en habla tipica (4,63 % a 1,97 %).

El modelo parte de una arquitectura transformer de aproximadamente 782 millones de parametros (dato de safetensors), con un contrato de audio fijo de 16 kHz mono y segmentos de hasta 29,5 segundos, coherente con la longitud de entrenamiento. La relevancia actual reside en que estos pesos GGUF permiten ejecutar el modelo en runtimes C++/Metal ligeros (transcribe.cpp) sin necesidad de GPU dedicada ni de frameworks Python, lo que facilita el despliegue local en entornos de asistencia a personas con trastornos del habla.

Esta ficha describe la variante cuantizada; los pesos originales en transformers y el adaptador LoRA se publican en repositorios separados del mismo autor. El repositorio ocupa 2,7 GB e incluye cuatro presets de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ASR basado en Qwen3-ASR) |
| Parametros totales | 782.452.240 (dato de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; segmento de audio de entrenamiento <= 29,5 s |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_0, Q4_K_M |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (613 tensores por preset, cuantizados desde un unico BF16 GGUF) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-ASR-0.6B-hf, un sistema ASR transformer de unos 0,6 mil millones de parametros. Sobre el se aplico un ajuste fino LoRA de una epoca sobre el corpus combinado `combine` de PL-HFT, que fusiona dos conjuntos de datos publicos coreanos del proyecto AI-Hub (MSIT/NIA): habla disartrica (161.911 segmentos, 283,86 horas, 44,20 % de la duracion) y habla tipica (236.282 segmentos, 358,32 horas, 55,80 % de la duracion), con un total de 398.193 segmentos y 642,18 horas. El preprocesado incluyo VAD con Silero y alineamiento forzado CTC coreano con kresnik/wav2vec2-large-xlsr-korean, conservando unicamente segmentos alineados ("Green") de hasta 29,5 segundos con pausas intra-enunciado preservadas. La desagregacion por trastorno del habla disartrico es: laringeo 57,9 % (164,44 h), audicion y habla 22,3 % (63,36 h) y neurologico 19,7 % (56,05 h).

La innovacion tecnica destacable es el entrenamiento conjunto sobre ambos dominios para eliminar el intercambio cruzado de rendimiento, junto con la exportacion directa a GGUF desde un BF16 comun y la validacion de fidelidad de cuantizacion en transcribe.cpp. No se documenta en la informacion disponible el uso de RLHF/DPO ni detalles adicionales de la arquitectura interna (atencion, capas, etc.).

## Capacidades

- Reconocimiento automatico del habla en coreano sobre audio de 16 kHz mono.
- Transcripcion robusta de habla disartrica (laringea, auditiva y neurologica) y de habla tipica en un mismo modelo.
- Manejo de segmentos de audio de hasta 29,5 segundos con pausas intra-enunciado naturales.
- Inferencia local en C++/Metal mediante transcribe.cpp (transcribe-cli) con indicacion de idioma (`-l ko`).
- Cuatro presets de cuantizacion para equilibrar precision y tamano (Q8_0, Q6_K, Q5_0, Q4_K_M).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio adicional ni modo de razonamiento.

## Casos de uso

- Subtitulado y transcripcion de audio coreano en local: el modelo procesa WAV de 16 kHz mono de hasta 29,5 s por segmento con transcribe-cli, adecuado para pipelines de subtitulado sin dependencia de la nube.
- Asistencia a personas con disartria: transcripcion de voz con trastornos laringeos, auditivos o neurologicos con CER de 0,79 % en el corpus de evaluacion, lo que permite interfaces de comunicacion aumentativa.
- Dictado y notas clinicas: conversion de grabaciones de consulta en coreano a texto para documentacion, aprovechando el rendimiento equilibrado en habla tipica (CER 1,97 %).
- Despliegue en dispositivos de borde: los presets Q5_0 (558,7 MB) y Q4_K_M (589,6 MB) permiten ejecucion en equipos con recursos limitados mediante runtime C++/Metal.
- Investigacion en ASR inclusivo: punto de partida reproducible (Apache 2.0) para comparar estrategias de ajuste conjunto frente a ajuste mono-dominio.
- Prototipado rapido de aplicaciones de voz en coreano: la integracion con transcribe.cpp y la descarga directa de GGUF simplifican la puesta en marcha sin stack Python.

## Benchmarks y rendimiento

Los datos disponibles son tasas de error (CER) sobre el corpus de evaluacion del autor, comparando el modelo base con distintas estrategias de ajuste:

| Configuracion | CER disartria | CER habla tipica |
|---|---|---|
| Qwen3-ASR-0.6B base | 4,26 % | 4,63 % |
| Ajuste completo solo disartria | no disponible | 15,01 % |
| LoRA solo disartria | no disponible | 8,02 % |
| LoRA conjunto (`combine`, modelo origen) | 0,79 % | 1,97 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni cifras de CER por preset GGUF; la model card solo indica que Q4_K_M mostro mayores tasas de error en las muestras evaluadas y que Q8_0 es la referencia de mayor precision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de archivo, los presets van de 558,7 MB (Q5_0) a 850,4 MB (Q8_0), por lo que la huella de memoria es inferior a 1 GB en pesos.
- GPU recomendadas: no disponibles en la informacion; el runtime validado es transcribe.cpp con soporte Metal (Apple Silicon).
- Cabe en GPU de consumo: si, dado el tamano reducido de los pesos (menos de 1 GB); no se especifican modelos concretos.
- Opciones de despliegue: transcribe.cpp (transcribe-cli) en la revision validada; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | CER disartria | CER tipico | Licencia | Formato |
|---|---|---|---|---|---|---|
| PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-GGUF (este) | 782 M | segmentos <= 29,5 s | 0,79 % | 1,97 % | Apache 2.0 | GGUF |
| Qwen/Qwen3-ASR-0.6B-hf (base) | ~0,6 B | no disponible | 4,26 % | 4,63 % | no disponible en la informacion | safetensors/transformers |
| PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria (merged) | 782 M | segmentos <= 29,5 s | 0,79 % | 1,97 % | Apache 2.0 | transformers |
| PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-LoRA | no disponible | segmentos <= 29,5 s | no disponible | no disponible | Apache 2.0 | peft (adaptador) |

No se dispone de datos de otros modelos ASR coreanos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano (`ko`); no se documenta multilingue.
- Contrato de audio estricto: 16 kHz mono WAV y segmentos de hasta 29,5 s; audios mas largos requieren troceado previo.
- El preset Q4_K_M mostro mayores tasas de error en las muestras evaluadas; se recomienda Q6_K o Q8_0 cuando la precision sea critica.
- Riesgo de alucinacion y errores en condiciones acusticas no representadas en el corpus de entrenamiento (no se documentan evaluaciones fuera de dominio).
- Los datos de entrenamiento (audio y transcripciones) no se redistribuyen; solo se publican los pesos.
- Sesgos conocidos: no documentados en la informacion disponible; la composicion del corpus (predominio laringeo en disartria) puede sesgar el rendimiento hacia ese subtipo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets AI-Hub subyacentes para usos derivados.
- El unico runtime validado es transcribe.cpp en una revision concreta; la compatibilidad con otras herramientas GGUF no esta garantizada.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-GGUF
- Modelo origen fusionado: https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria
- Adaptador LoRA: https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-LoRA
- Modelo base Qwen3-ASR: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Runtime transcribe.cpp (revision validada): https://github.com/handy-computer/transcribe.cpp/tree/5700f127e38dd53c4735ea23ef743b4b538eacd4
- Coleccion Korean Dysarthria Speech Recognition (ASR): https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Dataset disartria AI-Hub (dataSetSn=608): https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=608
- Dataset habla tipica AI-Hub (dataSetSn=109): https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=109
- Portal AI-Hub: https://www.aihub.or.kr
