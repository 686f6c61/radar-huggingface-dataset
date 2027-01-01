# Quat3rnion/DeepSeek-V4.1-Flash-1214-SelfSynth-Halogen-Loom

## Resumen

DeepSeek-V4.1-Flash-1214-SelfSynth-Halogen-Loom es un repositorio de pesos cuantizados del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario Quat3rnion. El modelo original es un transformer MoE de 551B parámetros totales con aproximadamente 15B parámetros activos, y esta variante redistribuye y recomprime sus pesos para que puedan ejecutarse íntegramente en RAM en un AMD Strix Halo (gfx1151) con 128 GiB de memoria unificada, dentro del pool de 110 GB de `halogen-flash-server:0.26.0`, sin streaming de expertos desde NVMe.

La aportación principal es el esquema de cuantización: las 40 capas MoE enrutadas (384 expertos por capa, 15.360 expertos en total) usan un formato propio denominado SelfSynth-V4 con trellises phi_4 y GPTQ por bloques de 128 con Viterbi ponderado por Hessiano diagonal (HV-Viterbi), mientras que las proyecciones densas combinan W4-N16K16-MSE v2 y Q4_K. El resultado son 316 GB de repositorio con menos de 105 GB cargados residentes, más dos tablas Engram de ~101 GB cada una que se consultan bajo demanda desde disco.

Es relevante ahora porque demuestra inferencia de un MoE de 551B en hardware consumer de gama alta (APU con memoria unificada), con decodificación especulativa DSpark, y porque publica métricas verificadas de velocidad y de calidad frente a una línea base Q4_K densa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas MoE enrutadas, 384 expertos por capa; pesos base en MXFP4 y MXFP8) |
| Parametros totales | 551B |
| Parametros activos | ~15B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SelfSynth-V4 (trellis 4D phi_4, R=5/R=6, Block-128 GPTQ + HV-Viterbi), W4-N16K16-MSE v2, Q4_K, VQ12, BF16 (MTP), tablas Engram respaldadas en disco |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (organizados en `parameter/*.safetensors`) |

## Arquitectura y entrenamiento

El modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` es un transformer de mezcla de expertos con 551B parámetros totales y ~15B activos. Las capas MoE enrutadas se organizan en 40 capas con 384 expertos cada una (15.360 expertos). El checkpoint upstream está almacenado mayoritariamente en MXFP4 para los expertos y MXFP8 para las proyecciones densas.

Esta variante está preparada por Quat3rnion con la denominación SelfSynth-V4 + W4-N16K16 v2 ("Halogen/Loom"). Los expertos enrutados se han recompuesto directamente desde los pesos MXFP4 sin conversión intermedia a FP16, usando trellises procedimentales phi_4 en 4D (sin codebook en disco), GPTQ por bloques de 128 con `damp=1.0` y Viterbi con mejoras de Hedges diagonales, calibrado sobre 2.048 activaciones reales de 40 capas. Las proyecciones densas `attn_q_b` y `ffn_{gate,up,down}_shexp` usan W4-N16K16-MSE v2 con 19,61 dB de SNR real, orientadas a ejecutar W4A4-HiLo con instrucciones WMMA en gfx1151; `attn_output_a/b` se mantienen en Q4_K para evitar bucles de repetición en decodificación greedy. Incluye un drafter especulativo DSpark de tres torres fusionado con cabeza Markov. El repositorio contiene únicamente pesos, licencia y README; no incluye tokenizer, `model.json` ni programas auxiliares.

## Capacidades

- Generación de texto autorregresiva con decodificación especulativa (DSpark, `d=5`).
- Razonamiento y código: el autor publica throughput separado para tareas de coding, reasoning y prose.
- Uso de herramientas: los resultados verificados reportan una puntuación `tools = 91` en el scorecard de fase 1.
- Probable soporte multilingüe (heredado del modelo base), pero no documentado en el repositorio.
- Cuantización de nivel de expertos y búsqueda de tablas Engram por capas 1 y 14 desde disco (no residentes en RAM).
- Capacidades multimodal, audio o visión: no disponible.
- Longitud de contexto y tokenizer: no disponible en la información proporcionada.

## Casos de uso

- Servicio local de inferencia de un MoE de 551B en un único equipo AMD Strix Halo: el objetivo declarado es ejecutar el modelo completamente en RAM dentro del pool de 110 GB de `halogen-flash-server:0.26.0`, lo que permite atender peticiones sin servidor de GPU independiente ni NVMe streaming de expertos.
- Investigación sobre cuantización de MoE: los formatos SelfSynth-V4 (trellises procedimentales sin codebook) y W4-N16K16-MSE v2 permiten reproducir experimentos de GPTQ por bloques con Viterbi ponderado por Hessiano diagonal, con los programas publicados en `peonist-ai/textiles`.
- Asistentes de código con latencia controlada: la decodificación especulativa DSpark a `d=5` proporciona 32,44 tok/s en tareas de coding, suficiente para autocompletado y generación en editor sobre hardware integrado.
- Razonamiento multi-paso en aplicaciones de larga duración: la Webía de 84 puntos en el scorecard `hard` (empatado en primera posición según el autor) y la tasa de finalización del 98,6 % con 0 errores configuran el modelo para pipelines de agentes con topes de hasta 4 slots de KV.
- Despliegue edge/server-HPC sin GPU discreta: con prefill de 894–1.167 tok/s entre 2K y 12K tokens, el repositorio sirve para experimentar con el modelo en situaciones de memoria unificada donde no cabe un stack CUDA equivalente.
- Comparación de impacto de cuantización: los logs de calidad frente a la línea base Q4_K densa (PPL 16,050 vs 16,364, delta −2,06 %, Top-1 88,8 %, Top-5 100 %) sirven como referencia para evaluar pérdida de calidad en MoE de gran tamaño.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre gfx1151, 128 GiB y `halogen-flash-server:0.26.0` (no hay resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible).

| Metrica | Valor |
|---|---|
| PPL media (Top-20, 80 pasos) | 16,050 |
| PPL línea base Q4_K densa | 16,364 |
| Delta PPL | −2,06 % |
| Top-1 coincidencia | 88,8 % |
| Top-5 coincidencia | 100,0 % |
| KL mediana / media / p95 | 0,0284 / 0,0407 / 0,1279 |
| Prefill (2K / 4K / 8K / 12K) | 894,3 / 1.008,3 / 1.117,1 / 1.166,8 tok/s |
| Decode coding (DSpark d=5) | 32,44 tok/s |
| Decode reasoning | 25,81 tok/s |
| Decode prose | 27,98 tok/s |
| Media decode | 28,74 tok/s |
| Scorecard `tools` | 91 (+9 vs `ds41-vq13`, 82, 0 bucles greedy) |
| Scorecard `hard` | 84 (empatado #1 según el autor) |
| Tasa de finalización (KV slots 4) | ≥ 98,6 %, 0 errores |

## Requisitos de hardware

- RAM/vRAM residente: menos de 105 GB para el estado activo (`routed_selfsynth_*.safetensors` ~25,5 × 3 + 22,16 = ~99,2 GB, más `dense.safetensors` 3,95 GB, `io.safetensors` 0,75 GB y `mtp_dspark_merged.safetensors` 2,55 GB), todo dentro de un pool de 110 GB.
- Tablas Engram: ~101,4 GB cada una en disco (capas 1 y 14), con lookups indirectos por archivo; no se cargan residentes.
- Hardware objetivo: AMD Strix Halo con gfx1151 y 128 GiB de memoria unificada; las métricas publicadas corresponden exclusivamente a esa plataforma.
- GPU consumer dedicada (RTX 4090, etc.): el tamaño residente (>100 GB) excede la VRAM de una 4090 (24 GB), por lo que no cabe sin offload; no se publican medidas en H100/A100.
- Opciones de despliegue: `halogen-flash-server:0.26.0` (runtime usado por el autor). vLLM, llama.cpp, Ollama y TGI no aparecen documentados para este repositorio.
- Latencia y throughput: ver tabla de benchmarks (28,74 tok/s medias en decode, prefill hasta 1.166,8 tok/s a 12K).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 551B / ~15B | no disponible | no disponible | MIT | Hugging Face (`deepseek-ai`) |
| Este repositorio (SelfSynth-V4 + W4-N16K16 v2) | 551B / ~15B | no disponible | PPL 16,050 vs 16,364 (Q4_K dense); 28,74 tok/s decode medios en gfx1151 | MIT | Hugging Face (`Quat3rnion/...`, 316 GB) |
| Variante `ds41-vq13` (referenciada por el autor) | 551B / ~15B | no disponible | scorecard `tools` 82 (frente a 91 en este repositorio) | no disponible | no disponible |
| Línea base Q4_K densa (commit `5130326091…` del historial) | 551B / ~15B | no disponible | PPL 16,364, usada como referencia | MIT (heredada del este repo) | Historial git del repositorio |

No se han proporcionado datos sobre modelos de terceros comparables en tamaño.

## Limitaciones y advertencias

- El repositorio solo contiene pesos, `LICENSE` y `README.md`; no incluye tokenizer, `model.json`, `provenance.json`, `weights.loom`, `llm_config.json` ni `program/*.loom`, por lo que no es autocontenido para arrancar en producción sin los archivos auxiliares del proyecto `peonist-ai/textiles`.
- Las métricas de calidad provienen de 80 pasos con logprobs Top-20 sobre una calibración limitada; el autor reporta episodios previos de bucles de repetición greedy cuando `attn_output_a/b` no está en Q4_K, lo que indica sensibilidad a la cuantización en decodificación greedy.
- La pérdida de PPL (−2,06 % respecto a Q4_K densa) es una medición interna, no un benchmark estándar de capacidades (MMLU, HumanEval, GSM8K no están disponibles).
- No se documentan sesgos conocidos, distribución de idiomas ni idiomas soportados en este repositorio.
- Los requisitos y el rendimiento solo están verificados en AMD Strix Halo (gfx1151) con memoria unificada y `halogen-flash-server`; no hay garantía de ejecución en otras plataformas (CUDA, ROCm discreto).
- Las tablas Engram (~202 GB en total, dos archivos de ~101,4 GB) exigen almacenamiento NVMe con lecturas bajo demanda; omitirlas puede impedir cargar las capas 1 y 14 correctamente.
- La licencia MIT cubre los pesos de este repositorio, pero conviene verificar los derechos aplicables al modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta y una antigüedad de dos días; es un artefacto experimental no revisado por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Quat3rnion/DeepSeek-V4.1-Flash-1214-SelfSynth-Halogen-Loom
- Modelo base (commit referenciado en el README): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Programa, especificaciones y benchmarks del autor: https://github.com/peonist-ai/textiles/tree/main/programs/Quat3rnion/deepseek-v41-flash
- Artículos, demos y papers: no disponible en la información proporcionada.
