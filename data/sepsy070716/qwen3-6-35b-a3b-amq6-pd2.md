# sepsy070716/Qwen3.6-35B-A3B-AMQ6-PD2

## Resumen

Qwen3.6-35B-A3B-AMQ6-PD2 es una cuantizacion de 4/6 bits de Qwen3.6-35B-A3B publicada por el usuario sepsy070716, orientada a Apple Silicon mediante la libreria MLX y Metal. El modelo base es un Mixture-of-Experts con 35B de parametros totales y 3B activos (segun el nombre del identificador), adaptado para ejecutarse en memoria unificada de Apple con un tamano de repositorio de 18,2 GB repartido en cuatro shards de safetensors.

La aportacion concreta de esta variante es el metodo AMQ 6.0: cuantizacion simetrica de escala unica con rotacion Hadamard RHT-256 y codebooks Gaussianos Lloyd-Max (LM3/LM4/LM5) sobre sub-bloques Ridge-GPTQ de tamano 32, junto con un router de decodificacion especulativa AMQ-PD 2.0 que combina un drafter MTP nativo (Qwen3.6 True MTP, 4-bit) con DFlash2 compartido en 8 bits y PLD. El objetivo es reducir el error de reconstruccion frente a cuantizaciones afines convencionales sin aumentar el tamano en bytes.

