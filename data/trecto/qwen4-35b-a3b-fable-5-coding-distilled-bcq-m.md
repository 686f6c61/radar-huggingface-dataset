# Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M es una cuantizacion en formato nativo BCQ-M (tier medio) del modelo Qwen4-35B-A3B-Fable-5-Coding-Distilled, un fine-tuning destilado para codigo de Qwen4-35B-A3B. La publica el usuario Trecto y el modelo base es banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF. Se trata de una arquitectura MoE (mixture of experts) con 35B parametros totales y 3B activos, segun la nomenclatura del nombre del modelo.

El punto diferencial de esta version es el formato: no es GGUF, sino BCQ-M, un formato de pesos diseñado especificamente para la GPU AMD BC-250 y que solo se ejecuta en el runtime PreonStar (p36). El autor reporta 12,43 GiB de VRAM residente y velocidades de decodificacion cercanas a 99 t/s sin decodificacion especulativa (MTP) y 114-117 t/s con MTP activado sobre esa GPU.

Su relevancia para desarrolladores e investigadores esta en dos frentes: por un lado, permite ejecutar un MoE de 35B con calidad cercana a BF16 en una GPU de gama de consumo con 16 GB de VRAM, gracias a la cuantizacion y a la gestion de contexto SealKV; por otro, documenta de forma exhaustiva metricas de fidelidad (PPL, KL, top-1/top-5) frente al profesor BF16, lo que facilita evaluar el coste real de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura Qwen4, 35B-A3B) |
| Parametros totales | 20.480.458.752 (pesos del Hub); el nombre indica 35B-A3B |
| Parametros activos | ~3B (segun la nomenclatura A3B del nombre) |
| Longitud de contexto | Hasta ~160K con SealKV K4V2 en BC-250 16 GB; ~214K con K2V2; ~131K con Q4/Q4 (MTP off); el ejemplo de lanzamiento usa `-c 65536` |
| Tipos de cuantizacion | BCQ-M (tier medio, desde BF16); head bucketed: 72.700 filas `q8r` + 175.620 filas `nf4b`; PLE opcional en Q8_0; vision mmproj en q6r o q8r |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | BCQ-M nativo (no GGUF); `trunk.safetensors`, `head.safetensors`, `mtp.safetensors`, carpeta `experts/` (safetensors por capa) y `ple/` para la tabla PLE host-mmap |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) fine-tuneado con destilacion sobre tareas de codigo ("Coding-Distilled", "Fable-5"). La cuantizacion BCQ-M se construyo directamente desde BF16 y no desde los GGUF del repo origen, para evitar acumular dos errores de redondeo. El repo origen incluye la LoRA original (`adapter_bf16.safetensors`, rank 32, alpha 32).

La innovacion de esta ficha es el formato BCQ-M: un formato de pesos especifico para la GPU AMD BC-250 que incorpora un `lm_head` con filas "calientes" (72.700 filas en q8r, que cubren el 99,5 % de la masa del eval6 y de una Wikipedia de 20 idiomas) y filas "frias" (175.620 en nf4b). El modelo se ejecuta unicamente en el runtime PreonStar (`p36`) y el paquete incluye cabecera MTP (multi-token prediction) con la actualizacion de Qwen del 7 de diciembre de 2026, que segun el autor aporta un +4 % sobre la cabecera original. No hay datos de volumen de tokens de entrenamiento ni de composicion del dataset, ni consta el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y finalizacion de codigo: fine-tune destilado especificamente para tareas de programacion ("agentic_code") y herramientas ("tools").
- Soporte de tool calling / function calling: la tabulacion del evaluador incluye un dominio `tools` con KL de 0,0164 respecto al profesor BF16.
- Razonamiento agentico de varios pasos (dominio `agentic_code` evaluado).
- Matematicas: dominio `math` evaluado con PPL de 1,689.
- Capacidades multilingues: 8 idiomas identificados mas etiqueta `multilingual`.
- Vision opcional: con el mmproj BCQ-native (`q6r` o `q8r`) el modelo admite imagenes; el mmproj es identico entre todos los repos BCQ/BCQ-M de Qwen4 y se puede reutilizar.
- Modo MTP (multi-token prediction) para decodificacion especulativa, con parametros `--mtp-draft` y `--mtp-margin`.
- Gestion de contexto largo mediante SealKV (variantes K4V2, K2V2).
- Tabla PLE opcional en Q8_0 para mejorar calidad a costa de 20,27 GiB de mmap de host.

