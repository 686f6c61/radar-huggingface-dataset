# oneiron-dev/Qwen3.5-2B-DSpark-GGUF

## Resumen

Qwen3.5-2B-DSpark-GGUF es un modelo borrador (draft model) para decodificacion especulativa, convertido y cuantizado a GGUF por el usuario oneiron-dev a partir de `rasyosef/Qwen3.5-2B-DSpark-v2`. No es un modelo generativo autonomo: su funcion es acelerar la inferencia de `Qwen/Qwen3.5-2B` en `llama.cpp` mediante el tipo de especulacion `draft-dspark`, proponiendo bloques de tokens que el modelo objetivo verifica en una sola pasada.

El borrador emplea `block_size=8`, cuatro capas de ventana deslizante de 2048 tokens, un vocabulario de borrador `d2t` nativo de 32.000 tokens, una cabeza Markov de rango 256 y una cabeza de confianza. Los pesos completos declarados en el Hub suman 347.068.929 parametros (~347 M), muy por debajo del modelo objetivo de 2B, lo que permite cargarlo junto al modelo principal con un sobrecoste de VRAM de aproximadamente 1,3 GiB.

Su relevancia actual es practica: en una RTX 4090 con `llama.cpp` upstream y el modelo objetivo `Qwen3.5-2B-Q4_K_M`, la variante `Q4_0_DS2-hq4` alcanza 662,14 tok/s frente a 422,45 tok/s del objetivo sin borrador (1,567x), con una longitud de aceptacion en vivo de 3,00 tokens por paso y cero divergencias greedy de margen amplio. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion de ventana deslizante (4 capas, ventana 2048), cabeza Markov de rango 256, cabeza de confianza y cabeza `d2t` de 32.000 tokens; modelo borrador para decodificacion especulativa |
| Parametros totales | 347.068.929 (~347 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el borrador; ventana deslizante de 2048 tokens por capa; el ejemplo de ejecucion usa `-c 4096` en el servidor |
| Tipos de cuantizacion | BF16 (lossless), Q8_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_M; cabezas `output.weight` de 32.000 filas en Q4_0, Q4_K, Q6_K y Q8_0; `markov_w1.weight` en F16 o Q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el modelo origen `rasyosef/Qwen3.5-2B-DSpark-v2`) |

## Arquitectura y entrenamiento

El borrador es un modelo auxiliar disenado para decodificacion especulativa con `block_size=8`: propone hasta 8 tokens por paso que el modelo objetivo `Qwen/Qwen3.5-2B` verifica en una unica pasada. Incluye cuatro capas con atencion de ventana deslizante de 2048 tokens, un vocabulario de borrador `d2t` de 32.000 tokens (frente a los 248.320 del objetivo), una cabeza Markov de rango 256 y una cabeza de confianza que permite descartar propuestas de baja probabilidad. La verificacion se realiza contra el vocabulario completo del objetivo.

Los pesos proceden de `rasyosef/Qwen3.5-2B-DSpark-v2` en BF16 safetensors, que no dispone de builds GGUF oficiales. oneiron-dev realiza la conversion directa a GGUF sin perdida (BF16) y genera variantes cuantizadas con distintos cuerpos (`Q8_0`, `Q4_K_M`, `Q4_K_S`, `Q4_0`, `Q3_K_M`) y cabezas `output.weight` de 32.000 filas en `Q4_0`, `Q4_K`, `Q6_K` y `Q8_0`, manteniendo `markov_w1.weight` en F16 o en una variante compacta Q8_0. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa sobre `Qwen/Qwen3.5-2B` en `llama.cpp` upstream.
- Verificacion conjunta con el modelo objetivo contra el vocabulario completo de 248.320 tokens.
- Control de confianza por paso mediante cabeza de confianza y parametros `--spec-draft-n-max` y `--spec-draft-p-min`.
- Integracion directa con `llama-server` mediante `-md <draft.gguf>` y `--spec-type draft-dspark`, sin parches de motor ni cambios en el cliente.
- Funcionamiento con muestreo greedy y no greedy (probado con `T=1.0`, `top_p=0.95`, `top_k=20`).
- Soporte de contexto con KV cache cuantizada (`q8_0` en el ejemplo).
- No es un modelo conversacional autonomo: no genera respuestas finales por si mismo, solo acelera al modelo objetivo.
- Capacidades multilingues: solo ingles (`en`).
- No dispone de vision, audio, tool calling ni modo de razonamiento propios; esas capacidades dependen del modelo objetivo `Qwen/Qwen3.5-2B`.

## Casos de uso

