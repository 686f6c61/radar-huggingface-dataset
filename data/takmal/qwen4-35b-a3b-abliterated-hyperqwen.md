# takmal/Qwen4-35B-A3B-abliterated-HyperQwen

## Resumen

`takmal/Qwen4-35B-A3B-abliterated-HyperQwen` es una conversión al formato de checkpoint del track Qwen4 de HyperQwen de un modelo Qwen4-35B-A3B con el comportamiento de rechazo eliminado ("abliterated"). Lo publica el usuario takmal a partir de `orcarouter/Qwen4-35B-A3B-abliterated` (pesos BF16), que a su vez deriva de la release oficial `Qwen/Qwen4-35B-A3B` en la revisión `c93e56b8`.

El modelo es un MoE de 35B parámetros totales con 3B activos por token (según la nomenclatura A3B del identificador) y una ventana de contexto de 262.144 tokens, según la configuración usada en el despliegue de referencia. La conversión aplica cuantización mixta: expertos enrutados en NVFP4, capas densas y LM head en int8 weight-only, embeddings en NVFP4, tabla PLE n-gram en FP8 y capa MTP cuantizada igual que las principales.

Su relevancia es doble: por un lado, permite ejecutar un MoE de 35B en dos GPU de consumo (RTX 3090 de 24 GB) con tensor parallelism; por otro, elimina los rechazos del modelo original, lo que lo hace apto solo para despliegues donde ese comportamiento sea intencionado y con control de acceso propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con capa MTP y tabla PLE n-gram; transformer con proyecciones GDN |
| Parametros totales | 35B (según el identificador del modelo; recuento sin verificar) |
| Parametros activos | 3B (según el identificador A3B; recuento sin verificar) |
| Longitud de contexto | 262.144 tokens (configuración de despliegue de referencia, `MML=262144`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, embeddings), int8 weight-only (capas densas, LM head, proyecciones GDN), FP8 (tabla PLE n-gram) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, ~19 GB, más `ple-ngram.safetensors` de 20,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia Qwen4 con 35B parámetros totales y 3B activos, que incluye una capa MTP (multi-token prediction), proyecciones GDN (gated delta network) y una tabla PLE n-gram almacenada en memoria host. El modelo base oficial fue entrenado por el equipo Qwen; los detalles de datos de entrenamiento, número de tokens y técnicas de alineación (RLHF/DPO) no están disponibles en la información proporcionada.

La modificación "abliterated" del modelo fuente elimina el comportamiento de rechazo mediante una proyección sobre un subespacio de 3 dimensiones del estado oculto. La auditoría de pesos incluida en la model card indica que 1.341 de 1.466 tensores son idénticos bit a bit al modelo oficial; los 125 tensores modificados son todas las escrituras al residual stream (down_proj de expertos enrutados y compartidos, o_proj de atención, out_proj de GDN), el embedding de tokens, una proyección de valores PLE y la capa MTP. Los valores singulares del cambio son 1, 0,987, 0,981 y 0,00027, y el subespacio captura al menos el 99,992% del cambio de cada tensor.

La conversión a HyperQwen cuantiza los expertos enrutados a NVFP4 con escala global `amax / (6 · 448)` compartida entre las proyecciones gate y up de cada experto, y escala de bloque FP8 por cada 16 elementos elegida entre 71 candidatos (0,70–2,10 × la escala amax simple) por error cuadrático mínimo. Sobre los pesos BF16 oficiales, este procedimiento reproduce exactamente las escalas globales de RadixArk con un error relativo de 0,081 frente al 0,085 de RadixArk (redondeo simple: 0,095). La tabla PLE n-gram recibe la escala FP8 por tensor de RadixArk, que también coincide exactamente.

## Capacidades

