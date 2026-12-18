# Yanyun233/Qwen4-35B-A3B-Ultra-Pi-Agent-v3

## Resumen

Qwen4-35B-A3B-Ultra-Pi-Agent-v3 es una publicacion comunitaria e independiente del usuario Yanyun233 que fusiona el adaptador LoRA Pi-Agent v3 de James Arslan sobre el pack cuantizado Strata Ultra de Qwen4-35B-A3B. El resultado es un modelo de texto orientado a tool calling y flujos de agente, distribuido en un unico fichero `.strata` de 28,1 GB que requiere un runtime nativo Strata y un fichero PLE (Positional/Layer Embedding) externo del repositorio upstream `strata-engine/Qwen4-35B-A3B-Strata`.

La relevancia de esta ficha es acotada: no es un lanzamiento oficial de Qwen ni de Strata, no es un GGUF ni un LoRA independiente, y el propio autor lo marca como archivo historico superado por las versiones v4 y v4.2. Su interes tecnico reside en la receta de merge (310 proyecciones del tronco, expertos enrutados sin tocar) y en la evaluacion pareada publicada en una Radeon W7900D de 48 GiB con ROCm, donde las puntuaciones de BFCL v3 mejoran de forma notable respecto al Ultra original.

El modelo se presenta como un MoE de 35B parametros totales y 3B activos (segun la nomenclatura A3B del identificador), con licencia Apache 2.0. No se proporcionan datos de longitud de contexto nativa, idiomas soportados ni composicion del dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferido de la nomenclatura A3B; no se detalla en la model card) |
| Parametros totales | 35B (segun identificador del modelo) |
| Parametros activos | 3B (segun identificador del modelo) |
| Longitud de contexto | No disponible (la evaluacion usa 8K de contexto, no se indica si es el maximo) |
| Tipos de cuantizacion | Pesos principales en formato Strata cuantizado; PLE disponible en Q4 y Q8_0; perfil mixto candidato de 20,84 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (runtime nativo Strata); PLE en GGUF (Q4 / Q8_0); tokenizer en formato tiktoken y JSON |
| Tamano del repo | 28,1 GB (pesos principales `.strata` de 28,08 GB) |
| Modelo base | `strata-engine/Qwen4-35B-A3B-Strata` + `jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA` (merge) |
| Pipeline | text-generation |
| Descargas | 0 |
| Likes | 2 |
| Fecha de creacion | 2026-12-08 |
| Ultima actualizacion | 2026-12-15 |

## Arquitectura y entrenamiento

La model card describe un merge de tipo `base_model_relation: merge` en el que el adaptador Pi-Agent v3 de James Arslan se integra en 310 proyecciones del tronco del pack cuantizado Strata Ultra, dejando los expertos enrutados sin modificar. Esta intervencion selectiva sobre el tronco, sin tocar los expertos, es la innovacion tecnica principal del release: busca mejorar el comportamiento de tool calling sin degradar el resto de capacidades del modelo base.

El modelo base Qwen4-35B-A3B sigue un diseno MoE con 35B parametros totales y 3B activos, segun la nomenclatura del identificador. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se especifica la arquitectura interna (atencion, capas, dimensiones) ni innovaciones como atencion lineal o decodificacion especulativa propias del modelo. El release menciona soporte opcional de un sidecar DFlash2 de RadixArk para aceleracion, no integrado en los pesos, y un perfil Radeon afinado que usa DFlash2 en solitario. La evaluacion se realizo con MTP nativo desactivado.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas no confirmados en la model card).
- Tool calling y function calling, con mejoras medidas en los splits `parallel` y `parallel_multiple` de BFCL v3.
- Flujos de agente y razonamiento multi-paso, segun la orientacion Pi-Agent del adaptador fusionado.
- Generacion y edicion de codigo: la evaluacion reporta HumanEval+ pass@1 de 147/164, sin ganancia respecto al Ultra original.
- Integracion con harness/adapter (etiqueta `harness-adapter` en el repo).
- Soporte de cuantizacion mixta en un perfil candidato no publicado.
- Capacidades de vision y audio: no disponibles en la informacion proporcionada (la version v4 menciona Vision, pero no aplica a este v3).

