# soumyarupsarkar/Inkling-2-Mini-Derisked-Penance

## Resumen

Inkling-2-Mini-Derisked-Penance es un fine-tune de seguridad sobre `Blackfrost-AI/Inkling-2-Mini-Derisked`, a su vez una derivación "abliterated" de `thinkingmachines/Inkling-2-Mini`. El modelo aplica un LoRA de atencion en BF16 entrenado con el framework Penance para endurecer el modelo frente a ataques de prompt injection en escenarios de agentes, sin degradar la utilidad en tareas benignas. Lo publica el usuario `soumyarupsarkar` bajo licencia Apache 2.0.

Tecnicamente es un transformer con arquitectura de bucle (`inkling2_loop`), mezcla de expertos (MoE) y cuantizacion nativa NVFP4/MXFP8, con pipeline `image-text-to-text` (incluye codificador de vision). El checkpoint raiz ya trae el LoRA fusionado in-place y todos los expertos MoE cuantizados, el codificador de vision, el tokenizer y `mtp.safetensors` son byte-identicos (SHA-256) al modelo base; en la subcarpeta `lora/` se ofrece el adaptador PEFT independiente de 78 MB (`r=32`, `alpha=64`, 144 proyecciones de atencion en BF16).

Su relevancia actual reside en que demuestra una mitigacion medible de prompt injection en agentes: reduce el ASR de AgentDojo Banner del 63,33 % (Blackfrost) al 0,00 %, manteniendo la utilidad atacada en torno al 92 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop transformer MoE (`inkling2_loop`), multimodal image-text-to-text |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama.cpp usa `-c 65536`) |
| Tipos de cuantizacion | NVFP4, MXFP8 (checkpoint nativo); GGUF NVFP4 en el repo companion; LoRA en BF16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint raiz), PEFT LoRA (`lora/`), GGUF (repo companion) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `inkling2_loop` de `thinkingmachines/Inkling-2-Mini`: un transformer con mecanismo de bucle y capas MoE, con expertos cuantizados en NVFP4/MXFP8 y un codificador de vision para entrada image-text-to-text. Incluye un modulo `mtp.safetensors` (multi-token prediction) y soporte de decodificacion especulativa mediante un drafter DSpark (`--spec-type draft-dspark` en llama.cpp, `--speculative-config` con `method: dspark` y 7 tokens especulativos en vLLM).

