# tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4 es una versión compactada y cuantizada del modelo Qwen3.6-35B-A3B de Alibaba, publicada por tenet-lab. El proceso reduce los parámetros totales de 35,95B a 17,37B (una merma del 51,69%) mediante una técnica de compactación MoE denominada REAP (calibrada por activaciones), complementada con destilación por forward-KL desde el profesor Top-64 y una cuantización CKA-GGUF adaptada a la tarea. El resultado es un modelo que conserva, según el autor, el 96,5% de la precisión original en código y matemáticas.

La relevancia del modelo reside en su perfil de despliegue: con 3B de parámetros activos por token y un archivo Q4_K_M de 9,74 GiB, cabe en GPUs de consumo de 12–16 GB y en Macs con Apple Silicon de 16 GB sin necesidad de offload por PCIe. Mantiene además el proyector de visión multimodal intacto (mmproj-model-f16.gguf) y el soporte de decodificación especulativa NextN MTP, lo que lo hace interesante para entornos de borde, estaciones de trabajo locales y escenarios con requisitos de privacidad.

El modelo se distribuye exclusivamente en formato GGUF para llama.cpp, Ollama y LM Studio, con licencia Apache 2.0. Los idiomas declarados en la model card son inglés, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP NextN; compactación REAP |
| Parametros totales | 16.920.781.952 (≈16,92B; el autor reporta 17,37B tras compactación) |
| Parametros activos | 3B por token (A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa -c 16384) |
| Tipos de cuantizacion | CKA-Q4_K_M (9,74 GiB / 10,46 GB) y CKA-IQ3_M (7,23 GiB / 7,76 GB); routers en F32 y shared_expert en Q8_0 |
| Idiomas soportados | en, zh, ru (segun model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); incluye mmproj-model-f16.gguf para visión |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer MoE con 256 expertos enrutados por capa y una capa NextN MTP para decodificación especulativa. La compactación REAP reduce los expertos enrutados de 256 a 112 en las 40 capas del backbone (más el bloque MTP blk.40), guiándose por un perfil de activaciones empírico de 41 bloques (reap_activation_profile.json). Sobre esa poda se aplica destilación por forward-KL con el profesor Top-64 para recuperar capacidad, y una cuantización CKA-GGUF calibrada con una importance matrix multdominio (prosa, matemáticas, AST de Python y diffs unificados).

La innovación técnica principal es la combinación de poda MoE consciente de activaciones con destilación KL y cuantización calibrada, que evita el colapso típico de la poda ingenua: el ablation del autor muestra que una poda naive a 96 expertos sin perfil ni KD cae a un 24,17% de macro media, frente al 91,67% del Compact-v4. Los routers ffn_gate_inp se mantienen en F32 y las proyecciones shared_expert en Q8_0 para preservar la estabilidad del enrutamiento. El proyector de visión se conserva sin alteraciones en F16.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos.
- Generación de código y tareas de AppSec (el autor etiqueta el modelo como orientado a coding y appsec).
- Matemáticas y resolución de problemas cuantitativos (GSM8K 0-shot reportado).
- Visión y image-text-to-text mediante el proyector mmproj-model-f16.gguf.
- Decodificación especulativa NextN MTP para acelerar la inferencia.
- Modo "terse-unslop": respuestas concisas, sin relleno conversacional (según la denominación del autor).
- Soporte multilingüe limitado a inglés, chino y ruso según la model card.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en estación de trabajo local: con 3B activos y 9,74 GiB en Q4_K_M, el modelo cabe en una RTX 4080/4090 o en un Mac de 16 GB y permite autocompletado, refactorización y revisión de parches sin enviar código a la nube.
- Revisión de seguridad de aplicaciones (AppSec): el autor orienta el modelo a este dominio, por lo que puede usarse para triaje de hallazgos, análisis de diffs y generación de parches en pipelines internos con datos sensibles.
- Análisis de capturas y diagramas: gracias al proyector de visión conservado, puede procesar imágenes junto a texto para documentar interfaces, leer diagramas de arquitectura o extraer información de capturas de pantalla.
- Despliegue en borde o air-gapped: al no requerir offload por PCIe y distribuirse en GGUF, encaja en portátiles con GPU de 10–12 GB (variante IQ3_M) para entornos sin conectividad.
- Prototipado rápido con Ollama o LM Studio: el comando `ollama run hf.co/...:Q4_K_M` permite tener el modelo operativo en minutos para pruebas de concepto y evaluación interna.
- Servicio de inferencia con llama-server: el soporte de decodificación especulativa NextN MTP y la ventana configurable (el ejemplo usa 16k) permiten montar un endpoint compatible con la API de OpenAI para aplicaciones conversacionales.
- Generación aumentada por recuperación (RAG) local: con contexto de 16k configurable y bajo consumo de VRAM, es viable indexar documentación interna y responder con recuperación en una sola máquina.

