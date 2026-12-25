# tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF es una version compactada y cuantizada en formato GGUF del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario tenet-lab. El proceso de compactacion aplica REAP (pruning de expertos enrutados) junto con un ajuste calibrado por activaciones y una destilacion forward-KL con top-64 del profesor, reduciendo los 256 expertos enrutados originales a 80 (una reduccion del 68,75%). El resultado es un modelo de aproximadamente 12B de parametros denominados por el autor (los metadatos del Hub informan de 33.662.338.944 parametros de pesos completos) que, cuantizado en Q4_K_M o IQ3_M, cabe en GPU de consumo y portatiles.

El modelo se distribuye con un esquema de particionado GPU/CPU: el primer shard (7,77 GiB en Q4_K_M, 5,95 GiB en IQ3_M) contiene los pesos MoE y se ejecuta en VRAM, mientras que el segundo shard (10,73 GiB, tabla de embeddings PLE/Engram en IQ4_NL) se mantiene en RAM del host mediante la opcion `-ot per_layer_token_embd=CPU` de llama.cpp. Ademas, incluye proyeccion multimodal (mmproj) para tareas image-text-to-text y esta ajustado con "terse-unslop" y calibracion de falsos rechazos, orientado a uso en AppSec y DevSecOps con baja tasa de sobre-rechazo.

Es relevante porque permite desplegar un modelo MoE orientado a razonamiento y codigo en equipos de 6-16 GB de VRAM (o Mac) con licencia Apache-2.0, sin depender de infraestructura de servidor, lo que lo hace adecuado para entornos air-gapped o pipelines de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B; 80 expertos enrutados tras pruning REAP (256 -> 80), con particion GPU/CPU PLE/Engram |
| Parametros totales | No disponible de forma desambiguada: el autor denomina el modelo "12B-A3B"; los metadatos del Hub indican 33.662.338.944 parametros de pesos completos |
| Parametros activos | No disponible ("A3B" sugiere ~3B activos en el modelo base, pero no se detalla en la informacion) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama-server usa `-c 16384` |
| Tipos de cuantizacion | Q4_K_M (18,50 GiB total), IQ3_M (5,95 GiB shard GPU), IQ4_NL (tabla PLE en RAM) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama / LM Studio), multimodal con mmproj |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformador MoE con 256 expertos enrutados. Tenet-lab aplica un proceso de compactacion REAP calibrado por activaciones combinado con una destilacion forward-KL usando el top-64 del profesor, que elimina el 68,75% de los expertos enrutados y deja 80 expertos. Ademas, el modelo incorpora una separacion "GPU Backbone + CPU PLE/Engram Split": el backbone MoE permanece en GPU y la tabla dispersa de embeddings por capa (PLE/Engram) se cuantiza a IQ4_NL y se ejecuta en RAM del host. Tambien se incluyen capas MTP (multi-token prediction) en el bloque 40 del shard 1 en formato Q8_0.

El ajuste posterior esta orientado a "Terse-Unslop": respuestas concisas, calibracion de falsos rechazos y baja tasa de sobre-rechazo, con enfasis en casos de uso de AppSec, DevSecOps y auditoria automatizada. Se ha empaquetado con kernels propios de Tenet (compact-moe, quant-snap-lancet) para CUDA y Metal. No se detallan el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion y reparacion de codigo (HumanEval Pass@1 de 88,33% en CKA-Q4_K_M segun el autor).
- Razonamiento aritmetico y resolucion de problemas matematicos (GSM8K 0-shot 86,67%).
- Procesamiento multimodal image-text-to-text mediante el proyecto multimodal mmproj incluido.
- Capacidad de ejecucion local en llama.cpp, Ollama y LM Studio, con soporte de chat Jinja (`--jinja`).
- Orientado a tareas de seguridad de aplicaciones (AppSec) y DevSecOps con menor sobre-rechazo.
- No se documentan explicitamente capacidades de tool calling, function calling ni agentes multi-paso; no disponible.
- Idiomas soportados no disponibles; heredados del modelo base no detallados.
- No se documenta un modo de razonamiento explicito con etiquetas think; no disponible.

## Casos de uso

