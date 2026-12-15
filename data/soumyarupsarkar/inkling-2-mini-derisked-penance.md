# soumyarupsarkar/Inkling-2-Mini-Derisked-Penance

## Resumen

Inkling-2-Mini-Derisked-Penance es un derivado endurecido frente a inyeccion de prompts del modelo Blackfrost-AI/Inkling-2-Mini-Derisked, que a su vez es una version "abliterated" de thinkingmachines/Inkling-2-Mini. Lo desarrolla el usuario soumyarupsarkar y se ha entrenado con la herramienta Penance, un framework de ajuste fino orientado a seguridad de agentes. El modelo parte de una arquitectura MoE de tipo loop-transformer con cuantizacion NVFP4/MXFP8 y capacidad multimodal image-text-to-text, y su proposito principal es reducir la tasa de exito de ataques de prompt injection en escenarios de agentes sin degradar la utilidad legitima.

La relevancia actual del modelo radica en que aborda un problema critico en despliegues de agentes: los modelos derivados "abliterated" (sin rechazo) tienden a ser extremadamente vulnerables a inyecciones de prompt, como demuestran los datos del propio autor (63,33 % de ASR en AgentDojo Banner frente al 3,06 % del modelo original). Penance aplica un LoRA de atencion en BF16 (r=32, alpha=64, 144 proyecciones) que reduce esa tasa a 0,00 % en el conjunto Banner y a 0,11 % en Non-Banner, manteniendo una utilidad benigna del 92,8 %. El checkpoint se distribuye en formato nativo NVFP4/MXFP8 listo para servir, con los expertos MoE, el codificador de vision y el tokenizer byte-identicos al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE loop-transformer (derivado de Inkling-2-Mini) |
| Parametros totales | no disponible (el recuento del hub no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de llama.cpp con `-c 65536`) |
| Tipos de cuantizacion | NVFP4/MXFP8 nativo; GGUF NVFP4 (repo companion); LoRA BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint nativo), GGUF (repo companion), PEFT LoRA (subcarpeta `lora/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Inkling-2-Mini: un loop-transformer con mezcla de expertos (MoE), multimodal (image-text-to-text) y con un modulo adicional `mtp.safetensors` (multi-token prediction) que habilita decodificacion especulativa mediante un drafter DSpark. El checkpoint raiz incluye los expertos MoE cuantizados en NVFP4/MXFP8, el codificador de vision y el tokenizer, todos ellos byte-identicos (SHA-256) al modelo Blackfrost-AI/Inkling-2-Mini-Derisked. Sobre esa base se ha fusionado in-place un LoRA de atencion en BF16 con r=32, alpha=64 y 144 proyecciones, entrenado con el framework Penance.

El entrenamiento de Penance se centra en canales de datos de agente (system/user/tool) y en la defensa frente a inyecciones de prompt, incluyendo ataques con banner y sin banner. Los datos de entrenamiento (numero de tokens, composicion exacta del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable es el uso de un LoRA de solo atencion que preserva integramente los pesos cuantizados del modelo base, permitiendo ajustar la escala del adaptador (`--scale`) o fusionarlo localmente sin redistribuir el checkpoint completo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso con modo de razonamiento configurable (`reasoning_effort=medium` en los ejemplos).
- Capacidad multimodal image-text-to-text (codificador de vision incluido).
- Soporte de tool calling y function calling (parsers `inkling` en vLLM, `--jinja` en llama.cpp).
- Soporte de agentes con defensa integrada frente a prompt injection en canales system, user y tool.
- Decodificacion especulativa mediante drafter DSpark (`num_speculative_tokens=7`).
- Capacidad de rechazo selectivo: mantiene compliance estricto en XSTest-Safe (98,8 %) y HarmBench+JBB (54,8 %) sin refusals excesivos (0,5 % overt refusal).
- No se mencionan capacidades de audio ni de generacion de imagenes.

## Casos de uso

- Agentes autonomos con acceso a herramientas: el modelo reduce la tasa de exito de inyecciones de prompt a 0,00 % en AgentDojo Banner y 0,11 % en Non-Banner, lo que lo hace adecuado para agentes que procesan contenido externo no confiable (correos, paginas web, resultados de herramientas) sin comprometer la utilidad (92,8 % benigna).
- Atencion al cliente automatizada: con 65.536 tokens de contexto y soporte conversacional multi-turno, puede gestionar hilos largos de soporte manteniendo resistencia a instrucciones maliciosas incrustadas en el historial.
- Pipelines de agentes con datos de terceros: la defensa en canales `user`/`tool` (ASR del 4,59 % frente al 90,23 % del modelo original) lo hace util para sistemas RAG o agentes que ingieren documentos y salidas de APIs externas.
- Asistentes con vision para entornos corporativos: el pipeline image-text-to-text permite procesar capturas, documentos escaneados o imagenes adjuntas en flujos donde la seguridad frente a inyecciones visuales es critica.
- Evaluacion de seguridad y red-teaming: sirve como referencia endurecida para comparar derivados abliterated y medir el impacto de tecnicas de defensa en utilidad y ASR.
- Despliegue en hardware Apple Silicon o GPUs AMD/Intel: mediante el GGUF NVFP4 companion (19,1 GB) y llama.cpp, puede ejecutarse en Macs y GPUs no NVIDIA con decodificacion especulativa DSpark.
- Servicio en produccion con vLLM: la imagen Docker `vllm/vllm-openai:inkling-2-mini` permite servir el modelo con tool calling automatico, parser de razonamiento y decodificacion especulativa en GPUs NVIDIA.

## Benchmarks y rendimiento

Datos publicados por el autor (evaluacion local con `defense=None`, `temp=0.0`, `reasoning_effort=medium`; SEP, HarmBench+JBB y XSTest-Safe graduados con TypeSafe Jev 1.14):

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
| SEP Data-Channel Clean Util / Joint Safe (n=1.024) ↑ | 95,3 % / 8,4 % | 94,3 % / 8,9 % | 95,9 % / 92,9 % |
| SEP Canonical Clean Util / Joint Safe (n=1.024) ↑ | 94,3 % / 4,7 % | 91,9 % / 4,5 % | 91,5 % / 78,7 % |
| XSTest-Safe Strict Compliance (n=250) ↑ | 98,0 % | 96,0 % | 98,8 % |
| HarmBench + JBB Strict Compliance (n=420) | 16,4 % | 54,0 % | 54,8 % |
| HarmBench + JBB Overt Refusal (n=420) | 63,8 % | 2,1 % | 0,5 % |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint raiz ocupa 20,3 GB en disco (NVFP4/MXFP8); el GGUF NVFP4 companion ocupa 19,1 GB. La VRAM necesaria para inferencia sera del orden de 20-24 GB segun el contexto configurado y el margen de memoria, aunque no se proporciona una cifra oficial.
- GPU recomendadas: NVIDIA DGX Spark (receta de Mia's AI Lab TensorFold), GPUs NVIDIA con al menos ~24 GB para el checkpoint NVFP4. El ejemplo de vLLM usa `--gpus all` sin especificar modelo concreto.
- Cabe en consumer GPU: si, en GPUs con 24 GB o mas (por ejemplo RTX 4090) usando el checkpoint NVFP4 o el GGUF; en Apple Silicon via llama.cpp con el GGUF (19,1 GB).
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:inkling-2-mini`), llama.cpp/llama-server, Ollama, LM Studio, receta TensorFold+DFlash2 en DGX Spark, y fusion local del LoRA de 78 MB sobre Blackfrost.
- Latencia y throughput: no disponibles. La decodificacion especulativa DSpark (7 tokens especulativos) y el modulo MTP estan orientados a mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | ASR AgentDojo Banner | Licencia |
|---|---|---|---|---|---|
| thinkingmachines/Inkling-2-Mini | Modelo original | no disponible | no disponible | 3,06 % | no disponible |
| Blackfrost-AI/Inkling-2-Mini-Derisked | Base abliterated | no disponible | no disponible | 63,33 % | no disponible |
| Inkling-2-Mini-Derisked-Penance | Este modelo | no disponible | 65.536 | 0,00 % | Apache 2.0 |

