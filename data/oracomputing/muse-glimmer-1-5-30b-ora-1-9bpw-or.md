# oracomputing/Muse-Glimmer-1.5-30B-Ora-1.9bpw-OR

## Resumen

Muse-Glimmer-1.5-30B-Ora-1.9bpw-OR es una cuantizacion de 1.9 bits por peso (bpw) del modelo multimodal Muse-Glimmer-1.5-30B, publicada por Ora Computing bajo licencia Apache 2.0. Se distribuye en formato EXL3/Trellis compatible con vLLM (mediante el plugin `ora-vllm`) y con ExLlamaV3 y TabbyAPI, y reduce el modelo original en BF16 (55,71 GB) a una entrega de unos 6,61 GB (8,4 veces menor) conservando, segun el autor, el 97,3% de la precision original en diez benchmarks.

El paquete cuantizado solo incluye los pesos de lenguaje (27,9B parametros segun la model card; el campo de parametros del Hub indica 1.913.998.464 pesos completos): no incorpora el codificador de vision, de modo que su funcionamiento efectivo es de generacion de texto con razonamiento y uso de herramientas. El checkpoint principal usa embeddings de tokens `IQ2_XXS` y la carpeta `exllamav3/` usa embeddings EXL3 de 4 bits, mientras las capas decodificadoras y la cabeza de salida son identicas bit a bit en ambos.

Su relevancia es practica: permite ejecutar un modelo de unos 30B en GPU de consumo o en aceleradores de gama media con un presupuesto de VRAM muy reducido, manteniendo una retencion de precision declarada cercana al 97% frente a alternativas cuantizadas comparables (p. ej., Loyal Puli 1.5 a 2,00 bpw con un 65,2% de retencion). El modelo base expone tambien modos de pensamiento mediante reflexion controlable (`reasoning_effort`) y parsers de tool calling y razonamiento en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base multimodal Muse-Glimmer-1.5-30B, aqui solo pesos de lenguaje) |
| Parametros totales | 27,9B en lenguaje (30B en el nombre del modelo); metadatos del Hub: 1.913.998.464 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 / Trellis a 1,9 bits por peso (1.90 bpw); embeddings `IQ2_XXS` (~2 bits) en el checkpoint principal y EXL3 de 4 bits en `exllamav3/` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `trellis`; EXL3 para ExLlamaV3 y `ora-vllm` para vLLM) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del base Muse-Glimmer-1.5-30B, que en su version original es un modelo multimodal de 55,71 GB en BF16. La cuantizacion emplea el formato EXL3/Trellis a 1,9 bits por peso, y el autor declara que mantiene el 97,3% de la precision media del original en diez benchmarks. Los dos checkpoints incluidos comparten capas decodificadoras y cabeza de salida identicas bit a bit; la unica diferencia es el embedding de tokens, porque ExLlamaV3 no puede leer `IQ2_XXS`.

En el apartado de entrenamiento del modelo base no se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplicaron RLHF o DPO; si se menciona soporte de razonamiento (parser `muse_glimmer`), tool calling y un parametro `reasoning_effort` con niveles `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`), lo que indica entrenamiento orientado a cadenas de razonamiento de profundidad controlable. La model card recomienda los parametros de muestreo del modelo base: `temperature = 1.0`, `top_p = 0.95`, `top_k = 64`.

## Capacidades

