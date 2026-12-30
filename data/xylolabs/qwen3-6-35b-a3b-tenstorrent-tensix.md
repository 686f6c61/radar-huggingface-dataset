# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix

## Resumen

Qwen3.6-35B-A3B-Tenstorrent-Tensix es una exportación cuantizada de Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs, pensada para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el runtime tensix-runner. El modelo base es un transformer multimodal de arquitectura MoE (35B de parámetros totales y unos 3B activos por token) con soporte de texto e imagen (pipeline `image-text-to-text`) y atención híbrida estilo DeltaNet.

La relevancia de esta ficha radica en que no es un checkpoint genérico de Hugging Face para CUDA, sino un paquete específico y empaquetado en tiles que lleva el formato de bloque flotante `bfloat4_b` del ecosistema Tensix a un modelo de 35B. La cuantización de tipo BFP4 (block floating point 4 bit) permite comprimirlo a un repositorio de 23,6 GB y distribuirlo en una topología de hasta cuatro chips Blackhole con tensor parallelism.

El objetivo de Xylolabs es habilitar la inferencia de un MoE multimodal de gran tamaño en hardware no-GPU, con mediciones públicas de throughput y consumo energético sobre Blackhole p300c (TT-QuietBox 2). No hay pesos en `safetensors` estándar listos para Transformers: el directorio `bfp4-packed/` requiere una herramienta de desempaquetado para recuperar `bf16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (DeltaNet + atención) y multimodal texto-imagen |
| Parametros totales | 35B (según nombre y modelo base Qwen3.6-35B-A3B) |
| Parametros activos | ~3B (A3B según nombre del modelo base; no detallado en la model card) |
| Longitud de contexto | No disponible en la model card de esta exportación |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en atención, DeltaNet y expertos enrutados y compartidos; resto en `bf16`, empaquetado en tiles Tensix |
| Idiomas soportados | No disponibles (los benchmarks de KL cubren inglés y coreano; no se declara lista de idiomas) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), no `safetensors` estándar para Transformers; desempaquetable a `bf16` |

## Arquitectura y entrenamiento

La exportación parte de Qwen/Qwen3.6-35B-A3B, un modelo MoE multimodal de 35B de parámetros totales y aproximadamente 3B activos por token. La model card indica que la cuantización aplica `bfloat4_b` sobre atención, DeltaNet, expertos enrutados y compartidos, dejando el resto de capas en `bf16`. El formato es de bloque flotante 4 bit, lo que reduce el tamaño del repositorio a 23,586 GB frente a los ~70 GB de pesos en `bf16`.

La técnica de cuantización se apoya en el pipeline `tensix-bfp-gptq` y en el empaquetado en tiles Tensix. La calidad de la cuantización se mide con KL sobre 8.188 posiciones de texto plano en inglés (WikiText-2) y coreano (Wikipedia), con un valor medio de 0,05013. El modelo base fue entrenado con dos etapas de preentrenamiento y ajuste de instrucciones (instrucción + refuerzo) en Qwen, aunque esta ficha no documenta datos propios de entrenamiento. No se especifica el número de tokens de entrenamiento ni si hubo RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto en múltiples idiomas (al menos inglés y coreano validados en la medición de KL).
- Procesamiento de imágenes y texto conjuntamente: el pipeline es `image-text-to-text`, por lo que admite entrada visual.
- Razonamiento y conocimiento general heredados del modelo Qwen3.6 35B-A3B.
- Generación y análisis de código (capacidad del modelo base Qwen; no verificada en esta exportación).
- Soporte de tool calling y agentes (heredado del modelo base; no documentado específicamente en la model card).
- Ejecución en topologías multi-chip con tensor parallelism (1, 2 y 4 chips Blackhole medidos).
- Decodificación en modo texto plano (`--trace`) y con imagen (`--image`) en Blackhole con `tensix-runner` v0.4.0 o superior.

## Casos de uso

- Inferencia local en escritorio o servidor con aceleradores Tenstorrent: el modelo corre en una TT-QuietBox 2 o en Wormhole/Blackhole mediante `tensix-runner` y `tensix-kernels`, sin GPU NVIDIA.
- Aplicaciones de bajo consumo energético: con 90,53 tok/s en 4 chips a 54,8 W y 0,606 J/tok en 1 chip, encaja en despliegues con restricciones térmicas o de factura eléctrica.
- Procesamiento multimodal de imagen y texto: el pipeline `image-text-to-text` permite tareas de descripción de imágenes, VQA básico o extracción de información a partir de capturas, siempre que el runtime soporte la entrada visual (`--image`).
- Evaluación y benchmarking de cuantización: el modelo sirve como referencia reproducida de BFP4 sobre un MoE de 35B, con métricas públicas de KL y tasas de generación.
- Integración en agentes de código y pipelines de CI: si el modelo base mantiene el soporte de tool calling, podría emplearse en tareas de generación o revisión de código; para ello habría que confirmar el desempaquetado a `bf16` y la compatibilidad con un runtime de inferencia estándar.
- Investigación en formatos `bfloat4_b`: el repositorio y los scripts de empaquetado permiten estudiar el impacto de la cuantización a nivel de bloque frente al `bfloat16` original, especialmente en contextos multilingües (inglés y coreano).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí hay mediciones de rendimiento de inferencia en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, `--kernels`, batch 1, decodificación en texto plano, `ttnn 0.83.0`):

| Folder | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Steady (tok/s) | Power (W) | Energy (J/tok) |
|---|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

La cuantización BFP4 reporta un KL medio de 0,05013 sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano. Las coincidencias eager 32/32 se midieron en 1, 2 y 4 chips. No hay comparativa de calidad frente al modelo base en `bf16` publicada en la model card.

## Requisitos de hardware

- Acelerador: Tenstorrent Blackhole o Wormhole (Tensix NPU); el pipeline `tensix-runner` se ha medido en Blackhole p300c.
- VRAM: no aplica; la memoria reside en la memoria de los chips Tensix. El paquete pesa 23,586 GB y se distribuye entre 1, 2 o 4 chips.
- GPU: no es un checkpoint cuantizado para CUDA; no hay versión GGUF ni procedimiento documentado para RTX 4090, A100 o H100.
- Topologías soportadas: 1 chip, 2 chips (TP2) y 4 chips (TP4) con `tensix-runner` v0.4.0 o superior y `tensix-kernels` `v0.4.0`.
- Software: `ttnn` 0.83.0, `tensix-runner`, `tensix-kernels`, `tensix-bfp-gptq` y oTensix (nombre corto `qwen3.6:35b-a3b`).
- Latencia y throughput: pp512 entre 1.958 y 2.906 tok/s según número de chips; generación entre 80,31 y 116,97 tok/s en régimen estable. El primer arranque compila kernels y tarda más.
- Despliegue alternativo: para Transformers, el usuario debe desempaquetar `bfp4-packed/` a `bf16` con `python -m tensix_bfp.packed unpack`, lo que exige recursos de GPU/CPU según el modelo completo en `bf16` y no está cuantificado en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Tenstorrent-Tensix (este) | 35B totales / ~3B activos | No disponible | Tiles Tensix BFP4 | Tenstorrent Tensix | Apache 2.0 |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B totales / ~3B activos | No disponible en esta ficha | `bf16` estándar | GPU CUDA / CPU | Apache 2.0 |
| Otras cuantizaciones GGUF / AWQ de Qwen MoE | Variable | Heredado del base | GGUF, AWQ, etc. | GPU / CPU | Apache 2.0 |

No hay comparativa de calidad de tarea entre esta exportación y alternativas `int4`/AWQ/GGUF; los únicos datos públicos son el KL y las tasas de generación en Blackhole. No se conocen otros checkpoints para Tensix que permitan una comparación directa.

## Limitaciones y advertencias

- No es un modelo de propósito general para GPU: solo se ejecuta con `tensix-runner` y kernels `tensix-kernels` sobre hardware Tenstorrent; no hay `safetensors` estándar listo para `transformers` ni GGUF.
- La model card no documenta la longitud de contexto del modelo base ni los idiomas soportados; la única evidencia lingüística es la medición de KL en inglés y coreano.
- La cuantización BFP4 introduce error (KL medio 0,05013). La evaluación cubre solo texto plano de dos idiomas; no hay evaluación en visión, código o tareas razonamiento intensivo, por lo que el impacto en esas áreas es desconocido.
- No hay benchmarks de tarea (MMLU, HumanEval, GSM8K) publicados en la información disponible, ni comparación directa con el modelo base en `bf16`.
- La ejecución con imagen (`--image`) es experimental en Blackhole con `tensix-runner` v0.4.0 o superior.
- Los kernels se recompilan en el primer arranque, lo que incrementa la latencia de arranque; los benchmarks usa `--kernels` y requieren ttar de `ttnn 0.83.0` y ciertas versiones de `tensix-kernels` (fuente del 2026-12-17) y `tensix-runner` (2026-12-19) para TP4.
- Licencia Apache 2.0, pero el proyecto es una iniciativa comunitaria independiente y no está afiliada ni patrocinada por Tenstorrent Inc.; los nombres Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent.
- Uso en producción: el marcado de contexto, la seguridad, el protocolo de tool calling y el soporte de agentes no están verificados en esta exportación; conviene validarlos antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels (rama v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Herramienta de desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Tablas completas de benchmarks del repo: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
