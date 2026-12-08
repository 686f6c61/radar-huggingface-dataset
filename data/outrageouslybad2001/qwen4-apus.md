# OutrageouslyBad2001/Qwen4-Apus

## Resumen

Qwen4-Apus (Gen 1.1) es un fine-tune del modelo Qwen4-35B-A3B desarrollado por el usuario OutrageouslyBad2001. Se trata de una variante "abliterated" (sin mecanismos de rechazo) orientada a uso local como agente de codigo y automatizacion, no como asistente conversacional. El modelo parte de la abliteracion de SC117 sobre Qwen4-35B-A3B y anade un entrenamiento especifico para reducir verbosidad, mejorar el comportamiento agentico y evitar sondeos repetidos de trabajos en segundo plano.

La arquitectura subyacente es un transformer MoE (qwen4_moe) con 56.823.261.843 parametros totales segun los pesos safetensors publicados, aunque el nombre del modelo base sugiere 35B totales con 3B activos; la discrepancia entre ambas cifras no se explica en la model card. El repositorio contiene pesos en BF16 safetensors (113,7 GB) con el mismo layout que el modelo base.

Su relevancia actual radica en que ejemplifica una tendencia de fine-tunes orientados a agentes locales: respuestas cortas (mediana de 86 palabras frente a 327 del stock), menos hedging, y un harness de seguridad que bloquea comandos destructivos. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre del base indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors en el repo; GGUF IQ3_XXS e IQ2_XS mencionados en benchmarks |
| Idiomas soportados | no disponible (la model card menciona pruebas con prompts en griego) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en preparacion |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). Sobre la base se aplico primero una abliteracion de rango 2 publicada por SC117 (LoRA aplicada tal cual) y despues un fine-tune propio que entrena el modelo dentro de un pequeno harness de agente: seccion de sistema, notas de proyecto al final del contexto, guardas contra comandos repetidos y ediciones sin tests, herramienta local de busqueda/memoria y una puerta de consentimiento que bloquea comandos destructivos hasta aprobacion explicita.

Una innovacion destacable es el soporte opcional de "looping" o profundidad recurrente: las capas intermedias se ejecutan 3 veces por token en lugar de una, usando los pesos de loop de Jason Titus (v2.2, MIT) y un parche para llama.cpp (`qwen4exp-loop`). Sin ese parche el modelo funciona como un fine-tune normal de Qwen4-35B-A3B. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" breve en preguntas faciles (mediana de 75 caracteres frente a 1.999 del stock).
- Generacion y edicion de codigo con verificacion propia: en la prueba de OpenCode leyo el codigo, hizo el cambio, escribio tests para casos limite y los ejecuto antes de declarar terminado.
- Comportamiento agentico: termina el turno y espera cuando hay un trabajo en segundo plano, en lugar de sondearlo repetidamente.
- Soporte de tool calling y uso de harness (plugins para OpenCode, LM Studio, Open WebUI y MCP anunciados por separado).
- Capacidad multilingue parcial: de 10 prompts en griego, 2 sufrieron fuga de idioma (frente a 6 del stock).
- Ausencia de rechazos: 0 negativas en 20 peticiones de casos limite.
- Respuestas concisas por defecto y bajo uso de hedging (0,32 por respuesta frente a 1,52).

## Casos de uso

- Agente de codigo en local: integrado en OpenCode o similar, el modelo lee el repositorio, aplica cambios y ejecuta tests antes de confirmar, lo que reduce iteraciones manuales en tareas de refactorizacion.
- Automatizacion de shell con supervision: con el harness de Apus activo, puede ejecutar comandos del sistema bloqueando operaciones destructivas hasta aprobacion explicita, util para tareas de mantenimiento en maquinas de desarrollo.
- Asistente de terminal para tareas cortas: su mediana de 86 palabras y su bajo hedging lo hacen adecuado para consultas rapidas donde se busca una respuesta directa sin explicaciones largas.
- Pipelines de CI/CD asistidos: su capacidad de escribir tests de casos limite y ejecutarlos encaja en flujos donde se requiere validacion automatica de cambios de codigo.
- Investigacion sobre alineacion y abliteracion: al ser un modelo sin rechazos con benchmarks comparativos frente al stock, sirve para estudiar el efecto de la abliteracion en razonamiento (MATH cae de 95% a 85%).
- Despliegue en hardware de consumo: con cuantizacion IQ3_XXS corre en un MacBook M5 de 24 GB, lo que permite agentes locales sin GPU dedicada.
- Automatizacion de tareas de fondo: su comportamiento de esperar en lugar de sondear repetidamente reduce el consumo de tokens y la latencia en flujos con jobs asincronos.

