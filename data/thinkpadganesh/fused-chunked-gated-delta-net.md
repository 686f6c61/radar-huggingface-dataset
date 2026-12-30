# thinkpadganesh/fused-chunked-gated-delta-net

## Resumen

`fused-chunked-gated-delta-net` es un kernel de alto rendimiento escrito íntegramente en Triton para la capa Gated DeltaNet en su representación chunked WY, orientado a los modelos Qwen3.5 y Qwen4, donde este tipo de capa constituye aproximadamente el 75 % de las capas de mezcla de tokens. Lo desarrolla el usuario de Hugging Face `thinkpadganesh` y se distribuye a través de la librería `kernels` del Hub, no como un modelo de pesos.

El artefacto resuelve un cuello de botella de cómputo: implementa en un único kernel fusionado las tres rutas necesarias para usar Gated DeltaNet en producción, es decir, inferencia, entrenamiento con backward completo y captura mediante `torch.compile` con `fullgraph=True`. Frente a la implementación de referencia `flash-linear-attention` (`fla`) y a PyTorch eager, el autor reporta aceleraciones de hasta 4,55x en entrenamiento y de más de 2.000x frente a eager en prefill por lotes.

Su relevancia radica en que las capas de atención lineal y delta-net son cada vez más habituales en modelos híbridos de contexto largo, y disponer de kernels Triton verificados numéricamente en `float32`, `float16` y `bfloat16` reduce la fricción para integrarlas en entrenamiento e inferencia sin salir del ecosistema PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: kernel Triton fusionado para capas Gated DeltaNet (representación chunked WY) |
| Parametros totales | No disponible (no aplica; no contiene pesos) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No aplica; el kernel se ha evaluado con longitudes de secuencia de 512, 2.048, 8.192 y 32.768 tokens |
| Tipos de cuantizacion | No disponible; el kernel opera en `bfloat16`, `float16` y `float32` |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | No disponible |
| Formato de pesos | No disponible; se distribuye como paquete de la librería `kernels` (código Triton/PyTorch) |

## Arquitectura y entrenamiento

El componente implementa la formulación chunked WY de Gated DeltaNet en un kernel Triton fusionado. En modo inferencia (`Mode.INFERENCE`) utiliza `CHUNK_SIZE=64` con `tl.dot` nativo en `bf16`/`fp16` para aprovechar los Tensor Cores. En modo entrenamiento (`Mode.TRAINING`) implementa un backward Triton en dos etapas con representación WY por chunks y sin `s_hist`, calculando los cinco gradientes `dq`, `dk`, `dv`, `dg` y `dbeta`. En modo compilación (`Mode.TORCH_COMPILE`) se expone como `torch.library.custom_op` compatible con `fullgraph=True`.

La verificación se realizó contra una referencia exacta en PyTorch para `float32`, `float16` y `bfloat16`, cubriendo el forward, los cinco gradientes del backward y la captura con `torch.compile(fullgraph=True)`. El proyecto se construyó y validó con la herramienta `kernel-factory` del mismo autor. No se dispone de información sobre datos de entrenamiento, ya que no se trata de un modelo entrenado sino de un kernel.

## Capacidades

- Inferencia de capas Gated DeltaNet con representación chunked WY en `bf16`/`fp16` usando Tensor Cores.
- Entrenamiento con backward completo: gradientes `dq`, `dk`, `dv`, `dg` y `dbeta`.
- Integración con `torch.compile` mediante `torch.library.custom_op` y `fullgraph=True`.
- Soporte de precisión `float32`, `float16` y `bfloat16`.
- Aceleración de prefill por lotes (evaluado con `B=4, H=8, D=64`).
- Orientado a las capas de mezcla de tokens de Qwen3.5 y Qwen4 (aproximadamente el 75 % de las capas según el autor).
- No incluye generación de texto, visión, audio ni tool calling, al no ser un modelo de lenguaje.

## Casos de uso

- Entrenamiento de modelos híbridos con capas Gated DeltaNet: el backward Triton en dos etapas sustituye la ruta de `fla` y reduce el tiempo de forward+backward a 0,5427 ms frente a 1,3998 ms para `L=2.048, B=1, H=8, D=64`, un 2,58x más rápido.
- Prefill de contexto largo en inferencia: con `L=32.768` el kernel tarda 2,5487 ms frente a 3,0536 ms de `fla`, lo que supone un 1,20x de mejora en secuencias muy largas.
- Prefill por lotes en servidores de inferencia: con `B=4, L=2.048` alcanza 0,3184 ms frente a 0,4106 ms de `fla` (1,29x) y 689,77 ms de PyTorch eager (2.166x), útil para lotes grandes en producción.
- Integración en pipelines con `torch.compile`: al exponerse como `torch.library.custom_op` con `fullgraph=True`, se puede capturar dentro de grafos compilados sin romper la especialización.
- Sustitución directa de implementaciones de referencia: la verificación frente a la referencia exacta en tres precisiones permite adoptarlo como reemplazo del forward y backward de `fla` en proyectos existentes.
- Prototipado de arquitecturas Qwen3.5/Qwen4: al cubrir las capas de mezcla de tokens de estos modelos, sirve para experimentar con variantes híbridas sin reescribir el kernel.

