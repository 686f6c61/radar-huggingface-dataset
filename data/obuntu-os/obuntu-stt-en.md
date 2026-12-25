# obuntu-os/obuntu-stt-en

## Resumen

Obuntu STT English (`obuntu-os/obuntu-stt-en`) es un modelo de reconocimiento automatico del habla (ASR) en ingles, desarrollado por obuntu-os, pensado para transcripcion local y sin conexion en entornos de escritorio, comandos de voz y dictado en ingles britanico o general. Se distribuye en formato CTranslate2 para su uso con `faster-whisper`, con un tamano de 168 MB, y deriva de `distil-whisper/distil-small.en` mediante un ajuste con LoRA.

El modelo esta orientado a un caso de uso muy concreto: dictado y comandos de voz de baja latencia en equipos de escritorio, con requisitos de recursos reducidos. Su licencia MIT y su formato optimizado para CPU/GPU de consumo lo hacen relevante para aplicaciones offline y despliegues ligeros donde no se puede depender de servicios en la nube. El repositorio ocupa aproximadamente 0,2 GB y solo soporta el idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Whisper destilado (distil-whisper), exportado a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, valor exacto no indicado) |
| Tipos de cuantizacion | no disponible (formato CTranslate2; cuantizaciones int8/float16 tipicas del runtime no confirmadas en la model card) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (compatible con `faster-whisper`) |

## Arquitectura y entrenamiento

El modelo parte de `distil-whisper/distil-small.en`, una variante destilada de la familia Whisper de OpenAI orientada a ASR en ingles con menor coste computacional que los modelos Whisper completos. Sobre esa base se aplico un ajuste con LoRA (Low-Rank Adaptation) para mejorar el rendimiento en comandos de voz de escritorio y dictado en ingles britanico y general. El resultado se exporto al formato CTranslate2, que optimiza la inferencia en CPU y GPU mediante el runtime `faster-whisper`.

La model card no detalla el numero de tokens de audio utilizados en el ajuste, la composicion del dataset ni si se emplearon tecnicas adicionales como RLHF o DPO. La unica informacion de entrenamiento disponible es la derivacion desde `distil-small.en` mediante LoRA y la optimizacion posterior a CTranslate2.

## Capacidades

- Reconocimiento automatico del habla en ingles (transcripcion de audio a texto).
- Optimizado para comandos de voz de escritorio y dictado en ingles britanico y general.
- Ejecucion local y offline mediante `faster-whisper` y CTranslate2.
- Inferencia ligera apta para CPU y GPU de consumo.
- No dispone de soporte multilingue (solo ingles).
- No se indica soporte de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Dictado en escritorio: el modelo transcribe voz a texto en tiempo real en aplicaciones de notas o editores, aprovechando su tamano reducido (168 MB) y su ejecucion offline para evitar dependencias de red.
- Comandos de voz locales: integracion en asistentes de escritorio para interpretar ordenes habladas en ingles sin enviar audio a servidores externos, gracias a su ajuste especifico para comandos de voz.
- Transcripcion de reuniones en ingles: procesamiento por lotes de grabaciones con `faster-whisper`, adecuado por su bajo consumo de recursos y su rendimiento en LibriSpeech (3,80% WER en test-clean).
- Subtitulado de contenido en ingles: generacion de transcripciones para videos o podcasts en ingles britanico, donde el modelo muestra una mejora de 0,83 puntos en MINDS-14 en-GB frente a la base.
- Aplicaciones de accesibilidad: conversion de voz a texto en herramientas de accesibilidad que deben funcionar sin conexion y con hardware modesto.
- Prototipado de pipelines ASR: uso como componente ligero en entornos de desarrollo o CI para validar flujos de transcripcion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark (WER, menor es mejor) | Base `distil-small.en` | Obuntu STT | Delta |
|---|---:|---:|---:|
| LibriSpeech `test-clean` | 3,98% | 3,80% | -0,18 pts |
| LibriSpeech `test-other` | 8,96% | 8,69% | -0,27 pts |
| MINDS-14 `en-GB` | 31,48% | 30,65% | -0,83 pts |

Los datos provienen de la model card del autor. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo pesa 168 MB en CTranslate2, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; por su tamano, cabe en GPU de consumo como RTX 3060, RTX 4090 o superiores, aunque el autor no lo especifica.
- Cabe en GPU de consumo: si, dado el tamano del modelo (168 MB); la model card no detalla modelos concretos.
- Opciones de despliegue: `faster-whisper` sobre CTranslate2 (formato nativo del modelo). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `obuntu-os/obuntu-stt-en` | no disponible (168 MB en CTranslate2) | no disponible | LibriSpeech test-clean 3,80% WER | MIT | Hugging Face |
| `distil-whisper/distil-small.en` | no disponible | no disponible | LibriSpeech test-clean 3,98% WER | no disponible en la informacion | Hugging Face |
| Whisper small | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |

La comparativa se limita al modelo base indicado en la model card; no se dispone de datos suficientes para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para transcripcion multilingue.
- El WER en MINDS-14 en-GB (30,65%) indica un rendimiento notablemente inferior en audio con acento britanico o condiciones menos limpias que en LibriSpeech.
- Riesgo de alucinacion en segmentos de audio con ruido, silencios largos o habla solapada, comportamiento comun en modelos Whisper destilados.
- No se dispone de informacion sobre sesgos especificos del ajuste LoRA.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones de la licencia del modelo base `distil-small.en` antes de desplegar en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion en produccion es limitada.
- No se especifican cuantizaciones ni requisitos de hardware verificados; el rendimiento real puede variar segun el runtime y el hardware.

## Enlaces

- Hugging Face: https://huggingface.co/obuntu-os/obuntu-stt-en
- Repositorio de codigo y recetas: https://github.com/obuntu-os/obuntu-ai
- Modelo base: https://huggingface.co/distil-whisper/distil-small.en
