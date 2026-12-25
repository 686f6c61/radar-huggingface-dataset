# tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF es una version compactada y cuantizada del modelo mixto Qwen3.6-35B-A3B de Qwen, publicada por el usuario tenet-lab. El autor aplica una tecnica propia de poda de expertos en modelos MoE («Activation-Calibrated REAP MoE Compaction»), reduciendo el modelo de 35,95B a 17,37B parametros totales (-51,69%) mediante la eliminacion de 144 de los 256 expertos enrutados en las 40 capas del backbone, seguida de destilacion forward-KL desde el profesor Top-64 y cuantizacion calibrada con una matriz de importancia multi-dominio (CKA-GGUF).

El resultado mantiene, segun el autor, un 96,5% de la capacidad del Qwen3.6-35B-A3B original en tareas de codigo y matematicas, con 3B de parametros activos por token. Esta disenado para caber en GPU de consumo de 12–16 GB y en Macs Apple Silicon de 16 GB sin offload por PCIe, incluyendo soporte de decodificacion especulativa mediante el borrador NextN MTP y un proyector multimodal de vision intacto (mmproj en F16).

Su relevancia actual reside en la combinacion de tres factores: distribucion en formato GGUF compatible con llama.cpp, Ollama y LM Studio; licencia Apache-2.0; y un enfoque de «terse unslop» y calibracion de falsos rechazos orientado a tareas de DevSecOps, AppSec y programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE compactado (base Qwen3.6-35B-A3B, familia qwen3_5_moe en el ecosistema de llama.cpp), 112 expertos enrutados por capa sobre 40 capas, mas bloque NextN MTP (blk.40) |
| Parametros totales | 16.920.781.952 (~16,9B segun metadatos del Hub); el autor declara 17,37B tras la compaction |
| Parametros activos | 3B por token (A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (10,46 GB), CKA-IQ3_M (7,76 GB); routers ffn_gate_inp en F32 y proyecciones shared_expert en Q8_0 |
| Idiomas soportados | Ingles, chino y ruso (segun campos language de la model card; el Hub no devuelve lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); proyector de vision separado en F16 (mmproj-model-f16.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer de tipo mixto de expertos con 40 capas en el backbone y 256 expertos enrutados por capa, mas un bloque NextN MTP (multi-token prediction) para decodificacion especulativa. Tenet-lab aplica una poda de expertos guiada por activaciones (REAP, con un perfil empirico de 41 bloques) que retiene 112 expertos enrutados por capa, reduciendo los parametros totales un 51,69% mientras mantiene intactos los routers en F32 y las proyecciones del experto compartido en Q8_0. Despues de la poda se aplica destilacion forward-KL desde un profesor Top-64 sobre el mismo backbone, y posteriormente la cuantizacion CKA-GGUF con una matriz de importancia (imatrix.dat) calibrada con texto en prosa, matematicas, AST de Python y diffs unificados.

La cuantizacion no es uniforme: los routers y las proyecciones del experto compartido se mantienen en alta precision para preservar el comportamiento de enrutamiento y las capacidades criticas, mientras que el resto de pesos emplea Q4_K_M o IQ3_M. El repositorio incluye tambien artefactos de reproducibilidad (reap_activation_profile.json, compact_report.json) que documentan los indices de expertos conservados y los scores REAP por capa. La model card menciona adicionalmente un ajuste fino de estilo y calibracion de rechazos («terse unslop», «low-overrefusal», «false-refusal-calibration»), aunque no se detalla la composicion del dataset de ese ajuste.

## Capacidades

- Generacion de texto conversacional (pipeline image-text-to-text con soporte de entrada de imagen y texto).
- Razonamiento y matematicas: el autor reporta un 91,67% de accuracy en GSM8K 0-shot con la cuantizacion CKA-Q4_K_M.
- Generacion de codigo: el autor reporta un 91,67% de Pass@1 en HumanEval con CKA-Q4_K_M.
- Vision: dispone de proyector multimodal separado (mmproj-model-f16.gguf) que, segun la model card, no se modifica respecto al modelo base.
- Decodificacion especulativa via bloque NextN MTP (blk.40) en llama.cpp.
- Multilingue limitado a ingles, chino y ruso segun los metadatos de idioma.
- Orientado a casos de AppSec, DevSecOps y programacion, con etiquetas de «low-overrefusal» y calibracion de falsos rechazos.
- Soporte de tool calling, function calling y uso en agentes: no confirmado en la informacion disponible (los tags no lo declaran).

## Casos de uso

- Asistente de programacion en local: el modelo, con 3B de parametros activos y cuantizacion Q4_K_M de 9,74 GiB, puede ejecutarse en una GPU de 12–16 GB o en un Mac de 16 GB y servir como autocompletado y generacion de codigo en un IDE sin envio de datos a terceros.
- Revision de codigo y analisis de diffs: la matriz de importancia del cuantizador incluye AST de Python y diffs unificados, lo que hace al modelo adecuado para tareas de revision de cambios en pipelines de CI/CD locales.
- Automatizacion de AppSec y DevSecOps: las etiquetas declaran soporte de tareas de appsec y devsecops, y el autor publica el benchmark SecGym-Eval; puede usarse como analizador de hallazgos o de politicas en entornos aislados (air-gapped) donde no se permite salida a la nube.
- Razonamiento matematico de nivel escolar y competicion basica: el 91,67% declarado en GSM8K 0-shot lo hace util para resolucion de problemas matematicos en herramientas educativas o de calculo asistido.
- Inferencia sobre imagenes con texto asociado: la disponibilidad del proyector multimodal permite consultas sobre capturas de pantalla o diagramas tecnicos en flujos de documentacion.
- Despliegue en portatiles y equipos de sobremesa sin GPU dedicada o con GPU de gama media: la variante IQ3_M (7,23 GiB) encaja en GPU de 10–12 GB y en portatiles con memoria unificada, permitiendo asistentes de codigo y analisis de texto offline.
- Prototipado de agentes con decodificacion especulativa: el bloque NextN MTP reduce la latencia en llama.cpp para tareas de generacion larga, aunque el soporte de tool calling no esta confirmado en la informacion disponible.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index del Hub (no verificados):

| Benchmark | Metrica | Valor | Condicion |
|---|---|---|---|
| GSM8K (openai/gsm8k) | Accuracy 0-shot | 91,67 | CKA-Q4_K_M |
| HumanEval (openai_humaneval) | Pass@1 | 91,67 | CKA-Q4_K_M |

El autor declara ademas una retencion del 96,5% de la capacidad del Qwen3.6-35B-A3B original en Q4_K_M y del 93,9% en IQ3_M. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 9,74 GiB (10,46 GB en disco) con CKA-Q4_K_M; 7,23 GiB (7,76 GB en disco) con CKA-IQ3_M; 0,90 GB adicionales para el proyector de vision mmproj-model-f16.gguf.
- GPU recomendadas: 12–16 GB para Q4_K_M (RTX 4070 Ti, RTX 4080, RTX 4090, L40S); 10–12 GB para IQ3_M (RTX 3060 12 GB, RTX 4060 Ti 16 GB, portatiles con GPU de gama media).
- Macs Apple Silicon: 16 GB de memoria unificada para Q4_K_M.
- Cabe en GPU de consumo sin offload por PCIe segun la model card.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (tags gguf, llama.cpp, ollama, lmstudio); el autor indica soporte de llama.cpp CUDA y decodificacion especulativa con NextN MTP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento declarado | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | ~16,9B–17,37B / 3B | No disponible | GSM8K 91,67; HumanEval 91,67 | Apache-2.0 | GGUF |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B / 3B | No disponible | Referencia: el autor declara retencion del 96,5% | Apache-2.0 | Safetensors (Hub) |
| Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF | No disponible / 3B | No disponible | No disponible | Apache-2.0 (segun repositorio del autor) | GGUF |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4 (variantes Q4_K_M e IQ3_M) | Mismo modelo base compactado | No disponible | Retencion 93,9% en IQ3_M | Apache-2.0 | GGUF |

La comparativa con modelos de otros proveedores de tamano similar (por ejemplo, otros MoE de ~15–17B totales y 3B activos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados (GSM8K y HumanEval, 91,67 ambos) no estan verificados y provienen de una ejecucion del propio autor en llama.cpp CUDA; no hay evaluacion independiente ni comparativa en la informacion disponible.
- La poda de expertos y la destilacion introducen una perdida declarada del 3,5% en Q4_K_M y del 6,1% en IQ3_M; el impacto por dominio no esta desglosado.
- Riesgo de alucinacion y de sesgos: no se han publicado analisis de sesgo ni tasas de alucinacion en la informacion disponible.
- La longitud de contexto no se especifica en la model card, por lo que no se puede garantizar el comportamiento en ventanas largas.
- El soporte multilingue declarado se limita a ingles, chino y ruso; no hay confirmacion de rendimiento en castellano.
- El uso comercial esta permitido por la licencia Apache-2.0, pero el modelo hereda cualquier restriccion propia de Qwen3.6-35B-A3B; revisar la licencia del modelo base antes de redistribuir.
- La etiqueta «unslop» y las declaraciones de calibracion de rechazos implican un ajuste de estilo que puede modificar la tasa de respuestas rechazadas respecto al modelo base; conviene evaluar las politicas de seguridad en produccion.
- La model card incluye etiquetas de razonamiento (think) definidas en el modelo base; la gestion de esas etiquetas depende de la configuracion del runtime de llama.cpp.
- El modelo tiene solo 1 like y 8.346 descargas en el Hub en la fecha de consulta, lo que supone una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Repositorio GitHub del autor: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval (dataset): https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Benchmark SecGym-Eval (repositorio): https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Foundry: https://foundry.tenet-lab.org
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variantes del autor: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF, https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF, https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF, https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF, https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
