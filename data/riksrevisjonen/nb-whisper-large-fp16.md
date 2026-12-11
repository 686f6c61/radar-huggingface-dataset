# Riksrevisjonen/nb-whisper-large-fp16

## Resumen

NB-Whisper Large MLX float16 es una conversion de formato del modelo NbAiLab/nb-whisper-large al formato MLX, optimizada para inferencia ASR sobre silicio de Apple. El modelo original lo desarrolla la Biblioteca Nacional de Noruega (Nasjonalbiblioteket) dentro del proyecto NoSTram, y esta conversion concreta la publica Riksrevisjonen (la Oficina del Auditor General de Noruega), una entidad no afiliada a NB AI-Lab. El objetivo es claro: permitir transcripcion de voz en noruego (bokmal y nynorsk) e ingles con aceleracion nativa en chips Apple (M1/M2/M3/M4) sin necesidad de CUDA.

La arquitectura es la de Whisper large-v3, un transformer encoder-decoder de 1.55 mil millones de parametros, con contexto de audio de 30 segundos y un vocabulario multilingue de 51.866 tokens. El modelo base se afinó sobre aproximadamente 66.000 horas de habla noruega, lo que redujo la tasa de error de palabras (WER) en bokmal de 10,4 (whisper-large) a 6,6. Es relevante ahora porque cubre un nicho concreto: desarrolladores y organismos publicos nordicos que necesitan ASR de calidad en noruego sobre portatiles Mac, sin infraestructura GPU dedicada.

Esta ficha se centra en la conversion MLX; las capacidades, limitaciones y sesgos son heredados sin cambios del modelo base de NbAiLab. Los pesos ocupan 6,2 GB en float16, lo que los hace manejables en memoria unificada de equipos Apple de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer), 32 capas encoder + 32 capas decoder |
| Parametros totales | 1.55 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 s de audio, 448 tokens de texto |
| Tipos de cuantizacion | float16 (esta conversion); el modelo base admite otras conversiones no especificadas aqui |
| Idiomas soportados | noruego (bokmal `nb`/`no`, nynorsk `nn`), ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (float16), repo de 6,2 GB |

## Arquitectura y entrenamiento

El modelo base es un Whisper large-v3 con `d_model` 1280, 20 cabezas de atencion, FFN de 5120, 128 bins mel, contexto de audio de 30 segundos, contexto de texto de 448 tokens y vocabulario multilingue de 51.866 tokens. Se afino desde openai/whisper-large-v3 sobre aproximadamente 66.000 horas de habla noruega procedente de NST, discursos del Stortinget, subtitulos de NRK y audiolibros de NLN. El resultado reportado fue un WER de 6,6 en bokmal frente a 10,4 del whisper-large original.

Esta conversion MLX no modifica pesos ni arquitectura: solo cambia el formato para ejecutarse con `mlx-whisper` o `mlx-beamwhisper` en Apple Silicon. El conversor de `mlx-beamwhisper` (MIT) esta adaptado de mlx-examples de Apple. La decodificacion puede ser greedy (`mlx-whisper`) o con beam search (`mlx-beamwhisper`, con `beam_size` configurable), lo que mejora la precision en noruego, especialmente en audio largo, a costa de mayor tiempo de procesamiento.

## Capacidades

- Transcripcion de voz a texto (ASR) en noruego bokmal, nynorsk e ingles.
- Deteccion automatica de idioma si se omite el parametro `language`.
- Decodificacion greedy o beam search (esta ultima via `mlx-beamwhisper`).
- Manejo de audio de hasta 30 segundos por ventana (con segmentacion para audio mas largo).
- Ejecucion nativa en Apple Silicon mediante MLX.
- Interfaz por linea de comandos y por API Python.
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada a los tres idiomas indicados.

## Casos de uso

