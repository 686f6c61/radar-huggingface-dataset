# pine66666/voicestudio-agent

## Resumen

VoiceStudio-Edge es un agente de voz autonomo y air-gapped (sin conexion a la nube) disenado para postproduccion cinematografica confidencial y doblaje automatico (ADR) sobre GPUs de consumo con 8 GB de VRAM. Lo desarrolla Xiaotian Huang como artefacto de investigacion de un MSc en Inteligencia Artificial en la School of Computing and Digital Media de la London Metropolitan University, con Jen Dodgson como supervisora. No es un modelo de pesos unicos, sino un sistema orquestado: combina ASR (Faster-Whisper en INT8), un LLM de razonamiento de 4B en GGUF Q4_K_M, un adaptador QLoRA 4-bit NF4 para condicionamiento afectivo y sintesis de voz zero-shot basada en XTTS-v2.

El problema que aborda es la fuga de datos bajo NDA y de huellas biometricas de voz que implica usar servicios TTS en la nube, ademas de los cuellos de botella de latencia y memoria de las cascadas de voz locales monoliticas. Propone una arquitectura productor-consumidor (SentenceBuffer + Dual-Worker TTSQueue) que desacopla la sintesis en GPU de la reproduccion, y descarga en CPU la verificacion de consentimiento biometrico, la forense del vocoder y el enrutado dinamico MCP, con 0.00 MB de VRAM.

La relevancia actual esta en su enfoque de gobernanza: incorpora una puerta de consentimiento biometrico (CVCG), marcas de agua de procedencia (RIFF AI50) y cumplimiento declarado del Art. 50 del EU AI Act. El codigo de orquestacion es MIT, pero los pesos de XTTS-v2 incluidos estan bajo CPML, solo para uso no comercial. El repositorio ocupa 2.0 GB y esta orientado a Windows 10/11 con CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema orquestado: ASR Faster-Whisper (CTranslate2), LLM de dialogo GGUF 4B, adaptador QLoRA 4-bit NF4 sobre modelo base, TTS XTTS-v2 con streaming productor-consumidor |
| Parametros totales | No disponible como cifra unica; el LLM de razonamiento es de 4B; el adaptador afectivo afecta a <0.2% de los parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ASR en GPU), Q4_K_M GGUF con KV cache q8_0 (LLM), 4-bit NF4 QLoRA (adaptador afectivo) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Codigo de orquestacion MIT; pesos XTTS-v2 bajo CPML (no comercial). Uso comercial restringido por los pesos upstream |
| Formato de pesos | GGUF (LLM), safetensors/adaptador QLoRA, pesos XTTS-v2 |

## Arquitectura y entrenamiento

El sistema sigue una metodologia de Design Science Research (DSRM) con arquitectura productor-consumidor. El ASR usa Faster-Whisper sobre CTranslate2 en INT8; el modulo de razonamiento es un LLM de 4B cuantizado a Q4_K_M GGUF con cache KV en q8_0; el condicionamiento afectivo es un adaptador QLoRA de 4 bits NF4 que entrena menos del 0.2% de los parametros (pico de 4.62 GB en entrenamiento); y la sintesis corre sobre XTTS-v2 con SentenceBuffer y Dual-Worker TTSQueue para streaming asincrono. La verificacion de consentimiento (CVCG), la forense Layer-0 con sonda 1D-CNN y DSP de 5 dimensiones, y el enrutado MCP se ejecutan en CPU con 0.00 MB de VRAM.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO para el LLM base. El adaptador afectivo se entreno con QLoRA 4-bit NF4 para clasificacion dramatica en 4 clases. Entre las innovaciones destacables estan el streaming productor-consumidor con decodificacion desacoplada de la reproduccion (0.384 RTF, 18.2x de aceleracion), la puerta de consentimiento biometrico con umbrales Sim >= 0.80 y S_bio >= 0.75, el marcado de procedencia RIFF AI50 conforme al Art. 50 del EU AI Act, y el enrutado determinista de subconjuntos de herramientas via MCP 2024-11-05 con ReAct asincrono.

## Capacidades

- Reconocimiento de voz (ASR) en ingles y chino mediante Faster-Whisper en INT8.
- Razonamiento y dialogo multi-turno con un LLM de 4B en GGUF.
- Sintesis de voz zero-shot con XTTS-v2 y streaming de baja latencia.
- Condicionamiento emocional/afectivo en 4 clases dramaticas mediante adaptador QLoRA (F1 macro de 94.2%).
- Orquestacion de herramientas mediante protocolo MCP 2024-11-05 con bucle ReAct asincrono y 3-5 herramientas dinamicas.
- Puerta de consentimiento biometrico (CVCG) con interceptacion de splicing al 100% y 0.0% de falsos positivos.
- Forense de audio y watermarking de procedencia (RIFF AI50, sonda 1D-CNN + DSP de 5 dimensiones).
- Operacion air-gapped, sin dependencia de servicios en la nube.
- Soporte multilingue limitado a ingles y chino.

## Casos de uso

