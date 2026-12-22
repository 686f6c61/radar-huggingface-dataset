# seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit es un modelo borrador (draft model) para decodificacion especulativa DFlash-2, empaquetado en formato MLX de 4 bits por el usuario seudonym a partir de los pesos QAT INT4 de Meta (`meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`). No es un modelo autonomo: se enlaza en tiempo de ejecucion al modelo objetivo Muse-Glimmer-1.5-30B y comparte con el sus `embed_tokens` y `lm_head`.

Su arquitectura es `DFlash2DraftModel`, con aproximadamente 2,8 mil millones de parametros y 5 capas, pensada para acelerar la generacion en Apple Silicon mediante decodificacion especulativa con bloques de 16 tokens y verificacion adaptativa. El repositorio ocupa 1,9 GB (1,87 GB en `model.safetensors`, 153 tensores) y esta bajo licencia Apache 2.0.

Su relevancia actual radica en que permite obtener aceleraciones superiores a 5x en decodificacion sobre Apple M5 Max con paridad greedy exacta frente al modelo objetivo, algo critico para desplegar modelos de 30B en hardware de consumo con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (transformer con convoluciones dinamicas, modelo borrador para decodificacion especulativa) |
| Parametros totales | ~2,8 mil millones (segun model card; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante de 2048 en las 5 capas, `use_cache: false`) |
| Tipos de cuantizacion | MLX 4-bit affine, `group_size=64`, escalas y sesgos en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 153 tensores) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash-2 de 5 capas con tamano oculto de 6656 e intermedio de 19968 (SwiGLU, `rms_norm_eps=1e-5`). La atencion usa 32 cabezas Q y 8 cabezas KV con `head_dim=128` y ventana deslizante de 2048 en todas las capas. Incorpora convoluciones dinamicas causales (`conv_kernel_size=2`, `conv_group_size=16`) en atencion y MLP por capa, y un selector de candidatos con `selector_rank=256` y `selector_top_k=16` basado en codebooks de predecesor y sucesor.

La configuracion especulativa DFlash-2 usa `block_size=16`, `mask_token_id=201818` y `target_layer_ids=[1, 13, 25, 37, 49]`, es decir, fusiona estados ocultos de cinco capas del modelo objetivo. Los pesos provienen de un reempaquetado de los pesos QAT `fractional_q4 (gs=256)` de Meta: los codigos `uint4` se reinterpretan como `uint32` empaquetado y las escalas y sesgos se replican 4x en subbloques de `gs=64` en bfloat16, con un error RMS relativo verificado inferior al 1%. Los 45 tensores restantes (selector de candidatos, convoluciones dinamicas y normas) se conservan sin cuantizar en bfloat16.

## Capacidades

- Decodificacion especulativa DFlash-2 como modelo borrador acoplado a un modelo objetivo Muse-Glimmer-1.5-30B.
- Generacion de codigo y extraccion estructurada de JSON verificadas en los benchmarks del autor.
- Comparticion de `embed_tokens` y `lm_head` con el modelo objetivo mediante `DFlash2DraftModel.bind()`.
- Verificacion adaptativa (`dflash_verify_mode: "adaptive"`) y bloques configurables (`dflash_block_size`).
- No es un modelo autonomo: no genera texto por si solo sin el modelo objetivo.
- Capacidades multilingues: no disponible.
- Tool calling y uso como agente: no disponible (depende del modelo objetivo).

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: emparejado con `seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit` en oMLX 0.8.7 o superior, multiplica por mas de 5x la velocidad de decodificacion en tareas de codigo y JSON.
- Generacion de codigo asistida en Mac: con una tasa de aceptacion del 93,4% en tareas Python, reduce el tiempo de espera en asistentes de programacion locales sobre M5 Max.
- Extraccion estructurada de JSON en pipelines de datos: con 97,6% de aceptacion y 9,86 tokens por ciclo, acelera la conversion de texto a esquemas JSON sin perder exactitud greedy.
- Despliegue de un modelo de 30B en memoria unificada de 128 GB: el borrador anade solo 1,87 GB, lo que permite mantener el modelo objetivo en cuantizacion de 4 o 6 bits junto al borrador.
- Servicios de chat multi-turno con baja latencia: la decodificacion especulativa reduce el tiempo por token en respuestas largas, mejorando la experiencia interactiva.
- Integracion en `mlx-vlm.generate`: se invoca con `--draft-model` y deteccion automatica de `--draft-kind dflash`, util para scripts de evaluacion y benchmarking.
- Configuracion de oMLX con `is_hidden: true`: permite ocultar el borrador del selector de modelos de chat manteniendolo como motor especulativo del objetivo.

