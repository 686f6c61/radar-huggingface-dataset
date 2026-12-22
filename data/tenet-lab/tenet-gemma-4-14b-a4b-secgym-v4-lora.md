# tenet-lab/Tenet-Gemma-4-14B-A4B-SecGym-v4-LoRA

## Resumen

Tenet-Gemma-4-14B-A4B-SecGym-v4-LoRA es un adaptador LoRA (formato PEFT) publicado por tenet-lab sobre el modelo base `google/gemma-4-26B-A4B-it`, orientado a generacion de parches de codigo de seguridad, razonamiento sobre vulnerabilidades y salidas concisas con etiquetas think. El adaptador se distribuye bajo licencia Apache-2.0 y el repositorio incluye tambien pesos en formato GGUF para su uso con llama.cpp, ademas de la receta de configuracion `tenet.toml` con perfiles de offload por VRAM (16, 24, 32 y 64 GB).

La propuesta de valor es aplicar un ajuste fino ligero sobre un modelo base de tipo MoE (segun la nomenclatura A4B del modelo base) para tareas de AppSec y evaluacion de seguridad, manteniendo la licencia permisiva del adaptador. El repositorio ocupa 0.1 GB, lo que es coherente con un adaptador LoRA y no con pesos completos. El proyecto forma parte del ecosistema Tenet v4, que incluye el benchmark SecGym-Eval, kernels CUDA/Metal y recetas de compresion de modelos.

