# tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF es una cuantizacion GGUF de un modelo derivado de Qwen/Qwen3.6-35B-A3B, publicado por tenet-lab. El autor aplica una compactacion MoE calibrada por activaciones (REAP) que reduce los expertos enrutados de 256 a 112 en las 40 capas del backbone, mas la capa NextN MTP `blk.40`, pasando de 35,95B a 17,37B parametros totales (una reduccion del 51,69%) y manteniendo 3B parametros activos por token. Sobre esa base se aplica destilacion forward-KL desde el profesor con top-64 y un ajuste de estilo "terse-unslop" orientado a reducir rechazos falsos.

El resultado es un modelo multimodal (pipeline `image-text-to-text`) con proyector de vision intacto (`mmproj-model-f16.gguf`), soporte de decodificacion especulativa mediante el cabezal MTP y cuantizaciones calibradas con una importance matrix multi-dominio (prosa, matematicas, AST de Python y diffs unificados). El autor declara una retencion del 96,5% de la precision de codigo y matematicas del Qwen3.6-35B-A3B original, con un tamano en disco de 9,74 GiB en Q4_K_M y 7,23 GiB en IQ3_M, lo que permite ejecutarlo en GPUs de consumo de 12-16 GB y en Macs con Apple Silicon de 16 GB.

Es relevante ahora porque propone un patron de compresion de modelos MoE grandes a coste reducido de VRAM sin reentrenamiento completo, empaquetado en formatos listos para llama.cpp, Ollama y LM Studio, con foco declarado en desarrollo, AppSec y DevSecOps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3.6-35B-A3B), con cabezal NextN MTP para decodificacion especulativa y torre de vision multimodal |
| Parametros totales | 17,37B tras compactacion (16.920.781.952 segun metadatos del Hub); base original: 35,95B |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (10,46 GB / 9,74 GiB), CKA-IQ3_M (7,76 GB / 7,23 GiB); proyectores de expertos enrutados en F32 y `shared_expert` en Q8_0; `mmproj` en F16 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos, y le aplica una compactacion REAP (activation-calibrated expert pruning) que elimina expertos enrutados en funcion de un perfil empirico de activaciones de 41 bloques (`reap_activation_profile.json`). Los routers `ffn_gate_inp` se mantienen en F32 y las proyecciones `shared_expert` se fijan en Q8_0 para preservar la fidelidad de enrutamiento. Tras la poda, el autor aplica destilacion forward-KL con top-64 desde el profesor original, de modo que el estudiante compactado recupera parte de la capacidad perdida.

Sobre esa base se aplica un ajuste de comportamiento "terse-unslop" orientado a respuestas concisas y a la calibracion de rechazos falsos (el autor etiqueta el modelo como `low-overrefusal` y `false-refusal-calibration`). Las cuantizaciones se generan con una importance matrix multi-dominio (`imatrix.dat`, 172 MB) que cubre prosa, matematicas, codigo Python y diffs unificados, y se publican como "CKA-GGUF". El cabezal NextN MTP (`blk.40`) se conserva para habilitar decodificacion especulativa en llama.cpp, y el proyector multimodal se distribuye aparte en F16 sin deriva.

## Capacidades

