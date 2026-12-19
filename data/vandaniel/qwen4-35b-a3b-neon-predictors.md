# vanDaniel/qwen4-35b-a3b-neon-predictors

## Resumen

`vanDaniel/qwen4-35b-a3b-neon-predictors` no es un modelo de lenguaje completo, sino un repositorio de artefactos auxiliares para el motor de inferencia `qwen4-neon`, orientado a Apple Silicon. Incluye dos predictores de trayectoria de expertos MoE en formato propietario `.q4pred` (Q4PR0002) y una repackaging en GGUF (`Q4_1`) del modelo `Qwen3.5-4B` de `mlx-community`, usada como etapa 1 de un pipeline NeuralRAG.

Los pesos base de `Qwen4-35B-A3B` no se duplican en este repositorio: deben descargarse de los repositorios oficiales de Qwen o Unsloth y repackearse localmente con la herramienta `qwen4-neon repack`. El objetivo de los predictores es permitir la ejecución de un MoE de 35B parámetros totales en apenas 4-6 GiB de memoria unificada mediante streaming de expertos desde NVMe con prefetch asíncrono.

El repositorio tiene 127 descargas, 0 likes, un tamaño total de 2,7 GB y licencia Apache 2.0. Los metadatos del Hub indican 4.205.751.296 parámetros de pesos completos, cifra que no coincide con el nombre del modelo base (35B-A3B) y que probablemente refleja el recuento de tensores almacenados en el repo, no del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictores: MLP de cuello de botella compartido por capa (`2048 -> R -> 256 x 5`, activacion SiLU, pesos Q8_0). Modelo base: MoE transformer (Qwen4-35B-A3B, 39 capas) |
| Parametros totales | No disponible para el modelo base en esta ficha. Predictor r256: `2048 -> 256 -> 256x5` por capa en 39 capas. Metadatos Hub del repo: 4.205.751.296 |
| Parametros activos | No disponible (el nombre del base sugiere 3B activos, sin confirmar en la informacion proporcionada) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona pruebas NIAH 3K) |
| Tipos de cuantizacion | Predictores: Q8_0 (formato Q4PR0002). Stage-1 NeuralRAG: Q4_1. Base Qwen4-35B-A3B: UD-Q4_K_M, GSQ-RCO-IQ3_XXS |
| Idiomas soportados | en, vi, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | `.q4pred` (Q4PR0002), GGUF, `.q4exp` (repack propio de expertos) |

## Arquitectura y entrenamiento

Los predictores `.q4pred` son MLPs de bajo rango compartidos por capa con cuello de botella (`2048 -> R -> 256 x 5`), activación SiLU y pesos cuantizados en Q8_0. Cubren las 39 transiciones de capa del modelo base y predicen las activaciones Top-8 de expertos con un horizonte de 5 capas (`d = 1..5`), lo que permite al motor `qwen4-neon` lanzar prefetch asíncrono de expertos fríos desde NVMe mediante listas SLRU en Zona 1 y Zona 2. Existen dos variantes: `rank=256` (33,22 MiB) y `rank=128` (16,70 MiB).

El tercer artefacto, `Qwen3.5-4B-Q4_1.gguf` (2,45 GiB), es una conversión repackeada de `mlx-community/Qwen3.5-4B-4bit` con una permutación de cabezas de valor de Gated DeltaNet específica de `qwen4-neon`, pensada para streaming efímero de capas en Metal con retención cero de RAM tras la etapa 1 del pipeline NeuralRAG. No se proporcionan datos sobre el conjunto de entrenamiento de los predictores, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Predicción de trayectoria de expertos MoE a 5 capas de horizonte (Top-8, `d = 1..5`) para prefetch asíncrono desde NVMe.
- Prefetch verificado con Top-8 exacto: el predictor solo adelanta expertos fríos, sin aproximación de routing.
- Compatible con cuantizaciones `UD-Q4_K_M` e `IQ3_XXS` del modelo base.
- Etapa 1 de NeuralRAG con retención cero de RAM tras la inferencia (streaming efímero de capas en Metal).
- Servidor compatible con OpenAI API (`/v1`) y UI de telemetría en el puerto 7860.
- CLI de chat con control de presupuesto de RAM (`--ram`) y `--top-k`.
- Soporte multilingüe heredado del modelo base (en, vi, multilingual).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Inferencia de un MoE de 35B en Apple Silicon con 16-18 GiB de memoria unificada: el predictor permite mantener solo 4-6 GiB de RAM activa mientras el resto de expertos se sirven por streaming desde NVMe, haciendo viable el modelo en un M3 Pro de 18 GiB.
- Servidor local compatible con OpenAI API: el motor `qwen4-neon` expone `/v1` en `127.0.0.1:7860`, de modo que herramientas que ya hablan con la API de OpenAI pueden apuntar al servidor local sin cambios de código.
- Asistente de código en local: la model card reporta 6/6 PASS en HumanEval/MBPP con ambas cuantizaciones, y decodificación de 40-50 tok/s en código con `IQ3_XXS`, adecuado para autocompletado y generación de funciones en un portátil.
- Pipeline RAG con huella de memoria mínima: `Qwen3.5-4B-Q4_1.gguf` actúa como etapa 1 de NeuralRAG con retención cero de RAM, útil en entornos donde el presupuesto de memoria es crítico y la etapa 1 debe liberar memoria antes de la etapa 2.
- Evaluación de motores de inferencia MoE con streaming: los predictores y la telemetría permiten medir tasas de acierto de prefetch, latencia de decodificación y uso de RAM en distintos presupuestos (`--ram 4.5gb`, `--ram 6.5gb`).
- Despliegue en entornos con almacenamiento NVMe rápido y poca RAM: el repack `.q4exp` alinea los expertos a 16 KiB y habilita `F_NOCACHE`, patrón aplicable a estaciones de trabajo con SSD NVMe y memoria limitada.