- Postproduccion cinematografica confidencial: el sistema procesa dialogo y genera ADR sin enviar material bajo NDA a la nube, manteniendo todo el pipeline en una estacion local con 8 GB de VRAM.
- Doblaje automatico con control emocional: el adaptador QLoRA de 4 clases permite ajustar la interpretacion dramatica de cada linea, util para versiones localizadas de contenido audiovisual.
- Asistentes de voz en entornos air-gapped: en instalaciones sanitarias, legales o de defensa donde no se permite salida a Internet, el agente opera completamente en local con ASR, LLM y TTS integrados.
- Verificacion de consentimiento en clonacion de voz: la puerta CVCG intercepta intentos de splicing no autorizado con 0.0% de falsos positivos, adecuada para flujos donde se exige consentimiento biometrico documentado.
- Automatizacion de tareas via MCP: el enrutado dinamico de 3-5 herramientas con ReAct permite al agente ejecutar acciones (consultas, edicion, control de flujo) ahorrando entre 60.1% y 78.6% de tokens segun la model card.
- Generacion de audiolibros y contenido narrado con marca de procedencia: el watermarking RIFF AI50 facilita el cumplimiento del Art. 50 del EU AI Act en publicacion de audio sintetico.
- Prototipado en GPUs de consumo: con 6.15 GB de pico de VRAM y 0 OOM en 500 turnos, sirve para investigacion en estaciones RTX 5060 Laptop u otras GPU de 8 GB.

## Benchmarks y rendimiento

Los datos disponibles son de verificacion de hipotesis del sistema, no benchmarks estandar de LLM (MMLU, HumanEval, GSM8K no estan publicados).

| Metrica | Baseline | VoiceStudio-Edge |
|---|---|---|
| VRAM pico (H1) | 7.84 GB (OOM) | 6.15 ± 0.04 GB (0 OOM / 500 turnos) |
| TTFA / RTF compuesto (H2) | 50.68 s / 1.00 | 2.12 ± 0.41 s / 0.384 ± 0.024 (18.2x) |
| Puerta anti-clonacion (H3) | 0.841 AUC-PRC | 0.986 AUC-PRC, 0.0% FAR, 100/100 TP |
| F1 macro afectivo 4 clases (H4) | 61.4% | 94.2 ± 0.8% (kappa = 0.923) |
| Ahorro de orquestacion MCP (H5) | No disponible | 60.1%-78.6%, 100% precision de enrutado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6.15 GB de pico en el conjunto del sistema (ASR INT8 + LLM 4B Q4_K_M + XTTS-v2 en streaming).
- GPU recomendada segun la model card: NVIDIA GeForce RTX 5060 Laptop GPU (8 GB) en entorno air-gapped; cualquier GPU CUDA con 8 GB o mas.
- Cabe en GPU de consumo de 8 GB; no se documentan pruebas en GPUs de menor VRAM.
- Plataforma: Windows 10/11 con CUDA; Python 3.10-3.12.
- Opciones de despliegue: el sistema se distribuye como bundle offline con modulos propios (core/asr.py, core/gemma_chat.py, core/xtts_fast.py, core/mcp_server.py); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFA de 2.12 ± 0.41 s, RTF compuesto de 0.384 ± 0.024, con 18.2x de aceleracion frente al baseline monolitico.

## Comparativa con modelos similares

| Sistema | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoiceStudio-Edge | LLM 4B + ASR + TTS XTTS-v2 | No disponible | Agente de voz air-gapped con gobernanza biometrica | MIT (codigo) / CPML (pesos XTTS-v2) | Hugging Face, 0 descargas |
| Cascada local Whisper + LLM + XTTS-v2 sin orquestacion | Variable | No disponible | Pipeline manual | Segun componentes | Amplia |
| Servicios TTS en la nube | No disponible | No disponible | API gestionada | Comercial | Amplia |

No se dispone de datos de benchmarks estandar para comparar el LLM de 4B con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: el codigo es MIT, pero los pesos XTTS-v2 incluidos estan bajo CPML, que restringe el uso a investigacion no comercial; el uso comercial del bundle completo no esta permitido sin revision legal.
- Idiomas: solo ingles y chino; no hay soporte declarado de castellano ni de otras lenguas.
- El LLM de 4B en Q4_K_M puede presentar alucinaciones en razonamiento complejo; no se publican evaluaciones de fidelidad factual.
- No se documentan sesgos demograficos ni linguisticos del ASR ni del TTS.
- Prohibicion explicita de clonacion de voz sin consentimiento y de desactivar las salvaguardas biometricas.
- Contexto del LLM no especificado, lo que limita planificar conversaciones de contexto largo.
- Dependencia de plataforma Windows + CUDA; no se documenta soporte Linux ni macOS.
- Repositorio con 0 descargas y 1 like: madurez y soporte comunitario muy limitados.
- El rendimiento reportado procede de un unico entorno (RTX 5060 Laptop, 8 GB) y puede no generalizarse.

## Enlaces

- Hugging Face: https://huggingface.co/pine66666/voicestudio-agent
- Documentacion de licencia de pesos: docs/NOTICE.md (en el repositorio)
- Politica de seguridad: docs/SECURITY.md (en el repositorio)
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales.
