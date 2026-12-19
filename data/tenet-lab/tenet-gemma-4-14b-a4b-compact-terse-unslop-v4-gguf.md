# tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF es una version compactada y cuantizada del modelo multimodal `google/gemma-4-26B-A4B-it` (licencia Apache-2.0), publicada por el laboratorio independiente tenet-lab. El modelo parte de una arquitectura MoE (Mixture of Experts) de 25,81B parametros con 4B activos por token y aplica una compactacion REAP (expert pruning) que reduce los expertos enrutados de 128 a 72 en las 30 capas, dejando el modelo en 15,81B parametros totales (-38,74%) y unos 15,24B segun los metadatos del Hub. Ademas, incorpora un ajuste fino con destilacion forward-KL desde el profesor original y una calibracion "Terse-Unslop" orientada a reducir rechazos innecesarios (false refusals).

El resultado es un modelo de ~15,8B parametros con ~4B activos por token, pensado para ejecutarse en GPUs de 12-16 GB y Macs con Apple Silicon de 16 GB sin offload por PCIe, manteniendo el proyector de vision multimodal intacto (`mmproj-model-f16.gguf`). Se distribuye unicamente en formato GGUF con cuantizaciones calibradas mediante imatrix (CKA-GGUF), lo que permite desplegarlo con llama.cpp, Ollama y LM Studio. Su relevancia actual radica en ofrecer una alternativa Apache-2.0 de peso reducido para cargas de codigo, matematicas y analisis de imagenes en entornos con restricciones de VRAM y requisitos de gobernanza empresarial en EE. UU. y la UE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con vision multimodal; 30 capas, 72 expertos enrutados por capa tras compactacion REAP (original: 128) |
| Parametros totales | 15.236.790.926 (~15,24B) segun metadatos del Hub; la model card indica 15,81B tras compactacion desde 25,81B |
| Parametros activos | ~4B por token (top-8 expertos activos, etiqueta A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (9,66 GiB), CKA-IQ3_M (7,37 GiB); routers en F32 y proyecciones densas GeGLU en Q8_0; proyector vision en F16 (1,11 GiB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE multimodal de `google/gemma-4-26B-A4B-it`: 30 capas con enrutamiento por token hacia un subconjunto de expertos (top-8 activos, ~4B parametros activos). Sobre esa base, tenet-lab aplica una compactacion REAP (Reap-Hope) guiada por activaciones y sin padding: los expertos enrutados pasan de 128 a 72 en todas las capas, lo que reduce el total de 25,81B a 15,81B parametros. Tras la poda, el modelo se ajusta mediante destilacion forward-KL desde el profesor original usando top-64, lo que preserva el comportamiento del modelo base pese a la perdida de expertos.

La cuantizacion se realiza con CKA-GGUF e imatrix calibrada, manteniendo los routers de las 30 capas (`router.proj`, `per_expert_scale`, `ffn_gate_inp`) en F32 y las proyecciones densas GeGLU (`blk.*.ffn_{gate,up,down}.weight`) en Q8_0 para evitar degradacion en el enrutamiento. El proyector de vision multimodal se conserva sin tocar en F16 (`mmproj-model-f16.gguf`, 1,11 GiB). El ajuste "Terse-Unslop v4" esta orientado a reducir rechazos falsos (false-refusal calibration) y a producir respuestas mas concisas, segun la nomenclatura del autor. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con modo conversacional (`conversational`).
- Razonamiento matematico y resolucion de problemas (GSM8K 0-shot reportado en 95,00%-96,67%).
- Generacion de codigo (HumanEval pass@1 reportado en 96,67%).
- Capacidades multimodales de imagen a texto (`image-text-to-text`) mediante el proyector de vision F16.
- Enfoque en tareas de seguridad de aplicaciones (AppSec) y DevSecOps, segun las etiquetas del autor.
- Calibracion de rechazos ("low-overrefusal", "false-refusal-calibration"): el autor indica que reduce negativas innecesarias.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; no disponible para otros idiomas.
- Modo de razonamiento: la model card menciona ejecucion con `--reasoning off` en los benchmarks, lo que sugiere que el modelo base soporta un modo de razonamiento, pero no se detalla en la informacion disponible.

## Casos de uso

- Asistente de codigo en estaciones de trabajo con GPU de 12-16 GB: el modelo cabe en Q4_K_M (9,66 GiB) o IQ3_M (7,37 GiB) y puede ejecutarse con llama.cpp u Ollama sin offload por PCIe, lo que lo hace adecuado para entornos de desarrollo con VRAM limitada.
- Revision de codigo y analisis de seguridad de aplicaciones (AppSec): las etiquetas del autor y el ajuste "Terse-Unslop" apuntan a cargas de DevSecOps donde se requiere baja tasa de rechazo y respuestas concisas; el modelo puede integrarse en pipelines de revision estatica asistida por LLM.
- Generacion de codigo en pipelines de CI/CD: con HumanEval pass@1 reportado de 96,67%, es util para autocompletado, generacion de tests y parches en entornos con requisitos de licencia Apache-2.0.
- Analisis de imagenes en entornos edge: el proyector de vision F16 (1,11 GiB) permite tareas de image-text-to-text en Macs de 16 GB o GPUs consumer, por ejemplo extraccion de informacion de capturas o diagramas.
- Tutoria matematica automatizada: con GSM8K 0-shot en el rango 95%-96,67%, puede emplearse en plataformas educativas que resuelven problemas aritmeticos paso a paso en ingles.
- Despliegue en entornos con gobernanza empresarial EE. UU./UE: la licencia Apache-2.0 y la ausencia de dependencias propietarias facilitan su adopcion en organizaciones que exigen licencias permisivas.
- Prototipado rapido con Ollama o LM Studio: el formato GGUF y las instrucciones de arranque con `ollama run hf.co/tenet-lab/...` permiten pruebas locales sin infraestructura adicional.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados por terceros; ejecucion con llama.cpp CUDA, `temp=0`, `--reasoning off`):

| Metrica | CKA-Q4_K_M | CKA-IQ3_M |
|---|---|---|
| GSM8K (0-shot, accuracy) | 95,00% | 96,67% |
| HumanEval (pass@1) | 96,67% | 96,67% |
| Macro Avg | 95,83% | 96,67% |
| Tamano en disco / VRAM estatica | 9,66 GiB | 7,37 GiB |
| Throughput (H200, 1 slot) | 50,5 tok/s | 47,4 tok/s |

No se han publicado resultados de benchmarks adicionales (MMLU, MMLU-Pro, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~9,66 GiB con CKA-Q4_K_M y ~7,37 GiB con CKA-IQ3_M; anadir ~1,11 GiB si se usa el proyector de vision F16.
- GPU recomendadas: el autor indica diseno para GPUs de 12-16 GB y Macs con Apple Silicon de 16 GB; los benchmarks se ejecutaron en H200 (throughput de 50,5 tok/s en Q4_K_M con 1 slot).
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) usando Q4_K_M o IQ3_M; en 8 GB no cabe con el proyector de vision.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse...`), LM Studio y el CLI `tenet-lab` (v0.3.16+). No se menciona soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: 50,5 tok/s (Q4_K_M) y 47,4 tok/s (IQ3_M) en H200 con 1 slot; no se proporcionan cifras para GPUs consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Gemma-4-14B-A4B-Compact (este) | 15,24B totales / ~4B activos | no disponible | GSM8K 95,00%-96,67%; HumanEval 96,67% | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 25,81B totales / ~4B activos | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| Tenet-Qwen4-16B-A3B-Compact | ~16B (segun nombre) | no disponible | no disponible | no disponible en la informacion proporcionada | GGUF en Hugging Face (10,1 GiB) |
| Tenet-Gemma-4-E4B-Terse-Unslop-v4 | ~4B (segun nombre) | no disponible | no disponible | Apache-2.0 | GGUF en Hugging Face (5,0 GiB) |

La comparativa se limita a los modelos de la misma familia Tenet v4 citados en la model card; no se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Los benchmarks (GSM8K, HumanEval) estan declarados por el autor y marcados como no verificados (`verified: false`); deben interpretarse con cautela.
- La compactacion REAP elimina 56 de 128 expertos por capa; aunque el autor reporta destilacion para compensar, puede haber degradacion en dominios no cubiertos por los benchmarks.
- El ajuste "Terse-Unslop" reduce rechazos por diseno, lo que puede aumentar el riesgo de respuestas inapropiadas o de alucinacion en consultas sensibles si no se aplican filtros adicionales.
- La longitud de contexto no esta disponible en la informacion proporcionada, lo que impide planificar cargas de contexto largo.
- El modelo esta pensado para inferencia en GGUF; no se documenta soporte para despliegues de alto rendimiento con vLLM o TGI.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los pesos derivados deben cumplir las condiciones de atribucion correspondientes; no se detallan restricciones adicionales en la informacion disponible.
- El modelo se distribuye con cuantizaciones agresivas (IQ3_M) cuyos resultados en benchmarks son declarados por el autor; en produccion conviene validar con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Foundry: https://foundry.tenet-lab.org
- Modelos relacionados: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF, https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF, https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF, https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF, https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
