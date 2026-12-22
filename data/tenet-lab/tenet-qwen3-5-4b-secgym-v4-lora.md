# tenet-lab/Tenet-Qwen3.5-4B-SecGym-v4-LoRA

## Resumen

Tenet-Qwen3.5-4B-SecGym-v4-LoRA es un adaptador LoRA publicado por tenet-lab sobre el modelo base Qwen/Qwen3.5-4B, orientado a generacion de parches de codigo de seguridad, razonamiento sobre vulnerabilidades y salidas concisas con etiquetas think. Se distribuye como adaptador PEFT en safetensors y tambien en formato GGUF para su uso con llama.cpp, lo que permite aplicar el ajuste sobre los pesos base sin duplicar el modelo completo. El repositorio ocupa 0,1 GB, coherente con un adaptador de bajo rango y no con un modelo de pesos completos.

El adaptador forma parte de la familia Tenet v4, que incluye pesos base cuantizados complementarios (Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF, 2,6 GiB), recetas de compresion y un benchmark propio denominado SecGym-Eval. La propuesta resulta relevante para equipos de AppSec que necesitan un modelo pequeno, desplegable en GPU de consumo, especializado en tareas de revision y parcheo de codigo, con licencia Apache-2.0 y soporte de llama.cpp para entornos con recursos limitados o air-gapped.

La informacion publicada no detalla el numero de parametros del adaptador, la composicion exacta del dataset de entrenamiento ni la longitud de contexto nativa del modelo base; estos datos se marcan como no disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (adaptador; el modelo base se denomina Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible de forma nativa; las recetas de despliegue usan ctx_size de 4096 a 32768 tokens |
| Tipos de cuantizacion | Adaptador en f16 GGUF para llama.cpp; pesos base cuantizados en Q4_K_M y otras variantes GGUF de la familia Tenet v4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador f16 para llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango acoplado a Qwen/Qwen3.5-4B mediante PEFT. La model card no especifica el rango, las capas objetivo ni el numero de parametros entrenados del adaptador. El ajuste se orienta a tres tareas declaradas: generacion de parches de codigo de seguridad, razonamiento sobre vulnerabilidades y produccion de salidas concisas con etiquetas think.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La familia Tenet v4 menciona tecnicas de compresion de modelos (REAP, compact-moe, quant-snap-lancet) y kernels CUDA/Metal para MoE, pero no se detalla su aplicacion concreta a este adaptador. El entrenamiento se evalua mediante el benchmark propio SecGym-Eval con la metrica Paired-SAFE.

## Capacidades

- Generacion de codigo y parches de seguridad: el adaptador esta especializado en producir correcciones de codigo y razonar sobre vulnerabilidades.
- Razonamiento sobre vulnerabilidades: evaluacion de fallos de seguridad en fragmentos de codigo.
- Salidas concisas con etiquetas think: la model card indica salidas terse con etiquetas think.
- Integracion con llama.cpp: el adaptador GGUF f16 se carga sobre pesos base cuantizados mediante llama-server.
- Carga mediante PEFT: compatible con PeftModel y AutoModelForCausalLM de transformers.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Revision automatizada de codigo en pipelines de CI/CD: el adaptador puede aplicarse sobre Qwen3.5-4B para detectar vulnerabilidades y proponer parches en pull requests, con despliegue via llama-server o PEFT en un runner con GPU.
- Generacion de parches de seguridad: dado un fragmento de codigo vulnerable, el modelo produce una correccion candidata, tarea para la que fue ajustado segun la model card.
- Triaje de hallazgos de analisis estatico: el modelo puede razonar sobre alertas de SAST y priorizar o explicar vulnerabilidades antes de la revision humana.
- Asistente de AppSec en entornos air-gapped: al ejecutarse con llama.cpp y pesos GGUF locales, puede desplegarse en redes aisladas sin salida a internet, escenario mencionado en la coleccion Tenet v4.
- Evaluacion comparativa con SecGym-Eval: el adaptador sirve como referencia para medir pass@4 y Paired-SAFE en tareas de parcheo de seguridad.
- Despliegue en estaciones de trabajo con GPU de consumo: las recetas Strata cubren perfiles de 16, 24, 32 y 64 GB de VRAM con ctx_size de 4096 a 32768 tokens, adecuadas para equipos de desarrollo individuales.
- Formacion y demostraciones de seguridad: el notebook de Colab en T4 y la CLI tenet-lab permiten probar el adaptador en recursos gratuitos o limitados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| SecGym pass@4 | 87,5% |
| SecGym vuln_pass@4 | 83,3% |
| Paired-SAFE | 100,0% |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; la model card enlaza pesos base cuantizados de 2,6 GiB (Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF) que, junto al adaptador f16, determinan el consumo real.
- Perfiles de despliegue declarados en la receta Strata: 16 GB (ctx 4096, kv q8_0), 24 GB (ctx 8192, kv q8_0), 32 GB (ctx 16384, kv f16, parallel 2) y 64 GB (ctx 32768, kv f16, parallel 3).
- GPU recomendadas: no se especifican modelos concretos; los perfiles de 16 GB apuntan a GPU de consumo de gama alta y los de 32-64 GB a GPU de estacion de trabajo o servidor.
- Cabe en GPU de consumo: si, segun el perfil de 16 GB con cuantizacion q8_0 del KV cache y flash attention activado.
- Opciones de despliegue: llama.cpp (llama-server con --lora y -ngl 99), PEFT con transformers, y CLI tenet-lab (tenet fit, tenet inspect, tenet compact). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3.5-4B-SecGym-v4-LoRA | Adaptador sobre Qwen3.5-4B (no disponible) | No disponible; recetas de 4096 a 32768 | SecGym pass@4 87,5%; Paired-SAFE 100% | Apache-2.0 | Hugging Face, GGUF y PEFT |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF | Base Qwen3.5-4B (no disponible) | No disponible | No disponible | Apache-2.0 | Hugging Face (2,6 GiB) |
| Qwen/Qwen3.5-4B | 4B (segun denominacion) | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se documenta; en tareas de parcheo de seguridad conviene validar las correcciones con tests y revision humana.
- Limitaciones de contexto o idioma: la longitud de contexto nativa y los idiomas soportados no estan disponibles; las recetas de despliegue limitan el contexto a 4096-32768 tokens segun VRAM.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El adaptador requiere cargar el modelo base; no es un modelo autonomo.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Los benchmarks publicados son exclusivamente del benchmark propio SecGym-Eval; no hay evaluaciones independientes en la informacion disponible.
- El modelo tiene 9 descargas y 0 likes en Hugging Face, lo que indica una validacion comunitaria muy limitada.
- La receta incluye referencias a un adaptador denominado Tenet-Edge-4B-AppSec-Pro-v4-SwiGLU-f16.gguf distinto del artefacto principal; debe confirmarse cual usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-SecGym-v4-LoRA
- Pesos base cuantizados: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Coleccion Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Benchmark SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