- Generación de texto en inglés y otros idiomas (lista de idiomas no disponible).
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen4-35B-A3B, sin datos de benchmarks publicados en esta ficha.
- Generación de código: capacidades del modelo base; no hay evaluación específica disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de predicción multi-token (MTP) para decodificación especulativa, activado con `MODE=mtp` en el script de despliegue.
- Capacidades multilingües: no disponibles.
- Visión: no incluida; la torre de visión no forma parte de este checkpoint.
- Comportamiento de rechazo eliminado: responde a solicitudes que el Qwen4 original declina.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar cómo cambia el comportamiento de un MoE de 35B tras eliminar la dirección de rechazo, comparando directamente con el modelo oficial en la misma infraestructura.
- Evaluación de cuantización NVFP4 en MoE: sirve para medir el impacto de la cuantización mixta (NVFP4 en expertos, int8 en densas, FP8 en PLE) sobre la calidad de generación frente a los pesos BF16.
- Despliegue en hardware de consumo: con dos RTX 3090 de 24 GB en tensor parallelism y `MODE=mtp`, el modelo ofrece una caché KV de 1.080.002 tokens (unas cuatro ventanas completas de 262.144), lo que permite servir contextos muy largos sin GPU de centro de datos.
- Procesamiento de documentos largos: la ventana de 262.144 tokens y la caché KV de más de un millón de tokens permiten analizar libros, expedientes o repositorios completos en una sola pasada con prefix caching.
- Generación de texto sin filtros en entornos controlados: aplicaciones internas donde se requiere que el modelo no decline solicitudes legítimas que el modelo original rechazaría, con registro y control de acceso propios.
- Banco de pruebas de inferencia: como referencia para validar el stack HyperQwen (vLLM nightly con el parche de `qwen4/`) y comparar el rendimiento de la capa MTP y del formato NVFP4 frente a otras implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos principales ocupan unos 19 GB (33 shards safetensors); la tabla PLE n-gram de 20,5 GB se mantiene en memoria host, por lo que se recomiendan unos 40 GB de RAM libre en el host.
- GPU recomendadas: el despliegue probado usa dos RTX 3090 (24 GB) con tensor parallelism (`--tensor-parallel-size 2 --enable-prefix-caching`), `MML=262144`, `SEQS=8` y `KVM=8000000000` (8 GB de caché KV por tarjeta).
- Cabe en GPU de consumo: sí, en dos RTX 3090 de 24 GB; según la model card, una sola tarjeta debería funcionar como en el build de syvai, pero no se probó en esta conversión.
- Caché KV reportada por vLLM: 1.080.002 tokens, aproximadamente cuatro contextos completos de 262.144 tokens.
- Opciones de despliegue: exclusivamente el stack HyperQwen (vLLM nightly con la serie de parches en `qwen4/` del repositorio, commit `5db33c8` usado en la conversión), mediante `MODE=mtp MODEL=/ruta bash qwen4/serve.sh`. vLLM estándar, SGLang y transformers no leen estos formatos.
- Sin `w4_gptq.safetensors` (sidecar int4 GDN opcional de HyperQwen): `serve.sh` funciona con las proyecciones GDN en int8, lo que deja menos espacio para caché KV en una sola tarjeta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| takmal/Qwen4-35B-A3B-abliterated-HyperQwen | 35B totales / 3B activos | 262.144 | NVFP4 + int8 + FP8 | Apache 2.0 | Hugging Face, solo stack HyperQwen |
| syvai/Qwen4-35B-A3B-HyperQwen | 35B totales / 3B activos | 262.144 | NVFP4 + int8 + FP8 (desde RadixArk NVFP4) | No disponible | Hugging Face, stack HyperQwen |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | No disponible | NVFP4 | No disponible | Hugging Face |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | No disponible | BF16 | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | BF16 oficial | No disponible | Hugging Face |

La diferencia clave frente a syvai/Qwen4-35B-A3B-HyperQwen es el origen de los pesos: este modelo parte de los pesos BF16 abliterated en lugar de la release NVFP4 de RadixArk, por lo que hereda la eliminación de rechazos. Frente a orcarouter/Qwen4-35B-A3B-abliterated, la ventaja es el tamaño (19 GB de pesos principales frente a BF16) y el soporte de MTP, a cambio de requerir el stack HyperQwen.

## Limitaciones y advertencias

- El comportamiento de rechazo está eliminado: el modelo responderá a solicitudes que el Qwen4 original declina. Debe desplegarse solo donde ese comportamiento sea intencionado, con control de acceso y registro propios.
- Solo carga en el stack HyperQwen (vLLM nightly con los parches de `qwen4/`). vLLM estándar, SGLang y transformers no leen estos formatos, lo que limita la portabilidad.
- La torre de visión no está incluida; el modelo es solo de texto.
- Los archivos Python del repositorio (`tokenization_qwen4.py`, `encoding_qwen4.py`, `processing_qwen4.py`, `qwen4_detector.py`) requieren `--trust-remote-code`; son idénticos a los de la release oficial en la revisión `c93e56b8`, pero la ejecución de código remoto es un riesgo operativo a evaluar.
- La tabla PLE n-gram de 20,5 GB se mantiene en memoria host, lo que exige unos 40 GB de RAM libre y puede ser un cuello de botella en máquinas con poca memoria.
- Sin el sidecar int4 GDN (`w4_gptq.safetensors`), una sola tarjeta tiene menos espacio para caché KV.
- Riesgo de alucinación y sesgos: no hay evaluación publicada específica para esta conversión; los sesgos heredados del modelo base y del proceso de abliteration no están caracterizados.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe más allá de lo que ofrezca el modelo base.
- El recuento de parámetros del identificador (35B totales / 3B activos) no está verificado; no debe inferirse VRAM a partir de él.
- Licencia Apache 2.0 en el repositorio, pero las licencias de los modelos fuente intermedios (orcarouter, RadixArk) no están disponibles en la información proporcionada; conviene verificarlas antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/takmal/Qwen4-35B-A3B-abliterated-HyperQwen
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B (revisión `c93e56b8`)
- Referencia de layout NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Build HyperQwen de referencia: https://huggingface.co/syvai/Qwen4-35B-A3B-HyperQwen
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen (commit `5db33c8`)