- Generacion de texto conversacional y razonamiento en dominios tecnicos.
- Generacion y edicion de codigo, con enfasis declarado en tareas de programacion y AppSec.
- Razonamiento matematico (GSM8K reportado en 91,67% de exactitud en 0-shot con CKA-Q4_K_M).
- Capacidades multimodales de imagen a texto mediante el proyector `mmproj-model-f16.gguf`.
- Soporte de decodificacion especulativa con el cabezal NextN MTP.
- Multilinguee limitado: ingles, chino y ruso.
- Calibracion de rechazos falsos ("low-overrefusal"), pensada para reducir negativas innecesarias en tareas legitimas.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia de programacion en portatil: con 9,74 GiB en Q4_K_M cabe en GPUs de 12-16 GB y en Macs de 16 GB, por lo que sirve como copiloto local de codigo sin depender de la nube.
- Revision de seguridad de codigo (AppSec/DevSecOps): el autor enfoca el modelo a tareas de analisis de codigo y auditoria; su tamano permite integrarlo en pipelines locales o air-gapped donde no se pueden enviar repositorios a servicios externos.
- Generacion de parches y diffs: la importance matrix incluye diffs unificados y AST de Python, lo que indica calibracion especifica para tareas de edicion de codigo y generacion de parches.
- Razonamiento matematico asistido: con 91,67% en GSM8K en 0-shot, es util para resolver problemas aritmeticos y explicar el paso a paso en entornos educativos o de prototipado.
- Procesamiento de imagenes con texto asociado: el proyector multimodal permite tareas de descripcion de imagenes, extraccion de texto de capturas y preguntas sobre imagenes tecnicas.
- Despliegue en edge con Ollama o LM Studio: al estar en GGUF y soportar llama.cpp, se puede servir localmente en equipos de desarrollo sin GPU dedicada de gama alta.
- Analisis de documentos tecnicos multilingues en ingles, chino y ruso, dentro de esos tres idiomas unicamente.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Metrica | Valor | Configuracion |
|---|---|---|---|
| GSM8K | Accuracy (0-shot) | 91,67 | CKA-Q4_K_M |
| HumanEval | Pass@1 | 91,67 | CKA-Q4_K_M |

Fuente: "Tenet v4 llama.cpp CUDA Benchmark". No se han publicado en la informacion disponible resultados de MMLU, MMMU ni otros benchmarks, ni comparativas directas con el modelo base en la model card.

## Requisitos de hardware

- VRAM estimada: 9,74 GiB en CKA-Q4_K_M y 7,23 GiB en CKA-IQ3_M; el proyector de vision anade 858 MiB si se usa.
- GPU recomendadas: 12-16 GB para Q4_K_M; 10-12 GB para IQ3_M.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4080) y en Macs con Apple Silicon de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; el autor menciona ejecucion sin offload por PCIe.
- Latencia y throughput: no disponibles; el autor indica soporte de decodificacion especulativa via NextN MTP, pero no publica cifras de tokens por segundo.
- Repositorio completo: 35,5 GB (incluye todas las cuantizaciones y ficheros auxiliares).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tenet-Qwen3.6-16B-A3B-Compact v4 | 17,37B | 3B | no disponible | Apache-2.0 | GGUF | Poda REAP + destilacion KL; vision via mmproj |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B | no disponible | no disponible | no disponible en la informacion | safetensors (presumible) | Modelo original sin compactar |
| Tenet-Qwen4-16B-A3B-Compact v4 | no disponible | no disponible | no disponible | no disponible | GGUF (10,1 GiB) | Otro modelo de la misma familia Tenet |
| Tenet-Gemma-4-14B-A4B-Compact v4 | no disponible | no disponible | no disponible | no disponible | GGUF (9,7 GiB) | Alternativa de la misma familia sobre Gemma-4 |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Los benchmarks declarados (GSM8K y HumanEval al 91,67%) no estan verificados (`verified: false`) y proceden del propio autor.
- La compactacion de expertos puede degradar capacidades no medidas; el autor solo reporta retencion del 96,5% en codigo y matematicas, no en otros dominios.
- Idiomas limitados a ingles, chino y ruso; no se garantiza un rendimiento adecuado en castellano.
- La longitud de contexto no esta documentada en la informacion disponible.
- Riesgo de alucinacion no cuantificado; el ajuste "unslop" y la reduccion de rechazos falsos pueden aumentar la probabilidad de respuestas afirmativas ante peticiones dudosas.
- Licencia Apache-2.0 en el modelo derivado, pero conviene verificar la licencia del modelo base Qwen3.6-35B-A3B antes de uso comercial, ya que no aparece en la informacion proporcionada.
- La model card contiene enlaces promocionales y de pago (AppSec Pro Pack, creditos de GPU); no son requisitos tecnicos del modelo.
- El repositorio incluye ficheros auxiliares de reproducibilidad (`imatrix.dat`, perfiles REAP) que no son necesarios para la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Foundry: https://foundry.tenet-lab.org