## Benchmarks y rendimiento

Resultados reportados por el autor en Apple M3 Pro (18 GiB de memoria unificada) con `qwen4_ud_q4km_r256_l5.q4pred` y verificación Top-8 exacta:

| Cuantizacion | RAM activa (Mach) | RAM en reposo | pp512 (tok/s) | Decode caliente (tok/s) | WikiText-2 PPL | HumanEval/MBPP | NIAH 3K |
|---|---:|---:|---:|---:|---:|---:|---:|
| `UD-Q4_K_M` (Top-8) | ~5,4-5,8 GiB | ~0,5 GiB | 240,5-258,6 | 28,9-29,8 (pico 30,9) | 4,45 | 6/6 PASS | 2/2 PASS |
| `GSQ-RCO-IQ3_XXS` (Top-8) | ~4,0-5,9 GiB | 0,46 GiB | 294,9-328,1 | 32,7-36,4 (código 40-50) | 5,35 | 6/6 PASS | 2/2 PASS |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- RAM activa estimada: 4,0-5,9 GiB con `IQ3_XXS` y 5,4-5,8 GiB con `UD-Q4_K_M` (medido en M3 Pro de 18 GiB).
- RAM en reposo: 0,46-0,5 GiB.
- Almacenamiento: 14,5 GiB para `IQ3_XXS` + 10,7 GiB de shard PLE; 22,0 GiB para `UD-Q4_K_M` + shard PLE compartido.
- GPU recomendadas: Apple Silicon con Metal (medido en M3 Pro de 18 GiB). No hay datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí en Apple Silicon con al menos 16-18 GiB de memoria unificada; no hay datos para RTX 4090 u otras.
- Despliegue: motor `qwen4-neon` (Rust, `cargo build --release`), servidor OpenAI-compatible y CLI de chat. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 240-328 tok/s en prefilling (`pp512`) y 28,9-36,4 tok/s en decodificación caliente (40-50 tok/s en código con `IQ3_XXS`).
- Repack local: ~15 s para `IQ3_XXS` y ~25 s para `UD-Q4_K_M`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos ni con otros motores de inferencia MoE.

## Limitaciones y advertencias

- El repositorio no contiene el modelo base: sin descargar `Qwen4-35B-A3B` de los repositorios oficiales y repackear los expertos, los artefactos no son utilizables.
- Los predictores son específicos de `qwen4-neon` y del formato `.q4pred`/`.q4exp`; no son portables a otros motores.
- Los benchmarks reportados provienen únicamente del autor y de un solo dispositivo (M3 Pro de 18 GiB); no hay validación independiente.
- El metadato de parámetros del Hub (4.205.751.296) no coincide con el nombre del modelo base (35B-A3B); conviene verificar antes de dimensionar despliegues.
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 del repositorio cubre los artefactos auxiliares; las condiciones de uso del modelo base dependen de su licencia upstream, no detallada aquí.
- El rendimiento depende críticamente de la velocidad del NVMe y de la memoria unificada disponible; en configuraciones por debajo de 16 GiB no hay datos de funcionamiento.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no deben asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanDaniel/qwen4-35b-a3b-neon-predictors
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF upstream (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo fuente del stage-1 NeuralRAG: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
