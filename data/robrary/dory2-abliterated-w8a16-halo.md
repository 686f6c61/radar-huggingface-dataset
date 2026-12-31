# robrary/dory2-abliterated-w8a16-halo

## Resumen

Dory2-abliterated-w8a16-halo es una conversión de cuantización mixta W8A16 (INT8 simétrico por fila en las matrices lineales, con embeddings BF16 mapeados en memoria del host) del checkpoint abliterado de 4.000 millones de parámetros NVIDIA-Nemotron-Labs Dory2.0-4B-BF16, publicada por el usuario robrary en Hugging Face. No es un entrenamiento nuevo: es un build de formato orientado al runtime Rust `braid-halo` para acelerar la inferencia en las APU AMD Ryzen AI MAX+ 395 (Strix Halo, arquitectura gfx1151) mediante ROCm.

El modelo base pertenece a la familia Nemotron de NVIDIA y sigue el diseño Dory 2.0, con 10 tablas de condicionamiento de bucle `(L, k)` precalculadas en este paquete y un vocabulario de embeddings de 768 MiB en BF16. El paquete pesa 4,5 GB en el repositorio (3,382 GiB en `dory2_hp.safetensors` más 768 MiB de embeddings) y se distribuye bajo licencia OpenMDW 1.1.

Su relevancia es acotada y de nicho: sirve como artefacto de archivo y preparación para ejecutar un modelo abliterado de 4B en hardware integrado sin GPU discreta, pero la propia model card advierte de que este build todavía no ha sido validado en GPU ni medido con la puerta de calidad `eval_dory2.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del linaje Nemotron / Dory 2.0 con tablas de condicionamiento de bucle (L, k), no descrita en detalle en la informacion disponible |
| Parametros totales | 4B (4.000 millones, segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (INT8 simetrico por fila en 309 matrices lineales), embeddings BF16, norms y escalas en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (etiquetada como `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (`dory2_hp.safetensors`, 922 tensores) mas `dory2.embed.bf16` en memoria mapeada |

## Arquitectura y entrenamiento

No hay informacion detallada en el repositorio sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni el proceso de alineación (RLHF, DPO u otros) del modelo base de NVIDIA. Lo que sí documenta la model card es la estructura del checkpoint: 922 tensores en total, de los cuales 309 son matrices lineales cuantizadas a W8A16 (INT8 simétrico por fila), mientras que el resto corresponde a normas, escalas y tablas en BF16 o F32. Se conservan 10 tablas `(L, k)` de condicionamiento de bucle precalculadas, lo que sugiere una arquitectura con mecanismos iterativos o recurrentes por capa, aunque su función exacta no se detalla.

La particularidad técnica de esta variante es la abliteración heredada del checkpoint `javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated`: se editaron únicamente 52 matrices escritoras del residual stream (`out_proj`, `o_proj`, `down_proj`), y los 722 tensores restantes son copias bit a bit del checkpoint BF16 original de NVIDIA. La conversión a W8A16 se hizo fuera de línea en macOS con el script `tools/convert_dory2.py` en modo `hp`, perfil definido en `config.json` como `braid_profile: hp`.

## Capacidades

- Generación de texto en modo autoregresivo (`pipeline_tag: text-generation`).
- Razonamiento en dos modos según la model card: modo directo y modo thinking (etiquetas think), aunque el propio autor advierte de que la abliteración es más débil en modo thinking.
- Modelo abliterado: las negativas de seguridad han sido eliminadas mediante la edición de los 52 tensores citados, tanto en modo directo (efecto fuerte) como en modo thinking (efecto más débil).
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o multimodalidad: no disponibles.
- Ejecución optimizada mediante ROCm en GPUs integradas AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo) a través del runtime `braid-halo`.

## Casos de uso

- Inferencia local en portátiles o mini-PCs con Ryzen AI MAX+ 395: el formato W8A16 reduce el peso a ~3,4 GiB más 768 MiB de embeddings, lo que permite cargar el modelo en el GTT de la APU (5,19 GiB reportados en el build con pesos originales) sin GPU discreta.
- Despliegue con el runtime `braid-halo`: los ficheros se copian manualmente a `models/dory2-hp/` y el servidor los detecta por nombre (`dory2_hp.safetensors` más `dory2.embed.bf16` y `tokenizer.json`), por lo que es utilizable como backend de generación de texto en Rust.
- Experimentación con modelos sin filtros de rechazo (abliterados) en entornos controlados: útil para investigar el comportamiento de los refusal mechanisms eliminados, siempre detrás de autenticación y con filtros de salida propios.
- Archivo y reproducibilidad de conversiones: el repositorio documenta el comando exacto `python3 tools/convert_dory2.py --src ... --dst ... --mode hp`, de modo que sirve como referencia para reproducir el empaquetado W8A16 de un checkpoint Dory 2.0.
- Benchmarking de cuantización: al ser un build de preparación sin medir, puede emplearse para comparar calidad y velocidad frente al BF16 de NVIDIA una vez disponible el binario `test_dory2` en un host gfx1151.
- Prototipado de generación de texto en local con un modelo de 4B cuantizado a INT8, con la latencia estimada de referencia de 50,3, 35,6 y 22,3 tok/s a L=1, 2 y 4 respectivamente (cifras heredadas del build con pesos originales, no medidas para esta variante).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ningún otro resultado de calidad, y el autor indica explícitamente que no se ha ejecutado la puerta `eval_dory2.py` sobre los pesos abliterados.