## Casos de uso

- Agentes de tool calling en produccion: el modelo esta optimizado para llamadas a herramientas en paralelo, con 186/200 en BFCL v3 parallel frente a 124/200 del Ultra original; es adecuado para orquestadores que emiten varias llamadas simultaneas a APIs.
- Asistentes de codigo con edicion de ficheros: el perfil de decodificacion medido (209,22 tok/s en cuatro ediciones de codigo identicas en bytes) sugiere uso interactivo en IDE o pipelines de revision, aunque sin ganancia demostrada en HumanEval+.
- Pipelines de CI/CD con agentes: la integracion con harness/adapter permite conectar el modelo a frameworks de agentes existentes; el tool calling paralelo reduce el numero de turnos en tareas de verificacion.
- Evaluacion comparativa de tecnicas de merge: util como referencia reproducible para investigar el efecto de fusionar adaptadores LoRA en proyecciones del tronco sin alterar expertos enrutados.
- Despliegue en hardware AMD de gama profesional: el perfil validado en Radeon W7900D de 48 GiB con ROCm 7.2.4 y DFlash2 permite servir el modelo en entornos ROCm sin GPU NVIDIA.
- Inferencia con offload en equipos modestos: el perfil Q4 PLE se probo en una RTX 4060 de 8 GiB con 32 GB de RAM y offload sustancial a disco, apto para pruebas y desarrollo local no critico.
- Experimentacion con cuantizacion PLE: la eleccion entre PLE Q4 (11,52 GB) y Q8 (21,76 GB) permite ajustar el compromiso entre calidad y huella de disco en funcion del presupuesto de almacenamiento.

## Benchmarks y rendimiento

Evaluacion pareada independiente en Radeon W7900D de 48 GiB, ROCm 7.2.4, mismo fork de Strata, PLE Q8, KV en int8, contexto de 8K, DFlash2 activado y MTP nativo desactivado:

| Evaluacion | Ultra original afinado | Ultra + Pi-Agent v3 (merge) |
|---|---:|---:|
| BFCL v3 parallel | 124/200 | 186/200 |
| BFCL v3 parallel_multiple | 152/200 | 177/200 |
| HumanEval+ pass@1 | 147/164 | 147/164 |
| Decodificacion mediana en cuatro ediciones de codigo identicas en bytes | 203,33 tok/s | 209,22 tok/s |

El autor aclara que el 69,0% a 90,75% reportado cubre solo esos dos splits de BFCL y no el leaderboard completo. HumanEval+ se evaluo con casos oficiales y un grader WASM independiente; no se ejecutaron herramientas reales. No hay datos de MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la model card advierte que las cifras de descarga (28,08 GB de pesos, 39,60 GB con PLE Q4, 49,84 GB con PLE Q8) son tamano en disco y no requisitos de VRAM.
- GPU recomendada para el perfil validado: Radeon W7900D de 48 GiB con ROCm 7.2.4 (evaluacion oficial del autor).
- GPU consumer: perfil Q4 PLE con smoke test en RTX 4060 de 8 GiB y 32 GB de RAM, con offload sustancial a disco; no se garantiza rendimiento en produccion.
- Opciones de despliegue: runtime nativo Strata con `--model-path` personalizado, fichero PLE Q4 o Q8 y directorio `tokenizer/` junto a los pesos; sidecar opcional DFlash2 de RadixArk. No es compatible con llama.cpp, vLLM, Ollama ni TGI en el formato `.strata` distribuido.
- Latencia y throughput: 209,22 tok/s de decodificacion mediana en el perfil W7900D con DFlash2; no hay datos de latencia prefill ni de otros perfiles.
- Almacenamiento: 28,08 GB de pesos principales mas 11,52 GB (PLE Q4) o 21,76 GB (PLE Q8), mas tokenizer y assets opcionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ultra-Pi-Agent-v3 | 35B totales / 3B activos | No disponible (8K en evaluacion) | BFCL v3 parallel 186/200; HumanEval+ 147/164 | Apache 2.0 | Publicado en HF; archivo historico |
| Qwen4-35B-A3B-Strata Ultra (base) | 35B totales / 3B activos | No disponible | BFCL v3 parallel 124/200; HumanEval+ 147/164 | No disponible en la informacion | Upstream `strata-engine` |
| Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF | No disponible | No disponible | 88,38% GPQA (segun model card v3) | No disponible en la informacion | Publicado en HF; version recomendada |
| Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit | No disponible | No disponible | No disponible | No disponible en la informacion | Publicado en HF; Apple Silicon |