## Benchmarks y rendimiento

Los datos siguientes proceden del autor y se midieron en una NVIDIA L4 con `bfloat16` y vaciado de HBM en frío de 256 MB.

Comparativa frente a `flash-linear-attention` con `B=1, H=8, D=64`:

| Longitud (L) | Modo | Ours | fla | Ratio (fla / ours) |
|---|---|---:|---:|---:|
| 2.048 | Inferencia | 0,1792 ms | 0,1618 ms | 0,90x |
| 2.048 | Entrenamiento (fwd+bwd) | 0,5427 ms | 1,3998 ms | 2,58x más rápido |
| 8.192 | Inferencia | 0,6410 ms | 0,5765 ms | 0,90x |
| 8.192 | Entrenamiento (fwd+bwd) | 2,5344 ms | 2,1658 ms | 0,85x |
| 32.768 | Inferencia | 2,5487 ms | 3,0536 ms | 1,20x más rápido |
| 32.768 | Entrenamiento (fwd+bwd) | 10,7931 ms | 10,7121 ms | 0,99x (empate) |

Prefill por lotes frente a PyTorch eager y `fla` con `B=4, H=8, D=64`:

| Longitud (L) | Modo | Eager PyTorch | fla | Ours | vs. eager | vs. fla |
|---|---|---:|---:|---:|---:|---:|
| 512 | Inferencia | 170,39 ms | 0,1137 ms | 0,1075 ms | 1.585x | 1,06x |
| 512 | Entrenamiento (fwd+bwd) | No disponible | 1,3875 ms | 0,3052 ms | No disponible | 4,55x |
| 2.048 | Inferencia | 689,77 ms | 0,4106 ms | 0,3184 ms | 2.166x | 1,29x |
| 2.048 | Entrenamiento (fwd+bwd) | No disponible | 1,5124 ms | 1,5370 ms | No disponible | 0,98x |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- Los benchmarks del autor se ejecutaron en una NVIDIA L4 en `bfloat16`; no se publican mediciones en otras GPU.
- Al ser un kernel y no un modelo, no hay una cifra de VRAM de pesos; el consumo vendrá determinado por los tensores de activación de la Gated DeltaNet y por el lote y la longitud de secuencia configurados, datos no especificados en la model card.
- El kernel usa `tl.dot` nativo en `bf16`/`fp16`, por lo que se beneficia de Tensor Cores; en GPU sin Tensor Cores el rendimiento sería previsiblemente inferior, aunque no hay mediciones al respecto.
- No hay información sobre tiempos de latencia o throughput más allá de las tablas de benchmarks incluidas.
- Opciones de despliegue: integración como paquete de la librería `kernels` del Hub con PyTorch y Triton, o como `torch.library.custom_op` dentro de código compilado con `torch.compile`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Aspecto | fused-chunked-gated-delta-net | flash-linear-attention (fla) | PyTorch eager |
|---|---|---|---|
| Naturaleza | Kernel Triton fusionado para Gated DeltaNet (chunked WY) | Biblioteca de referencia de capas lineales y delta-net | Implementación de referencia en PyTorch |
| Modos soportados | Inferencia, entrenamiento y `torch.compile` | Inferencia y entrenamiento | Inferencia y entrenamiento |
| Precisión | `bf16`, `fp16`, `fp32` | No disponible en la información | `bf16`, `fp16`, `fp32` |
| Rendimiento (B=4, L=2.048, inf.) | 0,3184 ms | 0,4106 ms | 689,77 ms |
| Rendimiento (B=1, L=2.048, entr.) | 0,5427 ms | 1,3998 ms | No disponible |
| Licencia | No disponible | No disponible en la información | No disponible en la información |
| Disponibilidad | Hub de Hugging Face, librería `kernels` | Repositorio público | Incluido en PyTorch |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene capacidades de razonamiento, visión o multilingüismo.
- La licencia no está indicada en la información disponible, por lo que no se puede confirmar el uso comercial sin consultar el repositorio del autor.
- Herramienta recién publicada: el repositorio muestra 0 descargas y 0 likes, y fue creado el 2026-12-29, por lo que la validación por la comunidad es nula.
- Los benchmarks provienen únicamente del autor y de una sola GPU (NVIDIA L4); no hay mediciones independientes.
- En varias configuraciones el kernel es algo más lento que `fla`: 0,90x en inferencia con `L=2.048` y `L=8.192`, 0,85x en entrenamiento con `L=8.192` y 0,98x en entrenamiento con `B=4, L=2.048`.
- El rendimiento depende de `CHUNK_SIZE=64` y de la disponibilidad de Tensor Cores; no se documentan condiciones de fallback.
- No se especifican requisitos de versiones de Triton, CUDA ni PyTorch, lo que puede afectar a la reproducibilidad.
- El nombre de archivo y el repo del autor no constituyen una garantía de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/thinkpadganesh/fused-chunked-gated-delta-net
- Repositorio del autor (kernel-factory): https://github.com/gan3sh500/kernel-factory
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
