# ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-NanoHead

## Resumen
Dory2.0-4B-Basalt-GPTQ-NanoHead es un empaquetado comunitario en formato Basalt (`.basalt`) desarrollado por el usuario ZedHez, no por NVIDIA, a partir del modelo oficial `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF` (con pesos derivados de la variante NVFP4). El modelo subyacente es un reasoning model hibrido de NVIDIA basado en un looped hybrid gated delta product (GDP), con 4.000 millones de parametros, 52 capas fisicas organizadas como 14 capas de entrada, 24 recurrentes repetidas en K bucles y 14 capas de salida, y atencion NoPE completa junto con 3 reflexiones de Householder por token.

El pack aplica una cuantizacion agresiva para reducir el tamano a 2,306 GiB, un 29,8% menos que el pack NVFP4 oficial de NVIDIA (3,285 GiB), combinando embedding de tokens en IQ4_NL, 40 matrices grandes en MXFP8 y una requantizacion GPTQ NVFP4 calibrada por activaciones para el `lm_head`. El objetivo es ofrecer la variante mas pequena y rapida del modelo manteniendo la ventana de contexto nativa de 262.144 tokens y una fidelidad alta frente a BF16 (top-1 del 95,85% y KLD medio de 0,01796 nats).

Su relevancia actual reside en que permite ejecutar un modelo de razonamiento con contexto de 262k en una unica GPU de consumo (RTX 5090) a velocidades superiores a 280 tok/s en generacion con thinking, algo inviable con pesos BF16. No obstante, requiere un motor precompilado incluido en el repositorio y no es compatible con la PR #4612 de llama.cpp sin parcheo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con looped Gated Delta Product (GDP): 14 capas de entrada + 24 recurrentes x K bucles + 14 de salida, atencion NoPE completa, 3 reflexiones de Householder por token |
| Parametros totales | 4B (modelo base Dory2.0-4B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 262.144 tokens nativos (el pack preasigna ~15,1 GiB de KV cache por defecto con `--max-context 262144 --loops 4`) |
| Tipos de cuantizacion | IQ4_NL (embedding de tokens), MXFP8 (40 matrices grandes), GPTQ NVFP4 (lm_head / output.weight); tambien etiquetado como nvfp4 y mxfp8 |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (los pesos estan sujetos a la licencia OpenMDW-1.1 de NVIDIA) |
| Formato de pesos | Basalt (`.basalt`), 2,306 GiB / 2.476.161.041 bytes |

## Arquitectura y entrenamiento
El modelo base utiliza una arquitectura hibrida poco convencional: 52 capas fisicas configuradas como 14 capas de entrada, 24 capas recurrentes que se ejecutan en K bucles (con K=4 en los benchmarks reportados) y 14 capas de salida. La atencion es NoPE (sin codificacion posicional explicita) de longitud completa, combinada con un bloque Gated Delta Product que aplica 3 reflexiones de Householder por token para la actualizacion de estado recurrente. Esta combinacion busca mantener capacidad de razonamiento y contexto largo con un coste computacional reducido en comparacion con un transformer denso equivalente.

Los detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. El pack en si es un trabajo de post-entrenamiento cuantizacion: se usaron 17.652 tokens de asistente con teacher forcing y logprobs top-256 para calibrar el GPTQ, y un conjunto OOD de 4.800 tokens (documentacion de Basalt, C++ y Python) para evaluar generalizacion. No se reporta entrenamiento adicional de los pesos mas alla de la cuantizacion.

## Capacidades
- Generacion de texto en ingles con modo thinking y modo no-thinking.
- Razonamiento matematico (GSM8K con resultados en modo thinking y sin thinking).
- Generacion de codigo (HumanEval evaluado en modo no-thinking).
- Tool calling / function calling con argumentos JSON (13 de 16 llama correctamente; 2 con fugas de XML segun la model card).
- Decodificacion especulativa mediante `--loop-draft` (configuracion K=4 con draft de 7 bucles).
- Contexto largo nativo de hasta 262.144 tokens.
- Uso en agentes y razonamiento multi-paso (la model card menciona uso en modo thinking con bucles recurrentes, aunque no detalla soporte explicito de frameworks de agentes).
- No se reportan capacidades de vision ni audio.

## Casos de uso
- Razonamiento matematico offline en estacion de trabajo: con GSM8K en 84,5% (thinking, todas las prompts) y 92,9% en respuestas finalizadas, el modelo sirve para resolver problemas aritmeticos en local sobre una RTX 5090 a 286 tok/s en modo thinking.
- Asistencia de programacion en IDE: HumanEval pass@1 del 86,6% en modo no-thinking permite autocompletar y generar funciones en un flujo de desarrollo con latencia baja (244-355 tok/s en fixtures de conversacion, estructura y prosa).
- Automatizacion de tool calling en pipelines internos: el modelo produce argumentos JSON validos en 13 de 16 casos, adecuado para orquestacion ligera donde el parser ignore o repara fugas XML menores.
- Analisis de documentos largos: con 262.144 tokens de contexto nativo y 3.851 tok/s de prefill a 16K y 3.537 tok/s a 32K, es viable procesar manuales tecnicos o repositorios completos en una sola pasada.
- Despliegue en un unico nodo con VRAM ajustada: configurando `--max-context 32768` el modelo consume aproximadamente 5 GiB de VRAM, lo que permite alojarlo en GPUs de consumo como RTX 4070 Ti o RTX 5080.
- Evaluacion de cuantizacion e investigacion: el pack incluye `benchmarks/benchmark_results.json` y `benchmark_summary.csv` con todas las configuraciones (RTN, GPTQ-Head y otras), util para estudiar el impacto de GPTQ NVFP4 en el `lm_head`.
- Prototipado de decodificacion especulativa: el motor Basalt incluido permite probar `--loop-draft 7` con K=4 bucles, sirviendo como banco de pruebas para tecnicas de draft en arquitecturas recurrentes.

## Benchmarks y rendimiento
Datos reportados por el autor del pack (greedy, t=0, 4 loops, `--answer-room 0`):

| Bench / Metrica | Valor |
|---|---|
| GSM8K thinking (todas las prompts / respuestas finalizadas) | 84,5% / 92,9% |
| GSM8K non-thinking | 83,5% |
| HumanEval non-thinking pass@1 | 86,6% |
| Tool calling (JSON valido) | 13/16 (2 fugas XML) |
| Fidelidad vs BF16 (17.652 tokens, top-256 logprobs): top-1 | 95,85% (baseline NVFP4 oficial: 96,50%) |
| Fidelidad vs BF16: KLD medio | 0,01796 nats (baseline NVFP4 oficial: 0,01319) |
| Fidelidad vs BF16: ratio PPL | 1,0205 |
| Generalizacion OOD (4.800 tokens Basalt/C++/Python): top-1 / KLD | 92,22% / 0,03332 |

| Pack | Tamano (vs oficial) | Top-1 vs BF16 | KLD vs BF16 | GSM8K think | HumanEval | K4 draft7 conv/struct/prose (t/s) | Thinking (t/s) | Stock PR #4612 |
|---|---|---|---|---|---|---|---|---|
| GPTQ Mini | 2,615 GiB (-20,4%) | 96,30% | 0,01479 | 81,0% | 86,0% | 237 / 336 / 229 | 268 | Requiere motor incluido |
| GPTQ NanoHead | 2,306 GiB (-29,8%) | 95,85% | 0,01796 | 84,5% | 86,6% | 244 / 355 / 247 | 286 | Requiere motor incluido |

## Requisitos de hardware
- VRAM con configuracion por defecto (`--max-context 262144 --loops 4`): el proceso del modelo ocupa 18.606 MiB (18,17 GiB) y `nvidia-smi` muestra aproximadamente 19,3 GiB incluyendo el escritorio. Los pesos en VRAM son solo 2.056 MiB (2,01 GiB); el resto es la preasignacion de KV cache (aproximadamente 15,1 GiB).
- VRAM con `--max-context 32768`: aproximadamente 5 GiB en total, sin cambio de calidad segun el autor.
- RAM del proceso: aproximadamente 1,1 GiB.
- GPU recomendada: RTX 5090 para el benchmark reportado (sm_120). El autor incluye un motor precompilado para sm_120 y un parche de codigo fuente para otras GPUs.
- Compatibilidad con GPUs de consumo: si con `--max-context 32768` (~5 GiB), cabe en RTX 4070 Ti, RTX 4080, RTX 5080 y RX 7900 XTX (con compilacion propia); con la configuracion de 262k solo cabe en RTX 5090, RTX 4090 no alcanza por VRAM (24 GiB frente a 19,3 GiB usados, aunque en una GPU dedicada sin escritorio podria ser ajustado).
- Opciones de despliegue: motor Basalt precompilado incluido en `engine/bin/basalt`; no se reporta soporte directo para vLLM, Ollama ni TGI; llama.cpp stock PR #4612 requiere soporte de `token_embd` IQ4_NL, por lo que el pack no funciona en stock sin el motor incluido o el parche de fuente.
- Prestaciones reportadas en una RTX 5090 (K=4, `--loop-draft 7`): fixtures de conversacion/estructura/prosa a 244/355/247 tok/s; generacion thinking de flujo unico a 286 tok/s; prefill de 16K/32K a 3.851/3.537 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-NanoHead (este pack) | 4B | 262.144 | Basalt (.basalt), 2,306 GiB | OpenMDW-1.1 | Requiere motor Basalt incluido; top-1 95,85% vs BF16 |
| Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-Mini (ZedHez) | 4B | 262.144 | Basalt, 2,615 GiB | OpenMDW-1.1 | Recomendado por el autor; top-1 96,30%; 268 tok/s |
| NVIDIA Dory2.0-4B NVFP4 oficial | 4B | 262.144 | NVFP4, 3,285 GiB | OpenMDW-1.1 | Baseline oficial compatible con stock PR #4612; top-1 96,50% |
| NVIDIA Dory2.0-4B BF16 GGUF | 4B | 262.144 | GGUF (BF16) | OpenMDW-1.1 | Referencia de precision, sin cuantizar |

No se dispone de datos de modelos comparables de otros fabricantes con arquitectura hibrida GDP similar en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo comunitario no oficial: construido y evaluado por una sola persona (ZedHez) en una unica RTX 5090; no cuenta con validacion de NVIDIA ni de terceros.
- Solo ingles: la model card declara idioma `en`, no se garantiza calidad en castellano ni en otros idiomas.
- Requiere motor especifico: el pack depende del motor Basalt incluido en `engine/` o de un parche de fuente; no funciona en llama.cpp stock sin soporte IQ4_NL para `token_embd`.
- Tool calling imperfecto: 13 de 16 llamadas con JSON valido, con 2 fugas de XML que pueden romper parsers estrictos.
- VRAM aparentemente desproporcionada: aunque los pesos son 2,01 GiB, la configuracion por defecto de 262k preasigna ~15,1 GiB de KV cache, llevando el total a ~18-19 GiB; muchos usuarios no esperaran esa huella.
- Fidelidad ligeramente inferior al baseline NVFP4 oficial (top-1 95,85% frente a 96,50%; KLD 0,01796 frente a 0,01319): la compresion extra del 29,8% tiene un coste medible en calidad.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 4B, aunque no se cuantifica en la informacion disponible.
- Sesgos: no se reportan analisis de sesgo en la informacion disponible.
- Licencia OpenMDW-1.1: es una licencia permisiva de NVIDIA, pero conviene revisar sus terminos de atribucion y uso antes de despliegue comercial en produccion.
- Sin garantia de mantenimiento: repositorio con 127 descargas, 0 likes y creado en 2026-12-27; actualizaciones futuras no estan garantizadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-NanoHead
- Modelo base NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Modelo base GGUF: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Pack hermano GPTQ Mini: https://huggingface.co/ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-Mini
- Otro pack del autor (Cascade 3 30B-A3B Basalt): https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-Basalt
- Perfil del autor: https://huggingface.co/ZedHez
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
