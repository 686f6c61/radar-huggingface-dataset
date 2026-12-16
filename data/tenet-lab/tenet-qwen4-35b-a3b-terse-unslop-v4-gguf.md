# tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF es una cuantizacion GGUF de un ajuste fino del modelo MoE Qwen/Qwen4-35B-A3B, publicada por tenet-lab bajo licencia Apache-2.0. El modelo base tiene 56.376.690.560 parametros totales con 3B activos por token (arquitectura MoE), y esta orientado a despliegue en entornos con recursos limitados mediante una division entre pesos en GPU y una tabla dispersa PLE/Engram en RAM del host.

La propuesta tecnica se centra en tres ejes: compresion de modelos (etiquetas reap-hope, model-compression, cka-gguf), calibracion de rechazos falsos (low-overrefusal, false-refusal-calibration) y uso en seguridad de aplicaciones y DevSecOps (appsec, devsecops). El pipeline declarado es image-text-to-text, por lo que incluye soporte de vision mediante proyector multimodal.

El repositorio ocupa 62,9 GB e incluye shards GGUF en cuantizaciones Q4_K_M, IQ3_M, IQ4_NL y un proyector mmproj. Es relevante ahora porque permite ejecutar un MoE de 35B activos con 3B activos en GPUs de consumo mediante llama.cpp y Ollama, con un reparto GPU/CPU documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen/Qwen4-35B-A3B) con proyector multimodal |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 16384) |
| Tipos de cuantizacion | Q4_K_M, IQ3_M, IQ4_NL, Q8_0 (shard shexp) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (base_model_relation: finetune) del Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). La variante publicada aplica una compresion calibrada por activaciones denominada CKA-GGUF, con recetas REAP para compactacion de expertos. El empaquetado separa los pesos MoE puros en GPU (shard 1, 20,60 GiB) de una tabla dispersa PLE/Engram en RAM del host (shard 2, 10,73 GiB, cuantizacion IQ4_NL mediante -ot per_layer_token_embd=CPU). El total CKA-Q4_K_M ocupa 31,33 GiB.

El ajuste "Terse-Unslop" apunta a reducir respuestas verbosas y recalibrar rechazos falsos (low-overrefusal, false-refusal-calibration), orientado a tareas de AppSec y DevSecOps. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. El modelo base incluye un modulo MTP (multi-token prediction) en el bloque blk.40, cuantizado en Q8_0.

## Capacidades

- Generacion de texto conversacional (pipeline conversational).
- Razonamiento con modo thinking activable (--reasoning on/off) y cadenas de razonamiento largas.
- Generacion de codigo: HumanEval Pass@1 de 91,67% en CKA-Q4_K_M.
- Matematicas: GSM8K 0-shot con 100,00% en CKA-Q4_K_M.
- Vision: pipeline image-text-to-text con proyector mmproj incluido.
- Soporte de cuantizacion calibrada por activaciones (CKA) y compactacion REAP de expertos.
- Orientado a seguridad de aplicaciones y DevSecOps (etiquetas appsec, devsecops).
- Compatible con endpoints y con llama.cpp, Ollama y LM Studio.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Revision de codigo en pipelines de CI/CD: el modelo puede integrarse en flujos DevSecOps para analizar diffs y detectar patrones inseguros, aprovechando su ajuste orientado a AppSec y su cuantizacion Q4_K_M de 31,33 GiB con reparto GPU/CPU.
- Asistente de seguridad en entornos air-gapped: al ejecutarse con llama.cpp y pesos GGUF locales, permite auditorias de repositorios sin conexion externa, coherente con la propuesta de tenet audit.
- Generacion de pruebas y codigo en produccion: con HumanEval Pass@1 de 91,67%, es adecuado para autocompletado y generacion de funciones en editores y pipelines, ejecutandose en una GPU de consumo mas RAM del host.
- Analisis de capturas y diagramas tecnicos: gracias al pipeline image-text-to-text y al proyector mmproj, puede interpretar imagenes de arquitectura o capturas de pantalla en flujos de documentacion tecnica.
- Razonamiento matematico y verificacion de calculos: con GSM8K al 100% en 0-shot, sirve para tareas de resolucion de problemas y comprobacion de resultados en modo thinking.
- Despliegue en estaciones de trabajo con VRAM limitada: el reparto GPU Backbone + CPU PLE/Engram permite ejecutar un MoE de 56B totales en GPUs de 24 GB con RAM del host, util para prototipado local.
- Reduccion de rechazos innecesarios en asistentes tecnicos: la calibracion low-overrefusal esta pensada para casos donde el modelo debe responder a consultas legitimas de seguridad sin rechazos falsos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en CKA-Q4_K_M con llama-server CUDA:

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K | Accuracy (0-shot, CKA-Q4_K_M) | 100,00% |
| HumanEval | Pass@1 (CKA-Q4_K_M) | 91,67% |
| WikiText-2 | Perplejidad (PPL) | 2,4406 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni verificacion independiente de estas cifras.

