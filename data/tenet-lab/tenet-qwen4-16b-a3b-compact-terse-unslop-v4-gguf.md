# tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF es una version compactada y cuantizada del modelo Qwen/Qwen4-35B-A3B, publicada por tenet-lab bajo licencia Apache-2.0. El autor aplica una tecnica propia de compactacion de mezcla de expertos (REAP + Teacher Top-64 Forward-KL) que reduce el numero de expertos de 256 a 112, obteniendo un modelo de aproximadamente 16.000 millones de parametros totales con 3.000 millones activos por token (de ahi el sufijo 16B-A3B). Se distribuye en formato GGUF para llama.cpp, Ollama y LM Studio, con un diseno de particion que separa los pesos MoE principales en GPU y la tabla PLE/Engram en RAM del host.

El modelo esta orientado a despliegue en hardware de consumo y entornos edge, con un peso total de 20,83 GiB en la cuantizacion CKA-Q4_K_M, de los cuales 10,10 GiB van a VRAM y 10,73 GiB a memoria del sistema. Ademas de generacion de texto, conserva capacidad de vision (pipeline image-text-to-text), y el autor lo presenta como especialmente calibrado para reducir rechazos falsos ("low-overrefusal") en tareas de seguridad de aplicaciones y DevSecOps.

Su relevancia actual radica en que demuestra que es posible podar agresivamente un MoE grande y mantener un rendimiento competitivo en razonamiento matematico y generacion de codigo (95% en GSM8K y 88,33% en HumanEval segun el autor), todo ello ejecutable en una GPU de gama alta de consumo con soporte de contexto de 16.384 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) derivado de Qwen4-35B-A3B, con particion GPU/CPU PLE (Per-Layer Embeddings) |
| Parametros totales | 37.792.221.056 (metadatos del Hub); el autor denomina al modelo "16B" tras la compactacion |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada `-c 16384`) |
| Tipos de cuantizacion | CKA-Q4_K_M (principal), CKA-IQ3_M, IQ4_NL (tabla Engram), Q8_0 (cabeza MTP `blk.40`), mmproj para vision |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards `00001-of-00002.gguf` y `00002-of-00002.gguf`, mas `engram/Tenet-Qwen4-engram-IQ4_NL.gguf_file` y `mmproj`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 256 expertos, y aplica una compactacion mediante REAP (expert pruning) combinada con destilacion por Teacher Top-64 Forward-KL, reduciendo el numero de expertos a 112. El resultado conserva la naturaleza MoE con 3.000 millones de parametros activos por token, lo que mantiene un coste de inferencia bajo pese al tamano total. La arquitectura incorpora PLE (Per-Layer Embeddings) y una tabla Engram que el autor separa en un shard disenado para residir en RAM del host (`-ot per_layer_token_embd=CPU`), mientras los pesos MoE principales se cargan en GPU.

El autor denomina a su esquema de cuantizacion "CKA-GGUF" e incluye una matriz de importancia (imatrix) para la cuantizacion. El ajuste fino posterior se etiqueta como "Terse-Unslop", orientado a respuestas concisas y a reducir rechazos innecesarios (calibracion de falsos rechazos). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card menciona una cabeza MTP (`blk.40` en Q8_0) compatible con decodificacion especulativa en llama.cpp.

## Capacidades

- Generacion de texto conversacional en formato chat (compatible con plantilla `--jinja`).
- Razonamiento matematico: 95% de acierto en GSM8K 0-shot segun el autor.
- Generacion de codigo: 88,33% Pass@1 en HumanEval segun el autor.
- Capacidad de vision: pipeline image-text-to-text con `mmproj` incluido.
- Soporte de tool calling y function calling (heredado de Qwen4 y compatible con servidor llama.cpp).
- Capacidad de agentes y razonamiento multi-paso (etiquetas think heredadas del modelo base, segun la nomenclatura de Qwen).
- Modo conciso ("terse") y calibracion para baja tasa de rechazo ("unslop").
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Orientado a tareas de AppSec y DevSecOps (auditoria de codigo, analisis de seguridad).

## Casos de uso

