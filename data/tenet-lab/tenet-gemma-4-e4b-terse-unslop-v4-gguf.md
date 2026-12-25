# tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF es una cuantización GGUF publicada por tenet-lab del modelo base google/gemma-4-E4B-it (Apache-2.0), calibrada con la técnica de "subspace surgery" Terse-Unslop de Stage-1 Lancet (preset terse-think), con una importancia matrix de 10 bloques en múltiples dominios y un proyector de visión multimodal sin modificar (mmproj-model-f16.gguf). El objetivo es un modelo pequeño apto para edge computing con muy pocos rechazos falsos, calibración de refusals y orientado a tareas de programación y AppSec.

Con 7.518.069.290 parámetros totales (metadatos del Hub), el modelo está pensado para entornos con 6–8 GB de VRAM o memoria unificada: portátiles, Apple Silicon y móviles mediante PocketPal. Incluye un ladder de cuantizaciones (CKA-Q4_K_M, CKA-Q8_0 y CKA-IQ4_XS) con pesos entre 4,72 y 7,45 GiB y rendimientos declarados de hasta 90,83% de media macro entre GSM8K y HumanEval.

La relevancia actual reside en la combinación de licencia Apache-2.0, soporte multimodal (image-text-to-text vía mmproj) y cuantizaciones compactas que lo integran en herramientas estándar (llama.cpp, Ollama, LM Studio), además de la publicación de dos informes con DOI (v4 paper y systems report) documentando el pipeline de compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B, con Per-Layer Embeddings PLE en 42 capas); decodificacion mediante llama.cpp |
| Parametros totales | 7.518.069.290 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (4,97 GiB), CKA-Q8_0 (7,45 GiB), CKA-IQ4_XS (4,72 GiB); proyector de visión en F16 (944,5 MiB) |
| Idiomas soportados | inglés (etiqueta `en` en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con `imatrix.dat` y `mmproj-model-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo deriva de google/gemma-4-E4B-it y conserva su arquitectura de transformer multimodal con Per-Layer Embeddings (PLE) en 42 capas (proyecciones `embed_tokens_per_layer`, `per_layer_input_gate` y `per_layer_projection`). Sobre este base, tenet-lab aplica Stage-1 Lancet Terse-Unslop mediante subspace surgery con `--preset terse-think`, manteniendo 0,0 de deriva PLE en las 42 capas. La cuantización se realiza con una importancia matrix (`imatrix.dat`) de 10 bloques y múltiples dominios que cubre prosa, matemáticas, AST de Python y diff unificados; la cabeza de salida, los embeddings de tokens y las proyecciones PLE quedan protegidas durante el proceso.

El proyector de visión se mantiene en F16 sin modificar (`mmproj-model-f16.gguf`) para preservar la capacidad image-text-to-text del modelo base. Los ficheros acompañantes `tenet_report.json` y `lancet_recipe.json` documentan la receta de compresión y la trazabilidad tamper-evident. No se dispone de información sobre datos de entrenamiento adicionales, RLHF/DPO o el volumen de tokens utilizados en la etapa de calibración.

## Capacidades

- Generación de texto conversacional y razonamiento, con la etiqueta "terse-think" mencionada en la receta (preset de etiquetas think reducidas).
- Generación de código: la model card reporta Pass@1 de 91,67% en HumanEval (CKA-Q4_K_M y CKA-Q8_0) y 96,67% en CKA-IQ4_XS.
- Razonamiento matemático: 83,33% en GSM8K con CKA-Q4_K_M, 86,67% con CKA-Q8_0 y 85,00% con CKA-IQ4_XS.
- Capacidad multimodal image-text-to-text mediante el proyector de visión F16 incluido.
- Orientación específica a AppSec y DevSecOps (etiquetas `coding`, `appsec`, `devsecops` en la model card).
- Calibración de rechazos: etiquetas `low-overrefusal` y `false-refusal-calibration` indican un ajuste para reducir rechazos falsos.
- Despliegue en llama.cpp, Ollama, LM Studio y PocketPal (etiquetas del repositorio).
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en portátiles con 6–8 GB de VRAM: los pesos CKA-Q4_K_M (4,97 GiB) y CKA-IQ4_XS (4,72 GiB) permiten ejecutar el modelo localmente en GPUs de consumo, manteniendo GSM8K por encima del 83% y HumanEval por encima del 91%.
- Asistente de código en IDE con llama.cpp u Ollama: la combinación de HumanEval ~91,67% y compatibilidad directa con GGUF facilita integrarlo como servidor local de completado y revisión de código.
- Revisión de seguridad y análisis de parches en pipelines DevSecOps: las etiquetas `appsec` y `devsecops`, junto con el imatrix construido con diffs unificados y AST de Python, apuntan a un uso en revisiones automáticas de cambios y generación de explicaciones de vulnerabilidades.
- Inferencia en móvil con PocketPal: la cuantización CKA-IQ4_XS (4,72 GiB) está etiquetada como recomendada para PocketPal y dispositivos edge de 6 GB.
- Aplicaciones multimodales en edge: el proyector mmproj-f16 permite pasar imágenes junto a texto (pipeline image-text-to-text) para tareas de descripción, extracción de información de capturas o documentos en dispositivos sin GPU dedicada.
- Calibración de refusals en asistentes empresariales: el ajuste Terse-Unslop y la etiqueta `false-refusal-calibration` reducen rechazos indebidos en flujos de atención o soporte, lo que encaja con el objetivo declarado de gobernanza Apache-2.0 para empresas en US/EU.
- Prototipado rápido de agentes conversacionales multi-turno en Ollama/LM Studio: no requiere dependencias propietarias y se carga como GGUF estándar con el `imatrix.dat` y la receta como artefactos de auditoría.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index y model card;Verified=false en el model-index). Evaluados en llama.cpp CUDA con `temp=0` y `--reasoning off`.

| Fichero | Cuantización | Huella | GSM8K (0-shot) | HumanEval (pass@1) | Media macro | Rendimiento (H200, 1 slot) |
|---|---|---|---|---|---|---|
| Tenet-Gemma-4-E4B-Terse-Unslop-v4-Q4_K_M.gguf | CKA-Q4_K_M | 4,97 GiB | 83,33% | 91,67% | 87,50% | 72,1 tok/s |
| Tenet-Gemma-4-E4B-Terse-Unslop-v4-Q8_0.gguf | CKA-Q8_0 | 7,45 GiB | 86,67% | 91,67% | 89,17% | 72,1 tok/s |
| Tenet-Gemma-4-E4B-Terse-Unslop-v4-IQ4_XS.gguf | CKA-IQ4_XS | 4,72 GiB | 85,00% | 96,67% | 90,83% | 69,9 tok/s |
| mmproj-model-f16.gguf | F16 | 944,5 MiB | — | — | — | — |
| imatrix.dat | imatrix | 8,87 MB | — | — | — | — |

No se han publicado en la información disponible resultados de MMLU, benchmarks multilingües ni evaluaciones independientes verificadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,72 GiB (CKA-IQ4_XS), 4,97 GiB (CKA-Q4_K_M) y 7,45 GiB (CKA-Q8_0), más 944,5 MiB si se carga el proyector de visión F16; hay que añadir la memoria del contexto KV correspondiente a la longitud de contexto efectiva (no disponible).
- GPUs recomendadas: la model card reporta throughput de 72,1 tok/s (Q4_K_M y Q8_0) y 69,9 tok/s (IQ4_XS) en H200 con un slot. La matriz de hardware recomendada por el autor es: 6–8 GB de portátil/Mac para Q4_K_M, 10–16 GB de Mac/estación de trabajo para Q8_0, y 6 GB edge/móvil para IQ4_XS.
- Compatibilidad con GPU de consumo: sí; el autor recomienda explícitamente portátiles de 6–8 GB y Apple Silicon, además de móviles vía PocketPal. No se indican modelos concretos de GPU de consumo (RTX, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y PocketPal, según las etiquetas y la model card.
- Latencia y throughput estimados: los valores publicados son de H200 con 1 slot (ver tabla de benchmarks). No se proporcionan cifras de latencia p95, TTFT ni throughput en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF | 7.518.069.290 | no disponible | GSM8K 83,33–86,67%, HumanEval 91,67–96,67% (según cuantización) | Apache-2.0 | HF (tenet-lab), GGUF |
| google/gemma-4-E4B-it (base) | no disponible en la información | no disponible | no disponible | Apache-2.0 | HF (google) |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF | no disponible | no disponible | no disponible | no disponible | HF (tenet-lab) |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | no disponible | no disponible | no disponible | no disponible | HF (tenet-lab) |

La información disponible solo aporta cifras propias del modelo; no hay datos comparativos de los modelos de referencia ni de terceros de la misma categoría para construir una comparativa cuantitativa.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran con `verified: false` en el model-index; no consta validación independiente.
- Idioma: la model card solo declara inglés (`language: en`). El comportamiento en castellano u otros idiomas no está documentado.
- La cuantización reduce el tamaño del modelo respecto al base en BF16; las métricas de cuantizaciones concretas pueden variar en dominios distintos a GSM8K/HumanEval, especialmente con IQ4_XS.
- Aunque la receta se denomina "Terse-Unslop" y el autor destaca `false-refusal-calibration`, no se publican tasas de rechazo, tasas de alucinación ni evaluaciones de seguridad específicas; conviene auditar dichos comportamientos antes de producción.
- La licencia Apache-2.0 no restringe el uso comercial, pero el modelo base google/gemma-4-E4B-it también es Apache-2.0 según la model card; verificar términos de la distribución base en el repositorio de Google por si hubiera condiciones adicionales no reflejadas en esta ficha.
- No se publica longitud de contexto, soporte de tool calling ni comportamiento de agentes en la información disponible; no se deben asumir estas capacidades sin evaluación propia.
- El proyector de visión se distribuye como fichero separado (`mmproj-model-f16.gguf`); sin él, la capacidad image-text-to-text no está disponible y el pipeline efectivo es text-generation.
- No hay datos sobre sesgos, toxicidad o robustez adversarial específicos de esta cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Colección HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- DOI v4 paper: https://doi.org/10.5281/zenodo.24945467
- DOI systems report: https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry (recetas REAP y auditoría): https://foundry.tenet-lab.org
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Qwen4-16B Compact: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Qwen4-12B UltraCompact: https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
- Qwen3.6-16B Compact: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Gemma-4-14B A4B Compact: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Perfil Hugging Face de tenet-lab: https://huggingface.co/tenet-lab
