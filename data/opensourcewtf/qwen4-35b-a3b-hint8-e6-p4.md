# OpensourceWTF/Qwen4-35B-A3B-HINT8-E6-P4

## Resumen

Qwen4-35B-A3B-HINT8-E6-P4 es una cuantización de tipo HINT (Hadamard Integer) del modelo MoE Qwen4-35B-A3B, publicada por el usuario OpensourceWTF. La ficha describe un pack de pesos pensado específicamente para Apple Silicon con Metal 4 (NAX) y el runtime Quicksilver (`qpk` / `qsrv` / `qwen4`), bajo el esquema de nomenclatura `HINT<trunk>-E<experts>-P<ple>`. El tronco (atención, GDN, expertos compartidos y `lm_head`) se cuantiza a 8 bits, los expertos enrutados a 6 bits y la tabla n-gram PLE a 4 bits en un fichero aparte.

El planteamiento técnico de HINT es inusual: en lugar de descomprimir pesos sub-8-bit a `fp16` o `bf16`, decodifica inline a `int8` para aprovechar las operaciones nativas `int8 × int8` de los tensor cores de Metal 4 y reducir a la mitad los bytes de staging en el bucle interno K. Una rotación Hadamard de 256 puntos reparte los canales atípicos entre toda la ventana, permitiendo una única escala `f32` por bloque de 256 pesos.

El modelo base es un Mixture-of-Experts de unos 35.000 millones de parámetros totales con 3.000 millones activos (según el identificador). El pack de pesos ocupa 31,86 GB en disco (`23` ficheros `.safetensors`) y requiere además la tabla n-gram compartida de 12,16 GB, sumando 44,02 GB. La licencia es Apache-2.0 y la relevancia inmediata es que permite servir un MoE de este tamaño en hardware Apple con streaming desde SSD de los expertos enrutados, sin transposición en tiempo de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (campo `architecture: qwen4_moe`; incluye módulos GDN y shared experts según la model card) |
| Parametros totales | 35B nominales según el identificador del nombre; recuento sin verificar |
| Parametros activos | 3B nominales según el identificador del nombre; recuento sin verificar |
| Longitud de contexto | No disponible en la información proporcionada (las evaluaciones se hicieron con ventanas de 8.192 tokens) |
| Tipos de cuantizacion | Trunk `HINT8` (`I8-H256-B256F`, 8,125 bpw) en atención, GDN, shared experts y `lm_head`; expertos enrutados `HINT6` (`L6G16M8-H256-B256F-V2`, 6,625 bpw, packing `b256-plane` 4+2, GPTQ + LDLQ + CD); PLE `HINT4` n-grama en tabla aparte (`76 B/row`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (23 ficheros, 31,86 GB) + tabla n-gram `NGRAM-HINT4` compartida (12,16 GB) |

Otros datos del repositorio: creado el 2026-12-29, actualizado el 2027-01-01, 93 descargas y 1 like en el momento de la consulta. Tamaño del repo: 31,9 GB.

## Arquitectura y entrenamiento

El modelo base es un MoE denominado `qwen4_moe`, con expertos enrutados por capa y expertos compartidos, más módulos GDN citados en la model card junto a la atención. La cuantización no modifica la arquitectura, solo la representación de los pesos. El tronco se codifica con `HINT8` (`I8-H256-B256F`), que actúa como techo de precisión 1:1 en `int8`; los expertos enrutados usan `HINT6` (`L6G16M8-H256-B256F-V2`) con una fórmula de "half-bits" gaussiana con `G16` (16s × 16d) sin tabla de consulta en memoria compartida, packing `b256-plane` 4+2 y optimización por GPTQ, LDLQ y CD. La tabla PLE (Engrams) se deja fuera del pack y se sirve por streaming desde SSD en formato `HINT4` n-grama compartido.

Las innovaciones técnicas declaradas por el autor son cuatro. Primera, HINT trata `int8` con rotación Hadamard de 256 puntos como sustrato universal de cómputo: los anchos sub-8-bit son frontends de compresión de ancho de banda de memoria que decodifican deterministamente a `int8` exacto (el autor afirma paridad 0 ULP entre FMA en `f64` y `f32`). Segunda, la rotación Hadamard convierte bloques con valores atípicos en bloques casi gaussianos, de modo que 256 pesos comparten una sola escala `f32` de bloque con recorte mínimo. Tercera, los niveles gaussianos de half-bit se sintetizan con aritmética IEEE-754 `half` (`fma` + `rint`), evitando tablas LUT en memoria compartida (0 B de SMEM LUT) que provocarían conflictos de bancos. Cuarta, los expertos enrutados mantienen el eje `E` en la dimensión 0 con porciones alineadas a página de 16 KiB / 4 KiB (768 / 64 / 16 KiB para `down_proj`; 1.536 / 128 / 32 KiB para `gate_up_proj`), lo que permite streaming directo desde SSD sin transposición al cargar.

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF, DPO).

## Capacidades

- Generación de texto autoregresiva con un modelo MoE de 35B totales y 3B activos nominales.
- Razonamiento de tipo científico y de opción múltiple: evaluado en GPQA Diamond con 173/198 aciertos (87,37 %) en este pack.
- Codificación y matemáticas: no disponible en la información proporcionada; la model card solo cita métricas de KLD sobre corpus de código (`sel-code`), no de ejecución de código.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Decodificación especulativa: la model card menciona MTP (multi-token prediction) que se mantiene en `HINT8`, lo que sugiere soporte de esa vía, sin más detalle.
- Streaming desde disco de los expertos enrutados y de la tabla PLE, diseñado para el runtime Quicksilver (`qpk` / `qsrv` / `qwen4`) en Apple Silicon.
- Decodificación bit-exacta y verificable bit a bit frente a los kernels de referencia `HINT8`, según el autor.

## Casos de uso

- Servicio local de un MoE de 35B en Mac de gama alta: el pack está pensado para Apple Silicon con Metal 4 (NAX) y Quicksilver, con streaming de expertos desde SSD. Es la situación para la que existe el formato, y la evaluación del autor se hizo sobre Apple M5 Ultra.
- Evaluación comparativa de cuantizaciones: al decodificar todos los anchos HINT a `int8` exacto y ser verificable bit a bit, el pack sirve como referencia reproducible frente a cuantizadores que descomprimen a 16 bits.
- Investigación en métodos de cuantización: la combinación de rotación Hadamard de 256 puntos, cuantización por bloques de 256 pesos y optimización GPTQ + LDLQ + CD con niveles half-bit es un objeto de estudio concreto para quien trabaja en cuantización de MoE.
- Asistencia en preguntas científicas de opción múltiple: los datos del propio autor muestran 173/198 en GPQA Diamond con 7 respuestas cortadas por límite de 65.536 tokens, útil para validar configuraciones de muestreo (`temperature 1.0`, `top_p 0.95`, `top_k 20`) contra una referencia BF16.
- Despliegue con presupuesto de disco contenido: 44,02 GB totales (31,86 GB de pack más 12,16 GB de tabla PLE), lo que permite tener el modelo en disco en un portátil o mini de escritorio sin clúster de GPUs.
- Experimentación con decodificación especulativa: el mantenimiento del módulo MTP en 8 bits permite probar esa vía sobre el mismo pack sin cuantizar por separado.
- Auditar degradación de calidad a distintos anchos: el autor publica comparativas `HINT8-E6-P4`, `E5`, `E4` y `HINT6-E4` con KLD y GPQA, lo que facilita elegir el punto de compromiso calidad/tamaño antes de desplegar.

## Benchmarks y rendimiento

Los datos publicados por el autor se miden sobre Apple M5 Ultra contra el modelo BF16 servido en `oMLX 0.8.5` (perplejidad base 6,7305) y frente a la cuantización `oQ4e` (`mlx-community/Qwen4-35B-A3B-oQ4e-mtp`). La prueba de KLD emplea WikiText-2 test split: 36 ventanas × 8.191 tokens predichos = 294.876 posiciones puntuadas, contexto de 8.192, sin token BOS. GPQA Diamond se evalúa con 198 preguntas de opción múltiple (`OpenAI simple-evals`), una pasada por pack, sin system prompt, con límite de salida de 65.536 tokens.

| Pack | Tamaño (GB, total / split) | KLD medio (± SE) | Mismo top-1 (± SE) | Ratio PPL (± SE) | GPQA Diamond (`k / 198`, %) |
|---|---:|---:|---:|---:|---:|
| `HINT8-E6-P4` (este pack) | 44,02 GB (31,86 + 12,16 PLE) | 0,025637 (± 0,000618) | 93,571 % (± 0,109 %) | 0,999207 (± 0,000562) | 173 / 198 (87,37 %, IC 95 % 82,74–92,01; 7 hit cap) |
| `HINT8-E5-P4` | 39,99 GB (27,83 + 12,16 PLE) | 0,027432 (± 0,000648) | 93,407 % (± 0,115 %) | 0,999860 (± 0,000547) | 170 / 198 (85,86 %, IC 95 % 80,99–90,72; 6 hit cap) |
| `HINT8-E4-P4` | 35,97 GB (23,81 + 12,16 PLE) | 0,035070 (± 0,000776) | 92,597 % (± 0,123 %) | 1,000089 (± 0,000609) | 166 / 198 (83,84 %, IC 95 % 78,70–88,98; 9 hit cap) |

