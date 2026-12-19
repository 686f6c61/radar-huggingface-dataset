# seudonym/Muse-Glimmer-1.5-30B-INT4-DFlash2-MLX-gs64

## Resumen

Muse-Glimmer-1.5-30B-INT4-DFlash2-MLX-gs64 es un modelo borrador (draft model) de decodificacion especulativa DFlash-2, empaquetado en formato MLX 4-bit con `group_size=64` por el usuario seudonym a partir de los pesos QAT de Meta `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`. No es un modelo autonomo: en tiempo de ejecucion, `DFlash2DraftModel.bind()` comparte `embed_tokens` y `lm_head` con el modelo objetivo `seudonym/Muse-Glimmer-1.5-30B-INT4-MLX-gs64`, de modo que su funcion es proponer tokens candidatos que el modelo grande verifica en paralelo.

La arquitectura es un transformer de 5 capas con aproximadamente 2.8B parametros, hidden size 6656, intermediate size 19968 (SwiGLU), atencion con 32 cabezas Q y 8 KV (`head_dim=128`) y `sliding_window=2048` en todas las capas. Incorpora convoluciones dinamicas por capa (`conv_kernel_size=2`, `conv_group_size=16`) y un selector de candidatos con codebooks de predecesor y sucesor de 202048 entradas y rango 256. El bloque especulativo usa `block_size=16` y extrae estados de las capas objetivo `[1, 13, 25, 37, 49]`.

