# sepsy070716/Qwen3.6-35B-A3B-AMQ6-PD2

## Resumen

Qwen3.6-35B-A3B-AMQ6-PD2 es una cuantizacion MLX del modelo multimodal Qwen3.6-35B-A3B, una arquitectura de mezcla de expertos (MoE) con capacidades de vision, publicada por el usuario sepsy070716 el 29 de diciembre de 2026. El paquete combina los pesos cuantizados con un motor de decodificacion especulativa denominado AMQ-PD 2.0, pensado para ejecucion en Apple Silicon mediante MLX y Metal.

El modelo resuelve dos problemas practicos: reducir el tamano de un MoE de 35.000 millones de parametros hasta 18,36 GB en disco (4 shards de pesos mas un ViT de vision de 27 capas), manteniendo una precision superior a la cuantizacion previa AMQ 5.1, y acelerar la inferencia con enrutado automatico entre un drafter MTP nativo de 4 bits y un mecanismo compartido DFlash2 de 8 bits.

La relevancia inmediata es que permite ejecutar un modelo multimodal con 17,10 GiB de memoria activa en un Mac de 32 GB de memoria unificada, con mediciones publicadas de hasta 30,97 tok/s en decodificacion M=1 sobre vision y 26,64 tok/s en tareas de JSON con 64,4 % de acierto de PLD. La licencia es Apache-2.0 y el repositorio esta en formato safetensors (MLX), no en GGUF ni en checkpoint estandar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (Qwen3.5/3.6 MoE + ViT Qwen3-VL de 27 capas con M-RoPE intercalado) |
| Parametros totales | 35.000 millones en la denominacion del modelo; recuento no verificado en la informacion disponible |
| Parametros activos | 3.000 millones en la denominacion del modelo (A3B); no verificado |
| Longitud de contexto | No disponible (la model card menciona ventanas de 5K en las pruebas y un lm_head de 248K en el enrutado de MTP) |
| Tipos de cuantizacion | LM5, LM4 y LM3 (Lloyd-Max gaussiano simetrico, escalas g=256 sin bias), Ridge-GPTQ con sub-bloques b=32, RHT-256 rotado, 4-bit en embedding y lm_head, 8-bit g64 en el ViT y 4-bit g64 en el drafter MTP; sin expertos en 2 bits |
| Idiomas soportados | No disponibles; la model card reporta pruebas en coreano, ingles y Python |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); 4 shards `model-00001-of-00004.safetensors` a `model-00004-of-00004.safetensors` mas `mtp/mtp_qwen36_4bit.safetensors` |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento original de Qwen3.6-35B-A3B (tokens, composicion del dataset, RLHF o DPO): solo describe el proceso de cuantizacion posterior. La arquitectura de base es un MoE con expertos enrutados por bloque (`switch_mlp`) y un codificador de vision Qwen3-VL de 27 capas que se añade como modulo autocontenido, con proyecciones `patch_embed`, `pos_embed`, `merger`, `linear_fc2` y normalizaciones en BF16, y 81 lineales de bloque (`qkv`, `proj`, `fc1`) en 8-bit g64 con Clipped-LSQ.

La cuantizacion AMQ 6.0 aplica rotacion RHT-256, escalas simetricas de grupo 256 sin termino de bias (en lugar de la cuantizacion afin g=64), cuantizadores Lloyd-Max gaussianos LM3/LM4/LM5 por sensibilidad y Ridge-GPTQ vectorizado con sub-bloques de 32. El inventario de precision declarado es `bf16=361, lm5_gptq=41, lm4_gptq=210, embed_4b=1, zipf_mid=24, zipf_crit=16`, sin ningun experto en 2 bits. El sistema AMQ-PD 2.0 añade tres compuertas de decodificacion especulativa: un drafter True MTP nativo de Qwen3.6 en 4-bit g64 (475,9 MB, `emb_first=True`) para peticiones en coreano, un DFlash2 compartido en 8 bits para codigo y JSON, y PLD con `ngram=6` como respaldo sin coste de intercambio. El enrutado es automatico y declara una mejora geometrica de 1,920x frente a AMQ-PD 1.0.