- Generacion de codigo asistida en local: con 88,33% Pass@1 en HumanEval y soporte de tool calling, puede integrarse en IDE o pipelines de CI/CD para autocompletado y generacion de tests sin salir del entorno del desarrollador, ejecutandose en una GPU de consumo.
- Analisis de seguridad de aplicaciones (AppSec): el autor lo calibra explicitamente para "low-overrefusal" en DevSecOps, de modo que puede revisar codigo en busca de vulnerabilidades sin rechazar peticiones legitimas de analisis ofensivo controlado.
- Atencion al cliente automatizada: con 16.384 tokens de contexto y formato conversacional, gestiona dialogos multi-turno con historial extenso en despliegues on-premise.
- Asistente de razonamiento matematico y analisis de datos: el 95% en GSM8K lo hace adecuado para resolver problemas aritmeticos encadenados en entornos educativos o de soporte financiero interno.
- Procesamiento de documentos con vision: gracias al `mmproj` puede extraer informacion de capturas, diagramas o formularios escaneados en flujos de digitalizacion.
- Agentes autonomos en edge: con 3.000 millones de parametros activos y particion GPU/RAM, es viable en portatiles con GPU de 12-16 GB para agentes que ejecutan tareas multi-paso con herramientas.
- Auditoria de codigo en entornos air-gapped: el shard disenado para RAM del host y el soporte de llama.cpp permiten despliegues sin conexion en redes aisladas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos en CKA-Q4_K_M con CUDA `llama-server`:

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K | Accuracy (0-shot) | 95,00% |
| HumanEval | Pass@1 | 88,33% |
| WikiText-2 | Perplejidad (PPL) | 2,6922 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada: 10,10 GiB para el shard 1 en CKA-Q4_K_M (pesos MoE principales en GPU); el shard 2 (10,73 GiB) se descarga a RAM del host mediante `-ot per_layer_token_embd=CPU`.
- Espacio en disco: 43,2 GB para el repositorio completo; ~20,83 GiB para la cuantizacion CKA-Q4_K_M.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para cargar el shard GPU con holgura; A100/H100 sobran para este modelo. En GPUs de 12-16 GB puede requerir reducir capas en GPU u optar por la variante IQ3_M.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con 24 GB; en GPUs de 16 GB con configuracion ajustada.
- Opciones de despliegue: llama.cpp (>= build #33626), llama-server, Ollama, LM Studio, y el CLI propio `tenet-lab` (`pip install -U tenet-lab`, comandos `tenet llama-args` e `tenet inspect`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 37,8B totales / 3B activos (compactado a "16B") | 16.384 | GSM8K 95%, HumanEval 88,33% | Apache-2.0 | Hugging Face, GGUF |
| Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF | "12B" / 3B activos (variante mas compacta del mismo autor) | no disponible | no disponible | Apache-2.0 | Hugging Face, GGUF (7,8 GiB) |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | "16B" / 3B activos (base Qwen3.6) | no disponible | no disponible | Apache-2.0 | Hugging Face, GGUF (9,7 GiB) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |

Las alternativas listadas son variantes del mismo autor o el modelo base; no se dispone de datos comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks (GSM8K, HumanEval, WikiText-2) estan declarados por el autor y marcados como `verified: false`; no han sido verificados de forma independiente.
- La compactacion agresiva de expertos (256 a 112) puede degradar capacidades en dominios poco representados en el ajuste; no se documenta una evaluacion exhaustiva de regresiones.
- El ajuste "Terse-Unslop" reduce rechazos, lo que puede aumentar el riesgo de respuestas inapropiadas en contextos sensibles; requiere filtros adicionales en produccion.
- No se especifican los idiomas soportados; el modelo base Qwen4 es multilingue, pero el ajuste fino puede haber sesgado el rendimiento hacia el ingles.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas de codigo y seguridad donde una respuesta incorrecta puede tener consecuencias graves.
- Requiere llama.cpp >= build #33626 y la opcion `-ot per_layer_token_embd=CPU`; configuraciones sin esta particion pueden fallar o consumir VRAM adicional.
- La licencia Apache-2.0 permite uso comercial, pero el modelo incluye componentes con DOI propios (paper v4 y Systems Report) cuyas condiciones conviene revisar.
- La model card incluye enlaces promocionales y de pago (AppSec Pro Pack, creditos Foundry); no afectan a la licencia del modelo, pero conviene distinguir la documentacion tecnica de la comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web oficial: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
