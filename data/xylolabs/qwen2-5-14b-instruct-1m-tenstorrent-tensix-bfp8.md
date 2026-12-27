# Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8 es una cuantización en formato block-floating-point de Qwen2.5-14B-Instruct-1M (Qwen) empaquetada en tiles para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo no es un entrenamiento nuevo: es una conversión de pesos a formatos nativos de la NPU (bfloat8_b y bfloat4_b) que se ejecuta con `tensix-runner` v0.2.0 o superior (Dual-Chunk Attention), mediante el stack tt-metal/ttnn/tt-forge.

El modelo hereda las capacidades del base: generación de texto instructiva con ventana de contexto de 1M de tokens, soporte multilingüe amplio (aunque la card declara solo inglés) y uso típico en razonamiento, código y tareas de contexto largo. La relevancia de esta variante es la ejecución local sobre hardware Tenstorrent: el repo publica dos carpetas, `bfp4-packed/` (13.76 GB empaquetados, KL media 0.07850 frente a BF16) y `bfp8-packed/` (17.16 GB, KL media 0.00197), medidas sobre 16.184 posiciones de inglés y coreano.

La ficha cubre la variante BFP8 (bfloat8_b en atención y MLP, resto en bf16), aunque el quickstart de la card descarga `bfp4-packed/`. Con 27 descargas y 0 likes, el proyecto es de nicho y comunitario, sin afiliación con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-14B-Instruct-1M) con pesos empaquetados en tiles para Tenstorrent Tensix; cuantización block-floating-point (bfloat8_b / bfloat4_b) |
| Parametros totales | No disponible de forma verificada (el recuento no está verificado; no inferir tamaño de pesos a partir de él) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el nombre del base indica 1M; no confirmado en la card de esta conversión) |
| Tipos de cuantizacion | `bfp8-packed/`: atención y MLP en bfloat8_b, resto en bf16. `bfp4-packed/`: MLP gate/up en bfloat4_b, atención y MLP down en bfloat8_b, resto en bf16 |
| Idiomas soportados | Inglés (declarado en la card); el eval de KL incluye inglés y coreano |
| Licencia | apache-2.0 (igual que el modelo base; cambios listados en NOTICE) |
| Formato de pesos | safetensors, empaquetados en tiles Tensix (carpetas `bfp8-packed/` y `bfp4-packed/`) |

## Arquitectura y entrenamiento

Se trata de Qwen2.5-14B-Instruct-1M, un transformer denso de la familia Qwen2.5, convertido a pesos Tensix tile-packed para Wormhole y Blackhole. La cuantización usa block-floating-point con formatos nativos bfloat8_b y bfloat4_b; el repo publica dos configuraciones con distinto compromiso de tamaño y fidelidad: BFP8 (17.161 GB empaquetados, KL media 0.00197 frente a BF16) y BFP4 (13.764 GB, KL media 0.07850). Las medidas de KL se calculan sobre 16.184 posiciones de WikiText-2 (inglés) y Wikipedia en coreano.

No hay entrenamiento ni RLHF/DPO nuevo: la información describe únicamente un proceso de cuantización post-entrenamiento y empaquetado. No se detalla el número de tokens de entrenamiento del modelo base, la composición de su dataset ni técnicas como decodificación especulativa. La ejecución requiere `tensix-runner` v0.2.0 o posterior (Dual-Chunk Attention) y el stack tt-metal/ttnn/tt-forge.

## Capacidades

- Generación de texto instructiva (pipeline text-generation).
- Razonamiento y tareas de seguimiento de instrucciones heredadas de Qwen2.5-14B-Instruct-1M.
- Generación de código y matemáticas (capacidades del base; no hay benchmarks propios publicados aquí).
- Contexto largo: el nombre del base indica ventana de 1M de tokens; no se confirma en la card de esta conversión.
- Multilingüismo: la card declara solo inglés; el eval de KL incluye coreano, lo que sugiere cierta cobertura adicional sin cuantificar.
- Ejecución en NPU Tenstorrent Tensix (Wormhole y Blackhole) vía `tensix-runner`, con traceo (`--trace`).
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada para esta conversión.

## Casos de uso

- Despliegue local sobre aceleradores Tenstorrent Blackhole/Wormhole: adecuado cuando ya se dispone de una QuietBox/Newton o una p300c y se quiere servir un instructivo de 14B sin GPU NVIDIA, usando el `bfp8-packed/` de mayor fidelidad (KL 0.00197).
- Evaluación de hardware Tensix: la card publica throughput medido (pp512 2.164,56 tok/s en 1 chip; tg128 d0 27,75 tok/s; 28,39 tok/s en tg512) y consumo (78,1 W, 2,749 J/tok en 1 chip), útil para comparativas de eficiencia energética.
- Prototipado de asistentes de código en pymes sin CUDA: con `tensix-runner` y el modelo en bf16/bfp8 como backend, integrado en flujos de edición asistida y revisión de código.
- Experimentación con cuantización en hardware: comparar `bfp4-packed/` (13,764 GB) y `bfp8-packed/` (17,161 GB) en la misma tarea para elegir el punto de operación según VRAM/DRAM de la NPU.
- Investigación en decodificación multi-dispositivo: la card mide 1 y 2 chips (tg128 d0 pasa de 27,75 a 36,61 tok/s; d4096 de 25,73 a 33,21 tok/s), relevante para estudiar escalado en tensor parallel sobre Tensix.
- Servicio de generación de textos largos (documentos, resúmenes) si se confirma el contexto de 1M en esta conversión, aprovechando BFP8 para maximizar fidelidad con el base.
- Pipelines reproducibles con agentes: la card propone un prompt para que un agente de código ejecute la descarga (`hf download`) y el arranque con `tensix-runner run ... --trace`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se aportan métricas propias de esta conversión:

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP gate/up bfloat4_b; atención y MLP down bfloat8_b; resto bf16 | 13.764 | 0.07850 |
| `bfp8-packed/` | Atención y MLP bfloat8_b; resto bf16 | 17.161 | 0.00197 |