Los únicos datos de rendimiento mencionados son estimaciones heredadas del build `robrary/dory2-4b-w8a16-halo` (pesos originales), no medidas para esta variante:

| Metrica | Valor estimado (no medido en esta variante) |
|---|---|
| Decode throughput | 50,3 / 35,6 / 22,3 tok/s a L=1 / 2 / 4 |
| Carga en frío | 743 ms |
| Memoria GTT | 5,19 GiB |
| Puerta de calidad eval_dory2.py | No ejecutada |

## Requisitos de hardware

- VRAM/GTT estimada: los pesos ocupan 3,382 GiB (`dory2_hp.safetensors`) más 768 MiB de embeddings BF16, con un total de 4,5 GB en el repositorio y ~5,19 GiB de GTT reportados en el build de referencia.
- Hardware objetivo: GPUs integradas AMD Ryzen AI MAX+ 395 (Strix Halo), arquitectura gfx1151, mediante ROCm y el runtime `braid-halo`.
- GPU dedicadas recomendadas (NVIDIA A100, H100, RTX 4090, etc.): no disponibles para esta variante; el formato está orientado al backend ROCm de `braid-halo`.
- Cabe en GPU de consumo: sí, en el perfil de memoria integrada compartida (GTT) de Strix Halo; no hay datos de compatibilidad con otras GPUs de consumo.
- Opciones de despliegue: `braid-halo` (servidor Rust) es el único backend documentado; al cargar desde el directorio local `models/dory2-hp/` acepta `dory2_nvfp4_q6.safetensors`, `dory2_ms.safetensors`, `dory2_q6.safetensors`, `dory2_hp.safetensors` o `dory2_bf16.safetensors` junto a `dory2.embed.bf16` y `tokenizer.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: estimación heredada de 50,3 / 35,6 / 22,3 tok/s a L=1/2/4 y 743 ms de carga en frío; hay que volver a medir antes de citarlas.
- Requisito de validación: para ejecutar la puerta de calidad sería necesario el binario `test_dory2` en un host gfx1151.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robrary/dory2-abliterated-w8a16-halo (este) | 4B | no disponible | W8A16 + embeddings BF16 | OpenMDW 1.1 | Hugging Face, repo de archivo sin integración en catálogo |
| robrary/dory2-4b-w8a16-halo | 4B | no disponible | W8A16 + embeddings BF16 | OpenMDW 1.1 | Referenciado en `src/catalog.rs` de braid-halo; único con métricas de tok/s (no validadas para abliterado) |
| javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated | 4B | no disponible | BF16 | no disponible en la informacion | Hugging Face; checkpoint fuente de la abliteración |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | no disponible | BF16 | no disponible en la informacion (origen de la licencia OpenMDW 1.1) | Hugging Face; checkpoint oficial de NVIDIA |

## Limitaciones y advertencias

- No validado: build de archivo y preparación, convertido fuera de línea en macOS, sin puerta de calidad `eval_dory2.py` ni medición de tok/s sobre los pesos abliterados. Las cifras de rendimiento no deben citarse como medidas.
- Sin integración automática: `src/catalog.rs` de braid-halo fija `robrary/dory2-4b-w8a16-halo` para el perfil `hp` de `dory2`, así que este repositorio no se descarga hasta que se cambie el catálogo; hay que copiar los ficheros manualmente a `models/dory2-hp/`.
- Abliteración: las negativas de seguridad están eliminadas (efecto fuerte en modo directo, más débil en modo thinking). El autor recomienda mantenerlo tras autenticación y aplicar filtros de salida propios antes de exponerlo.
- Riesgo de alucinación: no disponible, no hay evaluación de calidad publicada para esta variante.
- Sesgos conocidos: no disponibles.
- Idiomas y contexto: el repositorio no declara idiomas soportados ni longitud de contexto.
- Licencia: OpenMDW 1.1, etiquetada como `other`; derivada del checkpoint de NVIDIA, por lo que conviene revisar los términos de uso comercial del modelo base antes de producción.
- Naturaleza del artefacto: 722 de los 922 tensores son copias bit a bit de NVIDIA y 52 fueron editados por la abliteración; cualquier análisis de seguridad debe partir de ese hecho.

## Enlaces

- Hugging Face: https://huggingface.co/robrary/dory2-abliterated-w8a16-halo
- Repositorio del runtime braid-halo: https://github.com/robertefreeman/braid-halo
- Checkpoint base abliterado: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated
- Checkpoint original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build de referencia con pesos originales: https://huggingface.co/robrary/dory2-4b-w8a16-halo