## Capacidades

- Generacion de texto conversacional en formato imagen-texto-texto (`image-text-to-text`).
- Vision multimodal: OCR de facturas, lectura de graficos de barras, rejillas de color y gradientes, con paridad BF16 declarada (`cos_sim >= 0,9973`).
- Comprension y generacion de codigo, incluida generacion de Python de hasta 5K tokens en los benchmarks.
- Razonamiento matematico: la model card reporta 60/100 en GSM8K con `max=256`, por debajo de AMQ 5.1 (66/100) y de Qwen3.6 4-bit stock (56/100).
- Soporte de tool calling y enrutado de herramientas: 100,0 % en texto y 98,3 % en voz en el banco de tres etapas.
- Decodificacion especulativa nativa con MTP (multi-token prediction), DFlash2 y PLD, con enrutado automatico por tipo de peticion.
- Guarda CJK (`cjk_guard`) para evitar fugas de caracteres coreanos o chinos en salidas de otros idiomas.
- Capacidad multilingue documentada solo parcialmente (coreano e ingles medidos); no hay lista oficial de idiomas.
- No se mencionan capacidades de audio ni de llamada a funciones con esquema JSON verificada fuera del banco `json_schema`.

## Casos de uso

- Atencion al cliente multimodal en coreano: el enrutado automatico envia las peticiones coreanas al drafter True MTP, que eleva el rendimiento de 9,84 a 28,59 tok/s en preguntas tecnicas, un 2,91x segun las mediciones del autor; util para chat de soporte con imagenes adjuntas.
- Procesamiento de facturas y documentos escaneados: el ViT integrado obtiene 4/4 aciertos en `ocr_invoice` con 4,35 s de TTFT y 29,39 tok/s de decodificacion, suficiente para extraccion por lotes en un portatil Apple Silicon.
- Generacion de informes a partir de graficos: 8/8 en `bar_chart` y 4/4 en `korean_chart_qa` con cero fugas CJK, aplicable a cuadros de mando y analitica interna.
- Generacion de codigo con salida estructurada: 100 % en el banco de enrutado de herramientas y 26,64 tok/s en `json_schema` (1,38x sobre AMQ-PD 1.0), adecuado para pipelines que exigen respuestas JSON validas.
- Asistente local en Mac para desarrolladores: 17,10 GiB activos y 19,69 GiB de pico con vision, lo que permite ejecutar el modelo en un Mac de 32 GB sin GPU dedicada ni conexion a la nube.
- Automatizacion de agentes multi-paso con tolerancia a latencia media: las tareas de 5K tokens en coreano pasan de 5,11 a 20,87 tok/s (4,08x) al activar el MTP nativo, lo que hace viable el razonamiento encadenado largo.
- Prototipado de asistentes de voz con salida de funciones: 98,3 % de acierto en enrutado de herramientas por voz en el banco del autor.

## Benchmarks y rendimiento

### Error cuadratico medio en retencion no vista (frente a AMQ 5.1, mismo presupuesto de bytes)

| Proyeccion / bloque | MSE AMQ 5.1 | MSE AMQ 6.0 | Ratio |
|---|---:|---:|---:|
| `L19 o_proj` (LM5) | 0,003560 | 0,000950 | 0,267x |
| `L20 out_proj` (LM5) | 0,004606 | 0,001055 | 0,229x |
| `lm_head` (LM5) | 0,002566 | 0,000675 | 0,263x |
| `L20 switch_mlp` (128/200/200, 0 en 2 bits) | 0,013518 | 0,006693 | 0,495x |
| `L19 switch_mlp` (48/144/144, LM5/LM4) | 0,005272 | 0,002408 | 0,457x |

### Calidad y enrutado de herramientas (suite Moa de 4 etapas)

