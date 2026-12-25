# vcruz305/Hy4.1-Flash-Defused-SAGE-REXL3-5.36bpw

## Resumen

Hy4.1-Flash-Defused-SAGE-REXL3-5.36bpw es una cuantización en formato EXL3 de un modelo derivado de `tencent/Hy4.1-flash` (variante "defused"), preparada por el usuario vcruz305 con el cuantizador nativo REXL3 y el método propietario SAGE de precisión mixta. El resultado es un modelo MoE empaquetado en 13 shards safetensors que suman 101,42 GiB (~108,90 GB) a 5,36 bpw efectivos, además de un sidecar de parámetros "Engram" de 60,24 GiB (64,68 GB) en F8_E4M3 que se mapea desde NVMe sin consumir VRAM.

La innovación principal no es la arquitectura del modelo base, sino la estrategia de cuantización y de descarga de memoria: se preservan en BF16/F16/F32 los componentes sensibles (routers, proyecciones de atención `q_a_proj`/`kv_a_proj_with_mqa`/`kv_b_proj`, cuellos de botella densos, hyper-connections, corrección de logits de DFly2.1 y las normas) mientras que el resto del tronco MoE se cuantiza a 5,36 bpw en EXL3. Incluye además un draft head especulativo DFly2.1 de 5 capas.

Es relevante para desarrolladores e investigadores que quieran ejecutar localmente un modelo MoE de aproximadamente 54.400 millones de pesos con decodificación especulativa integrada y requisitos de VRAM reducidos respecto a la versión BF16 del modelo base. La publicación está orientada a exllamav3, con licencia Tencent Hy License derivada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base `hy_v4_flash`), con hasta 42 capas de tronco, `lm_head`, head especulativo DFly2.1 de 5 capas, hyper-connections y parámetros Engram |
| Parametros totales | 54.441.891.373 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 5,36 bpw (SAGE mixed precision) en el tronco; BF16/F16/F32 en routers, proyecciones de atención `q_a_proj`/`kv_a_proj_with_mqa`/`kv_b_proj`, cuellos densos, hyper-connections, logit correction y normas; F8_E4M3 con escalas F32 en el sidecar Engram |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License) |
| Formato de pesos | safetensors (13 shards EXL3 + 2 shards sidecar Engram) |

## Arquitectura y entrenamiento

El modelo deriva de `tencent/Hy4.1-flash` en el commit `0db369642c550cab91645d0c4a6bc1739da2ac0c`, y el autor indica que esta cuantización se hizo sobre una variante "defused" (modificada internamente) de ese modelo base. La organización es MoE, con 42 capas de tronco, `lm_head` y un draft head especulativo DFly2.1 de 5 capas; los metadatos del Hub reportan 54.441.891.373 parámetros totales. Los routers, las proyecciones de atención y los cuellos de botella densos se conservan en precisión completa, mientras que el resto se codifica a 5,36 bits por peso con EXL3.

La cuantización se realizó con el codificador CUDA nativo REXL3 (trellis) y con SAGE, un método de precisión mixta definido por el autor cuyo detalle no está publicado. Los parámetros Engram residen en un sidecar F8_E4M3 con escalas F32 para las capas L01, L11, L21 y L31, con cabecera alineada a 64 bytes para permitir `mmap` por copia cero desde NVMe sin ocupar VRAM. El autor reporta un Top-1 Agreement del 97,31 % y un KLD medio de 0,009618 nats frente al teacher BF16 defused, medido sobre secuencias de evaluación retenidas y el vocabulario completo de 120.832 tokens en float64. No se aportan datos sobre el dataset de entrenamiento del modelo base, número de tokens, ni fases de RLHF o DPO.

## Capacidades

- Generación de texto orientada a conversación (`text-generation`, `conversational` en los tags del Hub).
- Arquitectura MoE con expertos enrutados de forma dinámica; no se detallan parámetros activos por token.
- Decodificación especulativa integrada mediante un draft head DFly2.1 de 5 capas con corrección de logits.
- Soporte de inferencia cuantizada EXL3 con librería `exllamav3`.
- Vocabulario de 120.832 tokens según la evaluación publicada.
- No se confirma soporte de tool calling, agentes, visión, audio, modo thinking ni capacidades multilingües: no disponible.
- No se enumeran capabilities adicionales ni modos de razonamiento en la información disponible.

## Casos de uso

- Despliegue local de un MoE de ~54B en GPU de consumo alto (por ejemplo, 24 GB) combinando los shards EXL3 en VRAM con el sidecar Engram desde NVMe: la cuantización a 5,36 bpw y el diseño de sidecar reducen la huella de VRAM frente a BF16.
- Servicio de chat y atención al cliente de dominio interno: el formato de pipeline es `text-generation`/`conversational` y la decodificación especulativa DFly2.1 reduce latencia por token en generaciones largas.
- Experimentación con decodificación especulativa: el draft head DFly2.1 incluido en el repo permite medir la tasa de aceptación y la corrección de logits en escenarios reales sin necesidad de entrenar un draft propio.
- Inferencia por lotes en estaciones de trabajo con 1 o 2 GPU y almacenamiento NVMe rápido: el sidecar Engram se sustenta sobre `mmap` por copia cero, lo que evita duplicar memoria entre GPU y disco.
- Evaluación de métodos de cuantización mixed-precision: reproduce el pipeline REXL3/SAGE y las métricas publicadas (Top-1 Agreement 97,31 %; KLD 0,009618 nats) como referencia frente a otras cuantizaciones del mismo modelo base.
- Investigación sobre arquitecturas híbridas MoE con Engram e hyper-connections: el repo permite observar cómo se aplican tiering de parámetros y precisión selectiva por capa sin recompilar el modelo base.
- Integración en pipelines de exllamav3 para prototipos de texto con vocabulario multilingüe amplio (120.832 tokens) siempre que el caso de uso se ajuste al idioma real del modelo base, dato no disponible aquí.

