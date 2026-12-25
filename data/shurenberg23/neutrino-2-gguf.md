# shurenberg23/Neutrino-2-GGUF

## Resumen

Neutrino-2 es un modelo de razonamiento de 26,4 mil millones de parametros con arquitectura en bucle (looped) desarrollado por Fermion Research, comprimido 10,87 veces hasta 4,80 GB. Conserva el 98,8 % de la precision de la version oficial de 19,53 GB (86,97 % frente a 88,01 % de media en nueve benchmarks) y la iguala o supera en 4 de 9. Esta construido sobre Inkling-2-Mini, de Thinking Machines Lab.

La relevancia actual reside en que lleva un modelo de 26,4B a un portatil sin ventilador de 16 GB (MacBook Air M5) a mas de 100 tok/s con cabeza de decodificacion especulativa, y a 2.073 tok/s en una H100 con batch 288. Incluye una tecnica propia de cache KV (Fermion-KV) que permite 131.072 tokens de contexto en 6,3 GB de RAM.

Este repositorio concreto es la publicacion GGUF del modelo cuantizado (pesos completos declarados en metadatos del Hub: 1.671.217.392 parametros), con 6,5 GB de tamano total de repositorio. Soporta 11 idiomas: ingles, chino, aleman, espanol, frances, japones, ruso, suajili, telugu, tailandes y bengali. Su licencia es la Fermion Community License 1.1, de uso comunitario y no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura en bucle (looped) y cache Fermion-KV; base Inkling-2-Mini |
| Parametros totales | 26,4B (modelo original); 1.671.217.392 en los pesos de este repositorio GGUF |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens (en 6,3 GB de RAM con Fermion-KV en MacBook Air de 16 GB) |
| Tipos de cuantizacion | GGUF; compresion propietaria Fermion sub-2-bit; cache KV de 4 bits con Fermion-KV |
| Idiomas soportados | en, zh, de, es, fr, ja, ru, sw, te, th, bn |
| Licencia | Fermion Community License 1.1 (fermion-community-license-1.1) |
| Formato de pesos | GGUF; pesos propietarios `neutrino-2-mac.weights` (Apple silicon) y `neutrino-2-server.weights` (NVIDIA); `chat_template.jinja`, `tokenizer.json`, `config.json`, `WEIGHTS_MANIFEST.json` |

## Arquitectura y entrenamiento

Neutrino-2 emplea una arquitectura transformer "looped" (iterativa), en la que el bloque de atencion se aplica repetidamente, combinada con una cache KV propia denominada Fermion-KV. El modelo se comprime 10,87 veces respecto a los pesos originales en 16 bits (52,14 GB) y 4,07 veces respecto a la version oficial en 19,53 GB, hasta 4,80 GB. El modelo base es Inkling-2-Mini, de Thinking Machines Lab.

El detalle del entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no esta disponible en la informacion proporcionada. Si se documenta la evaluacion: 11.689 prompts, presupuesto de razonamiento de 30.000 tokens, ejecucion de codigo en sandbox para HumanEval+ y MBPP+, e IFEval con criterio estricto de prompt. La innovacion destacable es la decodificacion especulativa mediante una cabeza aparte de 131 MB (FermionResearch/Neutrino-2-Draft), que eleva la velocidad de 44,4 a 102,1 tok/s en MacBook Air M5 y multiplica por mas de 6 el rendimiento de Bonsai 2.5 27B en el mismo equipo.

## Capacidades