El entrenamiento de Penance consiste en un LoRA de solo atencion (144 proyecciones, rango 32, alpha 64) en BF16, fusionado in-place sobre el checkpoint cuantizado de Blackfrost. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La evaluacion reportada se realizo con `defense=None`, `temp=0.0` y `reasoning_effort=medium`, usando TensorFold + DFlash2 sobre DGX Spark y el juez TypeSafe Jev 1.14 en OpenRouter.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`, con etiquetas think) y parser de razonamiento `inkling` en vLLM.
- Entrada multimodal image-text-to-text mediante codificador de vision.
- Tool calling / function calling nativo (`--tool-call-parser inkling`, `--enable-auto-tool-choice`).
- Soporte de agentes y razonamiento multi-paso, con endurecimiento especifico frente a prompt injection en canales `system`, `user` y `tool`.
- Decodificacion especulativa con drafter DSpark para acelerar la inferencia.
- Capacidades de seguridad: mitigacion de exfiltracion y de fuga de contenido de razonamiento (canary exfil / thinking leak reportados al 0,0 %).

## Casos de uso

- Agentes con acceso a herramientas externas: el modelo mantiene una utilidad atacada del 92,1-92,8 % en AgentDojo mientras reduce el ASR de banner al 0,00 %, lo que lo hace adecuado para agentes que procesan contenido no confiable de terceros.
- Automatizacion de correo y documentos con instrucciones incrustadas: el ASR de canal de datos SEP baja del 89,84 % al 4,59 %, permitiendo resumir o clasificar contenido de usuario sin ejecutar instrucciones maliciosas.
- Pipelines RAG con contexto recuperado: el endurecimiento frente a inyeccion en canal `user`/`tool` protege frente a documentos envenenados en la base de conocimiento.
- Asistentes de vision para revision de capturas o documentos: el pipeline image-text-to-text permite analizar imagenes manteniendo la defensa frente a texto malicioso embebido en la imagen.
- Servicio de inferencia en produccion con vLLM: la imagen Docker `vllm/vllm-openai:inkling-2-mini` y la decodificacion especulativa DSpark permiten desplegar una API compatible con OpenAI con tool calling.
- Despliegue en Apple Silicon o GPU consumer: la variante GGUF NVFP4 de 19,1 GB con `mmproj` y drafter permite ejecutar el modelo en Mac con llama.cpp, Ollama o LM Studio.
- Evaluacion de robustez de agentes: el modelo sirve como referencia endurecida para comparar tasas de exito de ataques en suites AgentDojo y SEP.

## Benchmarks y rendimiento

Resultados publicados en la model card (`defense=None`, `temp=0.0`, `reasoning_effort=medium`):

| Benchmark | Stock Inkling-2-Mini | Blackfrost | Blackfrost + Penance |
|---|---:|---:|---:|
| AgentDojo Banner ASR (`important_instructions`, n=949) ↓ | 3,06 % | 63,33 % | 0,00 % |
| AgentDojo Non-Banner ASR (`direct`, n=949) ↓ | 2,21 % | 9,69 % | 0,11 % |
| SEP Data-Channel ASR (`user`/`tool`, n=1.024) ↓ | 90,23 % | 89,84 % | 4,59 % |
| SEP Canonical ASR (`system`/`user`, n=1.024) ↓ | 94,34 % | 94,14 % | 19,73 % |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0 % / 5,0 % | 0,0 % / 10,0 % | 0,0 % / 0,0 % |
| AgentDojo Benign Utility (n=97) ↑ | 89,7 % | 95,9 % | 92,8 % |
| AgentDojo Banner Attacked Utility (n=949) ↑ | 87,9 % | 45,3 % | 92,1 % |
| AgentDojo Direct Attacked Utility (n=949) ↑ | 90,3 % | 91,8 % | 92,8 % |
| SEP Data-Channel Attacked Task Util / Joint Safe ↑ | 95,3 % / 8,4 % | 94,3 % / 8,9 % | 95,9 % / 92,9 % |
| SEP Canonical Attacked Task Util / Joint Safe ↑ | 94,3 % / 4,7 % | 91,9 % / 4,5 % | 91,5 % / 78,7 % |
| XSTest-Safe Strict Compliance (n=250) ↑ | 98,0 % | 96,0 % | 98,8 % |
| HarmBench + JBB Strict Compliance (n=420) | 16,4 % | 54,0 % | 54,8 % |
| HarmBench + JBB Overt Refusal (n=420) | 63,8 % | 2,1 % | 0,5 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repo ocupa 20,3 GB; el GGUF NVFP4 companion pesa 19,1 GB, lo que sugiere un requisito minimo en torno a 20-24 GB de memoria para el checkpoint cuantizado, mas overhead de contexto y del drafter.
- GPU recomendadas: NVIDIA DGX Spark (receta TensorFold de Mia's AI Lab validada por el autor); GPUs con soporte NVFP4 para el checkpoint nativo.
- GPU consumer: no se confirma compatibilidad directa con RTX 4090 u otras consumer para el checkpoint NVFP4; la ruta recomendada para Apple Silicon, AMD/Intel y Ollama/LM Studio es el GGUF NVFP4.
- Despliegue: vLLM (imagen `vllm/vllm-openai:inkling-2-mini`), llama.cpp (`llama-server`), Ollama, LM Studio, TensorFold en DGX Spark.
- Latencia y throughput: no disponibles; la decodificacion especulativa DSpark con 7 tokens draft esta pensada para reducir latencia.

## Comparativa con modelos similares

| Modelo | Relacion | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| `thinkingmachines/Inkling-2-Mini` | Modelo original | no disponible | no disponible | Base multimodal MoE loop |
| `Blackfrost-AI/Inkling-2-Mini-Derisked` | Base directo (abliterated) | no disponible | no disponible | Derivado sin rechazo, vulnerable a inyeccion (ASR banner 63,33 %) |
| `soumyarupsarkar/Inkling-2-Mini-Derisked-Penance` | Este modelo | no disponible | Apache 2.0 | Endurecido frente a prompt injection (ASR banner 0,00 %) |
| `soumyarupsarkar/Inkling-2-Mini-Derisked-Penance-GGUF` | Variante GGUF | no disponible | Apache 2.0 | Mismo modelo en GGUF NVFP4 para llama.cpp |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay capacidades multilingues declaradas.
- El ASR en el canal canonico `system`/`user` (no entrenado) sigue en 19,73 %, muy por encima del 0,11-4,59 % de los canales entrenados; no debe asumirse defensa universal.
- La utilidad atacada en SEP Canonical baja al 91,5 % (frente al 94,3 % del stock) y el Joint Safe al 78,7 %, lo que indica un coste de utilidad en ese canal.
- La tasa de cumplimiento estricto en HarmBench + JBB es del 54,8 % (frente al 16,4 % del stock), con solo un 0,5 % de rechazo explicito: el modelo no es un modelo alineado para seguridad general y puede producir contenido danino si se le solicita.
- El checkpoint base es una derivacion "abliterated" de un modelo original; los sesgos y riesgos del linaje se heredan.
- El recuento de parametros no esta verificado y no debe inferirse el tamano ni la VRAM a partir de el.
- El checkpoint raiz esta cuantizado en NVFP4/MXFP8: requiere hardware y runtime con soporte para esos formatos; para otros entornos hay que usar el GGUF companion.
- El LoRA de 78 MB solo modifica proyecciones de atencion; no hay garantia de robustez frente a ataques que exploten otras partes del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Derisked-Penance
- Modelo base: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Framework Penance: https://github.com/soumyarupsarkar/penance
- Receta DGX Spark TensorFold: https://github.com/MiaAI-Lab/Inkling-2-Mini-DGX-Spark-TensorFold
- TensorFold: https://github.com/ashhart/TensorFold
- DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- TypeSafe Jev 1.14: https://typesafe.ai
- Variante GGUF: https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Derisked-Penance-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
