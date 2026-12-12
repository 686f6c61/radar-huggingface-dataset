# yashimosh/sorani-asr-zft3000

## Resumen

sorani-asr-zft3000 es un modelo de reconocimiento automatico del habla (ASR) especializado en kurdo sorani (codigo ISO `ckb`, escritura arabe). Lo desarrolla el usuario de Hugging Face yashimosh como un ajuste fino del modelo base `facebook/omnilingual-asr`, en concreto la variante `omniASR_CTC_300M_v2` de Meta, entrenada durante 3000 pasos sobre datos de habla en sorani. Resuelve un problema acotado pero relevante: la escasez de sistemas ASR de calidad para lenguas de bajos recursos como el sorani, que apenas cuentan con modelos publicos y con corpus transcritos de tamano reducido.

El modelo emplea una arquitectura CTC (Connectionist Temporal Classification) sobre el backbone de Omnilingual, con alrededor de 300 millones de parametros. Se ha afinado combinando el split de entrenamiento de FLEURS en ckb (10,5 horas) con el Zainab Sorani Kurdish Speech Corpus (24,1 horas), lo que suma unas 34,6 horas de audio transcrito. Su interes actual reside en que mejora de forma notable a alternativas mas grandes en habla conversacional (WER de 38,1 frente a 44,8 del Omnilingual 3B), a costa de rendir peor en lectura de noticias con ortografia estandar.

La publicacion es muy reciente (diciembre de 2026), sin descargas ni likes registrados, y se distribuye bajo licencia Apache-2.0. El autor publica ademas un repositorio de evaluacion comparativa (bake-off) con codigo de ajuste fino y de inferencia, lo que facilita su reproduccion y su uso practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza CTC (basada en facebook/omnilingual-asr, variante omniASR_CTC_300M_v2) |
| Parametros totales | aproximadamente 300 millones (segun el nombre de la variante base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kurdo sorani (ckb) |
| Licencia | Apache-2.0 |
| Formato de pesos | model.pt (PyTorch) cargado mediante fairseq2 y el yaml sorani_zft3000.yaml |

## Arquitectura y entrenamiento

El modelo parte de `omniASR_CTC_300M_v2`, un sistema de Meta Omnilingual ASR con backbone transformer y decodificacion CTC. La eleccion de CTC implica que la salida se alinea directamente con los frames de audio sin un decodificador autorregresivo, lo que limita el riesgo de bucles o de texto inventado, tal y como senala el autor. El ajuste fino se realizo durante 3000 pasos sobre dos fuentes: el split de entrenamiento de FLEURS en ckb (10,5 horas) y el Zainab Sorani Kurdish Speech Corpus (24,1 horas), sumando aproximadamente 34,6 horas de audio.

No se detalla en la informacion disponible el numero total de tokens de audio procesados, la composicion exacta del dataset mas alla de esas dos fuentes, ni si se aplicaron tecnicas de aumento de datos o regularizacion. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. El autor advierte de un sesgo de dominio: el modelo ha aprendido la ortografia coloquial del corpus Zainab, lo que explica su mejor rendimiento en conversacion y su peor resultado en lectura con ortografia estandar.

## Capacidades

- Reconocimiento automatico del habla en kurdo sorani (ckb) con escritura arabe.
- Transcripcion de audio a texto mediante decodificacion CTC, sin generacion autorregresiva.
- Mejor rendimiento en habla conversacional y espontanea que en lectura de noticias.
- Salida limitada al alfabeto y al dominio aprendidos; no cubre otros idiomas.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo thinking, vision ni audio mas alla del propio ASR.
- Capacidad multilingue: no disponible (monolingue en ckb).

## Casos de uso

- Transcripcion de entrevistas y conversaciones en sorani: el modelo rinde mejor en habla espontanea (WER 38,1 en el conjunto de conversacion Zainab), por lo que es adecuado para documentar entrevistas orales y material de campo.
- Subtitulado de contenido audiovisual en sorani: permite generar subtitulos automaticos para videos y podcasts en kurdo sorani, con la ventaja de que la decodificacion CTC no inventa texto.
- Archivado y busqueda de material oral: transcribir grabaciones historicas o de archivo para hacerlas indexables y buscables por texto.
- Asistencia a la transcripcion humana: como primera pasada automatica que un revisor humano corrige, reduciendo el tiempo de transcripcion manual en un corpus de bajos recursos.
- Investigacion linguistica: generar transcripciones a escala para estudios de dialectologia o de frecuencia lexica en sorani, asumiendo la ortografia coloquial aprendida.
- Sistemas de accesibilidad: conversion de voz a texto en aplicaciones para hablantes de sorani, especialmente en contextos conversacionales donde el modelo destaca.
- Prototipos de asistentes de voz en sorani: integrar el modelo como modulo ASR en un pipeline mayor, siempre que se acepte su dominio limitado y se valide con datos propios.

## Benchmarks y rendimiento

Resultados publicados por el autor (WER / CER, menor es mejor):

| Conjunto de prueba | zft3000 | Omnilingual 3B | MMS-kurdai |
|---|---|---|---|
| Conversacion Zainab (180 clips reservados) | 38,1 / 13,0 | 44,8 / 17,3 | 58,3 / 18,8 |
| FLEURS lectura de noticias (150 frases de test) | 33,8 / 7,5 | 24,4 / 6,2 | 38,7 / 9,5 |

El autor advierte de que el conjunto de prueba de conversacion Zainab comparte transcriptores con la porcion de entrenamiento, por lo que la mejora en conversacion es optimista. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con unos 300 millones de parametros, la inferencia en precision completa requiere del orden de 1-2 GB, pero no se confirma en la informacion.
- GPU recomendadas: no disponible. Por tamano, cabria esperar que funcione en GPU consumer, pero no se documenta.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: el autor indica cargar `model.pt` mediante el pipeline `ASRInferencePipeline` de `omnilingual-asr` (fairseq2) usando el yaml `sorani_zft3000.yaml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER conversacion (Zainab) | WER FLEURS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sorani-asr-zft3000 | aproximadamente 300 M | no disponible | 38,1 | 33,8 | Apache-2.0 | Hugging Face (yashimosh/sorani-asr-zft3000) |
| Omnilingual 3B (facebook/omnilingual-asr) | aproximadamente 3 B | no disponible | 44,8 | 24,4 | Apache-2.0 (base) | Hugging Face (Meta) |
| MMS-kurdai | no disponible | no disponible | 58,3 | 38,7 | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo de dominio y ortografia: el modelo aprendio la ortografia coloquial del corpus Zainab, por lo que rinde peor en lectura con ortografia estandar (WER 33,8 frente a 24,4 del Omnilingual 3B en FLEURS).
- Evaluacion optimista: el conjunto de prueba de conversacion Zainab comparte transcriptores con el entrenamiento, lo que infla la mejora reportada en habla conversacional.
- Monolingue: solo cubre kurdo sorani (ckb); no soporta otros idiomas ni variantes del kurdo como el kurmanji.
- Datos limitados: el ajuste fino se basa en unas 34,6 horas de audio, lo que restringe la cobertura de acentos, ruido y dominios.
- Riesgo de alucinacion reducido por la decodificacion CTC, pero persisten errores de transcripcion; el autor recomienda leer toda salida como texto de maquina.
- Licencia: Apache-2.0 para el modelo base y el ajuste, pero los datos de entrenamiento son CC BY 4.0 (FLEURS y Zainab), por lo que se exige atribucion a ambas fuentes.
- Produccion: sin descargas ni validacion externa registradas; conviene evaluar con datos propios antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yashimosh/sorani-asr-zft3000
- Repositorio de evaluacion y codigo: https://github.com/yashimosh/sorani-asr-bakeoff
- Modelo base: https://huggingface.co/facebook/omnilingual-asr
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Zainab Sorani Kurdish Speech Corpus (Mendeley Data, DOI 10.17632/75vzr9vpg4.1): https://doi.org/10.17632/75vzr9vpg4.1