- Transcripcion de actas parlamentarias y documentos oficiales: el modelo base se entreno con discursos del Stortinget, por lo que es adecuado para digitalizar sesiones y generar actas en bokmal con WER bajo.
- Subtitulado de contenido audiovisual noruego: util para productoras y medios que necesitan subtitulos en NRK-style sobre equipos Mac sin GPU dedicada.
- Accesibilidad en organismos publicos: transcripcion de reuniones y audiencias en tiempo casi real en portatiles Apple, con la ventaja de no requerir infraestructura cloud.
- Investigacion linguistica: generacion de transcripciones de corpus orales en nynorsk y bokmal para analisis fonetico o lexico.
- Archivado y busqueda de audio: conversion de archivos de audio historicos a texto indexable, aprovechando las 66.000 horas de entrenamiento en habla noruega.
- Prototipado rapido en Mac: desarrolladores que quieren validar pipelines ASR en local antes de desplegar en servidores, usando `mlx-whisper` con una sola llamada.
- Atencion al cliente en noruego: transcripcion de llamadas para analisis de calidad, siempre que se gestione el riesgo de alucinacion y se valide el resultado.

## Benchmarks y rendimiento

| Metrica | nb-whisper-large | whisper-large (referencia) |
|---|---|---|
| WER bokmal | 6,6 | 10,4 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican a un modelo ASR). No se dispone de datos de latencia o throughput medidos para esta conversion MLX.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos en float16 ocupan 6,2 GB; se recomienda al menos 8-16 GB de memoria unificada para margen de trabajo.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPU NVIDIA.
- Cabe en consumer hardware: si, en Mac con memoria unificada suficiente (M1 de 8 GB al limite; M2/M3 de 16 GB o mas con holgura).
- Opciones de despliegue: `mlx-whisper` (greedy) y `mlx-beamwhisper` (beam search), ambos via Python o CLI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el beam search incrementa el tiempo de procesamiento respecto a greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Riksrevisjonen/nb-whisper-large-fp16 | 1.55B | 30 s | no, nb, nn, en | Apache 2.0 | MLX (Apple Silicon) |
| NbAiLab/nb-whisper-large | 1.55B | 30 s | no, nb, nn, en | Apache 2.0 | Transformers (PyTorch) |
| openai/whisper-large-v3 | 1.55B | 30 s | multilingue amplio | MIT | Transformers, multiples formatos |

La diferencia clave frente al modelo base es el formato y el entorno de ejecucion (MLX vs PyTorch). Frente a whisper-large-v3, la ventaja es el WER notablemente menor en noruego (6,6 vs 10,4 en bokmal), a costa de un soporte linguistico mucho mas reducido.

## Limitaciones y advertencias

- Los modelos Whisper pueden alucinar o perder fragmentos de la transcripcion; no debe usarse sin revision en contextos criticos.
- Los sesgos del modelo base se heredan sin cambios; el despliegue exige evaluacion de riesgos y cumplimiento normativo de IA.
- Soporte limitado a noruego (bokmal, nynorsk) e ingles; no cubre otros idiomas.
- Contexto de audio de 30 segundos por ventana, lo que requiere segmentacion para grabaciones largas.
- La licencia Apache 2.0 permite uso comercial, pero los derechos del modelo base pertenecen a la Biblioteca Nacional de Noruega; esta conversion no anade garantias.
- Riksrevisjonen no esta afiliada a NB AI-Lab; para soporte o cambios, la referencia autorizada es el modelo base.
- No hay datos publicados de latencia ni throughput para esta conversion MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riksrevisjonen/nb-whisper-large-fp16
- Modelo base: https://huggingface.co/NbAiLab/nb-whisper-large
- Paper: https://arxiv.org/abs/2402.01917
- Repositorio del proyecto: https://github.com/NbAiLab/nb-whisper
- Herramienta de conversion: https://github.com/benediktgoodman/mlx-beamwhisper
- mlx-examples (Apple): https://github.com/ml-explore/mlx-examples
- whisper-large-v3: https://huggingface.co/openai/whisper-large-v3
- Licencia del modelo base: https://huggingface.co/NbAiLab/nb-whisper-large/blob/main/LICENSE