## Benchmarks y rendimiento

Medidos en Apple M5 Max (40 nucleos GPU, 128 GB de memoria unificada) con oMLX 0.8.7, `dflash_verify_mode: "adaptive"` y `dflash_draft_quant_enabled: false`, emparejado con `seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit`:

| Carga de trabajo | Decodificacion base (DFlash OFF) | Decodificacion DFlash-2 (DFlash ON) | Tok / ciclo | Tasa de aceptacion | Aceleracion | Paridad greedy |
|---|---:|---:|---:|---:|---:|:---:|
| Codigo Python (`is_valid_bst`, `temp=0`) | 26,6 tok/s | 146,4 tok/s | 9,55 | 93,4% (169/181) | 5,51x | 100% exacta |
| Extraccion JSON estructurada (`temp=0`) | 28,4 tok/s | 143,0 tok/s | 9,86 | 97,6% (122/125) | 5,04x | 100% exacta |

El resto de resultados de la tabla original no estaba completo en la informacion disponible.

## Requisitos de hardware

- Huella de pesos: 1,87 GB (1,74 GiB) en `model.safetensors`, segun la model card.
- Hardware objetivo: Apple Silicon, verificado en Apple M5 Max (40 nucleos GPU, 128 GB de memoria unificada).
- Requiere `mlx >= 0.32.5` y `mlx-vlm >= 0.8.1`; en oMLX, version 0.8.7 o superior.
- No esta pensado para GPU NVIDIA ni CUDA: el formato es MLX safetensors.
- VRAM adicional estimada: el borrador suma 1,87 GB a la memoria del modelo objetivo; el total depende de la cuantizacion del objetivo (4 o 6 bits).
- Opciones de despliegue: oMLX 0.8.7+ y `mlx-vlm.generate` con `--draft-model`.
- Throughput medido: 143-146 tok/s con DFlash activado frente a 26-28 tok/s sin el, en M5 Max.
- Configuracion critica: poner `"dflash_draft_quant_enabled": false` en el modelo objetivo para evitar doble cuantizacion del borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Funcion |
|---|---|---|---|---|---|
| seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit | ~2,8B | no disponible (ventana 2048) | MLX safetensors 4-bit | apache-2.0 | Borrador DFlash-2 |
| seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | no disponible | no disponible | MLX safetensors 4-bit | no disponible | Modelo objetivo |
| seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit | no disponible | no disponible | MLX safetensors 6-bit | no disponible | Modelo objetivo |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant | no disponible | no disponible | safetensors QAT INT4 | no disponible | Modelo base del borrador |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo y comparte con el `embed_tokens` y `lm_head`; no puede usarse solo.
- En oMLX 0.8.7, `dflash_draft_quant_enabled` vale `true` por defecto; si no se desactiva, el borrador se cuantiza dos veces y se degrada.
- La ventana deslizante de 2048 con `use_cache: false` limita el contexto util del borrador.
- El recuento de parametros (~2,8B) no esta verificado y no debe usarse para inferir VRAM.
- La cuantizacion a `gs=64` introduce un error medio relativo de escala de ~0,5% (1 ULP de BF16); el error RMS relativo verificado es inferior al 1%.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, GGUF ni llama.cpp.
- Idiomas soportados no disponibles; el comportamiento multilingue depende del modelo objetivo.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base de Meta puede tener condiciones adicionales no detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo objetivo QAD INT4: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Modelo objetivo oQ6e 6-bit: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Coleccion: https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
- Paper referenciado: arxiv:2504.13181
- Paper referenciado: arxiv:2609.19969