La comparativa se limita a variantes del mismo linaje, ya que no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Release comunitario no oficial: no es una publicacion de Qwen ni de Strata; el autor recomienda migrar a v4 o v4.2.
- Repositorio en estado de archivo: el propio README indica que v3 esta superado por `v4-Mixed-GGUF` y `v4-Standard-MLX-4bit`.
- Formato propietario: los pesos `.strata` exigen runtime nativo Strata; no hay GGUF ni safetensors del modelo fusionado en este repositorio.
- Dependencia de ficheros externos: el PLE y el tokenizer no estan incluidos y deben descargarse del repositorio upstream en una revision concreta.
- Evaluacion limitada: las mejoras se demuestran solo en dos splits de BFCL v3 en un unico hardware (W7900D) con un perfil concreto; no hay ganancia en HumanEval+ y no se ejecutaron herramientas reales.
- Perfil mixto no publicado: las puntuaciones de 88,38% GPQA mencionadas para v4 no aplican a este release; el perfil mixto de 20,84 GB de v3 no tiene pesos publicados.
- Riesgo de alucinacion y sesgos: no se documentan analisis de sesgo ni tasas de alucinacion en la informacion disponible.
- Idiomas y contexto: no se especifican idiomas soportados ni longitud de contexto nativa; el contexto de 8K usado en la evaluacion no debe asumirse como maximo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el adaptador tienen condiciones propias que conviene verificar antes de produccion.
- Descargas y validacion: el repo registra 0 descargas y 2 likes en el momento de la ficha; la verificacion de integridad debe hacerse con los ficheros SHA-256 publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Ultra-Pi-Agent-v3
- Pesos principales (`.strata`): https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Ultra-Pi-Agent-v3/resolve/main/Qwen4-35B-A3B-Ultra-Pi-Agent-v3.strata?download=true
- Repositorio GitHub (setup, receta de merge y evaluaciones): https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Sumas SHA-256 del release: https://github.com/YanYunCY/qwen4-ultra-pi-agent/blob/main/SHA256SUMS
- Guia de Windows: https://github.com/YanYunCY/qwen4-ultra-pi-agent/blob/main/docs/WINDOWS.md
- Configuracion de runtime ROCm: https://github.com/YanYunCY/qwen4-ultra-pi-agent/blob/main/docs/RUNTIME.md
- Modelo base Strata (PLE y tokenizer): https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/tree/be0314cb8e869650794a139c336a62af475ec561
- PLE Q4: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/resolve/be0314cb8e869650794a139c336a62af475ec561/Qwen4-35B-A3B-PLE-Q4.gguf?download=true
- PLE Q8_0: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/resolve/be0314cb8e869650794a139c336a62af475ec561/Qwen4-35B-A3B-PLE-Q8_0.gguf?download=true
- Sumas SHA-256 del PLE upstream: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/resolve/be0314cb8e869650794a139c336a62af475ec561/SHA256SUMS.txt
- Sidecar DFlash2 opcional: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Version recomendada v4 GGUF: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF
- Version recomendada v4 MLX 4-bit: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit
