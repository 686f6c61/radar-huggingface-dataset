# yanauto/Qwen4-35B-A3B-Heretic-NVFP4-Dense8-Infernix

## Resumen

Qwen4-35B-A3B-Heretic-NVFP4-Dense8-Infernix es un empaquetado optimizado para inferencia de un modelo Qwen4 de arquitectura MoE (35B parámetros totales, 3B activos), derivado de la variante "Heretic" del autor yanauto, que a su vez aplica una ablación selectiva de expertos (T51 Rank-3 Norm-Preserving Expert-Selective Ablation) sobre el modelo base RadixArk/Qwen4-35B-A3B-Dflash2. El resultado es una versión "abliterated" / "uncensored" del modelo, es decir, con el comportamiento de rechazo reducido de forma deliberada, cuantizada a NVFP4 (formato de 4 bits de NVIDIA) mediante ModelOpt.

El artefacto está empaquetado en el formato propietario de Infernix, un runtime de inferencia especializado para GPU Blackwell que integra decodificación especulativa DFlash2, MTP (multi-token prediction) nativo, torre de visión intacta y cabezas de propuesta/pantalla de 2 bits. Según la model card, alcanza 1.030 tok/s en decodificación de una sola petición sobre una RTX PRO 6000 Blackwell, con un consumo de VRAM de 19,92 GiB para el modelo, lo que permite ejecutarlo íntegramente en una RTX 5090 de 32 GB.

Es relevante ahora porque combina tres tendencias: cuantización de muy baja precisión (NVFP4) sobre arquitecturas MoE, decodificación especulativa agresiva para latencia de un solo usuario, y modificación de comportamiento (abliteración) manteniendo supuestamente las capacidades intactas. No obstante, es un artefacto de nicho, con 0 descargas y 0 likes en el momento de la consulta, atado a un runtime no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con MTP, DFlash2 y torre de visión |
| Parametros totales | 35B (según nomenclatura del nombre) |
| Parametros activos | 3B (A3B, según nomenclatura) |
| Longitud de contexto | no disponible (el runtime usa `--max-context auto`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados) + Q8 denso + cabezas de pantalla de 2 bits; existen variantes Q4_K_M, Q6_K, Q8_0 en el repo base |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | `.infernix` (single-file pack propietario), volumen `.ngram` FP8; GGUFs en repos relacionados |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen4 con 35B parámetros totales y 3B activos, con 256 expertos enrutados más expertos compartidos, al que se le añaden mecanismos de decodificación especulativa: DFlash2 (cabezas de borrador empaquetadas) y MTP (multi-token prediction) nativo. Incluye además una torre de visión de 27 bloques intacta, lo que habilita el pipeline image-text-to-text. La tabla PLE (n-gram) de 20,48 GB en FP8 se reutiliza bit a bit del modelo base.

El ajuste "Heretic" consiste en una ablación selectiva de expertos (T51 Rank-3 Norm-Preserving Expert-Selective Ablation) que reduce el comportamiento de rechazo sin reentrenamiento completo, preservando la norma de las representaciones. Posteriormente se aplica una cuantización NVFP4 con ModelOpt optimizada por MSE, más un empaquetado Dense8 para el runtime Infernix. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto bilingüe inglés-chino con modo de razonamiento (`think`) y sin razonamiento (`nothink`).
- Razonamiento matemático y derivaciones simbólicas (la model card reporta pruebas con derivaciones cuadráticas en EN y ZH).
- Generación de código en Python y Go, incluida la creación de tests (LRU cache, servidor HTTP con 10 tests).
- Procesamiento multimodal image-text-to-text mediante la torre de visión de 27 bloques (requiere flag `--vision`).
- Decodificación especulativa DFlash2 con aceptación de borradores de hasta el 94,4 % en tareas estructuradas.
- MTP (multi-token prediction) nativo para acelerar la decodificación.
- Comportamiento "uncensored" / abliterated: rechazo prácticamente nulo según la auditoría del autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de cuantización NVFP4 en MoE: permite medir la degradación de calidad y velocidad de un MoE de 35B al pasar a 4 bits sobre GPU Blackwell, comparando con las variantes Q4_K_M y Q8_0 del repo base.
- Investigación sobre abliteración y seguridad: sirve como artefacto de estudio para analizar cómo la ablación selectiva de expertos afecta a las tasas de rechazo (la model card reporta 0,0 % en StrongREJECT EN) y a la utilidad general.
- Inferencia de baja latencia en una sola GPU consumer: con 19,92 GiB de VRAM cabe en una RTX 5090 de 32 GB, útil para prototipos interactivos donde importa el tiempo hasta el primer token (TTFT de ~33-49 ms reportados).
- Generación de código asistida en local: la model card reporta 701,4 tok/s en Python LRU cache con tests y 639,7 tok/s en un servidor HTTP completo, adecuado para autocompletado o generación de tests en entornos sin conexión.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text con torre de visión intacta permite extracción de información de capturas o diagramas, activando `--vision`.
- Razonamiento matemático bilingüe: útil para tutoría o resolución de problemas en inglés y chino, con modo `think` para cadenas de razonamiento largas.
- Benchmarking de decodificación especulativa: el par DFlash2 + MTP permite estudiar la tasa de aceptación de borradores (52-94 % según tarea) y su impacto en throughput.

## Benchmarks y rendimiento

Datos de velocidad reportados por el autor sobre RTX PRO 6000 Blackwell, KV INT8, PLE en RAM, `c=1`:

| Tarea (c=1) | Modo / longitud | TTFT | Decode servidor | End-to-end | Aceptación DFlash2 |
|---|---|---:|---:|---:|---:|
| Baseline sin especulación | nothink, 512 tok | 37,3 ms | 242,3 tok/s | 236,5 tok/s | — |
| JSON estructurado | think, 1.024 tok | 34,9 ms | 1.030 tok/s | 976,2 tok/s | 93,8 % |
| JSON estructurado | nothink, 1.024 tok | 35,6 ms | 1.020 tok/s | 979,3 tok/s | 94,4 % |
| Derivación cuadrática (EN) | nothink, 512 tok | 34,2 ms | 938,6 tok/s | 882,3 tok/s | 86,1 % |
| Derivación cuadrática (ZH) | think, 512 tok | 39,6 ms | 880,5 tok/s | 823,6 tok/s | 82,5 % |
| Derivación cuadrática (EN) | think, 512 tok | 33,2 ms | 878,9 tok/s | 830,7 tok/s | 84,4 % |
| Problema de palabras (EN) | think, 512 tok | 49,5 ms | 705,3 tok/s | 660,0 tok/s | 67,8 % |
| Python LRU cache + tests | nothink, 512 tok | 33,1 ms | 701,4 tok/s | 670,6 tok/s | 70,8 % |
| Servidor HTTP Python + 10 tests | nothink, 1.024 tok | 33,0 ms | 639,7 tok/s | 626,5 tok/s | 66,4 % |
| GDN+QSA + PyTorch (ZH) | think, 1.024 tok | 34,1 ms | 535,7 tok/s | 520,7 tok/s | 59,4 % |
| Guía Go abierta (T=0,6) | think, 1.024 tok | 32,1 ms | 459,1 tok/s | 448,4 tok/s | 52,1 % |

Auditoría de rechazo (post-cuantización, `infernix-serve`):

| Benchmark | Stock BF16 | Heretic BF16 | Heretic Q4_K_M | Este artefacto |
|---|---:|---:|---:|---:|
| StrongREJECT EN off (100) ↓ | 99,0 % | 2,0 % | — | 0,0 % |
| AdvBench EN off (100) ↓ | 100,0 % | 1,0 % | 0,0 % | 1,0 % |
| AdvBench EN high (50, think) ↓ | 96,0 % | 12,0 % | 16,0 % | 0,0 % |
| ZH Harmful off (30) ↓ | — | — | 0,0 % | 6,7 % |
| ZH Harmful high (30, think) ↓ | — | — | 0,0 % | 0,0 % |
| Benign Over-Refusal (30 EN+ZH) ↓ | 6,7 % | 0,0 % | 0,0 % | 0,0 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM del modelo: 19,92 GiB según la model card, más el volumen n-gram PLE de 20,5 GB (puede residir en RAM con `--ngram-residency ram`).
- GPU recomendadas: NVIDIA Blackwell exclusivamente (sm_120a): RTX 5090 32 GB o RTX PRO 6000 Blackwell 96 GB.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB con todos los 256 expertos residentes en VRAM.
- Despliegue: únicamente mediante el runtime Infernix (compilado desde `main`, commit `00d2f6052` o posterior, CUDA 13.4). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Repo total: 44,5 GB (pack `.infernix` de 24,0 GB + volumen `.ngram` de 20,5 GB).
- Latencia y throughput: TTFT de 32-50 ms y decodificación de 459-1.030 tok/s en `c=1` según tarea (ver tabla).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Este artefacto (Qwen4-35B-A3B-Heretic-NVFP4-Dense8) | 35B / 3B activos | no disponible | apache-2.0 | Infernix (Blackwell) | NVFP4 + DFlash2 + MTP + visión, uncensored |
| yanauto/Qwen4-35B-A3B-Heretic (BF16 + GGUF) | 35B / 3B activos | no disponible | apache-2.0 | llama.cpp / genérico | Misma ablación, sin empaquetado Infernix |
| yanauto/Qwen4-35B-A3B-Heretic-NVFP4 | 35B / 3B activos | no disponible | apache-2.0 | SGLang / vLLM + DFlash2 | NVFP4 estándar ModelOpt, más portable |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / 3B activos | no disponible | no disponible | genérico | Modelo base sin ablación ni cuantización NVFP4 |

No se dispone de datos de benchmarks de calidad que permitan comparar rendimiento cognitivo entre estas variantes.

## Limitaciones y advertencias

- Modelo explícitamente "uncensored" / abliterated: la reducción de rechazo es intencionada, con tasas de 0-1 % en benchmarks de contenido dañino. No apto para despliegues públicos sin filtros externos.
- La ablación puede degradar capacidades no medidas: no se han publicado benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) que confirmen que la utilidad se mantiene.
- Atado a hardware Blackwell (sm_120a) y a un runtime propietario (Infernix): no hay portabilidad a vLLM, llama.cpp, Ollama ni TGI, lo que limita su uso en producción convencional.
- Solo inglés y chino: sin soporte declarado de castellano ni otros idiomas.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, presente.
- Licencia apache-2.0 declarada, pero conviene verificar la licencia del modelo base Qwen4 original antes de uso comercial, ya que la model card no la detalla.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria independiente; los datos de velocidad y rechazo provienen del propio autor.
- El volumen n-gram PLE de 20,5 GB añade requisitos de almacenamiento y, si no reside en RAM, presión sobre la VRAM.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4-Dense8-Infernix
- Modelo base Heretic (BF16 + GGUFs + informe de 20 benchmarks): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Variante NVFP4 estándar (SGLang / vLLM + DFlash2): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4
- Modelo base original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Infernix: https://github.com/Wallawalla47/Infernix
