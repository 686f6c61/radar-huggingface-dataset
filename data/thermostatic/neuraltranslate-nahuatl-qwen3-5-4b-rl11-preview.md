# Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview

## Resumen

NeuralTranslate Nahuatl Qwen3.5-4B es un modelo de traduccion automatica trilingue (espanol-nahuatl, ingles-nahuatl) desarrollado por Thermostatic, entrenado sobre una base Qwen3.5 de 4B parametros. El modelo se presenta como un traductor "vivo" de nahuatl construido sin objetivos sinteticos de SFT en nahuatl y sin filtracion de benchmarks, empleando una estrategia de auto-juego triangular trilingue (denominada RL7_TRI) y un ciclo de aprendizaje por refuerzo con win-rate sobre una poblacion congelada de evaluadores Nahuatl-COMET (RL11_MONO_QE).

La relevancia del modelo radica en su enfoque metodologico: en lugar de depender de datos sinteticos generados por modelos mayores, utiliza auto-juego y RL con recompensas de calidad de traduccion especificas para nahuatl. Segun la model card, alcanza un chrF++ de 33,72 en el conjunto bloqueado Meta BOUQuET test (3.600 frases, 12 splits), superando a google/madlad400-10b-mt (17,18) y a un modelo insignia denominado Qwen4-35B-A3B (32,84 en greedy).

