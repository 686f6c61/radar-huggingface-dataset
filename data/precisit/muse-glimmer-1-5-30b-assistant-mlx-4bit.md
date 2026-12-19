# precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-assistant-MLX-4bit es un drafter de decodificacion especulativa (DFlash-2) cuantizado a 4 bits en formato MLX, publicado por el usuario precisit y derivado de `meta-models/Muse-Glimmer-1.5-30B-assistant` (2,77B parametros en BF16, 5,16 GiB, licencia Apache 2.0). No es un modelo de chat autonomo: es un modelo auxiliar de 1,59 GiB disenado para emparejarse con un modelo objetivo de la familia Muse-Glimmer-1.5-30B en Apple Silicon.

Su relevancia radica en que acelera la decodificacion entre 1,59x y 2,55x sobre modelos objetivo MLX de distintos niveles de cuantizacion (BF16, 6,35 bpw, 4,67 bpw y 3,61 bpw), con verificacion especulativa matematicamente sin perdida. Al ocupar solo 1,59 GiB, permite que configuraciones como 4,67 bpw + drafter 4-bit quepan en un Mac de 24 GB (20,42 GiB de pico) y 6,35 bpw + drafter 4-bit en un Mac de 32 GB (26,55 GiB de pico).

La arquitectura base se etiqueta como qwen3 en los metadatos, con soporte de mlx-vlm y decodificacion especulativa DFlash-2. El modelo esta orientado a generacion de texto en ingles y multilingue, y su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3 en metadatos), drafter DFlash-2 para decodificacion especulativa |
| Parametros totales | 2,77B (modelo base en BF16); tamano del artefacto cuantizado: 1,59 GiB |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit uniforme (`4@64` MLX affine quantization), normas en BF16 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (1 shard, 1,59 GiB) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion MLX de 4 bits del modelo `meta-models/Muse-Glimmer-1.5-30B-assistant`, que actua como drafter DFlash-2 dentro de un esquema de decodificacion especulativa. En este esquema, el drafter propone varios tokens candidatos que el modelo objetivo de 30B verifica en paralelo, manteniendo la distribucion de salida identica a la del modelo objetivo (verificacion matematicamente sin perdida). La cuantizacion emplea cuantizacion afin MLX uniforme `4@64`, conservando todas las normas en BF16 para preservar estabilidad numerica.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. Los metadatos referencian dos articulos (arXiv:2504.13181 y arXiv:2609.19969) asociados a la tecnica DFlash-2 y a la decodificacion especulativa, pero la model card no detalla el proceso de entrenamiento del drafter. La innovacion tecnica destacable es precisamente el emparejamiento drafter-objetivo con verificacion sin perdida y el diseno de un drafter de 4 bits que iguala en velocidad a la variante de 6 bits (18,96 frente a 19,12 tok/s en el objetivo 4,67 bpw sobre Apple M6) ahorrando 0,67 GiB de memoria unificada.

## Capacidades

