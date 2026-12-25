# Seeaixyz/see-stt-1m

## Resumen

See-STT 1M es un modelo de reconocimiento automático del habla (ASR) en arabe egipcio desarrollado por See AI (fundador: Mahmoud Saad), disenado especificamente para transcripcion de intervenciones cortas de atencion al cliente en dialecto egipcio. El modelo cuenta con 958.103 parametros (aproximadamente 1M) y se distribuye como un unico checkpoint de 3,7 MB junto con el codigo de inferencia y el vocabulario.

El modelo no se ha desarrollado desde cero: es un ajuste de AuroraASR-1M, un modelo base publicado bajo licencia Apache 2.0, adaptado por See AI al dominio del arabe egipcio de atencion al cliente. Su relevancia radica en ser un ejemplo de modelo de muy bajo coste computacional orientado a un dialecto y dominio muy concretos, lo que permite desplegarlo en entornos con recursos minimos, aunque con una precision limitada.

El rendimiento medido en un conjunto de validacion de 64 turnos (649 palabras de referencia) es de 44,68% WER y 23,16% CER, cifras que reflejan las limitaciones de un modelo experimental de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 958.103 (aproximadamente 1M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (dialecto egipcio) |
| Licencia | proprietary-see-ai (el modelo base AuroraASR-1M es Apache 2.0) |
| Formato de pesos | checkpoint PyTorch (.pt, 3,7 MB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atencion, etc.). Se sabe que es un modelo de reconocimiento automatico del habla construido sobre AuroraASR-1M, un modelo base de aproximadamente 1M de parametros publicado bajo Apache 2.0, al que See AI aplico un ajuste para el dominio del arabe egipcio en atencion al cliente.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO. Tampoco se documentan innovaciones tecnicas destacables. El modelo se distribuye como un unico archivo de checkpoint (`see-stt-1m.pt`) acompanado de `see_stt.py` (codigo de inferencia) y `vocab.json` (vocabulario).

## Capacidades

- Reconocimiento automatico del habla en arabe egipcio.
- Especializado en intervenciones cortas de atencion al cliente en dialecto egipcio.
- Inferencia por linea de comandos o desde Python mediante `load_model` y `transcribe`.
- Requiere entrada de audio en formato WAV mono a 16 kHz.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues mas alla del arabe egipcio.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en arabe egipcio: el modelo puede convertir grabaciones cortas de interlocuciones de clientes en texto para su posterior analisis o archivado, aprovechando su especializacion en el dominio.
- Analisis de calidad de servicio: transcripcion de muestras de llamadas para extraer metricas de atencion, siempre con revision humana previa a cualquier decision.
- Prototipado de asistentes de voz de bajo coste: su tamano de 1M de parametros y 3,7 MB permite integrarlo en entornos embebidos o dispositivos con recursos muy limitados para pruebas de concepto.
- Enriquecimiento de registros de soporte: conversion de audio a texto para indexar conversaciones y facilitar busquedas en bases de conocimiento internas.
- Investigacion sobre ASR en dialectos arabes: util como punto de partida o linea base para experimentos con adaptacion de dominio en arabe egipcio.
- Generacion de subtitulos experimentales para contenido corto en dialecto egipcio, con revision obligatoria dado el nivel de error.
- Evaluacion comparativa de modelos ligeros: sirve como referencia de bajo coste frente a modelos ASR mas grandes en tareas acotadas.

## Benchmarks y rendimiento

Evaluado en un conjunto de validacion no utilizado en entrenamiento, compuesto por 64 turnos de atencion al cliente en arabe egipcio (649 palabras de referencia):

| Metrica | Resultado |
|---|---|
| Word error rate (WER) | 44,68% |
| Character error rate (CER) | 23,16% |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) en la informacion disponible. Las cifras anteriores corresponden unicamente a ese conjunto de validacion reducido y no deben interpretarse como garantia para otros hablantes, grabaciones o dominios.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 3,7 MB y el modelo tiene aproximadamente 1M de parametros, por lo que cabe en CPU y en cualquier GPU con memoria minima.
- GPU recomendadas: no se requieren GPU dedicadas; el modelo puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: el codigo de inferencia oficial es Python con PyTorch y NumPy (`see_stt.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| See-STT 1M | 958.103 | no disponible | WER 44,68% / CER 23,16% (conjunto de 64 turnos) | proprietary-see-ai | Hugging Face (Seeaixyz/see-stt-1m) |
| AuroraASR-1M | aproximadamente 1M | no disponible | no disponible | Apache 2.0 | modelo base citado por el autor |
| Otros modelos ASR arabes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de AuroraASR-1M ni de otros modelos ASR comparables en la informacion proporcionada, por lo que la comparativa se limita a los datos disponibles.

## Limitaciones y advertencias

- Modelo experimental y de muy bajo tamano: se esperan errores frecuentes de transcripcion, incluidos numeros y nombres propios.
- La precision cae sustancialmente fuera de su dominio: arabe estandar moderno, otros dialectos arabes, habla de formato largo, audio con ruido o vocabulario ajeno a llamadas de atencion al cliente egipcias.
- El rendimiento reportado (44,68% WER, 23,16% CER) procede de un conjunto de validacion muy pequeno (64 turnos, 649 palabras) y no es extrapolable a otros escenarios.
- Es necesario revisar las transcripciones antes de utilizarlas en produccion o en cualquier decision con consecuencias.
- La licencia es propietaria (`proprietary-see-ai`), lo que restringe el uso comercial segun los terminos de See AI; el modelo base AuroraASR-1M mantiene su licencia Apache 2.0.
- No se documentan sesgos especificos, pero al estar entrenado en un dominio acotado puede presentar sesgos de dominio y de hablantes.
- Riesgo de alucinacion en la transcripcion: el modelo puede producir palabras o cifras incorrectas, como se observa en el ejemplo de la model card (referencia "المجموع 80 جنيه" frente a salida "المجموع 8 جنيه").
- Requiere audio en WAV mono a 16 kHz; no se documenta soporte para otros formatos o frecuencias de muestreo.

## Enlaces

- Hugging Face: https://huggingface.co/Seeaixyz/see-stt-1m
- Sitio web de See AI: https://seeai.xyz