- Generacion de texto conversacional y continuacion de prompts (pipeline `text-generation`).
- Razonamiento de tipo "thinking" y etiquetas think con profundidad ajustable mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`).
- Uso de herramientas y function calling: `--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer` en vLLM.
- Soporte de agentes y razonamiento multi-paso, con parser de razonamiento dedicado (`--reasoning-parser muse_glimmer`).
- Servidor compatible con la API de OpenAI mediante `ora-vllm` o TabbyAPI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida en este repo (solo pesos de texto), aunque la cuantizacion conserva el `config.json` multimodal y requiere `--language-model-only`.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno servidas a traves de la API compatible con OpenAI de `ora-vllm` o TabbyAPI; la longitud de contexto exacta no esta documentada, aunque el formato EXL3 de 1,9 bpw permite desplegar el modelo en una unica GPU.
- Generacion de codigo con tool calling: pipeline con `--enable-auto-tool-choice` y `tool-call-parser muse_glimmer` para invocar ejecutores de tests, linters o APIs externas en un bucle agente.
- Agentes autonomos con razonamiento profundo: ajustar `reasoning_effort` a `high` o `xhigh` cuando se requiera una planificacion extensa, o bajarlo a `low` para tareas fragmentadas.
- Despliegue en GPU de consumo o gama media: el peso de 6,61 GB (principal) o 6,94 GB (`exllamav3/`) cabe en GPUs de 8-12 GB, con la opcion `--host-embedding` para liberar 347 MB de VRAM fijando `embed_tokens` en RAM del host.
- Prototipado en estaciones de trabajo con RTX 4090: en GPUs SM89 se recomienda `--exl3-prefill-mode fp16_accum` para obtener prefill mas rapido en prompts largos.
- Evaluacion de investigacion sobre compresion extrema: permite reproducir los cinco benchmarks del autor y comparar la retencion de precision frente a otras cuantizaciones (Loyal Puli 1.5, GGUF 2,5 bpw, BF16 original).

## Benchmarks y rendimiento

La model card proporciona una tabla comparativa de retencion de precision frente al modelo original BF16, sin cifras absolutas por benchmark en la informacion disponible.

| Modelo | Tamano (solo LM) | Bits por peso | Retencion de precision |
|---|---:|---:|---:|
| Muse-Glimmer-1.5-30B (original, BF16) | 55,71 GB | 16,00 | 100% |
| Ora 2.5bpw (v2) | 8,88 GB | 2,55 | 99,4% |
| Loyal Puli 1.5 | 6,95 GB | 2,00 | 65,2% |
| Ora 1.9bpw (este repo) | 6,61 GB | 1,90 | 97,3% |

La retencion de precision se define como la media, sobre los diez benchmarks de la model card (no se enumeran individualmente en la informacion disponible), del cociente entre la puntuacion de la cuantizacion y la del original. Los benchmarks se ejecutaron con el checkpoint de la carpeta principal (`IQ2_XXS`).

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 6,61 GB para el checkpoint principal y 6,94 GB para `exllamav3/`, mas overhead de activaciones y KV cache (depende de la longitud de contexto, no disponible); aplicar `--host-embedding` libera 347 MB de VRAM.
- GPU recomendadas por el autor: NVIDIA CUDA con compute capability `SM80`, `SM86`, `SM89`, `SM90`, `SM120` o `SM121` (Ampere, Ada, Hopper o Blackwell de la serie RTX 50); `SM10x` (B200/B300) no se soporta aun en las rutas exact-wire, ni `VLLM_BATCH_INVARIANT=1`.
- GPU de consumo: el peso de 6,61 GB cabe con holgura en RTX 3090 (24 GB), RTX 4070 Ti Super (16 GB), RTX 4080/4090 (16/24 GB) y, ajustando el contexto, en GPUs de 8-12 GB; en SM89 se recomienda `--exl3-prefill-mode fp16_accum`.
- Opciones de despliegue: `ora-vllm serve` con `vllm>=0.36.0,<0.37` y `humming-kernels>=0.1.19,<0.2`; el `vllm serve` estandar reconoce `ora-vllm` por su entry point `vllm.general_plugins`; tambien ExLlamaV3 >= 1.5.4 y TabbyAPI.
- Requisitos del sistema: Linux, Python >= 3.11, compilador C++20 (`g++` o `clang++`) y cabeceras CUDA para compilar el lanzador en el primer arranque; se recomienda `ora-vllm tune ./modelo --quick` una vez por modelo de GPU para autotunear.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Licencia | Retencion / rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Ora 1.9bpw (este repo) | 27,9B LM | 6,61 GB (1,90 bpw) | no disponible | Apache 2.0 | 97,3% del BF16 en diez benchmarks | Hugging Face (este repo) |
| Ora 2.5bpw (v2) | 27,9B LM | 8,88 GB (2,55 bpw) | no disponible | Apache 2.0 | 99,4% del BF16 | Hugging Face (`oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF`) |
| Loyal Puli 1.5 | no disponible | 6,95 GB (2,00 bpw) | no disponible | no disponible | 65,2% del BF16 | Hugging Face (`LoyalAI/Loyal-Puli-1.5-30B`) |
| Muse-Glimmer-1.5-30B (original BF16) | 30B (multimodal) | 55,71 GB | no disponible | no disponible | 100% (referencia) | Hugging Face (`meta-models/Muse-Glimmer-1.5-30B`) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; el modelo es de tipo conversacional y con razonamiento, sin datos de evaluacion de factualidad en esta ficha.
- Este repo contiene solo los pesos de lenguaje: al conservar un `config.json` multimodal es obligatorio pasar `--language-model-only` o el motor intentara cargar un codificador de vision inexistente.
- La carpeta principal usa `IQ2_XXS` para embeddings, incompatible con ExLlamaV3; para ExLlamaV3 y TabbyAPI hay que usar `exllamav3/` (que consume 330 MB mas).
- No se soportan Blackwell B200/B300 (`SM10x`) en las rutas exact-wire ni `VLLM_BATCH_INVARIANT=1`.
- En GPUs SM89 (RTX 4090) el prefill con `fp32_accum` es mas lento; el autor recomienda `fp16_accum` o `auto`.
- La retencion del 97,3% es una media sobre diez benchmarks; el rendimiento por tarea individual no se publica y puede caer mas en tareas sensibles a la cuantizacion (codigo, matematicas).
- Requisito de compilador C++20 y cabeceras CUDA en el primer arranque de `ora-vllm`: complica el despliegue en entornos minimos o contenedores sin toolchain.
- Licencia Apache 2.0 permisiva; se desconoce si los pesos base `meta-models/Muse-Glimmer-1.5-30B` tienen condiciones adicionales, dato no disponible.
- Longitud de contexto, idiomas soportados y benchmarks detallados no disponibles: no hay cifras para validar despliegues de contexto largo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-1.9bpw-OR
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion GGUF 2.5bpw: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- Loyal Puli 1.5: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- `ora-vllm` (repositorio): https://github.com/OraLLMCompress/ora-vllm
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Paper EXL3 referenciado en los tags: https://arxiv.org/abs/2406.11235
- Web de Ora Computing: https://www.oracomputing.com/en
- Blog de Ora Computing: https://www.oracomputing.com/en/blog
- Contacto: https://www.oracomputing.com/en/contact