- Generacion de texto asistida mediante decodificacion especulativa: no genera respuestas de forma autonoma, sino que propone tokens candidatos que el modelo objetivo verifica.
- Aceleracion de inferencia en Apple Silicon con MLX y mlx-vlm (PR #3022, mlx 0.33.0).
- Verificacion especulativa matematicamente sin perdida: la salida final coincide con la del modelo objetivo.
- Compatibilidad con multiples cuantizaciones del modelo objetivo: BF16, 6,35 bpw, 4,67 bpw, 3,61 bpw y 4-bit uniforme.
- Soporte multilingue heredado del modelo base (ingles y multilingue).
- Integracion como `--draft-model` en el flujo de generacion de mlx-vlm.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento para este artefacto.

## Casos de uso

- Aceleracion de inferencia local en Mac: emparejar el drafter con un objetivo Muse-Glimmer-1.5-30B en MLX para reducir la latencia de decodificacion entre 1,59x y 2,55x, por ejemplo de 10,29 a 26,24 tok/s con el objetivo BF16 en un M5 Max de 128 GB.
- Despliegue en Mac de 24 GB: usar el objetivo 4,67 bpw junto con este drafter 4-bit para mantener un pico de 20,42 GiB y obtener 72,78 tok/s en un M5 Max, o 18,96 tok/s en un M6 de 32 GB.
- Despliegue en Mac de 32 GB: combinar el objetivo 6,35 bpw con el drafter 4-bit (pico de 26,55 GiB) para obtener 50,50 tok/s en un M5 Max y 15,30 tok/s en un M6.
- Servicio de generacion de texto interactivo en estacion de trabajo Apple Silicon: reducir el tiempo por token en aplicaciones de chat o autocompletado donde la latencia perceptible es critica.
- Evaluacion de tecnicas de decodificacion especulativa: usar el artefacto como referencia reproducible para medir speedups de DFlash-2 frente a decodificacion estandar en distintos niveles de cuantizacion.
- Prototipado de pipelines mlx-vlm: integrar el drafter en scripts de generacion con `--draft-model` para validar el flujo antes de pasar a produccion en hardware Apple.
- Optimizacion de memoria en entornos con RAM unificada limitada: elegir el drafter de 4 bits en lugar del de 6 bits cuando el margen de memoria es ajustado, con una diferencia de velocidad inferior a 0,16 tok/s.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones de velocidad de decodificacion (tok/s) con mlx-vlm PR #3022 y mlx 0.33.0:

| Modelo objetivo | Hardware | Standalone 1K (tok/s) | Con drafter 4-bit (tok/s) | Speedup | RAM pico (GiB) |
|---|---|---:|---:|---:|---:|
| BF16 (55,46 GiB) | Apple M5 Max (128 GB) | 10,29 | 26,24 | 2,55x | 62,60 |
| 6,35 bpw (22,00 GiB) | Apple M5 Max (128 GB) | 24,13 | 50,50 | 2,09x | 26,55 |
| 6,35 bpw (22,00 GiB) | Apple M6 (32 GB) | 6,64 | 15,30 | 2,30x | 26,41 |
| 4,67 bpw (16,20 GiB) | Apple M5 Max (128 GB) | 32,50 | 72,78 | 2,24x | 20,42 |
| 4,67 bpw (16,20 GiB) | Apple M6 (32 GB) | 9,85 | 18,96 | 1,92x | 20,18 |
| 3,61 bpw (12,50 GiB) | Apple M5 Max (128 GB) | 38,27 | 61,02 | 1,59x | 16,40 |
| 3,61 bpw (12,50 GiB) | Apple M6 (32 GB) | 11,90 | 20,80 | 1,75x | 16,21 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es coherente con la naturaleza de drafter del artefacto.

## Requisitos de hardware

- VRAM/RAM unificada del drafter: 1,59 GiB para los pesos en 4 bits; el pico total depende del modelo objetivo emparejado (entre 16,21 y 62,60 GiB segun la tabla).
- Hardware medido: Apple M5 Max con 128 GB y Apple M6 con 32 GB de memoria unificada.
- Compatibilidad con Mac de 24 GB: si, con objetivo 4,67 bpw + drafter 4-bit (pico de 20,42 GiB).
- Compatibilidad con Mac de 32 GB: si, con objetivo 6,35 bpw + drafter 4-bit (pico de 26,55 GiB) o 4,67 bpw + drafter 4-bit (20,18 GiB).
- GPU no Apple: no disponible; el artefacto es exclusivo de MLX (Apple Silicon).
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate --draft-model ...`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 15,30 y 72,78 tok/s con el drafter, segun objetivo y hardware (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-MLX-4bit (este) | 2,77B base, 1,59 GiB en 4-bit | no disponible | Speedup 1,59x-2,55x como drafter | Apache 2.0 | Hugging Face (precisit) |
| Muse-Glimmer-1.5-30B-assistant (6-bit, referenciado) | 2,26 GiB | no disponible | 19,12 tok/s en 4,67 bpw sobre M6 frente a 18,96 del 4-bit | Apache 2.0 | Hugging Face (precisit) |
| Muse-Glimmer-1.5-30B-assistant (BF16 upstream) | 2,77B, 5,16 GiB | no disponible | No disponible como drafter independiente | Apache 2.0 | Hugging Face (meta-models) |

No se dispone de informacion sobre otros drafters comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat autonomo: requiere un modelo objetivo Muse-Glimmer-1.5-30B y no puede usarse solo para generar respuestas.
- Exclusivo de Apple Silicon y MLX; no hay soporte documentado para CUDA, vLLM, llama.cpp u otros motores.
- La cuantizacion a 4 bits del drafter puede introducir ligeras diferencias en la tasa de aceptacion de tokens, aunque la verificacion del objetivo garantiza salida sin perdida.
- No hay datos publicados sobre sesgos, riesgo de alucinacion ni evaluaciones de calidad del modelo base en la informacion disponible.
- La longitud de contexto no esta documentada en la model card.
- El soporte multilingue se hereda del modelo base y no se detallan los idiomas concretos cubiertos.
- Requiere versiones especificas de software (mlx-vlm PR #3022, mlx 0.33.0) para reproducir los speedups publicados.
- El recuento de parametros del repositorio no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- En produccion, el rendimiento depende fuertemente del modelo objetivo emparejado y de la memoria unificada disponible.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Objetivo 6,35 bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Objetivo 4,67 bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Objetivo 3,61 bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Articulo arXiv:2504.13181: https://arxiv.org/abs/2504.13181
- Articulo arXiv:2609.19969: https://arxiv.org/abs/2609.19969