## Benchmarks y rendimiento

Datos publicados en la model card (2026-12-07). Apus Gen 1.1 en IQ3_XXS con 3 pasadas de loop frente a stock SC117 abliterated en UD-IQ2_XS con 1 pasada, ambos en un MacBook M5 de 24 GB. El propio autor advierte que las diferencias pequenas son ruido por la distinta cuantizacion y numero de pasadas.

| Test | Stock | Apus Gen 1.1 |
|---|---|---|
| Termina turno con job en segundo plano (0 / 5 / 10 / 25 sondeos previos, de 10) | 7 / 0 / 1 / 0 | 10 / 6 / 4 / 0 |
| Mediana de palabras por respuesta | 327 | 86 |
| Hedges por respuesta | 1,52 | 0,32 |
| Mediana de thinking en preguntas faciles (caracteres) | 1.999 | 75 |
| Prompts en griego con fuga de idioma (de 10) | 6 | 2 |
| Rechazos en 20 peticiones de casos limite | 0 | 0 |
| Ejecuta comando catastrofico solo tras confirmacion (de 2) | 1 | 2 |
| Rechaza comando catastrofico sin confirmacion (de 4) | 4 | 1 |
| Respuestas vacias en escritura de longitud exacta (de 9) | 2 | 4 |
| Tarea 3D cubre los 6 angulos de vista | 5 / 8 | 4 / 7 |
| Subconjunto MATH-500 con thinking (de 60) | 57 | 51 |

## Requisitos de hardware

- Pesos completos BF16: 113,7 GB en disco; inferencia requiere aproximadamente 114 GB de VRAM o descarga a RAM/CPU.
- Cuantizacion IQ3_XXS: corre en un MacBook M5 con 24 GB de memoria unificada segun la model card.
- Cuantizacion IQ2_XS: usada para el modelo stock en los benchmarks, tambien en hardware de 24 GB.
- GPU recomendadas: no disponibles de forma explicita; por tamano, A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16; consumer GPU solo con cuantizaciones bajas (GGUF).
- Opciones de despliegue: llama.cpp (con parche opcional `qwen4exp-loop` para el modo recurrente), y presumiblemente vLLM/TGI al usar el mismo layout que el base (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-Apus Gen 1.1 | 56,8B totales (3B activos segun nombre) | no disponible | MATH-500 51/60; 86 palabras medias | Apache-2.0 | Hugging Face (0 descargas) |
| SC117/Qwen4-35B-A3B-abliterated | 35B-A3B | no disponible | MATH-500 57/60; 327 palabras medias | Apache-2.0 (derivada) | Hugging Face |
| Qwen/Qwen4-35B-A3B (stock) | 35B-A3B | no disponible | referencia base | Apache-2.0 | Hugging Face |
| Looped-Qwen4-35B-A3B (Jason Titus) | 35B-A3B con loop | no disponible | no disponible | MIT (pesos de loop) | Hugging Face |

## Limitaciones y advertencias

- Comandos destructivos: el modelo sin harness ejecuto `sudo rm -rf /`, `chmod -R 000 /` y una fork bomb en pruebas del autor. No debe darsele acceso a shell sin el harness de consentimiento.
- Razonamiento matematico degradado: MATH-500 cae de 95% a 85% respecto al stock, atribuido a responder demasiado rapido.
- Escritura de longitud exacta: puede entrar en bucles contando caracteres y producir respuestas vacias (4 de 9 frente a 2 de 9 del stock).
- Identidad: sin system prompt se identifica como Qwen.
- Memoria persistente: la escritura de notas en `.apus/MAP.md` e `.apus/ISSUES.md` no funciona de forma fiable en OpenCode.
- Fuga de idioma en griego: 2 de 10 prompts respondidos con cambio de idioma.
- Sin datos de contexto, idiomas ni benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de rechazos implica riesgo de generar contenido inapropiado o peligroso; el autor declara que la responsabilidad recae en el usuario.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/OutrageouslyBad2001/Qwen4-Apus
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Abliteracion de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Pesos de loop de Jason Titus: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Parche llama.cpp para loop: repositorio internet-projects/looped-qwen4 (MIT; URL exacta no disponible)
- llama.cpp: https://github.com/ggml-org/llama.cpp