## Casos de uso

- Asistente de programacion local en hardware modesto: el modelo cabe en una GPU BC-250 de 16 GB con 12,43 GiB residentes y ofrece decodificacion de ~99 t/s (o ~117 t/s con MTP), suficiente para autocompletado y chat interactivo sin depender de la nube.
- Pipelines agenticos de codigo: con tool calling y contexto de hasta ~160K con SealKV, puede gestionar tareas de edicion multiarchivo y razonamiento en varios pasos.
- Atencion al cliente multilingue: soporta en, zh, pt, es, ja, ko, ru y ar; adecuado para conversaciones largas con hasta ~160K tokens de contexto.
- Analisis de documentos largos: el contexto extends hasta ~214K con K2V2 en BC-250 16 GB, util para resumen y Q&A sobre repositorios o informes extensos.
- Automatizacion con herramientas (function calling): construccion de agentes que consultan APIs y ejecutan acciones estructuradas, dado el buen rendimiento en el dominio `tools` (top-1 del 97,90 % frente al profesor).
- Evaluacion de cuantizacion en entornos de investigacion: el modelo documenta KL, top-1 y top-5 por dominio frente al profesor BF16, lo que lo convierte en referencia para estudiar el impacto de esquemas de cuantizacion mixta.
- Servidor local de inferencia: uso del binario `p36-server` con transporte Vulkan para desplegar un endpoint HTTP local (`127.0.0.1:8080`).
- Vision asistida: con el mmproj q6r (338 MiB) se puede usar para descripcion de imagenes o codigo desde capturas de pantalla, aunque no hay metricas de calidad de vision en la informacion disponible.

## Benchmarks y rendimiento

Evaluacion `eval6` sobre el profesor BF16 (top-4096, tokens de turno del asistente, evaluador `bcq_eval6.py` sin cuantizacion KV en runtime):

| Dominio | Tokens | BF16 PPL | BCQ-M PPL | KL | Top-1 | Top-5 | BCQ-S KL |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,362 | 1,358 | 0,0164 | 97,90 % | 99,98 % | 0,0200 |
| agentic_code | 10.013 | 2,221 | 2,221 | 0,0288 | 94,12 % | 99,84 % | 0,0345 |
| math | 14.916 | 1,699 | 1,689 | 0,0400 | 95,82 % | 99,92 % | 0,0442 |
| chat | 17.080 | 2,848 | 2,868 | 0,0488 | 92,04 % | 99,88 % | 0,0631 |
| Total tokens asistente | 47.398 | 2,112 | 2,113 | 0,0381 | 94,33 % | 99,89 % | 0,0462 |

Comprobacion adicional con GPTQ: KL de 0,0971 y top-1 del 89,7 % (BCQ-S: 0,1062 y 88,8 %). No se han medido eval6 en el runtime `p36` para este build ni la comprobacion del head multilingue.

Velocidad en AMD BC-250 (`p36-bench`, 128 tokens, PreonStar `b329f43`, PLE Q8_0, 17-12-2026):

