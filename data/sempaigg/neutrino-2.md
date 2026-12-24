# SempaiGG/Neutrino-2

## Resumen

Neutrino-2 es un modelo de razonamiento de 26.400 millones de parametros con arquitectura en bucle (looped) desarrollado por Fermion Research, construido sobre Inkling-2-Mini de Thinking Machines Lab y comprimido un factor de 10,87x hasta 4,80 GB. El objetivo es ofrecer un modelo de razonamiento de gran tamano ejecutable en hardware de consumo y equipos de borde, manteniendo el 98,8 % de la precision de la version oficial de referencia (86,97 % frente a 88,01 % de media en nueve benchmarks).

La propuesta resulta relevante porque combina una ventana de contexto de 131.072 tokens (gestionada con su mecanismo Fermion-KV) con velocidades de decodificacion superiores a 100 tokens por segundo en un MacBook Air de 16 GB sin ventilador, y 2.073 tokens por segundo en una H100. Incorpora una cabeza de decodificacion especulativa de 131 MB y un runtime propio (`fermion-research`) con servidor compatible con la API de OpenAI. La licencia es propia (fermion-community-license-1.1), no abierta en sentido estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura en bucle (looped), derivada de Inkling-2-Mini; decodificacion especulativa y mecanismo de cache Fermion-KV |
| Parametros totales | 26.400 millones (26,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (con Fermion-KV; requiere 6,3 GB de RAM en MacBook Air de 16 GB) |
| Tipos de cuantizacion | Compresion propietaria sub-2-bit a 4,80 GB (pesos de 16 bits originales de 52,14 GB reducidos 10,87x); no se detallan esquemas de cuantizacion estandar |
| Idiomas soportados | Ingles, chino, aleman, espanol, frances, japones, ruso, suajili, telugu, tailandes y bengali (11 idiomas) |
| Licencia | fermion-community-license-1.1 (licencia propia, `license: other`) |
| Formato de pesos | Pesos propietarios `.weights` (`neutrino-2-mac.weights` y `neutrino-2-server.weights`), mas `chat_template.jinja`, `tokenizer.json`, `config.json` y `WEIGHTS_MANIFEST.json` |

## Arquitectura y entrenamiento

Neutrino-2 parte de Inkling-2-Mini de Thinking Machines Lab y aplica una compresion propietaria de Fermion Research que reduce los pesos de 16 bits (52,14 GB) a 4,80 GB, es decir, un factor de 10,87x respecto a los pesos en precision completa y 4,07x respecto a la publicacion oficial de 19,53 GB. La arquitectura es de tipo transformer en bucle (looped), con un presupuesto de razonamiento de 30.000 tokens utilizado en la evaluacion (etiquetas think), y se apoya en dos innovaciones tecnicas propias: Fermion-KV, un mecanismo de cache de clave-valor que permite sostener 131.072 tokens de contexto en 6,3 GB de RAM, y una cabeza de decodificacion especulativa externa de 131 MB alojada en `FermionResearch/Neutrino-2-Draft`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La evaluacion se realizo sobre 11.689 prompts en nueve benchmarks, con ejecucion de codigo en sandbox para HumanEval+ y MBPP+ y evaluacion estricta de prompts en IFEval.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) y presupuesto de hasta 30.000 tokens en la configuracion de evaluacion.
- Razonamiento matematico de alto nivel: 98,40 % en MATH-500 y 96,36 % en GSM8K.
- Generacion de codigo: 93,29 % en HumanEval+ y 76,19 % en MBPP+, con ejecucion verificada en sandbox durante la evaluacion.
- Soporte multilingue en 11 idiomas, con 89,78 % en MGSM (11 idiomas, 2.750 prompts).
- Tool calling / function calling: 78,06 % en BFCL de un solo turno.
- Seguimiento de instrucciones estricto: 89,65 % en IFEval con evaluacion prompt-strict.
- Orientado a agentes locales: la etiqueta `local-agents` y el agente Fermion Collider (open source) se ejecutan sobre el modelo.
- Despliegue en borde: optimizado para Apple Silicon y GPU NVIDIA Turing o superior.

## Casos de uso

