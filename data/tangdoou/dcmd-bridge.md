# tangdoou/DCMD-Bridge

## Resumen

DCMD-Bridge es un conjunto de checkpoints (pesos de puente) para acelerar la decodificación de profundidad RVQ (Residual Vector Quantization) en el modelo congelado `Qwen/Qwen3-Omni-30B-A3B-Instruct`, desarrollado por el usuario tangdoou en el marco del método "Decoupled Dual-Consumer Manifold Distillation" (DCMD). No es un modelo base independiente: es un módulo de destilación que se acopla al modelo Qwen3-Omni congelado para reducir el número de pasos de decodificación de profundidad (`K`) de 15 a 4 o 2, manteniendo la calidad de la síntesis de voz.

El problema que resuelve es la latencia en la generación de audio de los modelos de voz jerárquicos basados en RVQ, donde cada frame requiere decodificar múltiples niveles de codebook secuencialmente. DCMD-Bridge introduce dos cabezas destiladas de forma independiente dentro de un único grafo CUDA estático de frame completo, logrando aceleraciones de hasta 2,23× (en `K=2`) y 1,87× (en `K=4`) respecto al baseline nativo en GPU NVIDIA A800 con BF16.

La relevancia actual radica en que permite desplegar síntesis de voz de alta calidad con modelos grandes (Qwen3-Omni-30B-A3B) en entornos de producción con requisitos de latencia estrictos, sin necesidad de reentrenar el modelo base, y con checkpoints ligeros (99,4 MiB cada uno) compatibles con `torch.load(..., weights_only=True)`. La arquitectura concreta del modelo base es MoE (30B totales, 3B activos), y el contexto del modelo base no se detalla en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente de destilación (DCMD-Bridge) sobre Qwen3-Omni-30B-A3B-Instruct (MoE); decodificación RVQ con grafo CUDA estático |
| Parametros totales | 15,56 M (variante Sym-Skip); 10,31 M (variante Asym-Skip, no incluida en este repo) |
| Parametros activos | No aplica (el puente es un módulo denso; el modelo base tiene 3B activos de 30B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en BF16/PyTorch; el modelo base soporta cuantización estándar no detallada) |
| Idiomas soportados | No disponible (demos en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (tensores puros, cargables con `weights_only=True`) |

## Arquitectura y entrenamiento

DCMD-Bridge implementa el método "Decoupled Dual-Consumer Manifold Distillation" descrito en el paper arXiv:2612.13983. La idea central es destilar dos cabezas de forma independiente (una para el consumidor de waveform y otra para el consumidor de backbone) a partir del modelo Qwen3-Omni congelado, de modo que el puente pueda predecir los niveles de profundidad RVQ omitidos durante la decodificación. El prefijo congelado alimenta ambas cabezas dentro de un único grafo CUDA estático de frame completo, y la calibración se realiza offline a través de los consumidores de waveform y backbone congelados.

Los checkpoints publicados corresponden a la variante `Sym-Skip` con `γ=(1,1)`, `K=4` y `K=2`, `centering=tab`, `causal_k=1` y cuello de botella `d_bottleneck=(256, 512)`. Cada checkpoint ocupa 99,4 MiB y se distribuye como archivo `.pt` con tipos primitivos de Python y tensores puros. La variante `Asym-Skip` (`γ=(0,1)`) reduce los parámetros del puente en un 33,8% (de 15,56M a 10,31M) y se anuncia como lanzamiento incremental posterior, junto con soporte para Sesame CSM-1B (32 codebooks). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el proceso de destilación.

## Capacidades

- Aceleración de la decodificación RVQ en modelos de voz jerárquicos congelados (Qwen3-Omni-30B-A3B-Instruct), reduciendo la profundidad de decodificación de `K=15` a `K=4` o `K=2`.
- Síntesis de voz (text-to-speech) a 24 kHz en modo closed-loop, con decodificación oficial del Talker (`T=0.9`, `top_k=50`, `rep=1.05`).
- Ejecución dentro de un grafo CUDA estático de frame completo, lo que elimina la sobrecarga de lanzamiento de kernels y permite latencias estables en `B=1`.
- Compatibilidad con el runtime `dcmd-bridge` (scripts `generate_speech.py` y `benchmark_cudagraph.py`) y con `vLLM-Omni 0.32.0` en modo MRv2 Stage-1 Talker.
- Capacidades multilingües limitadas a lo observado en demos: inglés y chino.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni visión en la información disponible; estas dependen del modelo base Qwen3-Omni, no del puente.

## Casos de uso

- **Síntesis de voz en tiempo real para asistentes conversacionales**: el puente reduce la latencia de decodificación de audio de 20,086 ms a 10,743 ms (`K=4`) o 9,014 ms (`K=2`) en A800 con `B=1`, lo que permite mantener conversaciones fluidas con presupuestos de latencia por frame más ajustados.
- **Producción de TTS de alta calidad con modelos grandes**: al mantener el modelo base Qwen3-Omni-30B-A3B congelado y añadir solo 99,4 MiB de pesos, se puede desplegar síntesis de voz de calidad cercana al baseline (UTMOS 4,195 frente a 4,269 en `K=4`) sin reentrenar el modelo completo.
- **Integración en pipelines de vLLM-Omni**: el puente es compatible con `vLLM-Omni 0.32.0` en MRv2 Stage-1 Talker, alcanzando aceleraciones de 2,23×–2,78× (`K=4`) y 2,70×–4,13× (`K=2`) en decodificación Talker, lo que facilita su inclusión en infraestructuras de serving existentes.
- **Generación de audio para contenidos multilingües (inglés y chino)**: los demos oficiales muestran síntesis closed-loop en ambos idiomas con el mismo checkpoint, útil para localización de contenidos o doblaje automatizado.
- **Investigación en destilación de modelos jerárquicos**: el repositorio y el paper permiten reproducir experimentos de destilación dual-consumer y comparar variantes `Sym-Skip` frente a `Asym-Skip` en términos de parámetros, latencia y calidad (UTMOS, SIM-O, AVG ERR).
- **Benchmarking de grafos CUDA estáticos**: el script `benchmark_cudagraph.py` permite medir latencias de frame completo en `B=1` con `max_seq=384`, útil para evaluar optimizaciones de inferencia en GPUs NVIDIA A800 o similares.
- **Despliegue en entornos con memoria limitada para el módulo de aceleración**: al ser checkpoints de ~100 MiB, el coste adicional de memoria frente al modelo base es mínimo, lo que facilita su adopción en clústeres con restricciones de VRAM.

## Benchmarks y rendimiento

Los datos provienen de mediciones dedicadas en NVIDIA A800 con BF16, grafo CUDA estático de frame completo (`B=1`, `max_seq=384`, kernels PyTorch HF sin fusionar) y calidad closed-loop bilingüe held-out (`N=210`, decodificación oficial `T=0.9`, `top_k=50`, `rep=1.05`).

| Configuración | Profundidad `K` | Latencia (`B=1`) | Aceleración vs. CG nativo | UTMOS ↑ | SIM-O ↑ | AVG ERR (%) ↓ | Estado en este repo |
|---|---:|---:|---:|---:|---:|---:|---|
| Nativo `K=15` (CG estático) | 15 | 20,086 ms | 1,00× | 4,269 | 1,0000 | 3,33 | Baseline upstream |
| DCMD-Bridge `K=4` (`Sym-Skip`, `γ=(1,1)`) | 4 | 10,743 ms | 1,87× | 4,195 | 0,9785 | 3,80 | Publicado |
| DCMD-Bridge `K=2` (`Sym-Skip`, `γ=(1,1)`) | 2 | 9,014 ms | 2,23× | 3,629 | 0,9726 | 3,47 | Publicado |
| DCMD-Bridge `K=4` (`Asym-Skip`, `γ=(0,1)`) | 4 | ≈10,74 ms† | 1,87×† | 4,197 | 0,9765 | 3,61 | Mejor del paper (lanzamiento incremental) |
| DCMD-Bridge `K=2` (`Asym-Skip`, `γ=(0,1)`) | 2 | ≈9,01 ms† | 2,23×† | 3,726 | 0,9713 | 3,79 | Mejor del paper (lanzamiento incremental) |

† Los benchmarks emparejados de la misma sesión confirman que `Asym-Skip` reduce los parámetros del puente en un 33,8% (15,56M → 10,31M) manteniendo o mejorando ligeramente la latencia del grafo estático. En `vLLM-Omni 0.32.0` con MRv2 Stage-1 Talker en A800, `K=4` alcanza 2,23×–2,78× (2,11×–2,68× en OmniRunner E2E) y `K=2` alcanza 2,70×–4,13×.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita para el puente; los checkpoints ocupan 99,4 MiB cada uno. El modelo base Qwen3-Omni-30B-A3B requiere VRAM no detallada en la información disponible.
- **GPU recomendadas**: NVIDIA A800 (mediciones oficiales en BF16). No se documentan otras GPU en la información disponible.
- **Compatibilidad con GPU de consumo**: no disponible; no se indica si cabe en RTX 4090 u otras GPU consumer.
- **Opciones de despliegue**: runtime `dcmd-bridge` (scripts `generate_speech.py` y `benchmark_cudagraph.py`), `vLLM-Omni 0.32.0` (MRv2 Stage-1 Talker), PyTorch con grafos CUDA estáticos. No se mencionan llama.cpp, Ollama ni TGI.
- **Latencia y throughput estimados**: latencia `B=1` de 10,743 ms (`K=4`) y 9,014 ms (`K=2`) frente a 20,086 ms del baseline nativo en A800 con `max_seq=384`. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DCMD-Bridge `K=4` (Sym-Skip) | 15,56 M (puente) sobre Qwen3-Omni-30B-A3B | No disponible | 1,87× vs. nativo; UTMOS 4,195; SIM-O 0,9785 | Apache 2.0 | Hugging Face (tangdoou/DCMD-Bridge) |
| DCMD-Bridge `K=2` (Sym-Skip) | 15,56 M (puente) sobre Qwen3-Omni-30B-A3B | No disponible | 2,23× vs. nativo; UTMOS 3,629; SIM-O 0,9726 | Apache 2.0 | Hugging Face (tangdoou/DCMD-Bridge) |
| DCMD-Bridge `K=4` (Asym-Skip) | 10,31 M (puente) sobre Qwen3-Omni-30B-A3B | No disponible | 1,87× vs. nativo; UTMOS 4,197; SIM-O 0,9765 | Apache 2.0 | Anunciado como lanzamiento incremental |
| Qwen3-Omni-30B-A3B-Instruct (nativo, `K=15`) | 30B totales / 3B activos | No disponible | Baseline: 20,086 ms; UTMOS 4,269; SIM-O 1,0000 | No disponible en esta ficha | Hugging Face (Qwen/Qwen3-Omni-30B-A3B-Instruct) |
| Sesame CSM-1B (32 codebooks) | No disponible | No disponible | No disponible | No disponible | Soporte anunciado como lanzamiento incremental |

No se dispone de información sobre otros modelos comparables de la misma categoría (puentes de aceleración RVQ) en la documentación proporcionada.

## Limitaciones y advertencias

- **Dependencia del modelo base**: los checkpoints no son autónomos; requieren una copia local de `Qwen/Qwen3-Omni-30B-A3B-Instruct` y el runtime `dcmd-bridge` del repositorio de GitHub.
- **Calidad degradada en `K=2`**: UTMOS cae de 4,269 (nativo) a 3,629 en `K=2`, una reducción notable que puede ser inaceptable en aplicaciones de alta fidelidad. `K=4` mantiene UTMOS en 4,195, más cercano al baseline.
- **SIM-O reducido**: la similitud de hablante baja de 1,0000 a 0,9785 (`K=4`) y 0,9726 (`K=2`), lo que puede afectar a la consistencia de la voz en producciones largas.
- **AVG ERR ligeramente superior**: 3,80% (`K=4`) y 3,47% (`K=2`) frente a 3,33% del nativo, lo que indica un pequeño incremento en la tasa de error.
- **Idiomas no documentados oficialmente**: solo se confirman demos en inglés y chino; no hay lista oficial de idiomas soportados.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base Qwen3-Omni puede tener condiciones propias no detalladas en esta ficha; conviene verificar la licencia del modelo base antes de producción.
- **Hardware específico**: las mediciones oficiales son en NVIDIA A800 con BF16 y grafos CUDA estáticos; el rendimiento en otras GPU no está documentado.
- **Variantes no publicadas**: `Asym-Skip` y el soporte para Sesame CSM-1B están anunciados pero no disponibles en este repositorio.
- **Riesgo de alucinación y sesgos**: no se documentan en la información disponible; al depender del modelo base Qwen3-Omni, hereda sus sesgos y riesgos, que no se detallan aquí.

## Enlaces

- Hugging Face: https://huggingface.co/tangdoou/DCMD-Bridge
- Repositorio de código: https://github.com/tangdoou/DCMD-Bridge
- Paper (arXiv): https://arxiv.org/abs/2612.13983
- Hugging Face Paper: https://huggingface.co/papers/2612.13983
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Demos de audio: https://huggingface.co/tangdoou/DCMD-Bridge/resolve/main/demos/k15_en.wav, k4_en.wav, k2_en.wav, k15_zh.wav, k4_zh.wav, k2_zh.wav (bajo `demos/`)