## Benchmarks y rendimiento

La única evaluación publicada por el autor es la fidelidad de la cuantización frente al teacher BF16 defused:

| Metrica | Resultado |
|---|---|
| Top-1 Agreement | 97,31 % |
| Mean KLD | 0,009618 nats |
| Vocabulario evaluado | 120.832 tokens (float64) |
| Conjunto de evaluación | secuencias de evaluación retenidas |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los shards de GPU suman 101,42 GiB (108,90 GB) a 5,36 bpw, por lo que en un solo dispositivo cabe únicamente en GPU de clase 96–141 GB (H100 80 GB no alcanza en una sola unidad; se requiere reparto entre varias GPUs o un recurso de 141 GB).
- Sidecar Engram: 60,24 GiB (64,68 GB) en F8_E4M3 con escalas F32; por diseño se mapea desde NVMe y no consume VRAM, siempre que el almacenamiento tenga latencia y ancho de banda suficientes.
- GPU recomendadas: multi-GPU con H100/H200/A100 80 GB (por número de unidades según el reparto de los 13 shards), o hardware con 128 GB+ de VRAM unificado/compartido.
- GPU de consumo: no cabe en RTX 4090 24 GB ni en RTX 3090 24 GB sin offload adicional a RAM/NVMe; con PCIe y NVMe rápidos podría ejecutarse parcialmente, pero no está documentado.
- Librerías de despliegue: `exllamav3` es la única soportada según la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificación especulativa mediante DFly2.1 está diseñada para acelerar la generación, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vcruz305/Hy4.1-Flash-Defused-SAGE-REXL3-5.36bpw` | 54,44 B totales | no disponible | EXL3 SAGE 5,36 bpw + sidecar Engram F8_E4M3 | Tencent Hy License | Hugging Face, ExLlamaV3 |
| `tencent/Hy4.1-flash` (base) | no disponible | no disponible | BF16 (presumible) | Tencent Hy License | Hugging Face |
| Variante "defused" de `tencent/Hy4.1-flash` | no disponible | no disponible | BF16 (presumible) | Tencent Hy License | no disponible como repo público confirmado |
| Cuantizaciones EXL3 4–6 bpw genéricas de Hy4.1-flash | 54,44 B (aprox.) | no disponible | EXL3 estándar (bpw variable) | Tencent Hy License | no disponible |

No se han encontrado modelos comparables de la misma categoría en la información proporcionada; las filas de variantes alternativas se listan únicamente para situar el contexto del modelo base y deben considerarse no verificadas.

## Limitaciones y advertencias

- El método SAGE no está publicado, por lo que la reproducibilidad de la cuantización y la justificación de la precisión mixta no son verificables de forma independiente.
- El autor indica que el modelo parte de una variante "defused" del modelo base; no se detalla el alcance de esa modificación ni su impacto respecto al original `tencent/Hy4.1-flash`.
- La cuantización introduce pérdida (Top-1 Agreement 97,31 %, KLD 0,009618 nats), que en tareas sensibles puede traducirse en cambios de decisión respecto al modelo BF16.
- Licencia Tencent Hy License (licencia `other`): las restricciones comerciales y de redistribución no se detallan en el repositorio; es obligatorio revisar el archivo LICENSE antes de producción.
- Idiomas soportados no documentados; el uso en español no está verificado y podría requerir validación con el modelo base.
- Longitud de contexto no disponible, por lo que no se puede dimensionar el caso de uso sin consulta empírica.
- Requisitos de memoria muy altos: 101,42 GiB de VRAM para los shards EXL3 y 60,24 GiB de sidecar en NVMe; la degradación por latencia del `mmap` NVMe no está documentada.
- No se mencionan mitigaciones de sesgo ni evaluación de alucinación; en producción conviene añadir validaciones, filtros de salida y, en su caso, capas de moderación.
- Modelo con 0 descargas y 0 likes en el Hub, publicado el 2026-12-24; no existe validación por la comunidad.
- Requiere la librería `exllamav3`, con menor adopción que herramientas más comunes (vLLM, llama.cpp), lo que reduce las opciones de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vcruz305/Hy4.1-Flash-Defused-SAGE-REXL3-5.36bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Commit del modelo base referenciado en la model card: `0db369642c550cab91645d0c4a6bc1739da2ac0c`
- Librería de inferencia: `exllamav3` (referenciada en el repositorio del modelo; no se incluye enlace directo en la información disponible)
- Licencia: archivo `LICENSE` dentro del repositorio Hugging Face (Tencent Hy License)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