- Servicio de inferencia de baja latencia con `llama-server`: cargar el borrador con `-md` y `--spec-type draft-dspark` junto a `Qwen3.5-2B-Q4_K_M.gguf` para pasar de 422,45 a 662,14 tok/s en una RTX 4090, con un sobrecoste de 1.316 MiB de VRAM.
- Despliegue en una unica GPU de consumo: el par objetivo + borrador `Q4_0_DS2-hq4` con KV cache `q8_0` ocupa 3.128 MiB de pico, por lo que cabe en GPUs de 8 GB o superiores con margen.
- Generacion de codigo en produccion: en la categoria `coding` el borrador alcanza 683,85 tok/s (1,620x frente al objetivo sin borrador) con 3,12 tokens aceptados por paso, adecuado para asistentes de autocompletado y pipelines de CI/CD que requieran throughput alto.
- Procesamiento batch de extraccion de datos: la categoria `extraction` registra 773,02 tok/s (1,829x) y 3,58 tokens aceptados por paso, util para tareas de parsing y extraccion estructurada a gran volumen.
- Razonamiento matematico y STEM: `math` alcanza 894,20 tok/s (2,115x) y 4,25 tokens aceptados por paso; `stem` 609,22 tok/s (1,443x), lo que reduce el coste por consulta en cargas de resolucion de problemas.
- Evaluacion comparativa de tecnicas de especulacion: el repositorio incluye un banco de pruebas reproducible sobre 80 prompts de MT-Bench con orden A/B/B/A y dos baselines en frio, util para validar configuraciones de `--spec-draft-n-max` y `--spec-draft-p-min` antes de desplegar.
- Escritura y roleplay con muestreo no greedy: con `T=1.0`, `top_p=0.95`, `top_k=20` se obtienen 585,82 tok/s (1,386x) y 2,64 tokens aceptados por paso, suficiente para generacion creativa interactiva.

## Benchmarks y rendimiento

Medido en la ejecucion `NE-484-qwen35-2b-dspark-v2-eval-r1` sobre `question.jsonl` (80 prompts de MT-Bench en 8 categorias equilibradas, decodificacion greedy, un solo usuario, KV cache `q8_0`, RTX 4090, `llama.cpp` upstream). Ajustes del borrador: `--spec-draft-n-max 5 --spec-draft-p-min 0`.

| Arm | Weighted tok/s | vs Plain | vs Official v1 Q8_0 | Live acc. len | Peak VRAM (MiB) | Large-margin div |
|---|---:|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frio) | 422,45 | baseline | — | — | — | — |
| `ngram-mod` | 417,87 | 0,989x | — | — | — | — |
| Official DSpark v1 Q8_0 (`rasyosef/Qwen3.5-2B-DSpark-GGUF`) | 612,83 | 1,451x | baseline | 2,85 | 3348 | — |
| DSpark v2 Q4_0_DS2 + Q4_0 32K head | 662,14 | 1,567x [1,497; 1,645] | 1,081x | 3,00 | 3128 | 0 |
| DSpark v2 Q4_K_S_DS2 + Q4_0 32K head | 659,44 | 1,561x [1,490; 1,639] | 1,076x | 3,00 | 3130 | 0 |
| DSpark v2 Q4_K_M_DS2 + Q4_0 32K head | 655,42 | 1,552x [1,481; 1,628] | 1,069x | 3,01 | 3136 | 0 |
| DSpark v2 Q3_K_M_DS2 + Q4_0 32K head | 655,53 | 1,552x [1,481; 1,628] | 1,070x | 3,00 | 3110 | 0 |
| DSpark v2 Q4_K_S + Q8_0 markov_w1 + Q4_0 32K head | 658,08 | 1,558x [1,488; 1,635] | 1,074x | 3,00 | 3072 | 0 |
| DSpark v2 Q4_K_S_DS2 + Q4_K 32K head | 660,18 | 1,563x [1,493; 1,638] | 1,077x | 3,02 | 3130 | 0 |
| DSpark v2 Q4_K_S_DS2 (Q6_K 32K head) | 659,83 | 1,562x [1,502; 1,627] | 1,077x | 2,89 | 3144 | 0 |
| DSpark v2 Q4_K_M_DS2 (Q6_K 32K head) | 660,32 | 1,563x [1,502; 1,629] | 1,077x | 2,90 | 3150 | 0 |
| DSpark v2 Q8_0_DS2 (Q8_0 32K head, F16 markov_w1) | 645,00 | 1,527x [1,466; 1,592] | 1,052x | 2,90 | 3262 | 0 |
| DSpark v2 BF16 (lossless) | 606,87 | 1,437x [1,379; 1,499] | 0,990x | 2,90 | 3528 | 0 |

Desglose por categoria para `DSpark v2 Q4_0_DS2 + Q4_0 32K head`:

| Categoria | Weighted tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| coding | 683,85 | 1,620x | 3,12 |
| extraction | 773,02 | 1,829x | 3,58 |
| humanities | 537,25 | 1,272x | 2,38 |
| math | 894,20 | 2,115x | 4,25 |
| reasoning | 706,26 | 1,673x | 3,23 |
| roleplay | 553,56 | 1,310x | 2,46 |
| stem | 609,22 | 1,443x | 2,73 |
| writing | 705,68 | 1,668x | 3,24 |

