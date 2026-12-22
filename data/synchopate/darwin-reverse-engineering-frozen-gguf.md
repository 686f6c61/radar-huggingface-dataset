# Synchopate/Darwin-Reverse-Engineering-Frozen-GGUF

## Resumen

Darwin Reverse Engineering (Frozen) es un checkpoint GGUF cuantizado derivado de Synchopate Darwin v7.1, construido sobre el modelo base Inkling-2-Mini-Monza-RS-v3 (y, en ultima instancia, sobre thinkingmachines/Inkling-2-Mini). Se trata de un transformer con arquitectura MoE y capas "looped" (24 capas fisicas que se ejecutan como 48 capas logicas), con 26.070.385.152 parametros fisicos totales en texto y unos 3,4B parametros activos por token.

El modelo resuelve un problema muy concreto: ejecutar sin hooks personalizados la competencia de ingenieria inversa de binarios aprendida por Darwin v7.1, que originalmente vivia en un delta de continual learning de menos del 0,05% de los parametros (unos 22 MB) sobre el backbone congelado. Esta version "frozen" compila ese conocimiento directamente en pesos GGUF v3 estandar, de modo que cualquier investigador puede ejecutarlo en llama.cpp, Ollama o LM Studio sin runtime propietario y verificar el comportamiento por si mismo.

