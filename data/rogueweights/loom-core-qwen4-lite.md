# RogueWeights/loom-core-qwen4-lite

## Resumen

LoomCore v1.1 Lite (`RogueWeights/loom-core-qwen4-lite`) es un "sistema operativo estructural" de 2,84 GB extraido del modelo MoE abierto `Qwen4-35B-A3B` (Qwen Team, Alibaba Cloud) mediante escaneo de pesos sin datos, sin destilacion y descartando la tabla PLE `L01` (17,9 GB) y los expertos enrutados (26,2 GB). Lo publica RogueWeights el 26 de diciembre de 2026 bajo licencia Apache-2.0 y en formato MLX para Apple Silicon.

El modelo no funciona como un LLM autonomo clasico, sino como un co-procesador o "backbone" estructural que se empareja con un host intacto (por ejemplo `Qwen3.5-4B` o `OLMo-2-1B`) y con cartuchos de conocimiento `.loomcart/` paginados en Q4. Segun la model card, la combinacion рекомендуada (Round-Trip Co-Processor con host `Qwen3.5-4B`) alcanza 35-48 tok/s usando 7,7-8,9 GB de RAM, y el modo "One-Way Ultra-Tiny" con un host de 1B-3B alcanza 44-68 tok/s en 4,5-7,3 GB de RAM, con un intercambio en caliente de cartuchos de unos 145 ms. Es relevante porque propone un paradigma de despliegue modular en el que el conocimiento concreto se carga y descarga como cartuchos sobre un nucleo estructural de 40 capas, en lugar de servir un modelo monolitico de 35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone estructural de 40 capas extraido de MoE (`Qwen4-35B-A3B`); DeltaNet/QSA, 4-stream hyper-connections, routers y normas; backbone puro MLX |
| Parametros totales | No disponible (repo de 2,84 GB; `loomcore.safetensors` 2,39 GB + `l00_forge_experts.safetensors` 0,45 GB) |
| Parametros activos | No disponible (el donor era MoE `35B-A3B`, pero los expertos enrutados se descartan en el extracto) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos mixtos: Q6 (DeltaNet/QSA/embed/lm_head/shared_expert), Q8 (4-stream hyper-connections), BF16 (routers/norms), Q4 (capa 0 verbatim tape forge); cartuchos `.loomcart` en Q4 |
| Idiomas soportados | No disponible (la model card menciona que el host `Qwen3.5-4B` es multilingue con vocabulario compartido de 248K) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), mas `config.json`, `manifest.json` con verificación SHA-256 y tokenizer de Qwen4 |

## Arquitectura y entrenamiento

LoomCore v1.1 Lite es un extracto estructural de 40 capas obtenido de los pesos estaticos de `Qwen4-35B-A3B` mediante el escaneo "zero-data weight scanner" (`scry`), sin destilacion ni reentrenamiento. Conserva componentes estructurales como las capas DeltaNet/QSA, las hyper-connections de 4 flujos, los routers y las normas, y una capa 0 (`l00_forge_experts.safetensors`, 0,45 GB) descrita como "verbatim tape forge" que la model card senala como critica para la precision numerica y de digitos. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO o alineacion.

El despliegue se organiza en dos modos. En el modo Round-Trip Co-Processor, un host intacto (`Qwen3.5-4B` o `NVIDIA Dory 2.0 4B` de 4 bucles) conversa con LoomCore, que actua como co-procesador respaldado por cartuchos `.loomcart` paginados automaticamente en Q4; la model card afirma que este modo preserva los benchmarks de matematicas y codigo del host (`ARC 89/100`, `GSM8K 13/50`) ademas de la recuperacion de especialistas. En el modo One-Way Ultra-Tiny, LoomCore se dirige desde un host de 1B-3B (`OLMo-2-1B`, `Gemma-3-1B`, `SmolLM3-3B`) mediante un `.loomkey/` de 54-96 MB llamado "Plato's Key". El runtime (CLI `loom` de `rogueweights-loom >= 0.6.0`) es propietario y no forma parte del paquete de pesos.

## Capacidades

- Generacion de texto asistida por el host: LoomCore no genera texto de forma autonoma; aporta estructura y recuperacion de conocimiento al host intacto emparejado.
- Recuperacion de conocimiento especializado por cartuchos: intercambio en caliente de `.loomcart` en Q4 con latencia de ~145 ms segun la model card.
- Precision numerica y de digitos: la capa 0 verbatim tape forge (`s3`) esta disenada para sostener matematicas y codigo.
- Razonamiento multi-bucle: compatible con hosts de 4 bucles como `NVIDIA Dory 2.0 4B`.
- Integracion tipo co-procesador: servidor local con CLI (`loom serve --coprocessor`, `loom chat`) y consola interactiva (`loom console`) para el modo One-Way.
- Capacidades multilingues: dependen del host emparejado; el vocabulario compartido de 248K de `Qwen3.5-4B` se cita como soporte.
- Tool calling, function calling, capacidades de agentes, vision y audio: no documentados en la informacion disponible.

## Casos de uso