Muestreo no greedy (`T=1.0`, `top_p=0.95`, `top_k=20`, 16 prompts):

| Configuracion | tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| Plain target | 422,58 | baseline | — |
| Winning DSpark draft | 585,82 | 1,386x | 2,64 |

## Requisitos de hardware

- VRAM del borrador: 1.316 MiB de sobrecoste segun la medicion con `Qwen3.5-2B-Q4_K_M` como objetivo y KV cache `q8_0`.
- VRAM total del par objetivo + borrador: 3.128 MiB de pico con `Q4_0_DS2-hq4`; 1.812 MiB solo con el objetivo sin borrador.
- GPU de referencia: una RTX 4090 (24 GB) con `-ngl 99 -ngld 99`; el par cabe en GPUs consumer de 8 GB o superiores con KV cache cuantizada.
- GPU recomendadas: RTX 4090 como referencia medida; no se publican mediciones en A100, H100 ni otras GPUs.
- Opciones de despliegue: `llama.cpp` upstream con soporte `qwen35` y `--spec-type draft-dspark`; `llama-server` con `-md` para el borrador, `-ngl 99 -ngld 99`, `-fa on` y `--cache-type-k q8_0 --cache-type-v q8_0`. No se mencionan soportes para vLLM, Ollama ni TGI.
- Latencia y throughput: 662,14 tok/s en greedy con el borrador `Q4_0_DS2-hq4` frente a 422,45 tok/s del objetivo sin borrador; 585,82 tok/s con muestreo no greedy frente a 422,58 tok/s.
- Compatibilidad: requiere `llama.cpp` upstream con el tipo de especulacion `draft-dspark`; no necesita parches de motor ni cambios en el cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el banco (tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSpark v2 Q4_0_DS2 + Q4_0 32K head (este) | ~347 M | ventana deslizante 2048 por capa | 662,14 (1,567x vs plain) | apache-2.0 | GGUF en Hugging Face |
| Official DSpark v1 Q8_0 (`rasyosef/Qwen3.5-2B-DSpark-GGUF`) | no disponible | no disponible | 612,83 (1,451x vs plain) | no disponible | GGUF en Hugging Face |
| `ngram-mod` (especulacion n-grama en `llama.cpp`) | sin pesos adicionales | depende del objetivo | 417,87 (0,989x vs plain) | n/a (integrado en llama.cpp) | integrado en llama.cpp |
| Objetivo sin borrador (`Qwen3.5-2B-Q4_K_M`) | 2B (modelo objetivo) | no disponible | 422,45 (baseline) | apache-2.0 (segun modelo base) | GGUF en Hugging Face |

## Limitaciones y advertencias

- Solo funciona como borrador para `Qwen/Qwen3.5-2B`; no es un modelo autonomo ni genera respuestas finales.
- Requiere `llama.cpp` upstream con soporte `qwen35` y `--spec-type draft-dspark`; versiones sin ese soporte no lo cargaran correctamente.
- El rendimiento depende del modelo objetivo y de la cuantizacion elegida: con BF16 lossless el borrador rinde 606,87 tok/s, por debajo de la variante Q4_0_DS2 (662,14 tok/s) y de la v1 oficial Q8_0 en relacion 0,990x.
- Las mediciones se han realizado solo en una RTX 4090 con `llama.cpp` upstream; no hay datos de rendimiento en otras GPUs ni en otros motores.
- Idioma declarado: solo ingles (`en`); el comportamiento con prompts en castellano no esta documentado.
- La ganancia en categorias como `humanities` (1,272x) y `roleplay` (1,310x) es notablemente inferior a la de `math` (2,115x) o `extraction` (1,829x), por lo que el beneficio es desigual segun el tipo de tarea.
- El muestreo no greedy reduce la ganancia a 1,386x con 2,64 tokens aceptados por paso, frente a 1,567x y 3,00 en greedy.
- No se dispone de informacion sobre datos de entrenamiento, posibles sesgos ni evaluaciones de seguridad del borrador.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo origen `rasyosef/Qwen3.5-2B-DSpark-v2` y del modelo base `Qwen/Qwen3.5-2B`.
- Los archivos cuantizados del cuerpo del borrador (`Q4_0_DS2`, `Q4_K_S_DS2`, etc.) pueden introducir pequenas diferencias respecto al BF16; el banco reporta cero divergencias greedy de margen amplio en todas las variantes medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-2B-DSpark-GGUF
- Modelo origen (safetensors BF16): https://huggingface.co/rasyosef/Qwen3.5-2B-DSpark-v2
- Build oficial v1 GGUF: https://huggingface.co/rasyosef/Qwen3.5-2B-DSpark-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF del modelo objetivo (ejemplo de ejecucion): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Repositorio de `llama.cpp` (requerido con soporte `qwen35` y `--spec-type draft-dspark`): https://github.com/ggml-org/llama.cpp
