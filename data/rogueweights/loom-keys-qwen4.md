# RogueWeights/loom-keys-qwen4

## Resumen

`RogueWeights/loom-keys-qwen4` es un paquete de adaptadores lineales Compact Scaled FP16 (formato `.loomkey/`) que conectan modelos host pequenos y open-weight con el core modular `RogueWeights/loom-core-qwen4-lite` (Cut L04, sin L01 PLE). Lo desarrolla el usuario RogueWeights y se distribuye bajo licencia Apache 2.0 con la libreria `mlx`, por lo que su ejecucion esta orientada al stack de Apple (MLX).

No es un modelo de lenguaje en sentido estricto: es una coleccion de llaves de adaptacion que permiten acoplar hosts de familias y tokenizadores distintos —Qwen3.5-4B, NVIDIA Dory 2.0 4B, OLMo-2-1B, Gemma-3-1B-PT y SmolLM3-3B-Base— al core Qwen4 Lite, ya sea en modo Round-Trip Co-Processor (con escritura de vuelta y, en el caso de Dory, una matriz estatica `W_U` inversa verificada por SHA-256) o en modo One-Way.

Su relevancia es experimental: cada llave se ajusta en CPU mediante regresion ridge sobre unos 13.000 tokens neutros en ingles, sin fine-tuning de los pesos del host, y la matriz inversa de Dory se resuelve sobre 97.397 tokens compartidos exactos sin prompts. El repositorio ocupa 0,5 GB, no registra descargas ni likes y su publicacion es muy reciente (diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores lineales Compact Scaled FP16 (`.loomkey/`) sobre core modular Qwen4 Lite (Cut L04, sin L01 PLE) |
| Parametros totales | No disponible (adaptadores de 57 a 164 MB; el core referenciado es un modelo de 144M segun el enlace nativo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en FP16 escalado) |
| Idiomas soportados | No disponibles como lista oficial; la calibracion se realiza sobre unos 13.000 tokens neutros en ingles; el host Qwen3.5-4B se etiqueta como multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.loomkey/` (adaptadores), `static_wu_reverse.npz` para la matriz inversa de Dory 2.0; libreria `mlx` |

## Arquitectura y entrenamiento

El paquete no entrena un transformer nuevo: genera llaves de proyeccion lineal que mapean las representaciones de cada modelo host al espacio del core Qwen4 Lite. Cada llave se ajusta exclusivamente en CPU mediante regresion ridge sobre aproximadamente 13.000 tokens neutros de calibracion en ingles, sin palabras del dominio objetivo y sin modificar los pesos del host. Para el caso de Dory 2.0 4B (tokenizador distinto, 131K) se anade una Reverse Plato's Key estatica `W_U` resuelta sobre 97.397 tokens compartidos exactos con cero prompts, verificada por SHA-256, que habilita el modo Round-Trip Co-Processor con escritura de vuelta.

La arquitectura subyacente del core es modular: el repositorio referenciado `Loom-Core-150M-v1` sugiere un core nativo de 144M parametros, y el core Qwen4 Lite corresponde al corte L04 con la capa L01 PLE desactivada. No se documentan datos de pretraining, composicion del dataset, RLHF ni DPO para el core en la informacion disponible.

## Capacidades

- Adaptacion cross-family y cross-tokenizer: conecta hosts con vocabularios de 100K (OLMo-2 BPE), 128K (Llama-3 BPE), 131K (Dory), 248K (Qwen3.5) y 262K (Gemma-3 SentencePiece) al mismo core.
- Modo Round-Trip Co-Processor: escritura de vuelta al host, disponible para `qwen35_4b` (multilingue, STEM y codigo) y `dory2_4b` (factual en ingles, STEM y codigo).
- Modo One-Way: para `olmo2_1b` (chimera multilingue ultraligera), `gemma3_1b` (host en BF16) y `smollm3_3b` (profundidad completa).
- Verificacion de integridad SHA-256 en cada adaptador del paquete.
- Servicio local mediante CLI `loom serve --coprocessor` en un puerto configurable.
- Matriz de compatibilidad consultable con `loom compat`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Prototipado de arquitecturas modulares: acoplar un host de 1B a 4B ya entrenado a un core ligero de 144M para comparar calidad de generacion frente al host original sin reentrenar nada.
- Investigacion en interpretabilidad: los papers asociados ("Reading Circuits from Static Weights" y "The Hidden Operating System Inside Large Language Models") apuntan a extraer circuitos de pesos estaticos, y estas llaves sirven de banco de pruebas reproducible.
- Evaluacion de transferencia entre tokenizadores: comparar el rendimiento del core cuando el host usa BPE de Qwen3.5 frente a BPE Llama-3, SentencePiece de Gemma o el tokenizador de Dory, con la misma calibracion.
- Escritura de vuelta controlada en ingles factual y codigo: usar `dory2_4b` en modo Round-Trip como co-procesador sobre un host NVIDIA de 4B para tareas de QA factual y generacion de codigo.
- Chimera multilingue en hardware Apple: combinar `olmo2_1b` o `gemma3_1b` con el core en MLX para obtener una variante ligera multilingue ejecutable en portatiles con chip Apple Silicon.
- Servicio local de co-procesado: levantar `loom serve --coprocessor --host qwen35_4b --port 8790` como endpoint HTTP para integrar el core en pipelines de evaluacion internos.
- Reproduccion academica: re-ejecutar la resolucion por regresion ridge sobre los 13.000 tokens de calibracion y verificar las diferencias frente a la matriz estatica `W_U` de 97.397 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM orientativa: los adaptadores son pequenos (57 MB para `gemma3_1b`, 101 MB para `olmo2_1b` y `smollm3_3b`, 126 MB para `qwen35_4b`, 164 MB para `dory2_4b`); el consumo real lo domina el host y el core, no las llaves.
- GPU compatibles: la libreria es `mlx`, por lo que el objetivo natural son chips Apple Silicon (M1 a M4). No se documenta soporte para CUDA, A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con MLX; no se acredita ejecucion en GPU NVIDIA de consumo.
- Opciones de despliegue: CLI `rogueweights-loom >= 0.6.0` (`loom pull`, `loom serve --coprocessor`, `loom compat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se identifican paquetes equivalentes de adaptadores cross-family publicados en la informacion proporcionada. La comparacion mas cercana es interna al propio proyecto:

| Paquete | Host | Modo | Tamano | Licencia |
|---|---|---|---|---|
| `qwen35_4b` | Qwen3.5-4B (248K) | Round-Trip | 126 MB | Apache 2.0 |
| `dory2_4b` | NVIDIA Dory 2.0 4B (131K) | Round-Trip + `W_U` estatica | 164 MB | Apache 2.0 |
| `olmo2_1b` | OLMo-2-0425-1B (100K) | One-Way | 101 MB | Apache 2.0 |
| `gemma3_1b` | Gemma-3-1B-PT (262K) | One-Way | 57 MB | Apache 2.0 |
| `smollm3_3b` | SmolLM3-3B-Base (128K) | One-Way | 101 MB | Apache 2.0 |

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia publica de validacion independiente ni de resultados de calidad medidos.
- La calibracion se hace con unos 13.000 tokens neutros en ingles; el comportamiento fuera de ese dominio o en otros idiomas no esta documentado.
- Solo funciona con la libreria `mlx` y con `rogueweights-loom >= 0.6.0`; no hay soporte documentado para otras plataformas de inferencia.
- Dependencia estricta de versiones: la compatibilidad host x core x modo debe consultarse con `loom compat`; no se garantiza con otras revisiones del core.
- El modo One-Way no tiene escritura de vuelta; solo `qwen35_4b` y `dory2_4b` ofrecen Round-Trip.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Licencia Apache 2.0 permisiva para uso comercial, pero los modelos host (Qwen3.5, Dory, OLMo-2, Gemma-3, SmolLM3) tienen sus propias licencias que deben verificarse por separado.
- No se proporcionan resultados de benchmarks, contexto maximo ni latencias.

## Enlaces

- [Hugging Face: RogueWeights/loom-keys-qwen4](https://huggingface.co/RogueWeights/loom-keys-qwen4)
- [Core: RogueWeights/loom-core-qwen4-lite](https://huggingface.co/RogueWeights/loom-core-qwen4-lite)
- [Cartuchos: RogueWeights/loom-cartridges-qwen4-q4](https://huggingface.co/RogueWeights/loom-cartridges-qwen4-q4)
- [Core nativo: RogueWeights/Loom-Core-150M-v1](https://huggingface.co/RogueWeights/Loom-Core-150M-v1)
- [Codigo y CLI: github.com/rogueweights/loom](https://github.com/rogueweights/loom)
- [Matriz de compatibilidad](https://github.com/rogueweights/loom/blob/main/COMPATIBILITY.md)
- [Paper: Reading Circuits from Static Weights](https://doi.org/10.5281/zenodo.25643571)
- [Paper: The Hidden Operating System Inside Large Language Models](https://doi.org/10.5281/zenodo.25676413)
