# tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF es una version compactada y cuantizada del modelo multimodal google/gemma-4-26B-A4B-it, publicada por tenet-lab en formato GGUF. El autor aplica una tecnica de poda de expertos en arquitecturas Mixture-of-Experts (REAP) que reduce el modelo de 25,81B a 15,81B parametros totales (un -38,74%), pasando de 128 a 72 expertos enrutados en las 30 capas, combinada con destilacion forward-KL desde el modelo profesor y una cuantizacion calibrada por tareas denominada CKA-GGUF.

El modelo conserva la naturaleza MoE con unos 4B parametros activos por token (top-8) y mantiene el proyector de vision multimodal sin modificar (mmproj-model-f16.gguf). Su objetivo es ofrecer una alternativa bajo licencia Apache-2.0 que quepa en GPUs de 12-16 GB o Macs con Apple Silicon de 16 GB, sin necesidad de offload por PCIe, orientada a casos de uso de codigo, AppSec, DevSecOps y despliegue en entornos con requisitos de gobernanza en EE. UU. y la UE.

La relevancia actual radica en que demuestra que la poda agresiva de expertos en un MoE multimodal puede mantener un rendimiento competitivo en tareas de razonamiento matematico y generacion de codigo (95,00% en GSM8K y 96,67% en HumanEval con Q4_K_M, segun datos del autor) mientras reduce sustancialmente los requisitos de memoria para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con poda de expertos REAP |
| Parametros totales | 15.236.790.926 (~15,24B); el autor reporta 15,81B tras compactacion desde 25,81B |
| Parametros activos | ~4B (top-8 expertos activos por token, denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (9,66 GiB), CKA-IQ3_M (7,37 GiB); proyectores y routers en F32/Q8_0 |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer MoE multimodal con 30 capas y 128 expertos enrutados por capa. La intervencion de tenet-lab consiste en una compactacion REAP (Router-based Expert Activation Pruning) calibrada por activaciones y sin padding, que reduce el numero de expertos enrutados de 128 a 72 en todas las capas, lo que rebaja el total de parametros de 25,81B a 15,81B. Adicionalmente se aplica destilacion forward-KL pura desde el modelo profesor (top-64) para recuperar capacidad tras la poda, y una cuantizacion CKA-GGUF ajustada a las tareas objetivo.

Los detalles tecnicos de la cuantizacion incluyen mantener los 30 routers de capa (router.proj, per_expert_scale, ffn_gate_inp) en F32 y fijar las proyecciones densas paralelas GeGLU (blk.*.ffn_gate, ffn_up, ffn_down) en Q8_0, lo que preserva la precision del enrutamiento y de las capas densas mientras se comprime el resto. El proyector de vision multimodal se distribuye aparte en F16 (mmproj-model-f16.gguf, 1,11 GiB) sin modificar respecto al modelo base. Se incluyen artefactos de reproducibilidad: imatrix.dat, compact_report.json y reap_activation_profile.json.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico y resolucion de problemas (GSM8K).
- Generacion de codigo (HumanEval) y tareas de programacion.
- Capacidades multimodales de vision: pipeline image-text-to-text con proyector mmproj separado.
- Orientado a AppSec y DevSecOps segun los tags del autor.
- Ajuste de calibracion de rechazos ("low-overrefusal", "false-refusal-calibration") y modo "terse-unslop" para respuestas concisas.
- Compatible con tool calling y function calling a traves de los runtimes GGUF (llama.cpp, Ollama), aunque no se detalla soporte nativo en la informacion disponible.
- Modo de razonamiento desactivable (--reasoning off en llama.cpp) para respuestas directas.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en local: el modelo puede generar y completar codigo en entornos de desarrollo sin conexion, aprovechando su rendimiento en HumanEval (96,67% pass@1 con Q4_K_M) y su huella de 9,66 GiB que cabe en GPUs de 12-16 GB.
- Revision de seguridad de codigo (AppSec): con orientacion a DevSecOps y baja tasa de rechazos, puede integrarse en pipelines de revision estatica para analizar parches y sugerir correcciones en entornos air-gapped.
- Despliegue en estaciones de trabajo con Apple Silicon: la variante IQ3_M (7,37 GiB) permite ejecutar el modelo en Macs de 16 GB de memoria unificada mediante llama.cpp u Ollama, sin offload por PCIe.
- Analisis de imagenes y documentos con texto: gracias al proyector de vision F16, puede procesar capturas, diagramas o documentacion escaneada junto con instrucciones textuales en flujos de extraccion de informacion.
- Automatizacion de tareas de razonamiento matematico y calculo: su 95,00% en GSM8K lo hace adecuado para asistentes que resuelven problemas aritmeticos y verificaciones numericas en entornos con requisitos de gobernanza Apache-2.0.
- Chat de soporte tecnico en ingles con respuestas concisas: el ajuste "terse-unslop" y la calibracion de rechazos reducen respuestas evasivas, util en atencion al cliente automatizada o asistentes internos.
- Evaluacion y benchmarking de modelos comprimidos: los artefactos de reproducibilidad (imatrix, perfiles de activacion REAP) permiten a investigadores reproducir y comparar el efecto de la poda de expertos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), medidos con llama.cpp CUDA, temp=0 y --reasoning off:

| Metrica | CKA-Q4_K_M | CKA-IQ3_M |
|---|---|---|
| GSM8K (0-shot, accuracy) | 95,00% | 96,67% |
| HumanEval (pass@1) | 96,67% | 96,67% |
| Macro Avg | 95,83% | 96,67% |
| Tamano en disco / VRAM estatica | 9,66 GiB | 7,37 GiB |
| Throughput (H200, 1 slot) | 50,5 tok/s | 47,4 tok/s |

No se han publicado resultados de benchmarks adicionales (MMLU, MMMU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,66 GiB con Q4_K_M y 7,37 GiB con IQ3_M para los pesos; anadir 1,11 GiB si se usa el proyector de vision F16. El autor indica diseno para GPUs de 12-16 GB sin offload por PCIe.
- GPU recomendadas: el autor reporta throughput en H200 (50,5 tok/s con Q4_K_M, 1 slot); no se detallan cifras para A100, RTX 4090 u otras.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB (por ejemplo, gama RTX 4080/4090 o equivalentes) segun las cifras de VRAM declaradas.
- Apple Silicon: disenado para Macs de 16 GB de memoria unificada con la variante IQ3_M.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio; el autor proporciona un comando de Ollama (ollama run hf.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF:Q4_K_M).
- Latencia y throughput: 50,5 tok/s (Q4_K_M) y 47,4 tok/s (IQ3_M) en H200 con un solo slot, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Gemma-4-14B-A4B v4 (este) | ~15,24B totales / ~4B activos | no disponible | GSM8K 95,00%, HumanEval 96,67% (Q4_K_M) | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 25,81B totales / ~4B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Tenet-Gemma-4-E4B v4 | no disponible | no disponible | no disponible | Apache-2.0 | GGUF, 5,0 GiB |
| Tenet-Qwen4-16B-A3B v4 | no disponible | no disponible | no disponible | no disponible | GGUF, 10,1 GiB |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion de rendimiento se limita a los resultados declarados para este modelo.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo "verified": false).
- La poda de expertos (128 a 72) implica perdida de capacidad respecto al modelo base; el impacto en tareas fuera de GSM8K y HumanEval no esta documentado.
- El modelo esta orientado al ingles (language: en); el rendimiento en castellano u otros idiomas no esta evaluado.
- La longitud de contexto no esta especificada en la informacion disponible.
- La calibracion de rechazos ("low-overrefusal") puede aumentar el riesgo de respuestas inadecuadas en dominios sensibles si no se anaden salvaguardas externas.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base google/gemma-4-26B-A4B-it para uso comercial y redistribucion.
- El soporte multimodal depende del archivo mmproj separado; sin el, las capacidades de vision no estan disponibles.
- No hay informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad en la documentacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Foundry: https://foundry.tenet-lab.org
- Modelo hermano Tenet-Qwen4-16B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo hermano Tenet-Qwen4-12B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
- Modelo hermano Tenet-Qwen3.6-16B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo hermano Tenet-Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Modelo hermano Tenet-Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
