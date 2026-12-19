# pine66666/voicestudio-agent

## Resumen

VoiceStudio-Edge es un agente de voz autonomo y air-gapped desarrollado por Xiaotian Huang (London Metropolitan University) y publicado bajo el identificador `pine66666/voicestudio-agent`. No es un unico modelo de pesos, sino un sistema completo de orquestacion que combina ASR (Faster-Whisper en CTranslate2), un LLM de razonamiento de 4B en formato GGUF Q4_K_M, un adaptador QLoRA NF4 de condicionamiento afectivo, sintesis zero-shot con XTTS-v2 y un servidor MCP para orquestacion de herramientas. Su objetivo es ejecutar un pipeline de voz completo en una GPU consumer de 8 GB VRAM sin exposicion a la nube.

El sistema esta orientado a doblaje y postproduccion de cine con requisitos de confidencialidad (ADR, Automated Dialogue Replacement), e incorpora controles de consentimiento biometrico (CVCG), deteccion anti-clonacion de voz en CPU y marcas de agua RIFF `AI50`. La relevancia actual reside en su propuesta de cascada de voz local con presupuesto de memoria acotado (6,15 ± 0,04 GB pico) y latencia de streaming de 2,12 ± 0,41 s, documentada en un paper IEEE de 25 paginas incluido en el repositorio.

El repositorio ocupa 2,0 GB y se distribuye con licencia MIT para el codigo de orquestacion, aunque los pesos upstream de XTTS-v2 estan sujetos a la Coqui Public Model License (CPML), de uso exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multi-componente: ASR CTranslate2 Faster-Whisper (INT8), LLM de dialogo Gemma 4B (GGUF Q4_K_M, KV `q8_0`), adaptador QLoRA NF4 para condicionamiento afectivo, TTS zero-shot XTTS-v2, servidor MCP 2024-11-05 con ReAct asincrono |
| Parametros totales | No disponible de forma agregada; el LLM de razonamiento es de 4B y el adaptador QLoRA representa <0,2% de parametros |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ASR), GGUF Q4_K_M con KV cache `q8_0` (LLM), NF4 4-bit (QLoRA) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT para el codigo de orquestacion; XTTS-v2 bajo CPML (no comercial) |
| Formato de pesos | GGUF (LLM), safetensors/checkpoint XTTS-v2, `.npz` para el probe anti-clonacion |

## Arquitectura y entrenamiento

VoiceStudio-Edge sigue una metodologia de Design Science Research (DSRM) con arquitectura productor-consumidor: un `SentenceBuffer` y una `Dual-Worker TTSQueue` desacoplan la sintesis en GPU de la reproduccion, permitiendo streaming por frases. El pipeline encadena ASR (Faster-Whisper en CTranslate2 con cuantizacion INT8), un LLM de razonamiento de 4B en GGUF Q4_K_M con cache KV `q8_0`, un adaptador QLoRA NF4 de condicionamiento afectivo (menos del 0,2% de parametros, pico de entrenamiento de 4,62 GB) y sintesis zero-shot con XTTS-v2. La verificacion de consentimiento biometrico (CVCG), la forense de vocoder Layer-0 (CNN 1D + 5 dimensiones DSP + marca RIFF `AI50`) y el enrutado MCP se ejecutan integramente en CPU con 0,00 MB de VRAM.

El adaptador afectivo se entrena con QLoRA NF4 y alcanza un F1 de 94,2 ± 0,8% y MOS 4,49. El servidor MCP implementa el protocolo 2024-11-05 con inyeccion determinista de subconjuntos de 3 a 5 herramientas dinamicas y un ciclo ReAct asincrono con timeout de 3,0 s, logrando un 60,1%-78,6% de ahorro de tokens y 100% de precision de enrutado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico de voz (ASR) en ingles y chino mediante Faster-Whisper en CTranslate2 con cuantizacion INT8.
- Razonamiento y dialogo multi-turno con un LLM de 4B en GGUF Q4_K_M.
- Sintesis de voz zero-shot con XTTS-v2 y streaming por frases mediante `SentenceBuffer` y `Dual-Worker TTSQueue`.
- Condicionamiento afectivo (control emocional) mediante adaptador QLoRA NF4 con F1 de 94,2 ± 0,8% y MOS 4,49.
- Orquestacion de herramientas mediante servidor MCP 2024-11-05 con ciclo ReAct asincrono y 3-5 herramientas dinamicas.
- Verificacion de consentimiento biometrico (CVCG) en CPU con umbrales `Sim >= 0,80` y `S_bio >= 0,75`, latencia de 0,041 ms.
- Deteccion anti-clonacion de voz en CPU (CNN 1D Layer-0 + 5 dimensiones DSP + marca RIFF `AI50`), latencia aproximada de 250 ms.
- Ejecucion air-gapped sin conexion a la nube.
- Soporte de Windows 10/11 con CUDA y Python 3.10-3.12.

## Casos de uso

- Doblaje y ADR en postproduccion de cine: el sistema permite sustituir dialogos en un entorno air-gapped, evitando exponer guiones o huellas de voz a servicios en la nube, con un pico de 6,15 GB de VRAM que cabe en una GPU consumer de 8 GB.
- Asistentes de voz locales para entornos con requisitos de confidencialidad: el pipeline completo ASR + LLM + TTS se ejecuta sin salida a internet, adecuado para despachos legales, sanitarios o entornos industriales con NDA.
- Control de acceso con verificacion biometrica: el modulo CVCG valida consentimiento y similitud de voz antes de habilitar sintesis, con umbrales `Sim >= 0,80` y `S_bio >= 0,75` y latencia de 0,041 ms en CPU.
- Deteccion de deepfakes de audio: el detector anti-clonacion (CNN 1D + 5 dimensiones DSP + marca RIFF `AI50`) puede integrarse en pipelines de moderacion de contenido con una latencia de ~250 ms y 0,00 MB de VRAM.
- Agentes conversacionales con uso de herramientas: el servidor MCP con ReAct asincrono inyecta subconjuntos dinamicos de 3-5 herramientas con 100% de precision de enrutado y ahorro de tokens del 60,1%-78,6%.
- Prototipado de experiencias de voz en tiempo real en portatiles: la latencia de streaming de 2,12 ± 0,41 s y el RTF de 0,384 (18,2x de speedup) permiten dialogos interactivos en un portatil con RTX 5060 de 8 GB.
- Generacion de audiolibros o locuciones con control emocional: el adaptador QLoRA NF4 permite modular la expresividad con MOS 4,49 y F1 de 94,2%.

## Benchmarks y rendimiento

Resultados reportados en la model card para el sistema VoiceStudio-Edge (RTX 5060 Laptop, 8 GB VRAM, entorno air-gapped, α = 0,01):

| Hipotesis | Metrica | Baseline (μ₀) | VoiceStudio-Edge (μ₁ ±) |
|---|---|---|---|
| H1 - Seguridad de memoria | Pico de VRAM | No disponible | 6,15 ± 0,04 GB (0 OOM en 500 turnos) |
| H2 - Latencia de streaming | Latencia | No disponible | 2,12 ± 0,41 s (18,2x speedup, RTF 0,384) |
| H3 - Puerta anti-clonacion | Interceptacion | No disponible | 100% interceptacion, 0,0% FAR, 0,00 MB VRAM |
| H4 - Control afectivo | F1 / MOS | No disponible | 94,2 ± 0,8% F1, MOS 4,49 |
| H5 - Orquestacion MCP | Ahorro de tokens | No disponible | 60,1%-78,6% ahorro, 100% precision de enrutado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,15 ± 0,04 GB de pico segun los experimentos del autor, con 0 OOM en 500 turnos.
- GPU recomendadas: NVIDIA GeForce RTX 5060 Laptop GPU (8 GB VRAM) es la plataforma de evaluacion; se requiere CUDA 8 GB+.
- Cabe en GPU consumer: si, en GPUs de 8 GB VRAM o superiores con CUDA.
- Opciones de despliegue: no disponible de forma explicita; el sistema usa CTranslate2, llama.cpp-compatible GGUF para el LLM, XTTS-v2 para TTS y un servidor MCP propio. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: latencia de streaming de 2,12 ± 0,41 s, RTF de 0,384 y speedup de 18,2x frente al baseline. El modulo CVCG tiene 0,041 ms de latencia en CPU y el detector anti-clonacion ~250 ms.
- Plataforma: Windows 10/11, Python 3.10-3.12.

## Comparativa con modelos similares

No se dispone de comparativas con modelos equivalentes en la informacion proporcionada. VoiceStudio-Edge es un sistema de orquestacion multi-componente mas que un modelo unico, por lo que la comparacion directa con modelos TTS o LLM individuales no es aplicable sin datos adicionales.

| Sistema | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoiceStudio-Edge | Cascada ASR + LLM 4B + TTS XTTS-v2 | 4B (LLM) + componentes | No disponible | MIT (codigo) / CPML (XTTS-v2) | Hugging Face, GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos upstream de XTTS-v2 estan bajo Coqui Public Model License (CPML), de uso exclusivamente no comercial; el uso comercial del bundle completo requiere revision legal.
- El sistema esta disenado para Windows 10/11 con CUDA; no se documenta soporte para Linux, macOS ni CPU-only.
- Solo soporta ingles y chino.
- El LLM de razonamiento es de 4B en cuantizacion Q4_K_M, lo que limita su capacidad frente a modelos mayores en tareas complejas.
- No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que el rendimiento en tareas generales no esta verificado de forma independiente.
- El modelo tiene 0 descargas y 2 likes en Hugging Face, lo que indica una validacion externa muy limitada.
- La clonacion de voz no consentida y la desactivacion de las salvaguardas biometricas estan estrictamente prohibidas segun `docs/SECURITY.md`.
- El sistema declara cumplimiento con EU AI Act Art. 50 y UK GDPR Art. 9, pero no se aporta auditoria independiente.
- Riesgo de alucinacion del LLM de 4B no cuantificado en la informacion disponible.
- La longitud de contexto no esta especificada, lo que impide evaluar su idoneidad para conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/pine66666/voicestudio-agent
- Repositorio GitHub: https://github.com/pinelocalai/LocalAI-V3
- Paper IEEE (PDF): ./paper/VoiceStudio-Edge_IEEE_Paper.pdf
- Licencia: ./LICENSE
- Aviso de licencias upstream: ./docs/NOTICE.md
- Seguridad: ./docs/SECURITY.md
- Configuracion del proyecto: ./pyproject.toml
