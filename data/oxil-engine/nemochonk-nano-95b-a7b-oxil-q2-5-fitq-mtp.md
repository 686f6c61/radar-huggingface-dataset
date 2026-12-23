# oxil-engine/NemoChonk-Nano-95B-A7B-OXIL-Q2.5-FITQ-MTP

## Resumen

NemoChonk-Nano-95B-A7B-OXIL-Q2.5-FITQ-MTP es una cuantizacion de un modelo base de Mistral AI, `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario oxil-engine. Se trata de una compresion agresiva a 2,60 bits por peso de media en los expertos enrutados (Q2.5) que reduce el peso del modelo a 34,94 GiB, pensada para ejecutarse en Macs con Apple Silicon y 48 GB de memoria unificada o mas mediante el runtime OXIL sobre Metal 4.

El modelo original es una arquitectura MoE (mixture of experts) de tipo Mistral 5 Nano con 95.000 millones de parametros totales y 7.000 millones activos por token, contexto nativo de 1M tokens y cabeza de decodificacion especulativa MTP con profundidad 3. La cuantizacion emplea Trellis + Hadamard + QTIP Block-16 LDLQ con compensacion Hessiana y asignacion de sensibilidad por capa, e incorpora el peso cuantizado a FP8/BF16 del trunk y a MXFP4 nativo del MTP.

La relevancia actual radica en que permite ejecutar un modelo de 95B-A7B con contexto de hasta 524K tokens verificados en NIAH 2/2 sobre hardware consumer de 48 GB (M1 Max 64 GB reportado), con throughput de 55-58 tok/s en decodificacion muestreada y prefills de 314-315 tok/s a 14.800 tokens. Es un pack texto/codigo/razonamiento/tool calling: omite los pesos del ViT de vision de 30 bloques (3,11 GiB) presentes en el modelo nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Mistral 5 Nano) con DSA + Lightning Indexer, GDP (Gated DeltaProduct H=3) y cabeza especulativa MTP d=3 |
| Parametros totales | 95.000 millones (modelo base) |
| Parametros activos | 7.000 millones (modelo base) |
| Longitud de contexto | 1M nativo (verificado a 524K en NIAH 2/2 con KV cache TQ4) |
| Tipos de cuantizacion | Q2.5 FITQ Trellis + Hadamard + QTIP Block-16 LDLQ (2,60 bpw medio en expertos enrutados); trunk FP8/BF16; MTP MXFP4 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | 4 shards OXIL (`oQh v2`), 34,94 GiB totales, libreria `trellis` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95B totales y 7B activos por token, que combina atencion dinamica dispersa (DSA) con Lightning Indexer, capas de estado recurrente Gated DeltaProduct (H=3) y un cabezal integrado de decodificacion especulativa MTP con profundidad 3. La cuantizacion OXIL FITQ v1.0 distribuye la precision de forma no uniforme: los expertos enrutados (28 x 512 = 14.336 expertos) usan trellis con compensacion Hessiana QTIP Block-16 LDLQ (damping 0,01, calibrada sobre 4.096 tokens MXFP4 nativos de 8 dominios) y asignacion `w1` ponderada por sensibilidad (20x t2p5+LDLQ en capas tempranas, medias y finales; 8x t2+LDLQ en capas profundas 48-64) y `w2` pulido por minimos cuadrados FP32 (19x t3, 9x t2p5, sin t2). El trunk mantiene FP8/BF16 y el MTP conserva MXFP4 nativo.

La cuantizacion se evalua contra el modelo nativo mediante PPL y KL en tokens de retencion: 5,165 PPL (+6,14% frente a 4,867 nativo) y 0,0704 KL medio a 4.096 tokens; 4,310 PPL y 0,0391 KL a 256 tokens. Frente al pack Q3 del mismo autor (44,17 GiB, 5,247 PPL, 0,0844 KL), este Q2.5 reduce un 21% el delta de PPL y un 17% el KL con un 21% menos de huella. No se detalla la composicion exacta del dataset de entrenamiento del modelo base (numero de tokens ni si hubo RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto, razonamiento de multiples pasos y modo de razonamiento explicito (etiquetas think).
- Generacion de codigo y matematicas: 98,0% GSM8K, 90,0% MATH-500, 94,0% MBPP+ base.
- Tool calling y function calling mediante etiquetas de llamada a herramienta.
- Uso agente y multiturno de largo alcance: 29/30 (96,7%) en tareas de agente de contexto largo.
- Razonamiento de alto esfuerzo configurado con `effort=max`, temperatura 1,0 y top_p 1,0.
- Capacidades multilingues en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Decodificacion especulativa integrada mediante MTP depth=3.
- Contexto largo verificado a 524K tokens en NIAH 2/2 con KV cache TQ4.
- Sin capacidades de vision: los pesos del ViT de 30 bloques no estan incluidos en este pack.

## Casos de uso

- Agentes de programacion autonomos en local: integracion con Claude Code, GitHub Copilot CLI y OpenCode via `oxil launch`, idoneo porque el modelo alcanza 94% en MBPP+ base y 96,7% en tareas de agente multiturno con tool calling.
- Razonamiento de alta dificultad: evaluaciones tipo AIME 2025 (83,33%), MMLU-Pro (85,0%) y GPQA-Diamond (72,0%) se cubren con `effort=max` y headroom de memoria para KV cache de 128K-524K en 48 GB.
- Analisis de repositorios y documentos largos: el contexto verificado a 524K tokens con NIAH 2/2 y 1,85 GiB de KV cache permite tareas de sumarizacion y QA sobre codebases extensos sin fragmentar.
- Asistentes tecnicos multilingues: compresion a 34,94 GiB con trunk FP8/BF16 permite despliegue en estaciones de trabajo Mac con 48 GB para soporte tecnico en 10 idiomas.
- Despliegue local en Apple Silicon para desarrollo sin conexion: `oxil models pull` y `oxil start` sobre macOS 14+ con Metal 4, con guardrails automaticos de RAM a 48 GB y 0,0 MB de swap.
- Pipelinas de evaluacion y benchmarking: `oxil bench --eval --share` y `--long --context 128k` permiten generar informes reproducibles y contribuir al leaderboard comunitario.
- Prototipado de investigacion sobre cuantizacion: la asignacion por sensibilidad y las metricas PPL/KL publicadas sirven como referencia para estudiar trade-offs de compresion en MoE.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia nativa |
|---|---|---|
| MMLU-Pro (effort=max) | 85,0% (88,54% completado) | 83% |
| AIME 2025 | 83,33% (100,0% en 25 completados) | 88% |
| GPQA-Diamond | 72,0% (92,31% completado) | 81% |
| HLE Text-Only | 14,0% (25,00% completado) | 24,6% |
| GSM8K | 98,0% | no disponible |
| MATH-500 | 90,0% (10/10 Level 5) | no disponible |
| MBPP+ base | 94,0% | no disponible |
| Agente multiturno tool use | 29/30 (96,7%) | no disponible |
| PPL 4.096 tokens (WikiText-2+code+math+multilingue) | 5,165 | 4,867 (MXFP4+FP8) |
| KL medio 4.096 tokens | 0,0704 (mediana 0,0206, Top-1 90,0%, Top-5 99,6%) | 0 |
| NIAH 524K | 2/2 (130,7 tok/s prefill, 23,1 tok/s decode, 1,85 GiB KV) | no disponible |
| Velocidad M1 Max 64 GB (v0.2.3) | 314-315 tok/s prefill 14,8K; 55,5-58,5 tok/s decode; 81,3-83,9 tok/s B=4/B=8 | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada: 34,94 GiB totales (31,8 GiB trunk + 3,2 GiB shard MTP/embeddings); con 48 GB de RAM unificada deja ~13,1 GiB libres para macOS.
- GPU recomendadas: Macs Apple Silicon con 48 GB o mas (M1 a M6, macOS 14+ / Metal 4 en macOS 26+); verificado en M1 Max 64 GB con 0,0 MB de swap.
- Consumer GPU: pensado para Macs de 48 GB; no hay datos publicados para GPUs NVIDIA consumer con estas cuantizaciones OXIL.
- Opciones de despliegue: runtime OXIL via `brew install zach0028/oxil/oxil`; `oxil launch claude`, `oxil launch copilot`, `oxil code`; API compatible `/v1/messages` y `/v1/chat/completions`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: prefill 314-315 tok/s a 14,8K; decode 55,5-58,5 tok/s; Turn-2 a 136K en 317 ms; 524K a 130,7 tok/s prefill y 23,1 tok/s decode.
- KV cache: TQ4 de 128K-524K con 860 MiB (136K) a 1,85 GiB (524K) y guardrails automaticos de RAM.

## Comparativa con modelos similares

| Modelo | Tamano | Precision | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-OXIL-Q2.5-FITQ-MTP | 34,94 GiB | 2,60 bpw (Q2.5 FITQ) | 1M nativo, 524K verificado | PPL 5,165; KL 0,0704 | mistral-5-ecosystem-open-weight-license |
| NemoChonk-Nano-95B-A7B-OXIL-Q3-MTP | 44,17 GiB | 3-bit affine | 1M nativo | PPL 5,247; KL 0,0844 | mistral-5-ecosystem-open-weight-license |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 59,0 GiB | MXFP4+FP8 (nativo, con ViT) | 1M nativo | PPL 4,867; KL 0 | mistral-5-ecosystem-open-weight-license |

## Limitaciones y advertencias

- Sin vision: los pesos del ViT de 30 bloques (3,11 GiB) no estan incluidos; para multimodalidad hay que usar el pack nativo de 59,0 GiB en Macs de 96-128 GB+.
- Cuantizacion agresiva a 2,60 bpw: implica degradacion medible (PPL +6,14% a 4K tokens) y riesgo de errores en tareas de precision matematica o razonamiento extremo; los benchmarks de razonamiento se reportan con `effort=max` y filtrado de completados, lo que debe interpretarse con cautela.
- Riesgo de alucinacion estandar de un LLM de 95B-A7B en modo cuantizado; no hay datos especificos de sesgo en la informacion disponible.
- Ecosistema restringido: depende del runtime OXIL y de Metal 4 en macOS; no se documentan backends alternativos como vLLM o llama.cpp.
- Licencia `mistral-5-ecosystem-open-weight-license` (no Apache ni MIT): hay que revisar `LICENSE.md` del repo antes de uso comercial o redistribucion; el codigo OXIL del GitHub si es Apache-2.0.
- Guardrails de RAM automaticos a 48 GB pueden reducir el contexto efectivo si el sistema operativo consume memoria.
- Contexto maximo nativo de 1M, pero la verificacion practica publicada llega a 524K; el KV cache TQ4 ocupa 1,85 GiB a esa longitud.

## Enlaces

- Repo Hugging Face: https://huggingface.co/oxil-engine/NemoChonk-Nano-95B-A7B-OXIL-Q2.5-FITQ-MTP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GitHub OXIL (Apache-2.0): https://github.com/zach0028/oxil
- Sitio OXIL: https://oxil.dev
- Leaderboard Mac: https://oxil.dev/leaderboard
- Community Benchmarks (discussion #3): https://github.com/zach0028/oxil/discussions/3
- Notas 500K NVMe: https://oxil.dev/writing/500k-cold-resume
- Release notes v0.2.3: https://oxil.dev/releases/v0-2-3
