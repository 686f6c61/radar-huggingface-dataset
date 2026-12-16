# ShamelesAbyss/Qwen2.5-7B-Instruct-QMF

## Resumen

Qwen2.5-7B-Instruct-QMF es un paquete de investigación experimental publicado por ShamelesAbyss en Hugging Face, consistente en representaciones cuantizadas de tipo QMF-v1 derivadas del modelo base Qwen/Qwen2.5-7B-Instruct (revisión fijada `a09a35458c702b33eeacc393d103063234e8bc28`). No se trata de un checkpoint estándar de Transformers, GGUF, vLLM ni llama.cpp: requiere el runtime propio Quantum Morph Laboratory (`qml` / `qml-desktop`) para su ejecución. El repositorio no redistribuye los pesos BF16 originales, sino tres contenedores QMF verificados con CRC-32.

El modelo hereda la arquitectura Qwen2 del base: 7.615.616.512 parámetros, 28 capas, `hidden_size` de 3584, `intermediate_size` de 18944, 28 cabezas de consulta y 4 cabezas KV, con embeddings no atados de 152.064 × 3.584. La propuesta del autor es explorar el límite sub-2 bits por parámetro (bpp) en modelos de 7B, archivando tres artefactos con ratios de compresión frente a BF16 de 4,92x, 8,00x y 9,14x.

Su relevancia es fundamentalmente de investigación y reproducibilidad histórica: documenta empíricamente el punto de ruptura de la cuantización agresiva en 7B (el artefacto `qmr-175.qmf` sufre un colapso catastrófico de perplejidad con ratio 204,53 y retención del 4,2%), dato que motivó el calibrado `ResonanceMapB` del autor en experimentos posteriores sobre modelos de 14B. No está pensado para producción ni para uso comercial general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (28 capas, hidden_size 3584, intermediate_size 18944, 28 query heads, 4 KV heads, embeddings no atados) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | QMF-v1: `int3_hadamard` (3,251 bpp), QMR-200 (2,000 bpp), QMR-175 (1,750 bpp) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedores nativos `.qmf` (no safetensors, no GGUF, no Transformers) |

## Arquitectura y entrenamiento

El modelo es una transformación cuantizada del checkpoint Qwen2.5-7B-Instruct original. La arquitectura subyacente es la de Qwen2: transformer decoder-only con 28 capas, dimensión oculta de 3584, dimensión intermedia de 18944, 28 cabezas de atención con 4 cabezas KV (GQA), y matriz de embeddings sin atar de 152.064 × 3.584 entradas. El checkpoint BF16 de origen ocupa 15.230.871.888 bytes (14,19 GiB) distribuidos en 4 shards de safetensors.

No se ha realizado entrenamiento adicional: el autor describe el paquete como una transformación cuantizada experimental, no como un fine-tuning. Los tres artefactos QMF-v1 aplican métodos de cuantización propios del runtime Quantum Morph Laboratory, con verificación de integridad CRC-32 por blob y por fichero completo. El método `int3_hadamard` actúa como línea base convencional de 3 bits; `qmr-200` y `qmr-175` son puntos calibrados de la serie QMR orientados a explorar el umbral sub-2 bpp. Los datos de entrenamiento originales del modelo base (composición del dataset, número de tokens, uso de RLHF/DPO) no están documentados en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, código y matemáticas: capacidades del base Qwen2.5-7B-Instruct, aunque degradadas según el artefacto QMF empleado.
- Soporte de modo chat mediante la opción `--chat` del CLI `qml generate`.
- Inferencia con caché KV en INT8 (`--kv-cache int8`) y backend GPU completo (`--backend gpu-full`).
- Calibración BF16 de 196 tokens en streaming documentada en el experimento `exp-006`.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información proporcionada para estos artefactos QMF.

## Casos de uso

- Reproducibilidad histórica de experimentos de cuantización: investigadores pueden cargar los tres artefactos con `qml inspect-qmf` y `qml generate` para reproducir las métricas de `exp-006` (PPL ratio, KL medio, top-1 agreement, retención), verificando integridad CRC-32 contra los hashes SHA-256 publicados.
- Estudio del límite sub-2 bpp en modelos de 7B: `qmr-200.qmf` (2,000 bpp, retención 49,8%) y `qmr-175.qmf` (1,750 bpp, retención 4,2%) permiten caracterizar empíricamente el punto de colapso de perplejidad y comparar con el artefacto `int3_hadamard` como línea base de 3 bits.
- Validación de runtimes de cuantización: desarrolladores de Quantum Morph Laboratory pueden usar estos contenedores como casos de prueba para el parser QMF, la validación CRC-32 por blob y el pipeline de carga portable descrito en `RECOVERY_GENESIS.md`.
- Benchmarking de backend GPU: el experimento documenta 197 operadores GPU y 0 operadores con fallback a CPU en una RTX 4070 Laptop de 8 GB, lo que sirve como referencia para medir rendimiento de decodificación (6,8 a 9,1 tok/s) en hardware consumer.
- Investigación sobre calibración de cuantización: el colapso de `qmr-175.qmf` en 7B motivó el método `ResonanceMapB` aplicado en 14B QMR-175-v2 (75,0% de retención), por lo que estos artefactos sirven como evidencia empírica de partida en estudios comparativos de calibración.
- Docencia y divulgación técnica: los datos publicados (BPP completo, ratio frente a BF16, VRAM, tok/s, PPL ratio, KL medio, top-1 agreement) constituyen un caso de estudio concreto sobre los compromisos entre tasa de bits, calidad y velocidad de inferencia en modelos de 7B.

