# tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF es una version compactada y cuantizada del modelo Qwen/Qwen3.6-35B-A3B, publicada por tenet-lab. El autor aplica una tecnica propia de poda de expertos MoE (REAP, con calibracion por activaciones) que reduce el modelo de 35,95B a 17,37B parametros totales (un 51,69% menos) eliminando expertos enrutados: pasa de 256 a 112 expertos en las 40 capas del backbone, manteniendo el bloque NextN MTP (blk.40) y el proyector de vision multimodal. El resultado conserva, segun el autor, el 96,5% de la precision de codigo y matematicas del modelo original.

La relevancia practica esta en el despliegue en hardware de consumo: con 3B parametros activos por token y ficheros GGUF calibrados con una matriz de importancia multidominio (prosa, matematicas, AST de Python y diff unificado), el modelo cabe en GPUs de 12-16 GB y en Macs con 16 GB de RAM unificada sin offload por PCIe. El repositorio incluye ademas un ajuste fino orientado a reducir rechazos innecesarios ("Terse-Unslop", con etiquetas de calibracion de falsos rechazos) y soporte de decodificacion especulativa mediante el cabezal MTP.

El modelo se distribuye exclusivamente en formato GGUF para llama.cpp, Ollama y LM Studio, con licencia Apache-2.0 y soporte declarado de ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen3.6-35B-A3B), con bloque NextN MTP y torre de vision multimodal |
| Parametros totales | 16.920.781.952 (16,92B; el autor indica 17,37B tras la compactacion desde 35,95B) |
| Parametros activos | 3B por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (9,74 GiB), CKA-IQ3_M (7,23 GiB); routers en F32, expertos compartidos en Q8_0, proyector de vision en F16 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); incluye mmproj-model-f16.gguf para vision |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) con 40 capas en el backbone y un bloque adicional NextN MTP (blk.40) que actua como drafter para decodificacion especulativa. Sobre esa base, tenet-lab aplica una compactacion REAP (expert pruning) calibrada con activaciones: se eliminan expertos enrutados capa a capa (de 256 a 112 en las 40 capas), guiandose por un perfil empirico de activaciones de 41 bloques (`reap_activation_profile.json`) y un barrido de Pareto recogido en `compact_report.json`. El autor reporta que el proceso se complementa con destilacion forward-KL desde un profesor Top-64.

La cuantizacion es tambien propia ("CKA-GGUF"): los routers de expertos (`ffn_gate_inp`) se mantienen en F32 y las proyecciones de expertos compartidos (`ffn_{gate,up,down}_shexp.weight`) se fijan en Q8_0, con una matriz de importancia (`imatrix.dat`, 172 MB) construida con prosa, matematicas, AST de Python y diff unificado. El ajuste fino "Terse-Unslop v4" apunta a respuestas mas concisas y a una calibracion de falsos rechazos (el autor lo etiqueta como "low-overrefusal" y "false-refusal-calibration"). El proyector de vision se conserva sin deriva en F16 (`mmproj-model-f16.gguf`, 858 MiB).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion y analisis de codigo, con enfasis declarado en AppSec y DevSecOps.
- Razonamiento matematico (GSM8K reportado por el autor).
- Vision multimodal: pipeline `image-text-to-text` con proyector F16 incluido.
- Decodificacion especulativa mediante el cabezal NextN MTP (bloque blk.40).
- Soporte multilingue declarado en ingles, chino y ruso.
- Ajuste "Terse-Unslop": respuestas mas breves y menor tasa de rechazos innecesarios.
- Compatibilidad con llama.cpp, Ollama y LM Studio; etiquetado como compatible con endpoints.
- Soporte de tool calling / function calling: no disponible (no se detalla en la informacion proporcionada).
- Modo de razonamiento explicito: no disponible (no se detalla en la informacion proporcionada).

## Casos de uso