- Asistente de razonamiento en portatil sin refrigeracion activa: con 4,80 GB de pesos y 131.072 tokens de contexto, el modelo cabe en un MacBook Air de 16 GB y sostiene conversaciones largas a mas de 100 tokens por segundo con la cabeza especulativa.
- Agentes locales autonomos: la combinacion de tool calling (78,06 % en BFCL) y razonamiento multi-paso permite ejecutar agentes de varios pasos en la maquina del usuario sin depender de la nube, mediante Fermion Collider.
- Resolucion de problemas matematicos y cientificos: con 98,40 % en MATH-500 y 78,79 % en GPQA-Diamond, es adecuado para tutoria o verificacion de ejercicios de nivel universitario en local.
- Asistencia de programacion con ejecucion verificada: HumanEval+ de 93,29 % y MBPP+ de 76,19 % permiten integrarlo en pipelines de generacion y validacion de codigo, ejecutando tests en sandbox.
- Atencion al cliente multilingue: los 11 idiomas y los 131.072 tokens de contexto permiten gestionar hilos de conversacion extensos y clientes en varios idiomas con un unico modelo desplegado en un servidor OpenAI-compatible (`fermion serve neutrino-2`).
- Servicio de alto rendimiento en datacenter: 2.073 tokens por segundo por GPU en una H100 con lote de 288, apto para servir cargas concurrentes de razonamiento.
- Procesamiento de documentos largos en el borde: el contexto de 131.072 tokens con Fermion-KV (6,3 GB de RAM) permite resumir o consultar contratos, informes o bases de codigo extensas en un equipo de 16 GB.
- Evaluacion e investigacion en cuantizacion extrema: util como referencia sub-2-bit con 98,8 % de retencion frente al modelo oficial para estudios comparativos de compresion.

## Benchmarks y rendimiento

Evaluacion sobre nueve benchmarks (11.689 prompts, presupuesto de pensamiento de 30.000 tokens, sandbox para codigo y prompt-strict en IFEval):

| Benchmark | Neutrino-2 (4,80 GB) | Inkling-2-Mini oficial (19,53 GB) | Retencion |
|---|---:|---:|---:|
| MATH-500 (500) | 98,40 % | 98,40 % | 100,0 % |
| GSM8K (1.319) | 96,36 % | 96,44 % | 99,9 % |
| HumanEval+ (164) | 93,29 % | 92,68 % | 100,7 % |
| MGSM (11 idiomas, 2.750) | 89,78 % | 89,38 % | 100,4 % |
| IFEval (prompt-strict, 541) | 89,65 % | 92,98 % | 96,4 % |
| MMLU-Pro (2.000) | 82,20 % | 84,05 % | 97,8 % |
| GPQA-Diamond (396) | 78,79 % | 85,61 % | 92,0 % |
| BFCL (un turno, 3.641) | 78,06 % | 76,13 % | 102,5 % |
| MBPP+ (378) | 76,19 % | 76,46 % | 99,6 % |
| Media | 86,97 % | 88,01 % | 98,8 % |

Retencion frente a otras publicaciones sub-2-bit:

| Modelo | Tamano | Retencion | Base de comparacion |
|---|---:|---:|---|
| Neutrino-2 | 4,8 GB | 98,8 % | sus nueve benchmarks |
| Majorana-1 | 5,6 GB | 98,3 % | sus nueve benchmarks |
| Bonsai 2.5 27B | 6,0 GB | 97,4 % | reportado, suite de 16 benchmarks |
| Majorana-1S | 4,9 GB | 96,9 % | reportado, suite de 14 benchmarks |
| LookAtMyQuant v4 | 4,7 GB | 93,6 % | sus nueve benchmarks |
| Loyal Pack-of-Pups | 16,1 GB | 92,0 % | reportado, suite de 7 benchmarks |
| Loyal-Puli 30B | 7,0 GB | 85,0 % | reportado, suite de 8 benchmarks |

Rendimiento en MacBook Air M5 de 16 GB sin ventilador (decodificacion):

| Modelo y runtime | Tamano | tok/s |
|---|---:|---:|
| Neutrino-2 con cabeza especulativa | 4,8 GB + 131 MB | 102,1 (80,5 en matematicas, picos de 150) |
| Neutrino-2 con Fermion-KV a 32K | 4,8 GB + 131 MB | 98,9 |
| Neutrino-2 sin cabeza | 4,8 GB | 44,4 |
| Neutrino-2 solo en CPU | 4,8 GB | 17,3 |
| AtomicChat 26B (llama.cpp Metal) | 6,9 GB | 26,3 |
| Ministral-3 8B (Metal) | 5,2 GB | 20,9 |
| Unsloth 26B (llama.cpp Metal) | 7,8 GB | 20,7 |
| LookAtMyQuant v4 (MLX) | 4,7 GB | 19,0 |
| Bonsai 2.5 27B (PrismML Metal) | 6,0 GB | 16,2 |
| Gemma 4 12B (Metal) | 7,0 GB | 14,0 |
| Loyal-Puli 30B (MLX) | 7,0 GB | 8,6 |
| Liquid LFM2.5 24B Q4 | 13,6 GB | sin memoria |

En NVIDIA H100: 2.073 tok/s con lote de 288 en una sola GPU.

## Requisitos de hardware

