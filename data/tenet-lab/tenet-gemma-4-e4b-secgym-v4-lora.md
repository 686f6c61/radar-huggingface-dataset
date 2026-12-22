# tenet-lab/Tenet-Gemma-4-E4B-SecGym-v4-LoRA

## Resumen

Tenet-Gemma-4-E4B-SecGym-v4-LoRA es un adaptador LoRA (PEFT) publicado por tenet-lab sobre el modelo base google/gemma-4-E4B-it, orientado a generacion de parches de codigo de seguridad, razonamiento sobre vulnerabilidades y salidas concisas con etiquetas think. El adaptador se distribuye bajo licencia Apache-2.0 y esta disenado para integrarse tanto en flujos PEFT/Transformers como en llama.cpp mediante un fichero GGUF f16 de LoRA, lo que permite aplicarlo sobre pesos base cuantizados sin reentrenar el modelo completo.

Su relevancia radica en el enfoque de seguridad aplicada (AppSec) combinado con un perfil de compresion y despliegue en hardware modesto: el repositorio ocupa 0,2 GB y la model card incluye perfiles de offload de VRAM para presupuestos de 16, 24, 32 y 64 GB. El autor reporta metricas propias del benchmark SecGym-Eval (pass@4 del 87,5 %, vuln_pass@4 del 83,3 % y Paired-SAFE del 100,0 %), si bien no se han publicado resultados de benchmarks estandar independientes en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer google/gemma-4-E4B-it |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; los perfiles de despliegue sugeridos van de 4096 a 32768 tokens |
| Tipos de cuantizacion | LoRA en f16 (GGUF); pesos base cuantizables (la model card referencia Q4_K_M como ejemplo) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango acoplado al modelo base google/gemma-4-E4B-it mediante PEFT. No se trata de un modelo entrenado desde cero: hereda la arquitectura y los pesos del base y anade matrices de adaptacion de rango reducido. La model card no detalla el rango del LoRA, el numero de modulos adaptados ni la composicion exacta del dataset de entrenamiento.

El entrenamiento se enmarca en el proyecto Tenet v4 (con paper y systems report depositados en Zenodo) y en el benchmark SecGym-Eval, orientado a tareas de seguridad de codigo. La model card menciona tecnicas de compresion de modelo ("model-compression", "paired-safe") y una variante companion de pesos base cuantizados (Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF). No se especifica si hubo RLHF, DPO u otras fases de alineamiento adicionales sobre el adaptador.

## Capacidades

- Generacion de parches de codigo orientados a seguridad (security-code patch generation).
- Razonamiento sobre vulnerabilidades y analisis de codigo potencialmente inseguro.
- Salidas concisas con etiquetas think (modo de razonamiento terse).
- Generacion de texto general heredada del modelo base Gemma-4-E4B-it.
- Compatibilidad con llama.cpp mediante LoRA GGUF y con PEFT/Transformers.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Revision automatizada de pull requests en busca de vulnerabilidades: el adaptador puede aplicarse sobre el base en un pipeline de CI para generar parches candidatos y explicar el fallo de seguridad detectado.
- Generacion de parches de seguridad en produccion: combinado con llama.cpp y un fichero LoRA f16, se integra en un servidor local que sugiere correcciones sobre fragmentos de codigo vulnerables.
- Analisis estatico asistido por LLM: usar el modelo para priorizar hallazgos de SAST y proponer mitigaciones concretas en repositorios con muchos avisos.
- Formacion y evaluacion en AppSec: emplear el adaptador junto con SecGym-Eval para medir la calidad de parches generados por modelos locales en entornos air-gapped.
- Despliegue en estaciones de trabajo con VRAM limitada: los perfiles Strata (16/24/32/64 GB) permiten ejecutar el modelo con contexto de 4K a 32K en GPUs consumer y workstations.
- Auditoria de codigo en entornos aislados: al ser un LoRA Apache-2.0 aplicable sobre pesos base, encaja en flujos sin conexion donde no se pueden usar APIs externas.
- Asistente de revision de codigo en IDE: mediante llama-server con el LoRA cargado, ofrecer sugerencias locales de endurecimiento de codigo sin enviar datos a terceros.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (SecGym v4, evaluacion Paired-SAFE):

| Metrica | Resultado |
|---|---|
| SecGym pass@4 | 87,5 % |
| SecGym vuln_pass@4 | 83,3 % |
| Paired-SAFE | 100,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones independientes con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el adaptador ocupa 0,2 GB y se aplica sobre pesos base cuantizados. La model card sugiere un Q4_K_M del base y perfiles de 16, 24, 32 y 64 GB de VRAM.
- GPU recomendadas: no se especifican modelos concretos; los perfiles Strata cubren desde GPUs consumer de 16 GB hasta workstations de 64 GB.
- Cabe en GPU consumer: si, segun los perfiles de 16 GB y 24 GB (con contexto de 4096 y 8192 tokens respectivamente, KV cache q8_0 y flash attention).
- Opciones de despliegue: llama.cpp (llama-server con `--lora` y `-ngl 99`), PEFT + Transformers, y el CLI propio `tenet-lab` (`tenet fit`, `tenet inspect`, `tenet compact`).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el perfil de 64 GB sugiere contexto de 32768 tokens con KV cache f16 y `--parallel 3`; el de 32 GB, contexto de 16384 con `--parallel 2`.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoria (adaptadores LoRA de seguridad sobre modelos Gemma o modelos de AppSec). La informacion disponible solo menciona otros artefactos del mismo autor (Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF, Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF, entre otros), sin metricas comparables publicadas.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-Gemma-4-E4B-SecGym-v4-LoRA | No disponible | No disponible (perfiles 4K-32K) | Apache-2.0 | Adaptador LoRA sobre Gemma-4-E4B-it |
| Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF | No disponible | No disponible | Apache-2.0 (segun model card) | Pesos base cuantizados companion |
| Alternativas externas | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- No se documentan idiomas soportados; el comportamiento multilingue depende del modelo base y no esta validado en la model card.
- Las metricas SecGym son autoinformadas por el autor y no se han verificado de forma independiente.
- Al ser un adaptador LoRA, su comportamiento depende criticamente de la version y cuantizacion de los pesos base; cambios en el base pueden degradar los resultados.
- No se detalla la composicion del dataset de entrenamiento, por lo que no se puede evaluar el riesgo de sesgo ni de sobreajuste a un estilo concreto de parches.
- Riesgo de alucinacion en la generacion de parches: como todo LLM de codigo, puede producir correcciones sintacticamente validas pero semanticamente incorrectas; se recomienda validacion en CI.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-E4B-it tiene sus propias condiciones que deben respetarse al redistribuir o desplegar.
- No hay evidencia publicada de soporte de tool calling, agentes o vision en este adaptador.
- El proyecto tiene muy poca traccion (8 descargas, 0 likes en el momento de la consulta), lo que reduce la senal de calidad de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-SecGym-v4-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Pesos base cuantizados companion: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper Tenet v4: https://doi.org/10.5281/zenodo.24945467
- Systems Report: https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval (dataset): https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Benchmark SecGym-Eval (GitHub): https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