| Metrica | Qwen3.6 4-bit stock (19,53 GB) | AMQ 5.1 (17,722 GB) | AMQ 6.0 (17,723 GB) |
|---|---:|---:|---:|
| Etapa 1 coreano (bruto / `--cjk-guard`) | 24/24 | 23/24 / 24/24 | 23/24 / 24/24 (`cjk=0`) |
| Etapa 2 (estabilidad 5K / RAM pico) | 18/18 / 20,26 GiB | 18/18 / 18,58 GiB | 9/9 (100 %) / 19,34 GiB |
| Etapa 3 enrutado de herramientas (texto / voz) | — | 100,0 % / 96,7 % | 100,0 % / 98,3 % |
| Etapa 4 GSM8K n=100 (`max=256`) | 56/100 (`eos=48`) | 66/100 (`eos=60`) | 60/100 (`eos=51`) |
| Precision DFlash2 (JSON / LRU / codigo 5K) | 83,2 / 73,4 / 46,6 % | 76,7 / 67,2 / 53,2 % | 78,6 / 72,1 / 58,6 % |

### AMQ-PD 2.0 con la misma RAM (pico 20,86 GiB)

| Tarea | AMQ-PD 1.0 | AMQ-PD 2.0 | Aceleracion | Nivel / precision |
|---|---:|---:|---:|---|
| `json_schema` | 19,29 tok/s | 26,64 tok/s | 1,38x | PLD 64,4 % / DFlash8 74,9 % |
| `coding_lru_py` | 27,20 tok/s | 26,07 tok/s | 0,96x | DFlash8 71,6 % |
| `korean_tech` | 9,84 tok/s | 28,59 tok/s | 2,91x | True MTP 79,4 % |
| `5k_korean_letter` | 5,11 tok/s | 20,87 tok/s | 4,08x | True MTP 52,4 % |
| `5k_korean_explain` | 7,34 tok/s | 23,64 tok/s | 3,22x | True MTP 68,4 % |
| `5k_code_gen` | 20,11 tok/s | 19,93 tok/s | 0,99x | DFlash8 57,6 % |
| Media geometrica frente a AMQ-PD 1.0 | — | — | 1,920x | pico 20,858 GiB |

### Vision multimodal (27L Qwen3-VL ViT, 0,633 GB en 8-bit g64 mas BF16)

| Tarea de QA de imagen (196 tok de imagen) | Aciertos | TTFT | Decodificacion (M=1) | Fugas CJK |
|---|---:|---:|---:|---:|
| `ocr_invoice` | 4/4 | 4,35 s | 29,39 tok/s | 0 |
| `bar_chart` | 8/8 | 3,59 s | 30,09 tok/s | 0 |
| `color_grid` (limite de 180 tok) | 2/3 (`4x4` OK) | 3,40 s | 30,90 tok/s | 0 |
| `gradient_edges` | 2/2 | 3,46 s | 30,97 tok/s | 0 |
| `korean_chart_qa` | 4/4 | 3,66 s | 30,69 tok/s | 0 |

Estos resultados estan autopublicados por el autor del modelo, medidos en un M4 con 32 GB de memoria unificada, y no han sido replicados de forma independiente.

## Requisitos de hardware