- VRAM/RAM para inferencia: 4,80 GB de pesos; con Fermion-KV a 32K, una GPU de 8 GB es suficiente; 16 GB o mas permiten el contexto completo de 131K.
- Apple Silicon: MacBook Air de 16 GB con M5, macOS 26 o superior; 6,3 GB de RAM para el contexto de 131.072 tokens.
- GPU NVIDIA: Turing o superior (T4, RTX 20 a 50, A100, L4, H100), Linux x86_64 o Windows 10/11, con 8 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en RTX 20/30/40/50 con 8 GB o mas de VRAM para contexto de 32K.
- Opciones de despliegue: paquete propio `fermion-research` (`pip install -U fermion-research`; `fermion chat neutrino-2` y `fermion serve neutrino-2` con API compatible con OpenAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Cabeza de decodificacion especulativa: 131 MB adicionales en `FermionResearch/Neutrino-2-Draft`.
- Latencia y throughput: 102,1 tok/s en MacBook Air M5 con la cabeza, 98,9 tok/s con Fermion-KV a 32K, 44,4 tok/s sin la cabeza, 17,3 tok/s en CPU; en H100, 2.073 tok/s a lote 288. No se publican metricas de latencia por peticion (TTFT).

## Comparativa con modelos similares

| Modelo | Tamano | MMLU-Pro | GPQA-Diamond | Media (MMLU-Pro + GPQA) | Puntos por GB | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Neutrino-2 | 4,8 GB | 82,2 % | 78,8 % | 80,5 % | 16,8 | fermion-community-license-1.1 |
| Majorana-1 | 5,6 GB | 82,0 % | 77,8 % | 79,9 % | 14,3 | no disponible |
| LookAtMyQuant v4 | 4,7 GB | 79,2 % | 75,0 % | 77,1 % | 16,4 | no disponible |
| Gemma 4 12B QAT | 7,0 GB | 77,2 % | 78,8 % | 78,0 % | 11,2 | no disponible |
| Qwen3.5-4B | 9,3 GB | 79,1 % | 76,2 % | 77,7 % | 8,3 | no disponible |
| Inkling-2-Mini oficial | 19,5 GB | 84,1 % | 85,6 % | 84,8 % | 4,3 | no disponible |
| Nemotron-3.5 30B NVFP4 | 21,6 GB | 81,9 % | 75,4 % | 78,7 % | 3,6 | no disponible |
| Mistral-Small-4 119B FP8 | 120,9 GB | 78,0 % | 71,2 % | 74,6 % | 0,6 | no disponible |

Neutrino-2 lidera la eficiencia por GB (16,8 puntos por GB) frente a los modelos sub-2-bit comparables, y solo el modelo base oficial lo supera en precision absoluta a coste de 19,5 GB y 4,3 puntos por GB.

## Limitaciones y advertencias

- Licencia propietaria: `fermion-community-license-1.1` no es una licencia abierta estandar; las condiciones de uso comercial deben revisarse en el archivo `LICENSE.md` antes de incorporarlo a produccion.
- Pesos en formato propietario `.weights`: no hay exportacion documentada a safetensors ni GGUF, lo que ata el despliegue al runtime `fermion-research`.
- Hardware y sistema operativo restringidos: Apple Silicon en macOS 26 o superior, Linux x86_64 o Windows 10/11 con GPU NVIDIA Turing o superior; no se documenta soporte para AMD, ROCm ni Apple Silicon en Linux.
- Riesgo de alucinacion: es un modelo aun con razonamiento avanzado; en un benchmark de conocimiento como GPQA-Diamond cae un 6,8 % respecto al oficial (78,79 % frente a 85,61 %), por lo que no debe tratarse como fuente de verdad en dominios cientificos.
- Perdida en conocimiento general y seguimiento de instrucciones: 97,8 % de retencion en MMLU-Pro y 96,4 % en IFEval son las mayores fuentes de degradacion frente al modelo oficial.
- Contexto efectivo no verificado de forma independiente: los 131.072 tokens se apoyan en Fermion-KV, con 6,3 GB de RAM declarados; no hay evaluacion publicada de calidad a contextos largos.
- Nula traccion en la comunidad: 0 descargas y 1 reaccion en el momento de la consulta, con fecha de creacion reciente (2026-12-24), lo que implica ausencia de validacion por terceros.
- Sesgos: no se ofrece informacion sobre datos de entrenamiento, composicion del dataset ni mitigaciones de sesgo.
- Idiomas menos cubiertos: la evaluacion multilingue se limita a MGSM; idiomas como suajili, telugu, tailandes o bengali estan presentes en la etiqueta pero sin metricas publicadas.
- Eficiencia medida con runtime propio: las comparativas de velocidad se realizaron cada una en su propio runtime Metal GPU, lo que limita las inferencias directas sobre igualdad de condiciones.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/SempaiGG/Neutrino-2
- Modelo base (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cabeza de decodificacion especulativa: https://huggingface.co/FermionResearch/Neutrino-2-Draft
- Publicacion de lanzamiento: https://www.fermionresearch.com/research/neutrino-2/
- Instalacion del runtime: `pip install -U fermion-research`
- Fichero de licencia: `LICENSE.md` en el repositorio