Es relevante ahora porque propone una via de bajo coste para especializar un modelo grande de codigo en seguridad sin reentrenar el modelo base, y porque publica metricas de evaluacion especificas (SecGym `pass@4`, `vuln_pass@4` y `Paired-SAFE`) junto con artefactos reproducibles (DOI de paper y de informe de sistemas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base `google/gemma-4-26B-A4B-it` (MoE segun nomenclatura A4B) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los perfiles de ejemplo de `tenet.toml` usan 4096, 8192, 16384 y 32768 tokens segun VRAM |
| Tipos de cuantizacion | GGUF (se menciona un fichero `Tenet-Gemma-4-14B-A4B-SecGym-v4-LoRA-f16.gguf`); cuantizaciones del modelo base no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango cargado mediante PEFT sobre el modelo base `google/gemma-4-26B-A4B-it`. La nomenclatura del modelo base sugiere una arquitectura Mixture of Experts con aproximadamente 4B de parametros activos, aunque la model card no detalla la arquitectura interna ni el numero exacto de expertos. El adaptador se aplica sobre los pesos del modelo base y se puede combinar con los pesos cuantizados del companion `tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que el adaptador esta orientado a "security-code patch generation, vulnerability reasoning, and terse outputs" con etiquetas think, y que forma parte de un pipeline Tenet v4 que incluye recetas de compresion (`REAP`), kernels CUDA y Metal para MoE (`compact-moe`, `quant-snap-lancet`) y un benchmark propio (`SecGym-Eval`). Tampoco se documenta si el adaptador se entreno con datos sinteticos, con el benchmark SecGym o con corpus de vulnerabilidades reales.

## Capacidades

- Generacion de parches de codigo de seguridad y razonamiento sobre vulnerabilidades.
- Salidas concisas con etiquetas think (modo de razonamiento abreviado).
- Generacion de texto general heredada del modelo base Gemma 4.
- Uso como adaptador LoRA sobre el modelo base, sin necesidad de reentrenar pesos completos.
- Compatibilidad con llama.cpp mediante el fichero GGUF del adaptador y con PEFT/Transformers.
- Perfiles de despliegue por VRAM definidos en `tenet.toml` (16, 24, 32 y 64 GB).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Revision automatica de pull requests de seguridad: el adaptador se aplica sobre el modelo base para analizar diffs y proponer parches de vulnerabilidades, aprovechando la evaluacion SecGym `pass@4` del 87.5% como referencia de calidad en tareas de parcheo.
- Generacion de parches en pipelines de CI/CD: el adaptador GGUF se carga con `llama-server --lora` y se expone como endpoint local para sugerir correcciones de seguridad en pre-commit o en revisiones automatizadas.
- Triaje de vulnerabilidades en codigo heredado: con contexto de hasta 16384 o 32768 tokens segun el perfil de VRAM, el modelo puede analizar ficheros completos y razonar sobre patrones de vulnerabilidad.
- Asistente de AppSec en estaciones de trabajo con GPU consumer: los perfiles de 16 y 24 GB permiten ejecutar el modelo base cuantizado mas el adaptador LoRA en GPUs como RTX 4090 o similares, con KV cache en q8_0 y flash attention activado.
- Evaluacion comparativa de modelos de seguridad: el adaptador sirve como referencia reproducible frente a otros modelos en el benchmark SecGym-Eval, con metricas `vuln_pass@4` del 83.3% y `Paired-SAFE` del 100%.
- Formacion y auditoria en entornos air-gapped: el proyecto menciona `tenet audit` y recetas de despliegue aislado, utiles para equipos que no pueden enviar codigo a APIs externas.
- Prototipado de asistentes de codigo especializados: investigadores pueden partir de este adaptador para experimentar con ajustes LoRA adicionales sobre el mismo modelo base sin partir de cero.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion propios (SecGym v4, `Paired-SAFE`):

| Metrica | Resultado |
|---|---|
| SecGym `pass@4` | 87.5% |
| SecGym `vuln_pass@4` | 83.3% |
| `Paired-SAFE` | 100.0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparativas con modelos similares en esos benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el modelo base companion `Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF` se describe con 9.7 GiB en formato compacto, y los perfiles de `tenet.toml` cubren presupuestos de 16, 24, 32 y 64 GB.
- GPU recomendadas: no se especifican modelos concretos; los perfiles de VRAM apuntan a GPUs consumer de 16-24 GB (por ejemplo, RTX 4090 o equivalentes) y a GPUs de 32-64 GB para contextos largos y mayor paralelismo.
- Cabe en GPU consumer: si, segun los perfiles de 16 GB y 24 GB documentados en `tenet.toml`, con KV cache en q8_0 y flash attention.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`), PEFT + Transformers, y los perfiles de `tenet.toml` con parametros `-ngl`, `--ctx-size`, `--batch-size`, `-ctk`, `-ctv`, `-fa` y `--parallel`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este adaptador con alternativas equivalentes. La informacion disponible solo menciona otros modelos de la propia familia Tenet v4 (Qwen4-16B, Qwen4-12B, Qwen3.6-16B, Gemma-4-E4B, Qwen3.5-4B) como pesos compactos/edge, pero no ofrece metricas comparativas entre ellos ni con adaptadores LoRA de terceros para tareas de seguridad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Gemma-4-14B-A4B-SecGym-v4-LoRA | no disponible (adaptador LoRA) | no disponible | SecGym pass@4 87.5% | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se documentan sesgos conocidos ni evaluaciones de sesgo del adaptador.
- Riesgo de alucinacion: no se reportan tasas de alucinacion ni evaluaciones de robustez; en tareas de seguridad, una sugerencia de parche incorrecta puede introducir vulnerabilidades nuevas.
- El adaptador depende del modelo base `google/gemma-4-26B-A4B-it`; las limitaciones de contexto, idioma y licencia del modelo base aplican al conjunto.
- La licencia Apache-2.0 del adaptador no necesariamente cubre los pesos del modelo base, cuyos terminos deben verificarse por separado.
- El fichero GGUF de ejemplo en la receta se llama `Tenet-Gemma-4-14B-A4B-AppSec-Pro-v4-f16.gguf`, distinto del nombre del adaptador en el quickstart (`Tenet-Gemma-4-14B-A4B-SecGym-v4-LoRA-f16.gguf`); conviene verificar el artefacto correcto antes de desplegar.
- Las metricas publicadas (SecGym, `Paired-SAFE`) son propias del proyecto y no estan contrastadas con benchmarks externos.
- No hay informacion sobre idiomas soportados; el uso en castellano no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-SecGym-v4-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Companion GGUF: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Coleccion Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper Tenet v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
