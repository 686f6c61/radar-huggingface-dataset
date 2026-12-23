# Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8

## Resumen

Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8 es una cuantización en bloque de punto flotante (block floating point) del modelo Qwen/Qwen2.5-14B-Instruct-1M, publicada por Xylolabs y empaquetada específicamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es un transformer denso de 14 000 millones de parámetros con una ventana de contexto de un millón de tokens, orientado a generación de texto e instrucciones en inglés.

La relevancia de esta ficha no está en el modelo base, sino en el formato de pesos: en lugar de safetensors convencionales o GGUF, distribuye los tensores en "tiles" con cuantización bfloat8_b (y, en la variante bfp4, bfloat4_b en las proyecciones gate/up del MLP) pensados para ejecutarse directamente sobre NPUs de Tenstorrent mediante el runtime tensix-runner. El repositorio ocupa 27,8 GB e incluye dos carpetas de pesos empaquetados: `bfp8-packed/` (17,161 GB) y `bfp4-packed/` (13,764 GB).

El proyecto se declara independiente y no afiliado a Tenstorrent Inc. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), pesos empaquetados en tiles para Tensix |
| Parámetros totales | 14B (modelo base Qwen2.5-14B-Instruct-1M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1 000 000 tokens (según el modelo base) |
| Tipos de cuantización | bfloat8_b (atención y MLP) + bf16 en el resto; variante bfp4 con bfloat4_b en MLP gate/up y bfloat8_b en atención y MLP down |
| Idiomas soportados | Inglés (etiqueta `en` del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp8-packed/`, `bfp4-packed/`), no safetensors estándar pese a la etiqueta del repo |
| Tamaño del repo | 27,8 GB |
| Hardware objetivo | Tenstorrent Wormhole y Blackhole (NPU Tensix) |
| Runtime requerido | tensix-runner v0.2.0 o superior (Dual-Chunk Attention) |

## Arquitectura y entrenamiento

El modelo base, Qwen2.5-14B-Instruct-1M, es un transformer decoder-only denso de 14B parámetros entrenado por Alibaba Qwen con ajuste de instrucciones y una extensión de contexto hasta 1M tokens. Esta publicación no reentrena el modelo: aplica una cuantización post-entrenamiento en bloque de punto flotante (block floating point, BFP) y reorganiza los pesos en tiles compatibles con el formato de datos de los núcleos Tensix.

La cuantización BFP agrupa valores en bloques que comparten un exponente, lo que permite usar formatos de 8 y 4 bits (bfloat8_b, bfloat4_b) con menor pérdida que una cuantización escalar ingenua. La model card reporta la divergencia KL media frente a BF16 sobre 16 184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,00197 para la variante BFP8 y 0,07850 para la variante BFP4. El empaquetado incluye soporte de Dual-Chunk Attention en tensix-runner, necesario para manejar el contexto extendido del modelo base.

No se proporcionan en la información disponible datos sobre el dataset de entrenamiento del modelo base, ni sobre si hubo RLHF o DPO en su ajuste.

## Capacidades

- Generación de texto e instrucciones en inglés, heredadas del modelo base Qwen2.5-14B-Instruct-1M.
- Razonamiento de contexto largo: el modelo base soporta hasta 1M tokens, lo que habilita tareas sobre documentos extensos.
- Generación de código y matemáticas (capacidades estándar de la familia Qwen2.5-Instruct; no se detallan métricas en esta ficha).
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner, con decodificación trazada (flag `--trace`).
- Modo de decodificación greedy verificada: la model card reporta coincidencia exacta 32/32 entre ejecución eager y trazada.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito para esta publicación concreta.

## Casos de uso

- Inferencia de contexto largo en hardware Tenstorrent: el modelo base admite 1M tokens, por lo que puede usarse para resumir o responder preguntas sobre documentos muy extensos ejecutándose en Wormhole o Blackhole en lugar de GPU.
- Despliegue en entornos con NPUs Tenstorrent: equipos que ya dispongan de QuietBox o tarjetas Blackhole p300c pueden servir un modelo de 14B con el runtime tensix-runner sin depender de CUDA.
- Evaluación de cuantización BFP: investigadores pueden comparar las variantes `bfp8-packed/` y `bfp4-packed/` (KL 0,00197 frente a 0,07850) para medir el impacto de bfloat8_b y bfloat4_b en tareas downstream.
- Prototipado de bajo consumo energético: la model card reporta 78,1 W de consumo de placa y 2,749 J/token en decodificación con un chip Blackhole p300c, lo que lo hace adecuado para escenarios donde la eficiencia energética es crítica.
- Generación de texto en inglés con instrucciones: tareas de redacción, extracción de información y respuesta a preguntas en inglés aprovechando el ajuste instruct del modelo base.
- Benchmarking de kernels Tensix: el par eager/traced con coincidencia greedy 32/32 permite usar el modelo como referencia para validar cambios en tensix-kernels o tensix-runner.
- Servicio de chat multi-turno en inglés sobre documentos largos, siempre que el entorno de despliegue sea una NPU Tenstorrent compatible.

## Benchmarks y rendimiento

La model card proporciona mediciones de velocidad en un chip Tenstorrent Blackhole p300c (QuietBox 2, tensix-runner y tensix-kernels del 21-12-2026, decodificación trazada de usuario único, mediana de 3 ejecuciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia de placa | Energía |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2 164,56 | 27,75 | 25,73 | 28,39 | 78,1 W | 2,749 J/tok |
| `bfp4-packed/` | 2 | 1 722,49 | 36,61 | 33,21 | - | - | - |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica de calidad reportada es la divergencia KL frente a BF16 (0,00197 en BFP8 y 0,07850 en BFP4).

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (por ejemplo, un chip Blackhole p300c en QuietBox 2). No está pensado para GPU NVIDIA ni para CPU.
- VRAM: no aplica; el modelo se ejecuta sobre memoria de la NPU Tensix. El tamaño empaquetado es de 17,161 GB (BFP8) y 13,764 GB (BFP4).
- No cabe en GPU de consumo en su formato actual, ya que los pesos están empaquetados en tiles Tensix y requieren tensix-runner.
- Despliegue: tensix-runner v0.2.0 o superior (con Dual-Chunk Attention) y kernels tensix-kernels. La descarga se hace con `hf download` seleccionando la carpeta `bfp4-packed/*` o `bfp8-packed/*`.
- Throughput medido en un Blackhole p300c: 2 164,56 tok/s en prefill (pp512) y 27,75 tok/s en decodificación (tg128 d0) con un chip; 36,61 tok/s con dos chips.
- No se dispone de datos de latencia ni throughput para Wormhole en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-14B-Instruct-1M Tensix BFP8 (este) | 14B | 1M | Tiles Tensix BFP8/BFP4, NPU Tenstorrent | Apache 2.0 | Hugging Face, 42 descargas |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14B | 1M | Safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face, ampliamente usado |
| Xylolabs Qwen2.5-14B-Instruct-1M Tensix BFP4 | 14B | 1M | Tiles Tensix BFP4 (13,764 GB) | Apache 2.0 | Incluido en el mismo repo |

La comparación con otras cuantizaciones GGUF o AWQ del mismo modelo base no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio está etiquetado como `safetensors`, pero los pesos reales son tiles Tensix empaquetados; no se pueden cargar con transformers estándar ni con llama.cpp, vLLM u Ollama.
- El modelo solo está etiquetado para inglés (`en`), aunque la evaluación KL incluye texto en coreano; no hay garantía de calidad multilingüe.
- La variante BFP4 tiene una divergencia KL media de 0,07850 frente a BF16, notablemente mayor que la BFP8 (0,00197); puede degradar la calidad en tareas sensibles.
- No se han publicado benchmarks de calidad downstream (MMLU, HumanEval, GSM8K) para esta cuantización.
- El proyecto es independiente y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Requiere tensix-runner v0.2.0 o superior; versiones anteriores no soportan Dual-Chunk Attention necesario para el contexto extendido.
- Riesgo de alucinación heredado del modelo base Qwen2.5-14B-Instruct-1M; no se documentan mitigaciones adicionales en esta publicación.
- El repositorio tiene solo 42 descargas y 0 likes, lo que indica un proyecto muy reciente y poco validado por la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` por los cambios respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: ./BENCHMARKS.md (incluido en el repositorio de Hugging Face)
