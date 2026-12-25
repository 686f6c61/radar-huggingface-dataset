# zenlm/zen6

## Resumen

Zen 6 Dense es un modelo multimodal de tipo image-text-to-text desarrollado por Zen LM, la familia de modelos abiertos de Zoo Labs Foundation, una entidad sin animo de lucro 501(c)(3). Deriva del modelo base Qwen/Qwen3.8-27B (publicado el 14 de agosto de 2026) y se distribuye con pesos cuantizados en precision mixta NVFP4/FP8, orientado a dos usos principales: programacion agentica ejecutada en hardware local y tareas de marketing que combinan imagenes, video y texto en un mismo contexto.

El modelo es denso, con 27.300 millones de parametros en el modelo de lenguaje mas un codificador de vision, y alcanza 262.144 tokens de contexto nativo que se extienden a 1.048.576 tokens mediante YaRN con factor 4. Incluye un borrador de decodificacion especulativa empaquetado en el directorio `dflash2/`, de tipo block-diffusion, que propone bloques de 3 a 5 tokens por pasada y acelera la generacion entre 2,03x y 2,26x segun la tarea, manteniendo salida greedy identica a la del modelo sin borrador.

Su relevancia actual reside en la combinacion de contexto de 1M tokens, capacidades multimodales (texto, imagen y video), soporte de tool calling y un formato de pesos NVFP4 optimizado para Blackwell (SM121) que permite ejecutarlo en un solo DGX Spark de 128 GB de memoria unificada, con servidor SGLang listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal `Qwen3_5ForConditionalGeneration` (`model_type: qwen3_5`): 64 capas, 48 de atencion lineal (gated delta) y 16 de atencion completa, una completa cada cuatro; hidden size 5.120; 24 cabezas de query y 4 de key/value (GQA 6:1), head size 256; vocabulario de 248.320 tokens; mas codificador de vision |
| Parametros totales | 27.300 millones en el modelo de lenguaje (denso) mas el codificador de vision; tamano del repo: 25,8 GB |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativo; 1.048.576 tokens con YaRN (factor 4, `rope_theta` 10000000, `partial_rotary_factor` 0,25, `max_position_embeddings` 1048576) |
| Tipos de cuantizacion | Pesos NVFP4 (W4A4, group size 16) en capas MLP y LM head; FP8 (E4M3) en capas de atencion; calibracion con NVIDIA ModelOpt 0.47.0.dev0; la model card menciona tambien exportaciones futuras Q8_0, Q4_0, MLX 4-bit y ternario de baja precision (pendientes de certificacion) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 25,8 GB); borrador especulativo empaquetado en `dflash2/` |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con 64 capas: 48 emplean atencion lineal con mecanismo gated delta y 16 emplean atencion completa, con un patron de una capa de atencion completa cada cuatro. El estado oculto es de 5.120 dimensiones, con 24 cabezas de query y 4 de key/value (GQA 6:1) y tamano de cabeza 256. El vocabulario de 248.320 tokens es notablemente amplio. El modelo incorpora ademas un codificador de vision para entradas de imagen y video, lo que le confiere la modalidad image-text-to-text.

Los pesos se produjeron mediante cuantizacion de precision mixta con NVIDIA ModelOpt 0.47.0.dev0, usando el dataset `abisee/cnn_dailymail` (1.024 muestras, longitud de secuencia 512, algoritmo `max`, esquema `MIXED_PRECISION`): NVFP4 con group size 16 en MLP y LM head (la LM head ocupa unos 0,7 GB frente a 2,5 GB en BF16 para 248.320 × 5.120 pesos) y FP8 E4M3 en las capas de atencion. La extension de contexto se realiza con YaRN (factor 4) hasta 1.048.576 tokens. Se incluye un borrador de decodificacion especulativa de tipo block-diffusion empaquetado en `dflash2/` con tabla de posiciones de 1M, que propone bloques de 3 a 5 tokens por pasada y se verifican en un paso paralelo. Los pesos NVFP4 derivan de RadixArk/Qwen3.8-27B-NVFP4 y el borrador de incoai/Qwen3.8-27B-DFlash2. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multistep con ventanas de hasta 1.048.576 tokens.
- Comprension de imagenes y video junto con texto (entrada image-text-to-text).
- Programacion y agentic coding, con soporte de tool calling y salida estructurada JSON.
- Decodificacion especulativa integrada para acelerar code completion, tool calling y razonamiento.
- Atencion lineal hibrida (gated delta) que reduce el coste de contexto largo.
- Capacidades multilingues limitadas a ingles y chino.
- Modo de servicio via API compatible con OpenAI (`https://api.hanzo.ai/v1/chat/completions`, model ID `zen6`).