- Generacion de texto, razonamiento de varios pasos y matemáticas (MATH-500: 98,40 %; GSM8K: 96,36 %).
- Generacion y verificacion de codigo (HumanEval+: 93,29 %; MBPP+: 76,19 %).
- Soporte de tool calling y function calling (BFCL single-turn: 78,06 %).
- Razonamiento multimlingüe: MGSM en 11 idiomas con 89,78 %.
- Agentes locales y razonamiento multi-paso; compatible con el agente open source Fermion Collider.
- Modo de razonamiento largo con presupuesto de tokens de pensamiento (evaluado con 30.000 tokens).
- Seguimiento de instrucciones estrictas (IFEval prompt-strict: 89,65 %).
- Decodificacion especulativa opcional mediante cabeza drafte (131 MB).
- Contexto largo de 131.072 tokens con cache Fermion-KV.
- Compatibilidad con endpoints Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Agentes locales en portatil sin ventilador: con 4,80 GB de pesos cabe en un MacBook Air de 16 GB y alcanza 102,1 tok/s con la cabeza especulativa, lo que permite ejecutar agentes multi-paso en local sin GPU dedicada.
- Atencion al cliente y conversaciones de contexto largo: la ventana de 131.072 tokens con Fermion-KV permite gestionar historiales extensos y multi-turno con 6,3 GB de RAM, ideal en equipos de 16 GB.
- Generacion de codigo en produccion: HumanEval+ de 93,29 % y soporte de tool calling lo hacen apto para integrarse en pipelines de CI/CD para pruebas, autocompletado y correccion de codigo, con ejecucion en GPU T4 o RTX.
- Razonamiento matematico y educativo: MATH-500 de 98,40 % y GSM8K de 96,36 % lo habilitan para tutoria y resolucion guiada de problemas paso a paso.
- Despliegue de bajo coste en servidor: en una H100 alcanza 2.073 tok/s con batch 288, con un modelo de 4,80 GB que libera VRAM para contexto y concurrencia.
- Servicio OpenAI-compatible: el comando `fermion serve neutrino-2` expone un servidor compatible con la API de OpenAI para sustituir endpoints en aplicaciones existentes.
- Uso multilingüe en mercados emergentes: los 11 idiomas, incluidos telugu, tailandes, bengali y suajili, y el 89,78 % en MGSM permiten atencion y generacion en idiomas de baja cobertura.
- Investigacion sobre compresion extrema: los pesos y el manifiesto permiten reproducir los benchmarks de retencion (98,8 %) y estudiar cuantizacion sub-2-bit.

## Benchmarks y rendimiento

| Benchmark | Neutrino-2 (4,80 GB) | Inkling-2-Mini (19,53 GB) | Retencion |
|---|---:|---:|---:|
| MATH-500 (500) | 98,40 % | 98,40 % | 100,0 % |
| GSM8K (1.319) | 96,36 % | 96,44 % | 99,9 % |
| HumanEval+ (164) | 93,29 % | 92,68 % | 100,7 % |
| MGSM (11 idiomas, 2.750) | 89,78 % | 89,38 % | 100,4 % |
| IFEval (prompt-strict, 541) | 89,65 % | 92,98 % | 96,4 % |
| MMLU-Pro (2.000) | 82,20 % | 84,05 % | 97,8 % |
| GPQA-Diamond (396) | 78,79 % | 85,61 % | 92,0 % |
| BFCL (single-turn, 3.641) | 78,06 % | 76,13 % | 102,5 % |
| MBPP+ (378) | 76,19 % | 76,46 % | 99,6 % |
| Media | 86,97 % | 88,01 % | 98,8 % |

Rendimiento comparado en MacBook Air M5 (16 GB) con cada runtime:

| Modelo y runtime | Tamano | Decodificacion (tok/s) |
|---|---:|---:|
| Neutrino-2 + cabeza especulativa | 4,8 GB + 131 MB | 102,1 (80,5 en matematicas; picos de 150) |
| Neutrino-2 + Fermion-KV a 32K | 4,8 GB + 131 MB | 98,9 |
| Neutrino-2 sin cabeza | 4,8 GB | 44,4 |
| Neutrino-2 solo CPU | 4,8 GB | 17,3 |
| AtomicChat 26B (llama.cpp Metal) | 6,9 GB | 26,3 |
| Ministral-3 8B (Metal) | 5,2 GB | 20,9 |
| Unsloth 26B (llama.cpp Metal) | 7,8 GB | 20,7 |
| LookAtMyQuant v4 (MLX) | 4,7 GB | 19,0 |
| Bonsai 2.5 27B (PrismML Metal) | 6,0 GB | 16,2 |
| Gemma 4 12B (Metal) | 7,0 GB | 14,0 |
| Loyal-Puli 30B (MLX) | 7,0 GB | 8,6 |
| Liquid LFM2.5 24B Q4 | 13,6 GB | out of memory |

## Requisitos de hardware