El modelo tiene 4.539.265.536 parametros totales, un repositorio de 9,1 GB en safetensors y licencia Apache 2.0. Es una version "preview" (wave-3 monolithic champion) con fecha de creacion de diciembre de 2026 y sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5; tag `qwen3_5`) |
| Parametros totales | 4.539.265.536 (4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nahuatl (nah), espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer Qwen3.5 de 4B parametros (tag `qwen3_5`), adaptada mediante un pipeline de traduccion especializado. El entrenamiento combina dos fases descritas en la model card: un auto-juego triangular trilingue (`RL7_TRI`) que explota las direcciones ES-NAH, EN-NAH y ES-EN para generar senales de entrenamiento sin objetivos SFT sinteticos en nahuatl, y una fase de aprendizaje por refuerzo (`RL11_MONO_QE`) que optimiza el win-rate frente a una poblacion congelada de evaluadores Nahuatl-COMET (Tlahtolli-QE-4B).

La model card destaca explicitamente dos propiedades metodologicas: "Zero Synthetic Nahuatl SFT targets" (sin objetivos sinteticos de SFT en nahuatl) y "Zero Benchmark Leakage" (sin filtracion de benchmarks). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas como RLHF o DPO convencionales; el esquema de RL descrito se basa en recompensas de calidad de traduccion (COMET) en lugar de preferencias humanas.

## Capacidades

- Traduccion automatica trilingue: espanol a nahuatl, nahuatl a espanol, ingles a nahuatl y nahuatl a ingles.
- Traduccion bidireccional con soporte de variantes ortograficas (se reportan metricas "Raw" y "INALI", esta ultima referida a la ortografia normalizada del Instituto Nacional de Lenguas Indigenas).
- Evaluacion de calidad de traduccion integrada mediante el evaluador Nahuatl-COMET (Tlahtolli-QE-4B) usado durante el RL.
- Generacion de texto multilingue heredada de la base Qwen3.5 (no detallada en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion oficial al nahuatl: el modelo puede traducir textos administrativos y normativos del espanol al nahuatl, con la variante ortografica INALI, para su publicacion en comunidades hablantes; su entrenamiento sin datos sinteticos reduce el riesgo de calcos artificiales.
- Localizacion de interfaces y contenidos digitales: traduccion de cadenas de UI, menus y avisos del espanol o ingles al nahuatl en aplicaciones y sitios web dirigidos a hablantes de la lengua.
- Preservacion y digitalizacion de patrimonio oral y escrito: traduccion asistida de transcripciones y documentos historicos del nahuatl al espanol para investigadores y archivos linguisticos.
- Atencion ciudadana bilingue: integracion en sistemas de informacion publica que requieran responder en nahuatl a partir de consultas en espanol, aprovechando la direccion ES-NAH y NAH-ES.
- Educacion intercultural bilingue: generacion de materiales didacticos y ejercicios traducidos entre espanol y nahuatl para escuelas con programas de lengua indigena.
- Investigacion en traduccion automatica de lenguas de bajos recursos: el modelo sirve como referencia reproducible (licencia Apache 2.0, pesos safetensors) para experimentos de auto-juego y RL con evaluadores COMET en lenguas indigenas.
- Traduccion de subtitulos y contenido audiovisual: conversion de subtitulos del espanol o ingles al nahuatl para difusion cultural, con la ventaja de un modelo de 4B desplegable en infraestructura moderada.

## Benchmarks y rendimiento

Resultados reportados en la model card (chrF++, decodificacion greedy salvo indicacion):

| Suite | Modelo | Decode | ALL (chrF++) | ->NAH (Raw / INALI) | NAH-> |
|---|---|---|---:|---:|---:|
| Meta BOUQuET test bloqueado (3.600 frases, 12 splits) | google/madlad400-10b-mt (10B) | beam=4 | 17,18 | — | — |
| Meta BOUQuET test bloqueado (3.600 frases, 12 splits) | Qwen4-35B-A3B Flagship | greedy / MBR@8 | 32,84 / 33,34 | — | — |
| Meta BOUQuET test bloqueado (3.600 frases, 12 splits) | Este modelo (4B) | greedy | 33,72 | 29,71 / 32,92 | 37,74 |
| dev sin filtracion (2.100 frases, 14 splits) | Este modelo (4B) | greedy | 34,22 | 29,94 / 33,08 | 38,50 (AMNLP 33,31) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 4,5B parametros en safetensors (9,1 GB en fp16/bf16) se requiere aproximadamente 9-10 GB de VRAM en precision completa, y del orden de 3-5 GB en cuantizaciones de 4 bits (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamano, una RTX 4090 (24 GB) o A100/H100 permiten inferencia en fp16 sin problemas.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas de VRAM en cuantizacion, y en 16-24 GB en precision completa (estimacion).
- Opciones de despliegue: no indicadas en la model card; al ser pesos safetensors compatibles con la familia Qwen3.5, son aplicables frameworks estandar como vLLM, TGI o transformers, y llama.cpp/Ollama si se generan cuantizaciones GGUF (no confirmado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ (BOUQuET test) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (NeuralTranslate Nahuatl Qwen3.5-4B) | 4,5B | no disponible | 33,72 | Apache 2.0 | Hugging Face (preview) |
| google/madlad400-10b-mt | 10B | no disponible | 17,18 | no disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B Flagship | 35B (MoE) | no disponible | 32,84 (greedy) / 33,34 (MBR@8) | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de otros traductores especializados en nahuatl en la informacion proporcionada.

## Limitaciones y advertencias

- Version "preview": la model card la etiqueta como wave-3 monolithic champion preview; el comportamiento puede cambiar en versiones posteriores.
- Sin descargas ni likes registrados: no hay evidencia de uso comunitario ni validacion externa independiente de los resultados reportados.
- Los benchmarks proceden unicamente de la model card del autor; no se han verificado de forma independiente.
- Riesgo de alucinacion y de traducciones gramaticalmente plausibles pero semanticamente incorrectas, especialmente en textos largos o dominios especializados.
- Cobertura limitada a tres idiomas (nah, es, en); no se documenta el comportamiento en otras lenguas ni en variantes dialectales del nahuatl mas alla de la normalizacion INALI.
- No se especifican la longitud de contexto ni los tipos de cuantizacion soportados, lo que dificulta planificar despliegues en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe evaluar por su cuenta la calidad en su dominio concreto antes de desplegar.
- El pipeline de RL depende de un evaluador COMET especifico (Tlahtolli-QE-4B); los sesgos de ese evaluador pueden haberse transferido al modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