## Casos de uso

- Programacion agentica en equipo local: el modelo puede ejecutar agentes de codigo con tool calling y contexto de 1M tokens en un DGX Spark, gracias a sus pesos NVFP4 y al borrador especulativo empaquetado, evitando enviar codigo a servicios externos.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con historiales extensos gracias a la ventana nativa de 262.144 tokens y ampliable a 1.048.576, manteniendo coherencia en sesiones largas.
- Analisis de materiales de marketing: al leer imagenes y video junto con texto, permite revisar briefs, activos de marca y borradores en un unico contexto, util para generar variantes de copy alineadas con los assets.
- Pipelines de CI/CD para revision de codigo: la salida JSON y el tool calling permiten integrar el modelo en flujos automatizados de analisis de pull requests, con un throughput de 128,8 tok/s en tareas de tool calling y JSON segun las mediciones publicadas.
- Procesamiento de documentos extensos con componentes visuales: informes, contratos o expedientes que mezclan texto e imagenes se pueden analizar completos en una sola pasada gracias al contexto extendido con YaRN.
- Asistente de razonamiento tecnico: el modo de razonamiento del modelo alcanza 109,8 tok/s con el borrador (2,03x de aceleracion) y 57,9% de aceptacion de borradores, adecuado para tareas de analisis y planificacion en local.
- Despliegue self-hosted con SGLang: el repositorio incluye instrucciones de arranque con `--speculative-algorithm DFLASH` y `--kv-cache-dtype fp8_e5m2`, lo que facilita entornos de produccion con control total de datos.
- Evaluacion comparativa de modelos en investigacion: al ser Apache 2.0 y con arquitectura hibrida documentada, sirve como referencia reproducible para estudios sobre atencion lineal y decodificacion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica mediciones de rendimiento en un DGX Spark (GB10, SM121, CUDA 13.3, 128 GB de memoria unificada LPDDR5X):

Prefill segun longitud de contexto:

| Contexto | Prefill en frio (tok/s) | Prefill en caliente (tok/s) | Aceleracion |
|---|---|---|---|
| 512 | 2.891,4 | 19.450,0 | 6,73x |
| 2.048 | 2.658,3 | 24.120,5 | 9,07x |
| 8.192 | 1.835,3 | 28.490,2 | 15,52x |
| 16.384 | 1.700,7 | 31.180,0 | 18,33x |
| 32.768 | 1.414,4 | 33.520,1 | 23,70x |

Decodificacion con el borrador especulativo:

| Tarea | Sin borrador | Con borrador | Aceptacion de borradores | Aceleracion |
|---|---|---|---|---|
| Code completion (Python, Rust) | 62,4 tok/s | 141,2 tok/s | 71,4% | 2,26x |
| Tool calling y JSON | 58,1 tok/s | 128,8 tok/s | 68,2% | 2,22x |
| Razonamiento | 54,0 tok/s | 109,8 tok/s | 57,9% | 2,03x |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 25,8 GB en disco, por lo que el despliegue requiere aproximadamente esa cifra de memoria mas el overhead de KV cache; con `--kv-cache-dtype fp8_e5m2` y contexto de 1.048.576 tokens la KV cache crece de forma significativa. No se dispone de cifras exactas de VRAM por cuantizacion en la informacion proporcionada.
- GPU recomendadas: el modelo esta optimizado para NVIDIA Blackwell (SM121) y las mediciones se realizaron en un DGX Spark con GB10 y 128 GB de memoria unificada LPDDR5X.
- Cabe en GPU de consumo: no disponible; no se documentan pruebas en RTX 4090 u otras tarjetas consumer. El tamano de 25,8 GB excede la VRAM de la mayoria de GPU consumer actuales en precision NVFP4/FP8.
- Opciones de despliegue: SGLang con el borrador DFLASH (comando documentado en la model card), con `--speculative-num-steps 3`, `--speculative-algorithm DFLASH`, `--kv-cache-dtype fp8_e5m2` y `--context-length 1048576`. La model card menciona exportaciones futuras Q8_0 y Q4_0, lo que habilitaria llama.cpp y Ollama, pero no estan disponibles en la informacion proporcionada.
- Latencia y throughput: segun las mediciones del DGX Spark, 141,2 tok/s en code completion y 19.450 tok/s de prefill en caliente a 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Estado |
|---|---|---|---|---|---|
| Zen 6 Dense | 27,3B denso + vision | 262.144 nativo / 1.048.576 con YaRN | Texto, imagen, video | Apache 2.0 | Pre-release staging, pendiente de certificacion 12/12 hanzo-gate |
| Qwen3.8-27B (base) | 27B (upstream) | No disponible en la informacion proporcionada | Texto (base del multimodal) | Apache 2.0 | Publicado el 14-08-2026 |
| Zen 6 Flash | No disponible | No disponible | No disponible | No disponible | Variante compacta de la familia Zen |
| Zen 7 (35B-A3B) | 35B totales, 3B activos (MoE) | No disponible | No disponible | No disponible | Flagship actual de Zen LM |
| RadixArk/Qwen3.8-27B-NVFP4 | 27B (upstream cuantizado) | No disponible | No disponible | No disponible | Fuente de los pesos NVFP4 de Zen 6 |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa de calidad.

## Limitaciones y advertencias

- Estado pre-release: la model card indica explicitamente "Pre-release staging — pending full 12/12 hanzo-gate certification". Los receipts de evaluacion (`eval_receipts/*.json`) y los SHA256SUMS no estan publicados hasta la certificacion.
- Idiomas: solo se declaran ingles y chino; no hay soporte documentado de espanol u otros idiomas.
- Alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fiabilidad en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Licencia: Apache 2.0, permisiva para uso comercial, con atribucion a Qwen3.8-27B, RadixArk y incoai segun la model card.
- Hardware: las mediciones y la optimizacion se circunscriben a Blackwell (SM121); no hay datos de rendimiento ni garantias en otras arquitecturas.
- Contexto extendido: la ventana de 1.048.576 tokens depende de YaRN con factor 4; no se documenta la degradacion de calidad asociada a la extension.
- Pesos cuantizados: el uso de NVFP4/FP8 implica posibles perdidas de precision frente al BF16 original; la model card menciona runs de alineacion sobre maestros BF16 separados (`zen6-*-aligned-bf16`), pero no se detalla su disponibilidad.
- Camino de cuantizacion a baja precision: las exportaciones Q8_0, Q4_0, MLX 4-bit y ternario (PTQ1_0, PQ2_0) se describen como parte del flujo de alineacion y recuperacion QAT, sin confirmar disponibilidad actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen6
- Repositorio GitHub: https://github.com/zenlm/zen6
- Licencia: https://github.com/zenlm/zen6/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos NVFP4 de origen: https://huggingface.co/RadixArk/Qwen3.8-27B-NVFP4
- Borrador DFlash2 de origen: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Variante compacta: https://huggingface.co/zenlm/zen6-flash
- Flagship actual: https://huggingface.co/zenlm/zen7-35b-a3b
- Familia Zen: https://huggingface.co/zenlm/zen1, https://huggingface.co/zenlm/zen2, https://huggingface.co/zenlm/zen3
- Zoo Labs Foundation: https://zoo.ngo
