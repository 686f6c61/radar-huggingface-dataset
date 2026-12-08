# petehu0803/latex2voice

## Resumen

latex2voice es un adaptador LoRA para el modelo Qwen3-4B desarrollado por el usuario petehu0803, disenado para convertir expresiones matematicas en LaTeX a su forma hablada en ingles. El problema que resuelve es concreto: la mayoria de motores TTS leen ingles con fluidez pero fallan al encontrar notacion matematica como `x^2 + y^2`, por lo que este adaptador actua como front-end de normalizacion de texto (text normalization, TN) que reescribe las formulas a palabras antes de pasarlas al sintetizador.

La eleccion de un LLM pequeno con LoRA en lugar de reentrenar un TTS se justifica porque la conversion es puramente texto-a-texto: no requiere datos de audio, funciona completamente offline y permite mantener el motor TTS intercambiable (Kokoro, Piper, APIs comerciales). El adaptador se entrena sobre Qwen3-4B, un modelo base de 4 mil millones de parametros con licencia Apache 2.0, y anade 23,6 millones de parametros entrenables (0,58% del total) mediante LoRA con rango 32 sobre las proyecciones q/k/v/o.

El modelo es relevante ahora porque aborda un nicho practico poco cubierto: la accesibilidad de contenido cientifico y matematico en sistemas de lectura por voz, asi como la generacion automatica de audio para documentacion tecnica. Su enfoque de capas (reglas + modelo) y su protocolo de evaluacion reproducible lo hacen util como componente de produccion en pipelines TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32) sobre Qwen3-4B (transformer decoder-only) |
| Parametros totales | 4B (base) + 23,6M entrenables en el adaptador (0,58%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles; chino planificado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre las proyecciones de query, key, value y output del modelo base Qwen3-4B. No modifica la arquitectura del transformer subyacente; anade 23,6 millones de parametros entrenables sobre los 4 mil millones del modelo base. El entrenamiento se realizo con 6.272 pares completamente sinteticos organizados en cuatro niveles de dificultad: L1 (operaciones simples), L2 (sumas, integrales, derivadas), L3 (matrices, funciones por partes, normas) y L4 (formulas embebidas en frases en ingles). Ademas se incluyeron 400 muestras de identidad con texto plano para ensenar el comportamiento de guarda: el texto sin matematicas pasa sin cambios.

Los nombres de funciones y operadores siguen la lista `\DeclareMathOperator` de amsmath (30 operadores) mas operadores nombrados comunes (`softmax`, `ReLU`, `LayerNorm`, etc.) mediante paso directo de `\operatorname{}` y `\mathrm{}`. Una innovacion destacable es el tratamiento explicito de agrupacion en expresiones parentizadas bajo un exponente: `(a+b)^2` se lee como "the quantity a plus b, squared" para evitar la ambiguedad con `a + b^2`. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Conversion de LaTeX matematico a ingles hablado fluido, incluyendo exponentes, integrales, limites, matrices y funciones por partes.
- Normalizacion de texto como front-end para motores TTS: reescribe formulas antes de la sintesis.
- Comportamiento de guarda: el texto plano sin matematicas se devuelve sin modificar.
- Lectura de operadores nombrados y funciones matematicas comunes (amsmath y operadores como softmax, ReLU, LayerNorm).
- Agrupacion explicita en expresiones parentizadas bajo exponente para evitar lecturas ambiguas.
- Soporte de inferencia determinista (greedy) para resultados reproducibles.
- Requiere desactivar el modo de razonamiento del modelo base (`enable_thinking=False`) para obtener respuestas directas.
- Capacidad multilingue limitada: solo ingles; el chino esta planificado.

## Casos de uso

- Accesibilidad de contenido cientifico: integrado en lectores de pantalla o sistemas de lectura por voz, permite que personas con discapacidad visual escuchen formulas matematicas correctamente pronunciadas en lugar de notacion cruda.
- Generacion de audio para documentacion tecnica: en pipelines que convierten articulos, apuntes o libros de texto con formulas a audio, el adaptador normaliza las expresiones antes de pasarlas a Kokoro o Piper.
- Plataformas educativas online: cursos de matematicas y fisica pueden ofrecer versiones en audio de sus lecciones y ejercicios, manteniendo el motor TTS intercambiable.
- Podcasts y resumenes automaticos de papers: sistemas que generan audio a partir de articulos cientificos pueden usar el adaptador para que las formulas se lean de forma comprensible.
- Asistentes de voz para investigacion: un asistente que responde consultas sobre formulas matematicas puede producir respuestas habladas inteligibles sin reentrenar el TTS.
- Preprocesado en pipelines de ASR/TTS bidireccionales: en sistemas de dictado o conversion voz-texto-voz, el adaptador normaliza la salida matematica antes de la sintesis.
- Generacion de material de estudio audio para estudiantes: conversion de apuntes LaTeX a audio para repaso, con la ventaja de funcionar offline y sin dependencia de APIs externas.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Cobertura de simbolos (auditoria de 143 casos), capa de reglas | 143/143 |
| Cobertura de simbolos (auditoria de 143 casos), capa de modelo | 133/143 (el resto son variantes legitimas, p. ej. "is congruent to" para `\equiv`) |
| Formulas reservadas (held-out), L1-L3 por coincidencia exacta | 25/25 cada nivel (100/100 total aceptado) |
| Formulas reservadas, L4 por equivalencia semantica (juez Qwen3-8B local) | aceptado dentro de los 100/100 |
| Guarda (texto plano sin matematicas) | 30/30 sin cambios |
| Round-trip (TTS Kokoro-82M -> ASR Whisper -> juez LLM) | comprobaciones puntuales; errores homofonos de ASR fuera de alcance por diseno |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que la evaluacion se centra en la tarea especifica de normalizacion LaTeX-a-voz.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en bfloat16 requiere aproximadamente 8-9 GB; con cuantizacion de 4 bits podria reducirse a unos 2,5-3 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en bfloat16 sin cuantizar; RTX 3090 o RTX 4080 tambien son viables.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16; con cuantizacion, en GPUs de 4-6 GB.
- Opciones de despliegue: transformers + PEFT (metodo documentado), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se convierte el adaptador a GGUF (no documentado), TGI con adaptadores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el uso con greedy decoding y `max_new_tokens=120` sugiere respuestas cortas de baja latencia en GPU modernas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| latex2voice (este) | 4B base + 23,6M LoRA | no disponible | LaTeX a ingles hablado | apache-2.0 | Hugging Face (50 descargas) |
| Qwen3-4B (base) | 4B | no disponible | Generacion de texto general | apache-2.0 | Hugging Face |
| Motores TTS (Kokoro-82M, Piper) | 82M (Kokoro) | no aplica | Sintesis de voz | variable | Hugging Face / local |

No se dispone de datos de benchmarks comparativos con alternativas especificas de normalizacion LaTeX-a-voz en la informacion proporcionada. La comparativa con TTS se refiere a que este adaptador no sustituye al motor de sintesis sino que lo complementa como front-end.

## Limitaciones y advertencias

- Solo ingles; el soporte de chino esta planificado pero no disponible.
- Las lecturas canonicas son las elecciones mayoritarias de los generadores; LaTeX raro fuera de la distribucion auditada de 143 casos puede degradarse.
- Huecos conocidos: `\vec{v}` a veces se alucina semanticamente como "velocity"; `\nabla \cdot` no se lee de forma fiable como "divergence"; `\dots` ocasionalmente se emite literalmente.
- Las formulas de una sola letra son ambiguas por homofonia al hablarse ("c" = "see"); es una propiedad del habla, no un fallo del modelo.
- Riesgo de alucinacion en notacion poco frecuente, ya que el modelo base es generativo y el adaptador se entrena con datos sinteticos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Para produccion: requiere desactivar el modo de razonamiento (`enable_thinking=False`); el uso con muestreo aleatorio puede producir variantes no deseadas, por lo que se recomienda decodificacion greedy.
- Los errores homofonos del ASR en la evaluacion round-trip quedan fuera de alcance por diseno, lo que limita la validacion end-to-end en algunos casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/petehu0803/latex2voice
- Demo en vivo: https://demo.latex2voice.dev
- Codigo, generadores de datos y scripts de evaluacion: https://github.com/pphu0803/latex2voice
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