Su relevancia es practica: en Apple M5 Max con oMLX 0.8.7 reporta aceleraciones de 3.83x a 5.51x sobre la decodificacion sin DFlash en cargas de codigo, extraccion JSON y razonamiento matematico, con paridad greedy del 100% en los casos medidos. El repo ocupa 1.9 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` (transformer de 5 capas con convoluciones dinamicas y selector de candidatos) |
| Parametros totales | ~2.8B (modelo borrador; el modelo objetivo asociado es de 30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible a nivel de modelo; `sliding_window=2048` en las 5 capas, `block_size=16` para el bloque especulativo |
| Tipos de cuantizacion | MLX 4-bit affine con `group_size=64`, escalas y sesgos en `bfloat16`; 45 tensores permanecen en `bfloat16` sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 153 tensores, 1.87 GB (1.74 GiB) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash-2 de 5 capas con hidden size 6656 e intermediate size 19968, activacion SwiGLU y `rms_norm_eps=1e-5`. La atencion usa 32 cabezas de consulta y 8 de clave/valor con `head_dim=128`, ventana deslizante de 2048 y `use_cache: false`. Cada capa incorpora dos convoluciones causales dinamicas (`attention_conv` y `mlp_conv`) con kernel de tamano 2 y grupo de 16, cuyos parametros (`base_kernel` y `kernel_projection.weight`) se conservan en `bfloat16`. El selector de candidatos combina una proyeccion oculta `[256, 6656]` con dos codebooks de 202048 entradas y dimension 256 (`predecessor_codebook` y `successor_codebook`), con `selector_rank=256` y `selector_top_k=16`. La configuracion especulativa fija `block_size=16`, `mask_token_id=201818` y extraccion de estados en las capas `[1, 13, 25, 37, 49]` del modelo objetivo.

La conversion parte de los pesos QAT `fractional_q4 (gs=256)` de Meta: los codigos `uint4` se reinterpretan bit a bit como `uint32` empaquetado y las escalas y sesgos (`offset * scale`, calculados en FP32) se replican 4 veces en subbloques de `gs=64` y se almacenan en `bfloat16`. El autor reporta un redondeo medio relativo de escala de aproximadamente 0.5% (1 ULP de BF16) y un error RMS relativo verificado inferior al 1%. Las 36 proyecciones cuantizadas (fusion `fc`, 5 capas x 7 proyecciones de atencion y MLP) generan 108 tensores; los otros 45 tensores (selector de candidatos, convoluciones dinamicas y normas) se preservan sin cuantizar. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva como borrador especulativo del modelo objetivo `Muse-Glimmer-1.5-30B-INT4-MLX-gs64`.
- Decodificacion especulativa por bloques de 16 tokens con verificacion adaptativa (`dflash_verify_mode: "adaptive"`).
- Paridad greedy exacta con la decodificacion sin DFlash en los casos medidos a temperatura 0.
- Extraccion estructurada de JSON con tasas de aceptacion del 97.6% en la carga medida.
- Razonamiento matematico multi-paso con tasa de aceptacion del 91.2% en la carga medida.
- Soporte de tool calling en formato OpenAI, medido a 90.2 tok/s en modo muestreado.
- Generacion de codigo en streaming a temperatura 1.0.
- Capacidades multilingues: no disponible.
- Vision, audio o modo de pensamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia en Apple Silicon: emparejado con `Muse-Glimmer-1.5-30B-INT4-MLX-gs64` en oMLX 0.8.7 o `mlx-vlm >= 0.8.1`, reduce la latencia de decodificacion entre 3.83x y 5.51x en las cargas medidas, lo que permite servir el modelo de 30B en un Mac con memoria unificada.
- Generacion de codigo en streaming: en tareas de programacion a temperatura 1.0 alcanza 55.8 tok/s con aceptacion del 84.6%, adecuado para asistentes de autocompletado o chat de codigo en local.
- Extraccion estructurada de JSON: con aceptacion del 97.6% y 143 tok/s a temperatura 0, es util en pipelines de extraccion de datos donde la salida debe ser JSON valido y de baja latencia.
- Razonamiento matematico paso a paso: con 107.4 tok/s y aceptacion del 91.2% en problemas multi-paso, sirve para tutoria o resolucion asistida en entornos sin GPU dedicada.
- Integracion con tool calling: el soporte de llamadas a funciones en formato OpenAI a 90.2 tok/s permite construir agentes locales que invocan APIs desde un portatil Apple Silicon.
- Despliegue de bajo consumo en portatiles: el peso de 1.87 GB del drafter se suma al modelo objetivo y cabe en configuraciones de memoria unificada de 64 GB o superiores, habilitando inferencia privada sin conexion.
- Evaluacion de decodificacion especulativa: util como referencia reproducible para medir tasas de aceptacion y speedups en distintas cargas con `mlx-vlm generate --draft-model`.

## Benchmarks y rendimiento

Medidos en Apple M5 Max (GPU de 40 nucleos, 128 GB de memoria unificada) con oMLX 0.8.7, `dflash_verify_mode: "adaptive"` y `dflash_draft_quant_enabled: false`, emparejado con `seudonym/Muse-Glimmer-1.5-30B-INT4-MLX-gs64`:

| Carga | Decode base (DFlash OFF) | Decode DFlash-2 (ON) | Tok / ciclo | Tasa de aceptacion | Speedup | Paridad greedy |
|---|---:|---:|---:|---:|---:|:---:|
| Python coding (`is_valid_bst`, temp=0) | 26.6 tok/s | 146.4 tok/s | 9.55 | 93.4% (169/181) | 5.51x | 100% exacta |
| Extraccion JSON estructurada (temp=0) | 28.4 tok/s | 143.0 tok/s | 9.86 | 97.6% (122/125) | 5.03x | 100% exacta |
| Razonamiento matematico multi-paso (temp=0) | 28.1 tok/s | 107.4 tok/s | 6.68 | 91.2% (208/228) | 3.83x | 100% exacta |
| Coding en streaming (600 tok, temp=1.0) | no disponible | 55.8 tok/s | 4.96 | 84.6% (477/564) | no disponible | muestreada |
| Tool calling OpenAI (temp=1.0) | no disponible | 90.2 tok/s | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: el drafter ocupa 1.87 GB (1.74 GiB) en `model.safetensors`; debe sumarse la huella del modelo objetivo de 30B en INT4, no disponible en la informacion proporcionada.
- GPU recomendadas: Apple M5 Max (40 nucleos GPU, 128 GB de memoria unificada) es la plataforma donde se publican las mediciones; los tags incluyen `apple-silicon` y `apple-m5`.
- Compatibilidad con GPU consumer: disenado para Apple Silicon via MLX; no se indica soporte para GPUs NVIDIA o AMD.
- Opciones de despliegue: oMLX 0.8.7 o superior y `mlx-vlm >= 0.8.1` con `mlx >= 0.32.5`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 146.4 tok/s en Python coding, 143.0 tok/s en extraccion JSON, 107.4 tok/s en matematicas, 55.8 tok/s en streaming a temperatura 1.0 y 90.2 tok/s en tool calling, segun la tabla de benchmarks del autor.
- Configuracion critica: en oMLX 0.8.7 debe fijarse `"dflash_draft_quant_enabled": false` en el modelo objetivo para evitar una doble cuantizacion del drafter; opcionalmente `"is_hidden": true` oculta el drafter de los selectores de chat.

## Comparativa con modelos similares

No se dispone de datos de modelos borradores DFlash-2 comparables en la informacion proporcionada. La unica comparativa disponible es interna, frente a la decodificacion sin DFlash del mismo modelo objetivo:

| Alternativa | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decodificacion sin DFlash (modelo objetivo solo) | 30B (objetivo) | no disponible | 1x (26.6-28.4 tok/s) | apache-2.0 | disponible |
| Muse-Glimmer-1.5-30B-INT4-DFlash2-MLX-gs64 (este drafter) | ~2.8B (borrador) | `sliding_window=2048` | 3.83x-5.51x segun carga | apache-2.0 | disponible |
| Otros drafters DFlash-2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo `seudonym/Muse-Glimmer-1.5-30B-INT4-MLX-gs64` y comparte con el `embed_tokens` y `lm_head`; usarlo aislado no es valido.
- En oMLX 0.8.7, si no se fija `"dflash_draft_quant_enabled": false`, el drafter se cuantiza de nuevo al cargar y puede degradarse.
- Las mediciones de speedup y aceptacion corresponden a un Apple M5 Max de 40 nucleos GPU y 128 GB; no se garantizan en otros chips o configuraciones de memoria.
- La cuantizacion a `group_size=64` introduce un redondeo medio relativo de escala de aproximadamente 0.5% (1 ULP de BF16) respecto a los pesos QAT originales; el autor verifica un error RMS relativo inferior al 1%.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto reciente y sin validacion comunitaria amplia.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible de forma especifica para el drafter; en los casos medidos a temperatura 0 la paridad greedy con la decodificacion sin DFlash es del 100%.
- Limitaciones de idioma y contexto: no disponibles; la ventana deslizante de 2048 por capa puede restringir el alcance del borrador en contextos muy largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo objetivo y de los pesos base de Meta.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos o la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-INT4-DFlash2-MLX-gs64
- Modelo objetivo asociado: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-INT4-MLX-gs64
- Modelo base QAT de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Paper referenciado (arxiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado (arxiv:2609.19969): https://arxiv.org/abs/2609.19969