- Auditoria de codigo en pipelines de CI/CD: el modelo puede integrarse en un runner de llama.cpp con `--jinja` para revisar diffs y detectar patrones inseguros en PRs, aprovechando su ajuste DevSecOps y su baja tasa de falsos rechazos.
- Asistente local de revision de seguridad en entornos air-gapped: al no requerir conexion a servicios externos y caber en 6-16 GB de VRAM, se puede ejecutar en portatiles de analistas para tareas de triaje de alertas SAST.
- Generacion de pruebas unitarias y parcheo de codigo: con Pass@1 de 88,33% en HumanEval, es adecuado para autocompletar y corregir funciones en un IDE o bot interno.
- Resolucion de problemas matematicos y calculos de configuracion: con 86,67% en GSM8K, puede utilizarse para verificaciones numericas en scripts de infraestructura o estimaciones de costes.
- Asistente de documentacion tecnica multilingue en Mac: el shard GPU de 7,77 GiB (Q4_K_M) es ejecutable en Mac con Metal y el resto en RAM, lo que permite chat local para redaccion tecnica.
- Analisis de capturas o diagramas en flujos image-text-to-text: el mmproj permite describir imagenes de arquitectura o capturas de errores para diagnostico asistido, siempre que la VRAM disponible lo permita.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), medidos con CKA-Q4_K_M en llama-server con CUDA:

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K (0-shot) | Accuracy | 86,67% |
| HumanEval | Pass@1 | 88,33% |
| WikiText-2 | Perplejidad | 2,9045 |

No se han publicado en la informacion disponible resultados adicionales (MMLU, etc.) ni comparativas con otros modelos.

## Requisitos de hardware

- Shard GPU Q4_K_M: 7,77 GiB de VRAM; shard 2 en RAM del host: 10,73 GiB; total aproximado 18,50 GiB combinados.
- Shard GPU IQ3_M: 5,95 GiB de VRAM; cabe en portatiles con GPU de 6 GB; el autor reporta 177,8 tok/s en H200 en esta configuracion.
- GPU recomendadas: H200 (datos del autor), tarjetas de 8-16 GB para Q4_K_M (RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, Apple Silicon con Metal). No disponible informacion para A100/H100 especifica.
- Cabe en consumer GPU: si, tanto en configuracion IQ3_M (6 GB) como Q4_K_M con particion CPU/GPU.
- Opciones de despliegue: llama.cpp (version >= #33626 recomendada por el autor), Ollama, LM Studio.
- Comando de ejemplo: `./llama-server -m Q4_K_M/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-Q4_K_M-00001-of-00002.gguf -ot per_layer_token_embd=CPU -ngl 99 -fa on --jinja -c 16384`.
- Throughput conocido: 177,8 tok/s en H200 con IQ3_M. No disponible para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen4-12B-A3B (este) | ~12B (33,66B pesos completos) | No disponible (ejemplo 16384) | GSM8K 86,67%; HumanEval 88,33% | Apache-2.0 | GGUF en HF |
| Tenet-Qwen4-16B-A3B Compact | No disponible | No disponible | No disponible | No disponible (repo tenet-lab, presumible Apache-2.0) | GGUF, 10,1 GiB |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | No disponible | No disponible | Apache-2.0 | HF |
| Tenet-Qwen3.5-4B | ~4B | No disponible | No disponible | No disponible | GGUF, 2,6 GiB |

Las cifras de modelos comparables no estan detalladas en la informacion proporcionada; solo se dispone de tamano de ficheros GGUF de otras variantes de la misma familia Tenet v4.

## Limitaciones y advertencias

- Los benchmarks publicados son declarados por el autor y figuran como no verificados (`verified: false`).
- El pruning agresivo del 68,75% de expertos puede degradar tareas fuera del dominio de calibracion; no se detallan evaluaciones de robustez ni de conocimiento general.
- La particion PLE/Engram en RAM del host anade dependencia de la memoria RAM y de la implementacion especifica de llama.cpp (`-ot per_layer_token_embd=CPU`); sin esta opcion, la VRAM necesaria crece.
- El ajuste "Unslop" reduce rechazos, pero puede aumentar la probabilidad de responder a solicitudes delicadas; debe revisarse el uso en entornos sensibles.
- No se documentan sesgos conocidos ni evaluaciones multilingues.
- Riesgo de alucinacion: no se proporcionan evaluaciones especificas de fidelidad; al ser un modelo destilado y compactado, conviene añadir verificacion en produccion.
- Licencia Apache-2.0 permite uso comercial, pero el cumplimiento de las obligaciones del modelo base Qwen4-35B-A3B no se detalla en la informacion proporcionada.
- Se requiere llama.cpp reciente (>= #33626) para soportar las opciones del shard MTP y el particionado PLE.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Variantes compactas citadas: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF, https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF, https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF, https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF, https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