- Despliegue local en Mac con Apple Silicon: ejecutar un par host + LoomCore en 7,7-8,9 GB de RAM a 35-48 tok/s según la model card, sin necesidad de GPU dedicada.
- Asistentes de dominio con carga y descarga de conocimiento: cargar y sustituir cartuchos `.loomcart` especializados (documentacion interna, guias tecnicas) segun la consulta, con ~145 ms por intercambio, para ofrecer respuestas de nicho sin servir un modelo mayor.
- Entornos con memoria muy limitada: usar el modo One-Way con un host de 1B-3B y un `.loomkey/` de 54-96 MB para ejecutar desde 4,5 GB de RAM, adecuado para portatiles o equipos sin GPU.
- Asistencia matematica y de codigo en el dispositivo: combinar con un host que conserve sus benchmarks (`ARC 89/100`, `GSM8K 13/50`) y la capa 0 verbatim para tareas que exigen precision numerica.
- Investigacion sobre interpretabilidad y modularidad: usar los pesos estructurales extraidos y el escaner `scry` (repositorio de RogueWeights) para estudiar circuitos y expertos internos de un modelo MoE abierto.
- Prototipado de demos locales: el servidor `loom serve --coprocessor` expone una API local (`http://127.0.0.1:8790`) para integrar el par host + LoomCore enaplicaciones de escritorio o scripts de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo en la informacion disponible. La model card cita cifras del host emparejado en el modo Round-Trip (`ARC 89/100`, `GSM8K 13/50`) y metricas de rendimiento del despliegue (35-48 tok/s en 7,7-8,9 GB de RAM; 44-68 tok/s en 4,5-7,3 GB de RAM), pero no resultados propios de LoomCore frente a modelos comparables.

## Requisitos de hardware

- VRAM/RAM estimada: la model card indica 7,7-8,9 GB en modo Round-Trip Co-Processor y 4,5-7,3 GB en modo One-Way Ultra-Tiny.
- Plataforma: backend MLX; la etiqueta `apple-silicon` indica soporte para Mac con chips Apple M-series. No se documenta soporte CUDA ni x86.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; el modelo se distribuye solo en MLX.
- Encaje en GPU de consumo: afirmado para Apple Silicon (memoria unificada), no documentado para GPU discretas.
- Opciones de despliegue: CLI `loom` de `rogueweights-loom >= 0.6.0` con `pip install "rogueweights-loom[mlx] @ git+https://github.com/rogueweights/loom.git"`; comandos `loom serve --coprocessor` y `loom console`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 35-48 tok/s (Round-Trip) y 44-68 tok/s (One-Way), con ~145 ms de intercambio de cartuchos, según la model card.
- Requisitos adicionales: host externo (por ejemplo `Qwen3.5-4B`, `OLMo-2-1B`, `Gemma-3-1B`, `SmolLM3-3B`) y cartuchos `.loomcart` completos; sin ellos no hay generacion de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoomCore v1.1 Lite (`RogueWeights/loom-core-qwen4-lite`) | No disponible (2,84 GB de pesos) | No disponible | No disponible; 35-68 tok/s según modo | Apache-2.0 | Hugging Face, MLX, Apple Silicon |
| Qwen4-35B-A3B (donor) | 35B totales, ~3B activos (MoE) | No disponible | No disponible | Apache-2.0 | Pesos abiertos de Alibaba Cloud |
| Loom-Core-150M-v1 (`RogueWeights`) | 144M | No disponible | No disponible | No disponible | Hugging Face |
| Host `Qwen3.5-4B` (usado como emparejamiento) | 4B | No disponible (vocabulario compartido 248K) | ARC 89/100, GSM8K 13/50 segun la model card | No disponible | Citado por la model card |

## Limitaciones y advertencias

- Es un extracto estructural, no un modelo autonomo: sin host emparejado y sin cartuchos `.loomcart` no produce texto; esto invalida su uso directo como sustituto de un LLM.
- Requiere el runtime propietario `rogueweights-loom` (Python, MLX) y un ecosistema propio (`scry`, `.loomkey`, `.loomcart`), lo que introduce dependencia de un unico proveedor y de un repositorio Git externo.
- Documentacion tecnica incompleta: faltan parametros exactos, contexto, idiomas, datos de entrenamiento y benchmarks propios.
- Exclusivo de Apple Silicon (MLX): no sirve para servidores con GPU NVIDIA/AMD ni para despliegue en contenedores Linux estandar.
- Los cartuchos de conocimiento y las claves de host son repositorios separados; su disponibilidad y calidad condicionan las capacidades reales.
- Las cifras de rendimiento y de benchmarks citadas provienen solo de la model card del autor y no se han verificado de forma independiente.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un co-procesador, la fidelidad depende del host y de los cartuchos.
- Licencia Apache-2.0 en los pesos, pero la licencia del runtime CLI no se especifica en la informacion disponible; verificar antes de uso comercial.
- Repositorio con 76 descargas y 0 likes, creado el 26 de diciembre de 2026: ecosistema muy reciente y sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RogueWeights/loom-core-qwen4-lite
- Codigo y CLI Loom: https://github.com/rogueweights/loom
- Matriz de compatibilidad: https://github.com/rogueweights/loom/blob/main/COMPATIBILITY.md
- Escaner de pesos sin datos (scry): https://github.com/rogueweights/scry
- Host adapters `.loomkey`: https://huggingface.co/RogueWeights/loom-keys-qwen4
- Cartuchos de habilidades `.loomcart`: https://huggingface.co/RogueWeights/loom-cartridges-qwen4-q4
- Nucleo nativo en bucle (144M): https://huggingface.co/RogueWeights/Loom-Core-150M-v1
- Paper "Reading Circuits from Static Weights": https://doi.org/10.5281/zenodo.25643571
- Paper "The Hidden Operating System Inside Large Language Models": https://doi.org/10.5281/zenodo.25676413
- Showcase: https://rogueweights.com