Es relevante ahora porque permite auditar de forma independiente un modelo especializado en reparacion de codigo binario (C/C++ con oraculo diferencial ASan/UBSan) sobre hardware de consumo: el archivo ocupa 18,20 GiB y esta pensado para hosts CPU de 24-32 GB, Macs Apple Silicon de 24 GB o GPUs de 24 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas looped (24 capas fisicas / 48 logicas) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | ~3,4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (snapshot "Standard GGUF", 18,20 GiB); el base Inkling-2-Mini-Monza-RS-v3-GGUF incluye variantes como Q5_K_M |
| Idiomas soportados | en, it |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (compatible con llama.cpp b12604+, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Inkling-2-Mini: un transformer Mixture-of-Experts con capas recurrentes ("looped-transformer"), en el que 24 capas fisicas se aplican en dos pasadas para dar 48 capas logicas. Solo una fraccion pequena de los 26,07B parametros fisicos se activa por token (~3,4B), lo que reduce el coste de inferencia frente a un denso del mismo tamano. El checkpoint publicado es un snapshot congelado de Darwin v7.1: el delta de continual learning (menos del 0,05% de los parametros, ~22 MB) se ha compilado en los pesos GGUF estandar, sin tensores adicionales ni codigo de runtime propietario.

El entrenamiento de Darwin v7.1 se certifico sobre la suite OOD-454 de ingenieria inversa de binarios, con reparacion ciega en dos turnos (CEGAR) y un oraculo diferencial de `clang` con ASan/UBSan. No se dispone de datos publicos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; el autor solo menciona un pipeline de continual learning propietario y un motor de entrenamiento no liberado. La innovacion destacable es precisamente esa: convertir una actualizacion de continual learning en pesos estandar verificables, con una tarjeta de puntuacion publica y un verificador SHA-256 independiente.

## Capacidades

- Generacion de texto conversacional en ingles e italiano.
- Razonamiento y reparacion de codigo binario (ingenieria inversa): reparacion ciega en dos turnos sobre tareas C/C++ con oraculo diferencial ASan/UBSan.
- Compilacion y control de codigo C11 (subset CTRL6 de la suite General-36).
- Razonamiento de multiples pasos orientado a depuracion iterativa (esquema CEGAR).
- Capacidad general de QA y generacion evaluada en General-36 (QA20 + GEN10 + CTRL6).
- Modo "thinking" segun la model card (etiquetas think en el modelo base).
- Compatibilidad con endpoints estandar de text-generation; no se documenta soporte de tool calling ni function calling.
- No se documenta vision, audio ni capacidades multimodales.

## Casos de uso

- Reparacion automatica de bugs en codigo C/C++: el modelo puede enfrentarse a un fallo detectado por ASan/UBSan y proponer un parche en dos turnos ciegos, usando el oraculo diferencial como criterio de aceptacion. Es el caso para el que fue entrenado y certificado.
- Auditoria de seguridad de binarios: analisis de funciones compiladas para localizar patrones de desbordamiento o uso indebido de memoria, aprovechando su entrenamiento especifico en ingenieria inversa.
- Verificacion reproducible de modelos de continual learning: investigadores que quieran comprobar si un delta de entrenamiento se ha compilado correctamente en pesos GGUF pueden ejecutar el modelo en llama.cpp stock y comparar con la scorecard OOD-454.
- Generacion de codigo C11 en entornos con restricciones de compilacion: el subconjunto CTRL6 muestra que el modelo mantiene competencia en compilacion estricta, util en pipelines de CI que validan codigo generado.
- Despliegue en CPU o Apple Silicon sin GPU dedicada: con 18,20 GiB en disco, cabe en hosts de 24-32 GB de RAM y en Macs de 24 GB, lo que permite ejecutar un MoE de 26B en portatiles o servidores sin acelerador.
- Evaluacion comparativa de tecnicas de cuantizacion: al ser un GGUF estandar con SHA-256 publicado, sirve como referencia para medir perdida de calidad entre cuantizaciones (Q5_K_M del base frente al snapshot frozen).
- Asistente conversacional bilingue (en/it) en dominios tecnicos: su ventana de contexto no esta documentada, pero el uso conversacional multi-turno es compatible con el pipeline text-generation declarado.

## Benchmarks y rendimiento

Datos medidos por el autor sobre este GGUF congelado en `llama-server` stock, sin hooks, decodificacion greedy y reparacion ciega CEGAR de dos turnos:

| Subconjunto | Monza-RS v3 Base (GGUF stock) | Darwin v7.1 Raw Hook | Darwin Reverse Engineering (Frozen) |
|---|---:|---:|---:|
| General-36 (QA20 + GEN10 + CTRL6) | 36 / 36 | 36 / 36 | 36 / 36 |
| OOD-454 Discordant-21: reparacion ciega (CG) | 6 / 21 (28,6%) | 15 / 21 (71,4%) | 15 / 21 (71,4%) |
| OOD-454 Discordant-21: single-shot Pass 1 (1P) | 3 / 21 (14,3%) | 8 / 21 (38,1%) | 12 / 21 (57,1%) |
| Tamano en disco | 14,34 GiB | 14,34 GiB + ~22 MB | 18,20 GiB |

Nota de alcance: el autor no ha re-ejecutado las 433 tareas concordantes restantes de OOD-454 sobre el build compilado, por lo que no reclama un 434/454 re-certificado para esta version frozen. Los resultados de General-36 y Discordant-21 son las unicas mediciones directas publicadas.

## Requisitos de hardware

- VRAM/RAM estimada: 18,20 GiB en disco; el autor indica que se ejecuta en hosts CPU de 24-32 GB de RAM, Macs Apple Silicon de 24 GB o GPUs con 24 GB de VRAM. Contextos mas largos incrementan el uso de KV cache.
- GPUs recomendadas: RTX 3090/4090 (24 GB) para caber completo en VRAM; A100/H100 solo si se busca mayor throughput o contextos extensos.
- Consumer GPU: si, en tarjetas de 24 GB (RTX 3090, RTX 4090); en tarjetas de 16 GB habria que usar cuantizaciones mas agresivas o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp b12604+, Ollama, LM Studio; aceleracion opcional en CPU/hibrido con llama-modchip v4.2.0; CUDA, Metal y Vulkan soportados.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Notebook de Colab oficial disponible para ejecucion en la nube.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OOD-454 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin Reverse Engineering (Frozen) | 26,07B totales / ~3,4B activos | no disponible | 15/21 CG, 12/21 1P en Discordant-21; 36/36 General-36 | Apache 2.0 | GGUF publico en HF |
| Inkling-2-Mini-Monza-RS-v3 (base) | 26,07B totales / ~3,4B activos | no disponible | 6/21 CG, 3/21 1P en Discordant-21; 36/36 General-36 | Apache 2.0 (heredada) | GGUF publico en HF |
| Darwin v7.1 (raw hook) | 26,07B + delta ~22 MB | no disponible | 15/21 CG, 8/21 1P en Discordant-21; 36/36 General-36 | Apache 2.0 | No distribuido como GGUF estandar; requiere runtime propietario |
| Rosetta rank-32 LoRA GRPO | no disponible | no disponible | 429/454 blind 2-turn (p = 0,3593 frente a Darwin) | no disponible | no disponible |

La comparativa se limita al ecosistema declarado por el autor; no se dispone de datos de modelos externos como alternativas directas para ingenieria inversa de binarios.

## Limitaciones y advertencias

- Alcance de verificacion limitado: solo se midieron 36 controles generales y 21 tareas discordantes de OOD-454 sobre este build; las 433 tareas concordantes no se re-evaluaron.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que dificulta planificar despliegues con ventanas largas.
- Idiomas limitados a ingles e italiano; no hay soporte declarado de espanol.
- Riesgo de alucinacion estandar en modelos generativos; en tareas de reparacion de codigo el oraculo diferencial es imprescindible para validar propuestas.
- El conocimiento de continual learning compilado en pesos puede degradarse o mezclarse con el comportamiento base; el autor pide explicitamente reportar discrepancias.
- Licencia Apache 2.0 permite uso comercial, pero el motor de entrenamiento y el pipeline de Darwin siguen siendo propietarios y no se distribuyen.
- La arquitectura `inkling2_loop` no esta soportada por `llama-cpp-python` en el momento de la publicacion; el boton de Colab de Hugging Face genera un snippet incompatible.
- No hay datos publicados sobre sesgos, composicion del dataset ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synchopate/Darwin-Reverse-Engineering-Frozen-GGUF
- Modelo base GGUF: https://huggingface.co/Synchopate/Inkling-2-Mini-Monza-RS-v3-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Scorecard OOD-454 y verificador SHA-256: https://github.com/synchopate/darwin-ood454-scorecard
- Acelerador CPU llama-modchip v4.2.0: https://github.com/synchopate/llama-modchip
- Notebook de Colab: https://colab.research.google.com/github/synchopate/llama-modchip/blob/main/notebooks/darwin_re_frozen_colab.ipynb
- Paper: no disponible
- Demo: no disponible