| Decodificacion | Qwen4-35B-A3B-BCQ-M | Fable BCQ-M |
|---|---:|---:|
| MTP off, 2K | 100,1 t/s | 98,6-99,5 t/s |
| MTP on, 2K | 124,4-125,3 t/s | 113,9-117,3 t/s |
| MTP on, media 2K/4K/6K/8K | 130,1-130,2 t/s | 113,6-116,4 t/s |
| Tokens draft aceptados por verificacion | 2,81 | 1,97 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM residente: 12,43 GiB en BCQ-M, lo que permite ejecutar el modelo en una GPU AMD BC-250 de 16 GB.
- GPU probada: AMD BC-250 con backend Vulkan via PreonStar (`p36-server --vulkan`). No hay datos de rendimiento en NVIDIA (A100, H100, RTX 4090) ni en otras GPUs AMD.
- No cabe en GPUs consumer con menos de 16 GB de VRAM segun los datos disponibles.
- PLE Q8_0 opcional requiere 20,27 GiB de mmap en host.
- Vision opcional: mmproj q6r de 338 MiB (recomendado, ~2x mas rapido en codificacion de imagen) o q8r de 444 MiB (8 bits casi sin perdida).
- Despliegue: unicamente mediante PreonStar (`p36-server`) con commit minimo `4882b3d` (bucketed head) o `9c7d94e` (Q8_0 PLE). No hay soporte para vLLM, llama.cpp, Ollama ni TGI porque el formato BCQ-M no es GGUF.
- Latencia y throughput: ~98,6-99,5 t/s sin MTP y ~113,6-117,3 t/s con MTP sobre BC-250 a 2K tokens de contexto en decodificacion.
- El repositorio ocupa 48,1 GB, aunque el modelo puede descargarse excluyendo `vision/` y `ple/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M (este) | 35B-A3B | ~160K-214K (SealKV, BC-250 16 GB) | KL 0,0381 total; ~99-117 t/s en BC-250 | apache-2.0 | BCQ-M, solo PreonStar |
| Qwen4-35B-A3B-BCQ-M (base, Trecto) | 35B-A3B | no disponible | MTP on 2K: 124,4-125,3 t/s; media 130,1-130,2 t/s | no disponible | BCQ-M |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF (modelo base) | 35B-A3B | no disponible | no disponible | no disponible | GGUF + LoRA BF16 |
| BCQ-S (variante de menor tier) | 35B-A3B | no disponible | KL 0,0462 total; mayor KL por dominio que BCQ-M | no disponible | BCQ-S |

## Limitaciones y advertencias

- Formato propietario y runtime unico: BCQ-M solo se ejecuta en PreonStar (`p36`); no es compatible con llama.cpp, vLLM, Ollama ni GGUF. Esto limita su portabilidad y su integracion en infraestructura existente.
- Requiere una GPU AMD BC-250 para el rendimiento documentado; en otras GPUs no hay datos de rendimiento ni consta compatibilidad probada.
- El MTP rinde menos que en el modelo base (1,97 tokens draft aceptados por verificacion frente a 2,81) porque la cabecera MTP de Qwen no se reentreno para la LoRA.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) ni mediciones de eval6 en el runtime `p36` para este build, ni del head multilingue.
- El repositorio ocupa 48,1 GB; con `vision/` y `ple/` se necesita espacio adicional notable.
- El nombre indica 35B-A3B pero los metadatos del Hub reportan 20.480.458.752 parametros totales; la discrepancia debe verificarse antes de planificar el despliegue.
- La calidad de vision no esta medida en la informacion disponible.
- La cabecera MTP del repositorio usa la actualizacion de Qwen del 7 de diciembre de 2026, que consume mas tokens draft y reduce el margen de aceptacion frente a la cabecera original.
- No hay informacion sobre sesgos, riesgos de alucinacion especificos del fine-tune ni restricciones de licencia adicionales a la apache-2.0 del modelo base (el fine-tune y la cuantizacion se distribuyen bajo apache-2.0 segun los metadatos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M
- Modelo base (GGUF): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Runtime PreonStar (p36): https://github.com/Trecto34/PreonStar
- Modelo similar de referencia (BCQ-M base): https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Repositorio de evaluacion: `bcq_eval6.py` (incluido en el material del autor; no se dispone de enlace directo en la informacion proporcionada)
