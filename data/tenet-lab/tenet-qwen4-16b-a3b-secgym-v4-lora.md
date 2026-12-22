# tenet-lab/Tenet-Qwen4-16B-A3B-SecGym-v4-LoRA

## Resumen

Tenet-Qwen4-16B-A3B-SecGym-v4-LoRA es un adaptador LoRA (PEFT) publicado por tenet-lab sobre el modelo base `Qwen/Qwen4-35B-A3B`, orientado a generacion de parches de codigo de seguridad, razonamiento sobre vulnerabilidades y salidas concisas con etiquetas think. El adaptador se distribuye en formato safetensors y tambien como GGUF para su uso con llama.cpp, con un tamano de repositorio de 0,1 GB, lo que confirma que se trata unicamente de los pesos del adaptador y no del modelo completo.

El modelo resuelve un problema concreto: adaptar un modelo MoE de gran tamano (35B parametros totales, 3B activos segun la nomenclatura A3B del modelo base) a tareas de AppSec y generacion de parches seguros sin necesidad de reentrenar los pesos base. Su relevancia radica en que permite desplegar un asistente especializado en seguridad sobre hardware de consumo o estaciones de trabajo con 16-64 GB de VRAM, combinando el adaptador con las versiones cuantizadas del modelo base publicadas por el mismo autor.

La licencia es Apache-2.0, lo que facilita su uso comercial y su integracion en pipelines de CI/CD o herramientas de auditoria. El autor publica ademas un benchmark propio, SecGym-Eval, y dos DOI de Zenodo que documentan la metodologia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE Qwen/Qwen4-35B-A3B |
| Parametros totales | No disponible (el recuento de parametros del adaptador no esta verificado; el modelo base tiene 35B totales) |
| Parametros activos | No disponible (el modelo base es A3B, aproximadamente 3B activos) |
| Longitud de contexto | No disponible en la model card; los perfiles de despliegue sugieren 4K-32K segun VRAM |
| Tipos de cuantizacion | GGUF (Q4_K_M en el modelo base companero); adaptador en f16 GGUF y safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen4-35B-A3B`, un modelo de mezcla de expertos (MoE) con 35B parametros totales y aproximadamente 3B activos por token. El adaptador en si es un LoRA de rango bajo en formato PEFT, con una version GGUF en f16 para llama.cpp. No se dispone de informacion sobre el rango del LoRA, los modulos objetivo ni la composicion exacta del dataset de entrenamiento.

La model card menciona dos innovaciones tecnicas del ecosistema Tenet: la compactacion REAP (usada en las versiones Compact/Edge del modelo base) y el benchmark Paired-SAFE, que evalua la capacidad del modelo de generar parches seguros frente a parches vulnerables. El entrenamiento parece orientado a producir salidas concisas ("terse") con etiquetas think, y a reducir el "slop" en las respuestas. No se documentan detalles de RLHF, DPO ni numero de tokens de entrenamiento.

## Capacidades

- Generacion de parches de codigo de seguridad (patch generation) y razonamiento sobre vulnerabilidades.
- Salidas concisas con etiquetas think para modo de razonamiento controlado.
- Generacion de texto general heredada del modelo base Qwen4-35B-A3B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales: evaluacion Paired-SAFE (generacion de parches seguros), compactacion REAP en el modelo base companero.

## Casos de uso

- Generacion automatica de parches de seguridad en pipelines de CI/CD: el adaptador puede integrarse en un flujo que detecte vulnerabilidades (SAST) y proponga parches, usando llama.cpp o PEFT sobre el modelo base cuantizado. Su especializacion en SecGym lo hace adecuado para este escenario.
- Revision de codigo en pull requests: el modelo puede analizar diffs y senalar riesgos de seguridad, con salidas concisas gracias al entrenamiento "terse".
- Asistente de AppSec en entornos air-gapped: el autor menciona despliegues air-gapped con `tenet audit`; el adaptador GGUF permite ejecucion local sin conexion.
- Formacion y evaluacion de equipos de seguridad: el benchmark SecGym-Eval y el adaptador permiten reproducir evaluaciones de generacion de parches seguros.
- Razonamiento sobre vulnerabilidades en informes: el modelo puede resumir y clasificar hallazgos de seguridad con etiquetas think para trazabilidad del razonamiento.
- Despliegue en estaciones de trabajo con 16-32 GB de VRAM: los perfiles Strata (16gb, 24gb, 32gb) documentan configuraciones de llama-server con contextos de 4K a 16K, adecuadas para equipos de desarrollo con RTX 4090 o similares.
- Generacion de codigo asistida en entornos con requisitos de licencia permisiva: al ser Apache-2.0, puede usarse en productos comerciales sin restricciones copyleft.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| SecGym pass@4 | 87,5% |
| SecGym vuln_pass@4 | 83,3% |
| Paired-SAFE | 100,0% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores provienen de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador aislado; el modelo base companero Qwen4-16B-A3B Compact ocupa 10,1 GiB en GGUF.
- GPU recomendadas: segun los perfiles Strata, estaciones de trabajo con 16, 24, 32 o 64 GB de VRAM.
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas (por ejemplo RTX 4090 de 24 GB) usando el modelo base cuantizado Q4_K_M y el adaptador GGUF.
- Opciones de despliegue: llama.cpp (llama-server con `--lora`), PEFT con transformers, y presumiblemente vLLM u Ollama no estan documentados en la model card.
- Latencia y throughput estimados: no disponible. Los perfiles Strata indican `--parallel 1` en 16-24 GB y `--parallel 2-3` en 32-64 GB, con `n_batch` de 256 a 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen4-16B-A3B-SecGym-v4-LoRA | Adaptador sobre 35B-A3B | No disponible (4K-32K segun perfil) | SecGym pass@4 87,5% | Apache-2.0 | Hugging Face, GGUF |
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF | Modelo base compactado (10,1 GiB) | No disponible | No disponible | Apache-2.0 (segun tags) | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de seguridad especializados de otros autores. La comparativa se limita al ecosistema Tenet y al modelo base.

## Limitaciones y advertencias

- El recuento de parametros del adaptador no esta verificado; no debe inferirse el tamano del modelo ni la VRAM a partir de el.
- No se dispone de informacion sobre sesgos, idiomas soportados ni calidad en dominios distintos a seguridad.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los benchmarks SecGym son del propio autor y no han sido verificados de forma independiente.
- El adaptador requiere el modelo base Qwen4-35B-A3B; no es un modelo autonomo.
- Las versiones GGUF del modelo base companero tienen nombres que no coinciden exactamente con el ID del adaptador (16B vs 35B en la nomenclatura), lo que puede generar confusion en el despliegue.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- Los resultados de benchmark (87,5% pass@4, 100% Paired-SAFE) provienen unicamente de la model card del autor.
- No se documentan restricciones de contexto ni comportamiento en conversaciones multi-turno largas.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-SecGym-v4-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base cuantizado companero: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
