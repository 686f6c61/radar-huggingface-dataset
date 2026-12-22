# tenet-lab/Tenet-Qwen4-12B-A3B-SecGym-v4-LoRA

## Resumen

Tenet-Qwen4-12B-A3B-SecGym-v4-LoRA es un adaptador LoRA (PEFT) publicado por tenet-lab sobre el modelo base Qwen/Qwen4-35B-A3B. Su propósito declarado es la generación de parches de código de seguridad, el razonamiento sobre vulnerabilidades y la producción de salidas concisas con etiquetas think. Se distribuye bajo licencia Apache-2.0 y está pensado para integrarse con llama.cpp (como LoRA en formato GGUF) o mediante la librería PEFT sobre los pesos base.

El repositorio contiene únicamente el adaptador (tamaño aproximado de 0,1 GB), no los pesos completos del modelo base. La nomenclatura del ID ("12B-A3B") no coincide con el modelo base referenciado ("Qwen4-35B-A3B"), y la información disponible no aclara la relación exacta entre ambos tamaños; los pesos cuantizados asociados se publican en un repositorio hermano (Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF, 7,8 GiB).

La relevancia actual reside en su enfoque especializado en tareas de seguridad de código (SecGym) con métricas publicadas por el autor (pass@4 del 87,5 %, vuln_pass@4 del 83,3 %, Paired-SAFE del 100 %), así como en su compatibilidad con despliegues de bajo presupuesto de VRAM mediante perfiles de offload y cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base Qwen/Qwen4-35B-A3B; arquitectura del base no detallada en la información disponible |
| Parametros totales | No disponible (el repositorio contiene solo el adaptador, ~0,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información del modelo; los perfiles de despliegue del autor sugieren ventanas de 4.096 a 32.768 tokens según VRAM |
| Tipos de cuantizacion | GGUF (adaptador en f16; pesos base asociados en Q4_K_M); KV cache q8_0 o f16 según perfil |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de bajo rango acoplado al modelo base Qwen/Qwen4-35B-A3B mediante PEFT. La información disponible no detalla la arquitectura interna del modelo base (transformer denso o MoE), el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El adaptador está especializado en tareas de seguridad de código: generación de parches, razonamiento sobre vulnerabilidades y respuestas concisas con etiquetas think. El autor publica dos documentos técnicos asociados (paper v4 y systems report) con DOI de Zenodo, así como un benchmark propio denominado SecGym-Eval. No se dispone de más detalles sobre el procedimiento de entrenamiento en la información proporcionada.

## Capacidades

- Generación de parches de código orientados a seguridad (security-code patch generation).
- Razonamiento sobre vulnerabilidades y análisis de código inseguro.
- Salidas concisas con etiquetas think (modo de razonamiento terse).
- Generación de texto general heredada del modelo base Qwen/Qwen4-35B-A3B.
- Compatibilidad con llama.cpp mediante LoRA en GGUF y con PEFT/transformers.
- Soporte de tool calling, agentes o capacidades multimodales: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Revisión automatizada de pull requests en pipelines de CI/CD: el adaptador puede generar parches candidatos para vulnerabilidades detectadas por analizadores estáticos, integrándose como paso de pre-merge con llama-server y el LoRA cargado.
- Auditoría de código en entornos air-gapped: el despliegue con llama.cpp y pesos GGUF cuantizados permite ejecutar el modelo en máquinas sin conexión externa, algo relevante para equipos de AppSec con requisitos de confidencialidad.
- Generación de parches de seguridad asistida: dado un hallazgo (CWE, fragmento de código vulnerable), el modelo propone una corrección y razona sobre el impacto, con salidas concisas gracias al modo terse.
- Formación y evaluación en seguridad de código: el benchmark SecGym-Eval y las métricas Paired-SAFE permiten usar el adaptador como referencia en ejercicios de evaluación de modelos para tareas de AppSec.
- Asistente de triaje de vulnerabilidades: clasificación y priorización de informes de vulnerabilidad con explicaciones breves, aprovechando el razonamiento con etiquetas think para trazar la cadena de decisión.
- Despliegue en estaciones de trabajo con VRAM limitada: los perfiles Strata (16, 24, 32 y 64 GB) permiten ajustar ctx_size, batch y tipo de KV cache para ejecutar el modelo en GPUs de consumo o Apple Silicon.
- Integración en herramientas de desarrollo vía PEFT: carga del adaptador sobre el modelo base en Python para experimentación e investigación con transformers.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación SecGym v4, Paired-SAFE):

| Metrica | Resultado |
|---|---|
| SecGym pass@4 | 87,5 % |
| SecGym vuln_pass@4 | 83,3 % |
| Paired-SAFE | 100,0 % |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- El adaptador en sí ocupa ~0,1 GB; el requisito real de VRAM viene determinado por los pesos base y la cuantización elegida.
- Pesos base cuantizados asociados: Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF con tamaño de 7,8 GiB, apto para GPUs de 8-16 GB según contexto y KV cache.
- Perfiles de despliegue publicados por el autor (Strata):
  - 16 GB de VRAM: ctx_size 4.096, n_batch 256, KV cache q8_0, flash attention activado.
  - 24 GB de VRAM: ctx_size 8.192, n_batch 512, KV cache q8_0.
  - 32 GB de VRAM: ctx_size 16.384, n_batch 512, KV cache f16, parallel 2.
  - 64 GB de VRAM: ctx_size 32.768, n_batch 1.024, KV cache f16, parallel 3.
- GPU recomendadas: no especificadas por el autor; los perfiles cubren desde GPUs de consumo de 16 GB (p. ej. RTX 4080/4090 con contexto reducido) hasta 64 GB (A100 80 GB, H100, Apple Silicon con memoria unificada amplia).
- Opciones de despliegue: llama.cpp (llama-server con `--lora`), PEFT + transformers; vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, por lo que una comparación justa requeriría datos del modelo base y de otros adaptadores especializados en seguridad de código, que no están disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen4-12B-A3B-SecGym-v4-LoRA | No disponible (adaptador sobre Qwen4-35B-A3B) | No disponible | SecGym pass@4 87,5 %; Paired-SAFE 100 % | Apache-2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo generativo de código, puede producir parches sintácticamente válidos pero incorrectos o inseguros, por lo que requiere revisión humana en producción.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; el contexto efectivo depende del perfil de despliegue (4.096 a 32.768 tokens según VRAM).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B, no detallada en la información disponible.
- Inconsistencia de nomenclatura: el ID del repositorio indica "12B-A3B" mientras que el modelo base declarado es "Qwen4-35B-A3B"; debe confirmarse qué pesos base corresponden antes de desplegar.
- El repositorio contiene solo el adaptador; es imprescindible descargar los pesos base o los GGUF asociados para su uso.
- Las métricas de benchmarks son autoinformadas por el autor y no se han contrastado con evaluaciones independientes.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-SecGym-v4-LoRA
- Pesos base cuantizados asociados: https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Colección HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval (dataset): https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Benchmark SecGym-Eval (GitHub): https://github.com/tenet-lab/SecGym-Eval
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