## Benchmarks y rendimiento

Resultados registrados en el experimento `exp-006` (v0.6.0, RTX 4070 Laptop GPU de 8 GB, WGPU `GpuFull` + caché KV INT8, 197 operadores GPU / 0 operadores CPU fallback, calibración BF16 de 196 tokens en streaming):

| Artefacto | BPP completo | VRAM (MiB) | Decode tok/s | PPL ratio | KL medio | Top-1 agreement | Retención % | Estado |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `int3_hadamard.qmf` | 3,251 | 2.741,5 | 6,8 | 1,07 | 0,164 | 86,3% | 89,7% | OK |
| `qmr-200.qmf` | 2,000 | 1.670,4 | 9,1 | 2,13 | 1,633 | 52,6% | 49,8% | OK |
| `qmr-175.qmf` | 1,750 | 1.477,6 | 6,9 | 204,53 | 6,403 | 8,0% | 4,2% | CLIFF (v0.6.0 temprana) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (medida en `exp-006` con caché KV INT8): 2.741,5 MiB para `int3_hadamard.qmf`, 1.670,4 MiB para `qmr-200.qmf` y 1.477,6 MiB para `qmr-175.qmf`.
- GPU de referencia documentada: RTX 4070 Laptop GPU con 8 GB de VRAM, con 197 operadores GPU y 0 operadores con fallback a CPU.
- Cabe en GPU consumer: sí, los tres artefactos caben holgadamente en una GPU de 8 GB según las mediciones publicadas.
- Opciones de despliegue: exclusivamente Quantum Morph Laboratory (`qml` / `qml-desktop`, distribución nativa vía GitHub Releases). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Throughput medido en decodificación: 6,8 tok/s (`int3_hadamard`), 9,1 tok/s (`qmr-200`) y 6,9 tok/s (`qmr-175`) en la RTX 4070 Laptop de 8 GB.
- Tamaño en disco de los contenedores: 3.095.137.370 bytes (2,88 GiB) para `int3_hadamard.qmf`, 1.903.872.891 bytes (1,77 GiB) para `qmr-200.qmf` y 1.665.902.309 bytes (1,55 GiB) para `qmr-175.qmf`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato / runtime | Rendimiento documentado |
|---|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-QMF (`int3_hadamard`) | 7,62B | No disponible | 3,251 bpp | Apache-2.0 | QMF / QML | PPL ratio 1,07; retención 89,7% |
| Qwen2.5-7B-Instruct-QMF (`qmr-200`) | 7,62B | No disponible | 2,000 bpp | Apache-2.0 | QMF / QML | PPL ratio 2,13; retención 49,8% |
| Qwen2.5-7B-Instruct-QMF (`qmr-175`) | 7,62B | No disponible | 1,750 bpp | Apache-2.0 | QMF / QML | PPL ratio 204,53; retención 4,2% (colapso) |
| Qwen/Qwen2.5-7B-Instruct (base BF16) | 7,62B | No disponible | BF16 (16 bpp) | Apache-2.0 | Safetensors / Transformers | Referencia de calibración (PPL ratio 1,0) |

No se dispone de datos comparativos con otras alternativas cuantizadas de la misma categoría (por ejemplo, variantes GGUF de Qwen2.5-7B-Instruct) en la información proporcionada.

## Limitaciones y advertencias

- `qmr-175.qmf` presenta un colapso catastrófico de perplejidad documentado (PPL ratio 204,53, retención 4,2%, salida degenerativa) y se archiva únicamente como evidencia histórica del límite sub-2,0 bpp en 7B. No debe usarse para generación de texto real.
- `qmr-200.qmf` retiene solo el 49,8% de top-1 agreement frente al BF16 de referencia, con un PPL ratio de 2,13; la degradación de calidad es sustancial.
- El paquete no es compatible con herramientas estándar (Transformers, GGUF, vLLM, llama.cpp); requiere el runtime Quantum Morph Laboratory y su CLI `qml`. No existen pesos BF16 redistribuidos en el repositorio.
- Idioma limitado a inglés (`en`) según los metadatos del modelo.
- Licencia Apache-2.0 heredada del base, pero el uso previsto es estrictamente experimental y de reproducibilidad local; el autor recomienda revisar las salidas antes de su uso.
- No se documentan datos de sesgos del modelo base ni evaluaciones de seguridad en la información proporcionada.
- Riesgo de alucinación y errores de razonamiento elevado en los artefactos QMR, proporcional a la degradación de perplejidad medida.
- Los resultados de rendimiento corresponden a una única configuración de hardware (RTX 4070 Laptop 8 GB) y a la versión v0.6.0 del runtime; no se garantiza su traslado a otras configuraciones.
- La revisión de metadatos de 2026-12-10 (aclaración GENESIS) indica que no se reclaman nuevos resultados de calidad, throughput o compatibilidad respecto a las mediciones históricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/Qwen2.5-7B-Instruct-QMF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Registro del experimento `exp-006`: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/blob/main/experiments/exp-006-event-horizon-wave3-7b-sub2bit.toml
- Ficheros de atribución y licencia en el repositorio del modelo: `ATTRIBUTION.md`, `LICENSE`, `SHA256SUMS`, `RECOVERY_GENESIS.md`