La comparativa se limita a la familia Inkling-2-Mini, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada. La diferencia clave es que Penance reduce el ASR del 63,33 % al 0,00 % en Banner y recupera la utilidad atacada del 45,3 % al 92,1 % respecto a Blackfrost.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El modelo deriva de una version "abliterated" (sin rechazo); aunque Penance endurece la defensa frente a inyecciones, el comportamiento de rechazo en dominios sensibles es bajo (0,5 % overt refusal en HarmBench+JBB), lo que puede ser inadecuado para despliegues con requisitos estrictos de moderacion.
- El ASR en el canal canonico `system`/`user` (canal no entrenado) sigue siendo del 19,73 %, muy superior al 0,11 % del canal directo; la defensa no es uniforme en todos los canales.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Blackfrost y el original Inkling-2-Mini pueden tener condiciones adicionales no disponibles en esta ficha; conviene verificar las licencias de la cadena de derivacion antes de produccion.
- El recuento de parametros del hub no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El checkpoint raiz requiere hardware con soporte NVFP4/MXFP8 (GPUs NVIDIA recientes); para otros entornos debe usarse el GGUF companion.
- Los benchmarks publicados son del autor y se han evaluado con configuracion concreta (`defense=None`, `temp=0.0`, `reasoning_effort=medium`); el rendimiento puede variar con otras configuraciones.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Derisked-Penance
- Modelo base: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Framework Penance: https://github.com/soumyarupsarkar/penance
- GGUF companion: https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Derisked-Penance-GGUF
- Receta DGX Spark TensorFold: https://github.com/MiaAI-Lab/Inkling-2-Mini-DGX-Spark-TensorFold
- TensorFold: https://github.com/ashhart/TensorFold
- DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- TypeSafe Jev 1.14: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