KL sobre 16.184 posiciones de inglés y coreano (WikiText-2 test, Wikipedia coreana).

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia placa | Energía |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.164,56 | 27,75 | 25,73 | 28,39 | 78,1 W | 2,749 J/tok |
| `bfp4-packed/` | 2 | 1.722,49 | 36,61 | 33,21 | - | - | - |

Medido en un chip Tenstorrent Blackhole p300c (QuietBox 2, `tensix-runner` y `tensix-kernels` de 2026-12-21, decode single-user trazado, mediana de 3 ejecuciones; 32/32 coincidencia exacta greedy eager-traced). No hay datos de `bfp8-packed/`.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole), ejecutado con `tensix-runner` v0.2.0 o superior. No hay soporte publicado para GPU NVIDIA/AMD en esta conversión.
- Tamaño en disco/DRAM: 17,161 GB empaquetados (`bfp8-packed/`) y 13,764 GB (`bfp4-packed/`); el repo completo ocupa 27,8 GB.
- Capacidad medida en Blackhole p300c (QuietBox 2): 1 chip y 2 chips, con craving single-user (27,75–28,39 tok/s en 1 chip; 36,61 tok/s en 2 chips a d0).
- Consumo y eficiencia: 78,1 W de placa y 2,749 J/tok en 1 chip con `bfp4-packed/`.
- Opciones de despliegue: `tensix-runner` (CLI `run ... --trace`) sobre tt-metal/ttnn/tt-forge. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- No cabe en GPU consumer estándar: el formato de pesos es nativo Tensix, no un GGUF/safetensors estándar ejecutable en CUDA.
- Latencia y throughput: los valores de pp/tg anteriores; no hay latencias por petición ni datos de concurrencia multi-usuario.

## Comparativa con modelos similares

| Aspecto | Este modelo (BFP8 Tenstix) | Qwen/Qwen2.5-14B-Instruct-1M (base) | `bfp4-packed/` (misma familia) |
|---|---|---|---|
| Tamaño | 17,161 GB empaquetados | No especificado | 13,764 GB empaquetados |
| Contexto | No confirmado en la card (base indica 1M) | Indica 1M | No confirmado |
| Cuantización | bfloat8_b + bf16 | bf16 | bfloat4_b/bfloat8_b + bf16 |
| Fidelidad (KL) | 0.00197 | 0 (referencia) | 0.07850 |
| Hardware | Tenstorrent Tensix | GPU/NPU estándar | Tenstorrent Tensix |
| Licencia | apache-2.0 | apache-2.0 | apache-2.0 |
| Velocidad medida | No publicada para BFP8 | No disponible | 27,75–36,61 tok/s (tg128, 1–2 chips p300c) |

No se dispone de comparativas con otros modelos de 14B cuantizados en la información proporcionada.

## Limitaciones y advertencias

- Sólo se ejecuta en hardware Tenstorrent Tensix mediante `tensix-runner` v0.2.0+; no es un checkpoint portable a vLLM/llama.cpp/Ollama/TGI.
- La card declara únicamente inglés entre los idiomas soportados; la evaluación de KL incluye coreano, pero no se cuantifica calidad multilingüe.
- No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible: la evidencia de fidelidad se limita a KL frente a BF16.
- Riesgo de degradación en `bfp4-packed/`: KL media 0.07850 es ~40 veces mayor que la de `bfp8-packed/` (0.00197); para tareas sensibles conviene comparar fidelidad por tarea.
- Riesgo de alucinación y sesgos del base: no se documentan mitigaciones en esta card; los modelos cuantizados pueden amplificar errores del base.
- Contexto largo: la ventana de 1M se deduce del nombre del base, no de una confirmación en la card de esta conversión; el eval único de 16.184 posiciones no valida comportamiento en ventanas extremas.
- Licencia Apache 2.0 con cambios listados en NOTICE: revisar NOTICE antes de redistribución; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc. y el proyecto no está afiliado a la empresa.
- Adopción muy baja (27 descargas, 0 likes) y dataset de benchmarks incompleto: para producción conviene validar de forma independiente.
- Reproducibilidad de throughput limitada por versiones concretas de software (snapshots del 2026-12-21 de `tensix-runner` y `tensix-kernels`).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner: https://github.com/XylolabsInc/tensix-runner
- Guía del modelo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-tenstorrent-tensix/
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio HF