## Benchmarks y rendimiento

Datos declarados por el autor (llama.cpp CUDA, temp=0, modo no-thinking, sin solapamiento con el split de test):

| Checkpoint | Expertos | GGUF estático | GSM8K (0-shot) | HumanEval (pass@1) | Media macro | Retención vs 35B | WikiText-2 PPL |
|---|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (Q4_K_M) | 256 | 19,13 GiB | 93,33% | 96,67% | 95,00% | 100,0% | 6,72 ± 0,12 |
| Compact-v4 CKA-Q4_K_M | 112 | 9,74 GiB | 91,67% | 91,67% | 91,67% | 96,5% | 9,04 ± 0,17 |
| Compact-v4 CKA-IQ3_M | 112 | 7,23 GiB | 88,33% | 90,00% | 89,17% | 93,9% | 9,34 ± 0,18 |
| Ablación: poda naive (Q4_K_M, sin perfil ni KD) | 96 | 8,57 GiB | 8,33% | 40,00% | 24,17% | 25,4% | 37,03 ± 0,82 |

Los resultados del model-index (GSM8K 91,67% y HumanEval 91,67% en CKA-Q4_K_M) coinciden con la tabla anterior. No se han publicado otros benchmarks (MMLU, MMLU-Pro, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9,74 GiB para CKA-Q4_K_M y 7,23 GiB para CKA-IQ3_M; añadir 0,90 GB si se carga el proyector de visión.
- GPU recomendadas: RTX 4080/4090 (16–24 GB) para Q4_K_M con contexto amplio; RTX 3060 12 GB o RTX 4070 para Q4_K_M con contexto moderado; GPUs de 10–12 GB para IQ3_M.
- Cabe en GPU de consumo: sí, en el rango de 12–16 GB según el autor, y en Macs con Apple Silicon de 16 GB.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio; también la CLI tenet-lab para inspección y compactación.
- Latencia y throughput: no disponible en la información proporcionada; el autor no publica tokens por segundo.
- Decodificación especulativa NextN MTP soportada, lo que puede mejorar el throughput en llama.cpp sin datos concretos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | GSM8K | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Tenet-Qwen3.6-16B-A3B Compact v4 (Q4_K_M) | 17,37B (16,92B safetensors) | 3B | no disponible (ejemplo 16k) | 91,67% | 91,67% | Apache 2.0 | GGUF |
| Qwen3.6-35B-A3B (Q4_K_M) | 35,95B | 3B | no disponible | 93,33% | 96,67% | Apache 2.0 | GGUF |
| Tenet Compact v4 (IQ3_M) | 17,37B | 3B | no disponible | 88,33% | 90,00% | Apache 2.0 | GGUF |
| Poda naive del mismo base | 96 expertos | no disponible | no disponible | 8,33% | 40,00% | Apache 2.0 | GGUF |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index); tómense como orientativos.
- La compactación REAP reduce la diversidad de expertos: aunque retiene el 96,5% en código y matemáticas, puede degradar dominios no cubiertos por la importance matrix (prosa, matemáticas, Python y diffs).
- El aumento de perplejidad en WikiText-2 (9,04 frente a 6,72 del modelo base) indica una pérdida medible en modelado de lenguaje general.
- Idiomas limitados a inglés, chino y ruso según la model card; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad ni de sesgos.
- El autor comercializa un add-on "AppSec Pro v4" de pago; verificar qué funcionalidades quedan cubiertas por la licencia Apache 2.0 del modelo publicado.
- El repositorio ocupa 35,5 GB e incluye artefactos de reproducibilidad (imatrix.dat, perfiles REAP, informes); conviene descargar solo los GGUF necesarios.
- El contexto máximo no se documenta en la información disponible; el ejemplo de llama-server usa 16k, pero no debe asumirse como límite oficial.
- La model card está truncada en la información proporcionada; pueden existir restricciones o instrucciones adicionales no recogidas aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web de Tenet Lab: https://tenet-lab.org
- Colección Tenet v4 en Hugging Face: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- CLI tenet-lab en PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