- VRAM/memoria unificada: 17,10 GiB activos con vision activada y 16,51 GiB sin vision; pico medido de 19,69 GiB en vision y 20,86 GiB en las pruebas AMQ-PD 2.0.
- Tamano en disco: 18,8 GB totales del repositorio (17,723 GB de pesos AMQ 6.0, 475,9 MB del drafter MTP y el ViT dentro de los 5 shards).
- Entorno soportado: exclusivamente Apple Silicon con MLX y Metal; el autor valida en M4 con 32 GB de memoria unificada.
- GPU consumer: cabe en un Mac con 32 GB o mas de memoria unificada; no se documenta soporte en tarjetas NVIDIA, CUDA, ROCm ni en formatos GGUF.
- Opciones de despliegue: runtime propio `runtime/amq6/` (con `loader.py`, `kernels_amq6.py`, `modules.py`) y `runtime/amq_pd2/` (`engine.py`, `pld.py`, `qwen36_mtp.py`, `fast_dflash2.py`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 3,40 a 4,35 s en tareas de vision con 196 tokens de imagen; decodificacion de 29,39 a 30,97 tok/s con M=1; 5,11 a 28,59 tok/s segun tarea y drafter activo en texto, con media geometrica de 1,920x sobre AMQ-PD 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Memoria activa | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-AMQ6-PD2 | 35B totales / 3B activos (segun denominacion) | AMQ 6.0: LM3/LM4/LM5, Ridge-GPTQ g=256 sin bias, sin expertos 2-bit | 17,10 GiB | no disponible | Apache-2.0 | safetensors MLX |
| Qwen3.6-35B-A3B 4-bit stock | 35B totales / 3B activos (segun denominacion) | 4-bit estandar | 19,53 GB en disco | no disponible | no disponible en la informacion | no disponible |
| AMQ 5.1 (mismo base Qwen3.6) | 35B totales / 3B activos (segun denominacion) | AMQ 5.1 (g=64 afin) | 17,722 GB en disco, 18,58 GiB pico | no disponible | Apache-2.0 | safetensors MLX |

En los datos proporcionados, AMQ 6.0 reduce el MSE de holdout a entre 0,229x y 0,495x del de AMQ 5.1 a igualdad de bytes, mejora el enrutado por voz de 96,7 % a 98,3 % y la precision de DFlash2 en codigo 5K de 53,2 % a 58,6 %. En cambio, empeora GSM8K (60/100 frente a 66/100 de AMQ 5.1) y reduce la precision DFlash2 en JSON (78,6 % frente a 76,7 % de AMQ 5.1, pero por debajo del 83,2 % del 4-bit stock). No se dispone de modelos comparables de otras familias en la informacion suministrada.

## Limitaciones y advertencias

- El modelo solo funciona con MLX en Apple Silicon; su importacion en CUDA, vLLM, llama.cpp u Ollama no esta soportada por el runtime incluido.
- Las etiquetas think no se mencionan en la model card; el comportamiento de razonamiento extendido no esta documentado y no debe asumirse.
- Riesgo de alucinacion no cuantificado por el autor; en tareas de vision, `color_grid` obtiene 2/3 con el limite de 180 tokens, lo que sugiere fallos en cuadriculas complejas y con presupuesto de tokens ajustado.
- La salida en coreano puede contener caracteres CJK no deseados si no se activa `--cjk-guard`, que si no se pasa deja la etapa 1 en 23/24 en lugar de 24/24.
- No hay lista oficial de idiomas soportados; solo coreano e ingles estan medidos, y las pruebas de otros idiomas no existen.
- GSM8K cae de 66/100 (AMQ 5.1) a 60/100 (AMQ 6.0), por lo que la cuantizacion AMQ 6.0 no es estrictamente superior en razonamiento matematico.
- Los datos de benchmarks son autopublicados en `benchmarks/` del propio repositorio y no estan verificados por terceros; el repositorio tiene 102 descargas y 1 like en el momento de la consulta.
- El repositorio incluye codigo ejecutable (`runtime/amq6/`, `runtime/amq_pd2/`, `loader.py`, `kernels_amq6.py`); debe auditarse antes de ejecutarlo en produccion, ya que la model card no detalla su politica de seguridad.
- El recuento de parametros del autor (35B totales / 3B activos) no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- Licencia Apache-2.0 en los pesos publicados, pero la trazabilidad de la licencia de los pesos Qwen originales no se detalla en el repositorio.
- La ventana de contexto real del modelo base no se declara; no debe asumirse un contexto largo a partir del nombre del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sepsy070716/Qwen3.6-35B-A3B-AMQ6-PD2
- No se han proporcionado otros enlaces (paper, blog, codigo fuente o demo) en la informacion disponible.