El autor declara además que `HINT8-E6-P4` reduce la KLD un 57,0 % frente a `oQ4e` en `sel-rp`, un 58,7 % en `sel-code` y un 51,1 % en `wikitext-2`, y que la reduce un 27–36 % frente a `HINT8-E4-P4`. La referencia de `oQ4e` incluye su propia tabla n-grama cuantizada (35,22 GB). Los datos de `HINT6-E4-P4` no estaban completos en la información facilitada.

## Requisitos de hardware

- VRAM/VRAM unificada estimada: no disponible en la información proporcionada. El pack suma 44,02 GB en disco (31,86 GB de pesos más 12,16 GB de tabla PLE), pero el diseño hace streaming de expertos y de la tabla PLE desde SSD, por lo que la huella en memoria depende del runtime y no está publicada.
- GPU recomendadas: Apple Silicon con Metal 4 (NAX) es el objetivo declarado; las evaluaciones se hicieron en Apple M5 Ultra. No hay datos para GPUs discretas (A100, H100, RTX 4090) porque el formato está ligado a los kernels de Quicksilver y Metal.
- Encaje en GPU de consumo: no disponible. El pack está orientado a memoria unificada de Apple, no a VRAM de GPU discreta.
- Opciones de despliegue: Quicksilver (`qpk` / `qsrv` / `qwen4`) sobre Apple Silicon con Metal 4. El `oMLX 0.8.5` aparece en la evaluación únicamente como servidor del modelo BF16 de referencia, no como runtime verificado del pack.
- Latencia y throughput: no disponible.
- Otros requisitos deducibles de la model card: más de 44 GB de espacio libre en SSD para el pack y la tabla compartida, y almacenamiento con capacidad de streaming alineado a página (16 KiB / 4 KiB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `HINT8-E6-P4` (este pack) | 35B/3B nominales (sin verificar) | no disponible | KLD 0,025637 en WikiText-2; GPQA 87,37 % | Apache-2.0 | Hugging Face, 93 descargas |
| `HINT8-E5-P4` | 35B/3B nominales | no disponible | KLD 0,027432; GPQA 85,86 % | Apache-2.0 | Hugging Face |
| `HINT8-E4-P4` | 35B/3B nominales | no disponible | KLD 0,035070; GPQA 83,84 % | Apache-2.0 | Hugging Face |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | 35B/3B nominales | no disponible | KLD declarada 51–59 % por encima de este pack | no disponible | Hugging Face |

Todos comparten el mismo modelo base y, por tanto, la misma clase de tamaño. La alternativa relevante fuera del ecosistema HINT sería `oQ4e` en MLX; no hay datos sobre otros cuantizadores GGUF o GPTQ de Qwen4-35B-A3B en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (35B/3B) no está verificado y procede del identificador del modelo; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El formato está atado a kernels concretos (Quicksilver sobre Metal 4 / NAX). Usarlo en vLLM, llama.cpp, Ollama o TGI no está respaldado por la información disponible y probablemente requiera conversión.
- Los datos de calidad (KLD, mismo top-1, PPL, GPQA) los publica el propio autor del pack en una única máquina (Apple M5 Ultra), sin replicación independiente.
- GPQA Diamond se midió con una sola pasada por pack (`n_repeats = 1`) y sin system prompt, con 7 respuestas que alcanzaron el límite de 65.536 tokens; el intervalo de confianza al 95 % es de ±4,6 puntos aproximadamente, por lo que las diferencias de 1–3 puntos entre packs no son concluyentes.
- La tabla PLE es un artefacto compartido externo (`OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4`): si falta o se corrompe, el pack no funciona como está documentado.
- La model card llama `HINT4-E2-P4` al pack de comparación en un punto y lo llama `HINT8-E4-P4` en otro; la nomenclatura de la familia no es interna del todo coherente en el documento original.
- Licencia Apache-2.0 para este pack; conviene verificar la licencia del modelo base y de la tabla PLE por separado antes de uso comercial.
- Riesgo de alucinación, sesgos e idiomas soportados: no disponibles en la información facilitada.
- No hay ningún dato de latencia, throughput, contexto máximo oficial ni comportamiento en producción.

## Enlaces

- Repositorio del pack: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E6-P4
- Tabla PLE compartida: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4
- Pack de comparación `HINT8-E5-P4`: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E5-P4
- Pack de comparación `HINT8-E4-P4`: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E4-P4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de referencia `oQ4e`: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Gráfico KLD de la familia HINT: ./charts/hint_kld_bars_x16x9.png (relativo al repositorio del pack)
- Gráfico precisión vs. bitwidth efectivo: ./charts/hint_kld_pareto_x16x9.png (relativo al repositorio del pack)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