- Asistencia de codigo en estacion local: con 3B parametros activos y un fichero Q4_K_M de 9,74 GiB, el modelo puede ejecutarse en una GPU de 12-16 GB para autocompletado, revision de parches y generacion de tests sin depender de la nube.
- Revision de seguridad de codigo (AppSec): el ajuste esta orientado a DevSecOps y analisis de codigo; encaja en pipelines de revision de pull requests o analisis de diffs, donde la matriz de importancia incluye diffs unificados y AST de Python.
- Despliegue en portatiles y Macs de 16 GB: la variante IQ3_M (7,23 GiB) permite inferencia local en equipos con 10-12 GB de VRAM o Apple Silicon de 16 GB sin offload por PCIe.
- Analisis de imagenes y documentos: al conservar el proyector de vision F16, puede usarse para describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en un flujo image-text-to-text.
- Entornos air-gapped: al distribuirse como GGUF y con recetas y auditoria propias del proyecto, encaja en despliegues sin conexion donde no se puede llamar a APIs externas.
- Decodificacion especulativa de baja latencia: el bloque MTP permite acelerar la generacion en llama.cpp, util en asistentes interactivos con presupuesto de VRAM ajustado.
- Atencion al cliente o asistentes multi-turno en ingles, chino y ruso: el ajuste "Terse-Unslop" reduce respuestas largas y rechazos innecesarios, lo que simplifica el filtrado de salidas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`), medidos en llama.cpp con CUDA y cuantizacion CKA-Q4_K_M:

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| GSM8K | Accuracy (0-shot, CKA-Q4_K_M) | 91,67 | Fuente: Tenet v4 llama.cpp CUDA Benchmark |
| HumanEval | Pass@1 (CKA-Q4_K_M) | 91,67 | Fuente: Tenet v4 llama.cpp CUDA Benchmark |

El autor afirma una retencion del 96,5% de la precision de codigo y matematicas del Qwen3.6-35B-A3B original con Q4_K_M, y del 93,9% con IQ3_M. No se han publicado en la informacion disponible resultados de MMLU, MMLU-Pro u otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estatica estimada: 9,74 GiB con CKA-Q4_K_M (10,46 GB en disco) y 7,23 GiB con CKA-IQ3_M (7,76 GB en disco). El proyector de vision anade 858 MiB si se usa el modo multimodal.
- GPU recomendadas por el autor: 12-16 GB para Q4_K_M (por ejemplo, RTX 4070 Ti / 4080 / 4090 en el rango consumer) y 10-12 GB para IQ3_M.
- Apple Silicon: cabe en Macs con 16 GB de memoria unificada sin offload por PCIe.
- Despliegue: llama.cpp (con soporte CUDA/Metal y kernels MoE propios del proyecto), Ollama y LM Studio; el autor menciona kernels CUDA y Metal `compact-moe` y `quant-snap-lancet`.
- Latencia y throughput: no disponible (no se aportan cifras concretas de tokens por segundo en la informacion proporcionada).
- Aceleracion opcional: decodificacion especulativa con el bloque NextN MTP incluido en el modelo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-16B-A3B-Compact (este) | 16,92B / 3B | no disponible | Apache-2.0 | GGUF | MoE podado con REAP desde Qwen3.6-35B-A3B; vision incluida |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B / 3B | no disponible | no disponible | safetensors (original) | Modelo de partida, sin poda; mayor huella de VRAM |
| Tenet-Qwen4-16B-A3B-Compact v4 | no disponible | no disponible | no disponible | GGUF (10,1 GiB) | Hermano del mismo autor sobre Qwen4 |
| Tenet-Gemma-4-14B-A4B-Compact v4 | no disponible | no disponible | no disponible | GGUF (9,7 GiB) | Hermano del mismo autor sobre Gemma-4 |

Los modelos hermanos del mismo autor (Qwen4-12B, Qwen3.5-4B, Gemma-4-E4B) cubren rangos de VRAM de 2,6 a 10,1 GiB, por lo que este modelo se situa en la franja media-alta del catalogo Tenet v4. No se dispone de datos comparativos de benchmarks frente a esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados (GSM8K y HumanEval) estan marcados como no verificados y proceden del propio autor; deben tratarse como orientativos.
- La poda de expertos (de 256 a 112) implica perdida de capacidad frente al modelo base; el autor reconoce una retencion del 96,5% (Q4_K_M) y del 93,9% (IQ3_M), no del 100%.
- El ajuste "Terse-Unslop" reduce rechazos, lo que puede aumentar el riesgo de respuestas complacientes o de menor cautela en dominios sensibles; conviene revisar su comportamiento en tareas de seguridad.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse la del modelo base sin verificarla.
- Los idiomas declarados son solo en, zh y ru; el rendimiento en castellano no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.6-35B-A3B y conviene comprobar las condiciones del modelo base.
- Al ser un GGUF cuantizado, la precision numerica depende de la cuantizacion elegida; IQ3_M degrada mas que Q4_K_M.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; como cualquier LLM de 3B activos, puede inventar hechos o APIs inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Modelo hermano Qwen4-16B: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo hermano Qwen4-12B: https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
- Modelo hermano Gemma-4-14B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Modelo hermano Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Modelo hermano Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