## Requisitos de hardware

- VRAM estimada: 20,60 GiB en GPU para el shard 1 Q4_K_M, mas 10,73 GiB en RAM del host para el shard 2 (total CKA-Q4_K_M: 31,33 GiB).
- Configuracion minima recomendada: GPU con 24 GB de VRAM (RTX 3090, RTX 4090) y al menos 12 GB de RAM libre del host.
- GPUs de datacenter: A100, H100 o similares permiten cargar mas capas en GPU y reducir la dependencia de RAM.
- No cabe integramente en GPUs de consumo de 16 GB o menos con esta cuantizacion; el autor remite a variantes Compact/Edge de modelos mas pequenos para esos casos.
- Opciones de despliegue: llama.cpp (>= build #33626), llama-server, Ollama, LM Studio.
- Parametros de ejecucion recomendados: -ngl 99 -fa on --jinja -c 16384, con -ot per_layer_token_embd=CPU para el reparto.
- Muestreo: con thinking activado, temperature 1.0, top_p 0.95, top_k 20 y repeat_penalty 1.0; con thinking desactivado, temperature 0.7, top_p 0.8, top_k 20, repeat_penalty 1.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF | 56,38B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Ajuste AppSec con reparto GPU/CPU |
| Qwen/Qwen4-35B-A3B (base) | 56,38B totales / 3B activos | no disponible | Apache-2.0 | safetensors | Modelo base sin cuantizar |
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF | no disponible | no disponible | Apache-2.0 | GGUF | Variante compacta (~10,1 GiB GPU) del mismo autor |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | no disponible | no disponible | no disponible | GGUF | Alternativa de otro modelo base (~9,7 GiB GPU) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (verified: false).
- El modelo esta cuantizado en Q4_K_M e inferiores; la perdida de precision frente al base en safetensors no esta cuantificada en la informacion disponible.
- Requiere llama.cpp en una build concreta (>= #33626) y el parametro -ot per_layer_token_embd=CPU; configuraciones distintas pueden degradar el rendimiento.
- El uso de repeat_penalty mayor que 1.0 desestabiliza el razonamiento largo segun el autor y puede provocar bucles de hasta 64k tokens en GPQA y MMLU-Pro.
- La longitud de contexto maxima no esta documentada; el ejemplo usa 16384 tokens.
- No se documentan los idiomas soportados ni sesgos conocidos.
- El ajuste "Unslop" reduce rechazos, lo que puede aumentar el riesgo de respuestas a consultas sensibles; debe evaluarse en produccion.
- La licencia Apache-2.0 permite uso comercial, pero el ajuste fino y las recetas REAP/CKA provienen de tenet-lab y no se detalla su soporte a largo plazo.
- El repositorio de 62,9 GB incluye multiples cuantizaciones; debe descargarse solo el shard necesario.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