Es relevante porque demuestra que un MoE de esta escala puede ejecutarse localmente en un Mac con 32 GB de memoria unificada a velocidades de decodificacion aprovechables (hasta 28,59 tok/s con True MTP en tareas en coreano) manteniendo precision cognitiva aceptable en routing de herramientas y en GSM8K, con licencia Apache-2.0 y pesos publicados abiertamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (campo `qwen3_5_moe` en la libreria MLX) |
| Parametros totales | 35B (segun identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (segun sufijo A3B del identificador; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AMQ 6.0 con RHT-256, Lloyd-Max LM3/LM4/LM5, Ridge-GPTQ (b=32), embed_4b, zipf_mid y zipf_crit; sin expertos en 2 bits. Drafter MTP en 4-bit g64; DFlash2 en 8-bit |
| Idiomas soportados | no disponibles en la model card; los benchmarks reportan coreano, ingles y codigo/JSON |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 17,723 GB) + safetensors del drafter MTP; libreria MLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de tipo Mixture-of-Experts con enrutamiento por capa (`switch_mlp`) y parametros activos del orden de 3B. Sobre esa estructura, esta publicacion aplica una cuantizacion post-entrenamiento personalizada: rotacion Hadamard de 256 dimensiones (RHT-256) previa a la cuantizacion para reducir valores atipicos, cuantizacion simetrica con una sola escala por bloque (`bias=0`, `g=256`) y codebooks Gaussianos de Lloyd-Max de 3, 4 y 5 bits asignados selectivamente por capa y por experto, con calibracion Ridge-GPTQ en sub-bloques de 32.

La distribucion de bits resulta en 361 tensores en bf16, 41 en LM5-GPTQ, 210 en LM4-GPTQ, 1 embedding en 4 bits y 40 expertos adicionales con asignacion zipf (24 mid, 16 crit), eliminando por completo los expertos en 2 bits. La decodificacion especulativa se implementa con un router automatico (AMQ-PD 2.0) que elige entre el drafter True MTP nativo de Qwen3.6 (475,9 MB, 4-bit g64) para peticiones en coreano y entre DFlash2 compartido en 8 bits con PLD (`ngram=6`) para codigo y JSON. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; los pesos proceden del Qwen3.6-35B-A3B BF16 original.

## Capacidades

- Generacion de texto conversacional y de respuestas tecnicas, con especial atencion a coreano e ingles.
- Generacion de codigo en Python y cumplimiento de esquemas JSON.
- Tool calling y enrutamiento de funciones, evaluado en el benchmark de Stage 3 con 100,0% en texto y 98,3% en voz.
- Razonamiento multi-paso con presupuesto de tokens: GSM8K con `max=256` obtiene 60/100.
- Decodificacion especulativa integrada con tres modos seleccionables (True MTP, DFlash2 8-bit y PLD ngram-6).
- Estabilidad en contextos de 5K tokens con guardas CJK (`--cjk-guard`), alcanzando 24/24 en las pruebas coreanas.
- Compatibilidad con `incoai/Qwen3.6-35B-A3B-DFlash2` como base de drafting para codigo y JSON.

## Casos de uso

- Asistente de codificacion local en Mac: el modelo enrutaria peticiones de codigo al drafter DFlash2 + PLD con precision del 71,6% en `coding_lru_py` y 58,6% en `5k_code_gen`, consiguiendo alrededor de 26 tok/s en un chip M4 de 32 GB sin depender de la nube.
- Generacion de JSON estructurado con esquema: el modo PLD + DFlash2 alcanza 26,64 tok/s y precision de aceptacion del 74,9%, adecuado para pipelines de extraccion de datos en local.
- Procesado de documentos coreanos de 5.000 tokens: con True MTP el modelo sostiene 20,87-23,64 tok/s en generacion de 5K en coreano, lo que lo hace viable para analisis de cartas o informes extensos en ese idioma.
- Atencion al cliente multilingue en borde: con tool calling al 98,3% en modo voz y ventana de 5K, puede gestionar conversaciones con invocacion de funciones sin servidor externo.
- Automatizacion de tareas de razonamiento matematico ligero: GSM8K con presupuesto de 256 tokens obtiene 60/100, suficiente para estimaciones y formularios en flujos internos.
- Desarrollo con restricciones de privacidad: al ejecutarse completamente en Apple Silicon con licencia Apache-2.0, es apto para entornos donde no se pueden enviar datos a APIs externas.
- Prototipado e investigacion en cuantizacion: el repositorio incluye scripts de prueba (`phase0_proof.py`, `phase0b_proof.py`, `test_kernels.py`) que sirven de base para replicar y comparar metodos de cuantizacion en MLX.

## Benchmarks y rendimiento

Phase 0b: MSE en holdout no visto frente a AMQ 5.1 con igual presupuesto de bytes (ratios <= 1,000x):

| Proyeccion / Bloque | AMQ 5.1 MSE | AMQ 6.0 MSE | Ratio |
|---|---:|---:|---:|
| `L19 o_proj` (LM5) | 0,003560 | 0,000950 | 0,267x |
| `L20 out_proj` (LM5) | 0,004606 | 0,001055 | 0,229x |
| `lm_head` (LM5) | 0,002566 | 0,000675 | 0,263x |
| `L20 switch_mlp` (128/200/200, 0 en 2 bits) | 0,013518 | 0,006693 | 0,495x |
| `L19 switch_mlp` (48/144/144, LM5/LM4) | 0,005272 | 0,002408 | 0,457x |

Calidad y routing (suite Moa de 4 etapas, Apple Silicon M4, 32 GB unificados):

| Metrica | Stock Qwen3.6 4-bit (19,53 GB) | AMQ 5.1 (17,722 GB) | AMQ 6.0 (17,723 GB) |
|---|---:|---:|---:|
| Stage 1 coreano (raw / `--cjk-guard`) | 24/24 | 23/24 / 24/24 | 23/24 / 24/24 (cjk=0) |
| Stage 2 estabilidad 5K / pico RAM | 18/18 / 20,26 GiB | 18/18 / 18,58 GiB | 9/9 (100%) / 19,34 GiB |
| Stage 3 tool routing (texto / voz) | no disponible | 100,0% / 96,7% | 100,0% / 98,3% |
| Stage 4 GSM8K n=100 (`max=256`) | 56/100 (`eos=48`) | 66/100 (`eos=60`) | 60/100 (`eos=51`) |
| `DFlash2` acc (JSON / LRU / 5K code) | 83,2 / 73,4 / 46,6% | 76,7 / 67,2 / 53,2% | 78,6 / 72,1 / 58,6% |

AMQ-PD 2.0 frente a AMQ-PD 1.0, mismo presupuesto de RAM (pico 20,86 GiB):

| Tarea | AMQ-PD 1.0 | AMQ-PD 2.0 | Speedup | Modo / aceptacion |
|---|---:|---:|---:|---|
| `json_schema` | 19,29 tok/s | 26,64 tok/s | 1,38x | PLD 64,4% / DFlash8 74,9% |
| `coding_lru_py` | 27,20 tok/s | 26,07 tok/s | 0,96x | DFlash8 71,6% |
| `korean_tech` | 9,84 tok/s | 28,59 tok/s | 2,91x | True MTP 79,4% |
| `5k_korean_letter` | 5,11 tok/s | 20,87 tok/s | 4,08x | True MTP 52,4% |
| `5k_korean_explain` | 7,34 tok/s | 23,64 tok/s | 3,22x | True MTP 68,4% |
| `5k_code_gen` | 20,11 tok/s | 19,93 tok/s | 0,99x | DFlash8 57,6% |
| Geomean frente a AMQ-PD 1.0 | — | — | 1,920x | pico 20,858 GiB |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval ni otros estandares habituales fuera del GSM8K indicado.

## Requisitos de hardware

- Peso de los shards del modelo: 17,723 GB (cuatro ficheros safetensors); el drafter MTP anade 475,9 MB.
- Memoria activa reportada por el autor: 16,51 GiB; pico de ejecucion con el router AMQ-PD 2.0: 20,86 GiB.
- Pico medido en Stage 2 (estabilidad 5K): 19,34 GiB, frente a 18,58 GiB en AMQ 5.1 y 20,26 GiB en el Qwen3.6 4-bit de stock.
- Hardware de referencia de los benchmarks: Apple Silicon M4 con 32 GB de memoria unificada.
- No requiere GPU dedicada; el runtime es MLX/Metal y no se han publicado pruebas en CUDA, ROCm ni otros backends.
- Opciones de despliegue: solo libreria MLX mediante `runtime.amq6.loader.load_qwen36_amq6`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Throughput observado: entre 19,93 y 28,59 tok/s segun tarea y drafter, con picos de 20,87 tok/s en generacion de 5K tokens en coreano mediante True MTP.
- Latencia no reportada de forma independiente; el autor remite a `sepsy070716/Qwen3.6-35B-A3B-AMQ5.1-PD1` para maximizar el rendimiento bruto de `gather_qmm` de MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-AMQ6-PD2 | 35B totales / 3B activos (no verificado) | no disponible | 17,723 GB + 475,9 MB MTP | Geomean 1,920x frente a AMQ-PD 1.0; 0,229-0,495x MSE vs AMQ 5.1 | Apache-2.0 | Hugging Face, MLX |
| Qwen3.6-35B-A3B-AMQ5.1-PD1 | mismo base | no disponible | 17,722 GB | 18,58 GiB pico en Stage 2; 66/100 en GSM8K; throughput MLX `gather_qmm` superior | Apache-2.0 | Hugging Face, MLX |
| Qwen3.6 4-bit (stock) | mismo base | no disponible | 19,53 GB | 56/100 GSM8K; 24/24 coreano; 20,26 GiB pico | Apache-2.0 | MLX |
| incoai/Qwen3.6-35B-A3B-DFlash2 | base compatible | no disponible | no disponible | Drafter DFlash2 reutilizable en codigo/JSON | no disponible | Hugging Face |

## Limitaciones y advertencias

- Tamano de parametros inferido del identificador; el autor advierte explicitamente que el recuento no esta verificado y que no debe derivarse de el ni la VRAM ni el tamano de pesos.
- Solo funciona con MLX en Apple Silicon; no hay soporte publicado para CUDA, ROCm ni bosques de servidores Linux con GPU.
- Requiere codigo de runtime propio (`runtime/amq6/` y `runtime/amq_pd2/`), no un `AutoModel` estandar; la integracion en produccion implica mantener ese codigo.
- Los benchmarks son de un solo hardware (M4 32 GB) y de conjuntos pequenos (GSM8K n=100), lo que introduce varianza; AMQ 6.0 obtiene 60/100 frente a 66/100 de AMQ 5.1 en esa metrica.
- El enrutado depende del idioma: el modo True MTP esta orientado a coreano y DFlash2 a codigo/JSON, por lo que el rendimiento en otros idiomas no esta documentado.
- No se documenta el contexto maximo soportado; las pruebas solo llegan a 5K tokens.
- El modelo hereda los sesgos del Qwen3.6-35B-A3B original; no hay evaluacion de seguridad ni de sesgo en la model card.
- Licencia Apache-2.0 permite uso comercial, pero la model card no detalla restricciones adicionales del modelo base Qwen3.6.
- Los enlaces a `incoai/Qwen3.6-35B-A3B-DFlash2` y a los scripts de `benchmarks/` son la unica documentacion adicional; la ficha no incluye papers ni blogs externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sepsy070716/Qwen3.6-35B-A3B-AMQ6-PD2
- Variante orientada a rendimiento bruto: https://huggingface.co/sepsy070716/Qwen3.6-35B-A3B-AMQ5.1-PD1
- Drafter DFlash2 compatible: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- Ficheros de runtime (incluidos en el repositorio): `runtime/amq6/`, `runtime/amq_pd2/`, `runtime/amq_pd/`, `runtime/amq3/`, `runtime/amq5/`
- Informes de benchmarks: carpeta `benchmarks/` del propio repositorio