- VRAM/RAM para inferencia: 4,80 GB de pesos; 6,3 GB de RAM con Fermion-KV para 131.072 tokens de contexto en Apple silicon.
- Apple silicon: MacBook Air M5 sin ventilador de 16 GB; mas de 100 tok/s con cabeza especulativa. Requiere macOS 26 o posterior.
- NVIDIA: GPU Turing o superior, Linux x86_64 o Windows 10/11; 8 GB de VRAM o mas (cache Fermion-KV de 4 bits permite 32K en 8 GB y 131K en 16 GB o mas).
- Modelos de GPU mencionados: T4, RTX 20-50 series, A100, L4, H100.
- En GPU consumer: cabe holgadamente en RTX 2060 o superior de 8 GB para contexto medio; un portatil de 16 GB lo ejecuta en GPU unificada.
- Despliegue: paquete `fermion-research` (`fermion chat neutrino-2`, `fermion serve neutrino-2` con API OpenAI-compatible); la publicacion GGUF sugiere soporte adicional via llama.cpp; en Windows instalar PyTorch con CUDA (`pip install torch --index-url https://download.pytorch.org/whl/cu126`).
- Latencia y throughput: 102,1 tok/s en MacBook Air M5; 98,9 tok/s con Fermion-KV a 32K; 17,3 tok/s en CPU; 2.073 tok/s en H100 con batch 288.

## Comparativa con modelos similares

| Modelo | Tamano | Retencion | MMLU-Pro | GPQA-Diamond | Puntos por GB |
|---|---:|---:|---:|---:|---:|
| Neutrino-2 | 4,8 GB | 98,8 % | 82,2 % | 78,8 % | 16,8 |
| LookAtMyQuant v4 | 4,7 GB | 93,6 % | 79,2 % | 75,0 % | 16,4 |
| Majorana-1 | 5,6 GB | 98,3 % | 82,0 % | 77,8 % | 14,3 |
| Gemma 4 12B QAT | 7,0 GB | no disponible | 77,2 % | 78,8 % | 11,2 |
| Qwen3.5-4B | 9,3 GB | no disponible | 79,1 % | 76,2 % | 8,3 |
| Version oficial (19,5 GB) | 19,5 GB | 100 % | 84,1 % | 85,6 % | 4,3 |
| Nemotron-3.5 30B NVFP4 | 21,6 GB | no disponible | 81,9 % | 75,4 % | 3,6 |
| Mistral-Small-4 119B FP8 | 120,9 GB | no disponible | 78,0 % | 71,2 % | 0,6 |

En velocidad, Neutrino-2 (102,1 tok/s) supera a Ministral-3 8B (20,9), Gemma 4 12B (14,0) y Bonsai 2.5 27B (16,2) en el mismo portatil. Licencia: Fermion Community License 1.1, distinta de las licencias Apache/MIT de otros modelos; verificar terminos para uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; proceden del dataset de entrenamiento de Inkling-2-Mini, no especificado.
- Alucinacion: riesgo no cuantificado; GPQA-Diamond cae un 8 % respecto a la version oficial (78,8 % frente a 85,6 %) y MMLU-Pro un 2,2 %, indicando mayor degradacion en razonamiento cientifico que en matemáticas o codigo.
- Contexto e idioma: la ventana de 131K depende de Fermion-KV; sin ella el contexto utilizable y la velocidad disminuyen. MGSM solo cubre 11 idiomas y no hay datos por idioma individual.
- Licencia: Fermion Community License 1.1 es no estandar; el campo `license: other` indica restricciones que deben revisarse para uso comercial o redistribucion. Los pesos GGUF son de un tercero (`shurenberg23`), con 0 descargas y 1 like, por lo que la trazabilidad y el soporte no estan garantizados.
- Formato: los pesos propietarios `neutrino-2-mac.weights` y `neutrino-2-server.weights` requieren el paquete `fermion-research` 0.3.1 o posterior; la portabilidad fuera de ese stack es limitada.
- Produccion: la cabeza especulativa es un modelo aparte cuyo SHA-256 se verifica al primer arranque; sin ella la velocidad cae a 44,4 tok/s y sin Fermion-KV el contexto se reduce. No hay datos de fallos, evals de seguridad ni de robustez adversarial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/shurenberg23/Neutrino-2-GGUF
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Cabeza especulativa (draft): https://huggingface.co/FermionResearch/Neutrino-2-Draft
- Modelo Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Nota de publicacion: https://www.fermionresearch.com/research/neutrino-2/
- Paquete de inferencia: `pip install -U fermion-research` (instalacion de PyTorch CUDA: https://download.pytorch.org/whl/cu126)
