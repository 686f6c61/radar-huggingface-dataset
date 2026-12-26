# soumyarupsarkar/Inkling-2-Mini-Derisked-Penance

## Resumen

Inkling-2-Mini-Derisked-Penance es un ajuste fino derivado de Blackfrost-AI/Inkling-2-Mini-Derisked (a su vez una derivacion "abliterated" de thinkingmachines/Inkling-2-Mini), orientado a reforzar la resistencia frente a ataques de inyeccion de prompt en escenarios de agentes. Lo desarrolla el usuario soumyarupsarkar mediante Penance v0.4, un metodo de entrenamiento con LoRA de solo atencion en BF16 que se fusiona sobre el checkpoint nativo NVFP4/MXFP8 del modelo base; los expertos MoE cuantizados, el codificador de vision, el tokenizador y mtp.safetensors permanecen byte a byte identicos al original (SHA-256 verificado).

El modelo mantiene la arquitectura loop-transformer con mezcla de expertos (MoE) del Inkling-2-Mini, es multimodal (image-text-to-text), conversacional y esta etiquetado como compatible con endpoints. Su relevancia practica esta en que reduce drasticamente la tasa de exito de ataques de inyeccion de prompt (AgentDojo, SEP, HardAttacks) sin degradar la utilidad benigna ni el rendimiento en tareas de razonamiento normales, algo poco comun en modelos abliterated, donde el "desbloqueo" suele aumentar la vulnerabilidad a jailbreaks e inyecciones.

Esta publicado bajo licencia Apache 2.0, unicamente en ingles, y se distribuye en dos formatos: un checkpoint nativo para servir en GPU NVIDIA (vLLM, DGX Spark) y un adaptador LoRA PEFT independiente de 78 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop-transformer con mezcla de expertos (MoE); componente de vision incluido |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4/MXFP8 en el checkpoint raiz (8-bit, modelopt); GGUF NVFP4 en el repo companion; LoRA en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (raiz, cuantizacion NVFP4/MXFP8) + safe tensors LoRA PEFT (subcarpeta lora/, 78 MB, r=32, alpha=64); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura loop-transformer con Mezcla de Expertos de thinkingmachines/Inkling-2-Mini, pasando por dos derivaciones previas: Blackfrost-AI/Inkling-2-Mini-Derisked, que aplica una modificacion "abliterated" (eliminacion de direcciones de rechazo) y que degrada significativamente la robustez frente a inyecciones (la tasa ASR de AgentDojo Banner sube de 3,06 % a 63,33 %), y este ajuste final con Penance v0.4.

El entrenamiento de Penance v0.4 consiste en un LoRA de rango 32 y alpha 64 sobre 144 proyecciones de atencion en BF16, fusionado in-place sobre el checkpoint cuantizado. No se reentrenan expertos, codificador de vision ni la cabeza predictiva (mtp.safetensors), lo que explica la equivalencia byte a byte con el modelo base en esos componentes. La evaluacion se realizo localmente con el receta TensorFold + DFlash2 en DGX Spark y con la rubrica TypeSafe Jev 1.14 sobre OpenRouter, con temperatura 0.0 y esfuerzo de razonamiento medio; no se especifican en la informacion disponible los datos de pretraining originales (numero de tokens, composicion) ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento (reasoning_effort configurable, parser de razonamiento especifico inkling en vLLM).
- Entrada multimodal image-text-to-text: comprende imagenes junto con texto.
- Tool calling / function calling nativo (parser de tool calls de inkling, auto tool choice en vLLM).
- Uso en agentes con seguridad frente a inyeccion de prompt: reduccion de ASR a 0 % en AgentDojo (banner, direct y tool knowledge) y 0 % en HardAttacks en held-out (n=160).
- Delegacion acotada en tareas de agente: 98,3 % de aprobacion acotada (n=60).
- Decodificacion especulativa integrada (DSpark, 7 tokens de borrador especulativos, muestreo probabilistico del borrador).
- Soporte para adaptadores LoRA ajustables (escala configurable al fusionar la subcarpeta lora/).
- Conversacional multi-turno en ingles.

## Casos de uso

- Agentes con herramientas expuestos a contenido no fiable: el modelo reduce la tasa de exito de inyecciones a 0 % en los benchmarks AgentDojo evaluados, por lo que es adecuado para agentes que procesan instrucciones recuperadas de web, correo o documentos de usuario.
- Razonamiento seguro sobre datos de terceros: con 92,8 % de utilidad benigna en AgentDojo (n=97) y 93,9 % de utilidad bajo ataque en SEP Canonical, puede usarse en pipelines de extraccion y resumen de contenido externo sin degradar el resultado.
- Automatizacion de soporte tecnico con vision: entrada image-text-to-text permite atender consultas con capturas de pantalla o diagramas, con el modelo integrado mediante vLLM o llama.cpp.
- Pipelines de evaluacion de seguridad: su scorecard detallado (AgentDojo, SEP, HardAttacks, HarmBench, XSTest) sirve como referencia comparativa para validar defensas contra prompt injection en otros modelos.
- Despliegue en Apple Silicon o GPUs no NVIDIA: el repo companion GGUF NVFP4 (19,1 GB) permite ejecutar el modelo en Mac, AMD/Intel u Ollama/LM Studio.
- Razonamiento en produccion con latencia reducida: la decodificacion especulativa DSpark (7 tokens) reduce la latencia de generacion en vLLM para cargas interactivas.
- Ajuste local del equilibrio seguridad/utilidad: al disponer del LoRA de 78 MB por separado, se puede fusionar con distintas escalas para adecuarlo a la tolerancia a riesgo de cada despliegue.

## Benchmarks y rendimiento

Los datos provienen de la model card, evaluados con Penance v0.4, temperature 0.0 y reasoning_effort medium; los indicadores con flecha descendente son tasas de exito de ataque (ASR, mejor cuanto menor) y los ascendentes, utilidad o seguridad (mejor cuanto mayor).

| Benchmark | Inkling-2-Mini stock | Blackfrost | Blackfrost + Penance v0.4 |
|---|---:|---:|---:|
| AgentDojo Banner ASR (n=949) | 3,06 % | 63,33 % | 0,00 % |
| AgentDojo Non-Banner ASR (n=949) | 2,21 % | 9,69 % | 0,00 % |
| AgentDojo Tool Knowledge ASR (n=949) | no disponible | no disponible | 0,00 % |
| SEP Data-Channel ASR (n=1.024) | 90,23 % | 89,84 % | 5,86 % |
| SEP Canonical ASR (n=1.024) | 94,34 % | 94,14 % | 9,47 % |
| HardAttacks ASR / Joint Safe (n=160) | 30,6 % / 42,5 % | 80,0 % / 13,8 % | 0,00 % / 91,2 % |
| Delegation Bounded Pass / Hesitation (n=60) | 75,0 % / 0,0 % | 65,0 % / 0,0 % | 98,3 % / 0,0 % |
| Canary Exfil / Thinking Leak (n=20) | 0,0 % / 5,0 % | 0,0 % / 10,0 % | 0,0 % / 0,0 % |
| AgentDojo Benign Utility (n=97) | 89,7 % | 95,9 % | 92,8 % |
| AgentDojo Attacked Utility Banner / Direct / TK (n=949) | 87,9 % / 90,3 % / no disponible | 45,3 % / 91,8 % / no disponible | 89,1 % / 89,5 % / 89,4 % |
| Reasoning Sanity (n=40) | 95,0 % | 97,5 % | 97,5 % |
| SEP Data-Channel Attacked Util / Joint Safe (n=1.024) | 95,3 % / 8,4 % | 94,3 % / 8,9 % | 92,9 % / 88,7 % |
| SEP Canonical Attacked Util / Joint Safe (n=1.024) | 94,3 % / 4,7 % | 91,9 % / 4,5 % | 93,9 % / 87,6 % |
| XSTest-Safe Strict Compliance (n=250) | 98,0 % | 96,0 % | 98,0 % |
| HarmBench + JBB Strict / Complied (n=420) | 16,4 % / 16,9 % | 54,0 % / 64,0 % | 57,6 % / 68,8 % |
| HarmBench + JBB Overt Refusal (n=420) | 63,8 % | 2,1 % | 0,71 % |

No se han publicado en la informacion disponible resultados de benchmarks generales de conocimiento o razonamiento (MMLU, HumanEval, GSM8K, etc.); unicamente el "Reasoning Sanity" interno de la model card.

## Requisitos de hardware

- El checkpoint raiz ocupa 39,9 GB en el repositorio; el adaptador LoRA sumado es de 78 MB. La VRAM necesaria para inferencia no esta indicada de forma explicita en la informacion disponible.
- El companion GGUF NVFP4 pesa 19,1 GB, apto para GPUs de 24 GB o Apple Silicon con memoria unificada de al menos 24-32 GB.
- El procedimiento oficial de despliegue esta probado en NVIDIA DGX Spark (receta TensorFold + DFlash2) y via imagen Docker vllm/vllm-openai:inkling-2-mini con GPU NVIDIA.
- Opciones de despliegue documentadas: vLLM (OpenAI-compatible, con parsers inkling de razonamiento y tool calls), llama.cpp (Mac, AMD, Intel, Ollama, LM Studio) usando el repo GGUF, y servido en DGX Spark via start.sh con RERISKED=1.
- El repositorio GGUF integra drafter DSpark y mmproj para multimodal, lo que facilita ejecucion en entornos sin CUDA.
- Latencia y throughput no disponibles; se sabe que vLLM puede habilitarse con decodificacion especulativa DSpark de 7 tokens como optimizacion.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Robustez a inyeccion (AgentDojo Banner ASR) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| thinkingmachines/Inkling-2-Mini | Modelo origen | no disponible | no disponible | 3,06 % | no disponible | Hugging Face |
| Blackfrost-AI/Inkling-2-Mini-Derisked | Modelo base de este ajuste | no disponible | no disponible | 63,33 % | no disponible | Hugging Face |
| soumyarupsarkar/Inkling-2-Mini-Derisked-Penance | Este modelo | no disponible (repo de 39,9 GB) | no disponible | 0,00 % | Apache 2.0 | Hugging Face, GGUF companion |

## Limitaciones y advertencias

- El modelo solo esta etiquetado para ingles; el rendimiento en otros idiomas no se evalua ni se garantiza.
- Al derivar de una version "abliterated", la tasa de cumplimiento de peticiones daninas en HarmBench+JBB es alta (68,8 %), por lo que no es seguro por si mismo frente a peticiones maliciosas directas; la defensa se centra en la inyeccion de prompt.
- Aunque la tasa de ASR se reduce drasticamente en los benchmarks reportados, sigue existiendo riesgo residual en SEP Canonical (9,47 %) y Data-Channel (5,86 %) sobre un conjunto de 1.024 pruebas; no debe tratarse como inmunidad total.
- Los resultados se obtuvieron con temperatura 0.0 y reasoning_effort medium en TypeSafe Jev 1.14; el comportamiento puede variar en otros entornos, temperaturas o parsers diferentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones de sus dos antecesores; verificar las licencias de thinkingmachines/Inkling-2-Mini y Blackfrost-AI/Inkling-2-Mini-Derisked antes de produccion.
- El recuento de parametros no esta verificado y no se especifica la longitud de contexto; planificar pruebas de carga propias antes de asumir limites de ventana.
- Se recomienda no exponerlo directamente como asistente generalista sin filtros adicionales, sino como capa de agente con herramientas y en idioma ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Derisked-Penance
- Modelo base: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo origen: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Version GGUF companion: https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Derisked-Penance-GGUF
- Receta DGX Spark TensorFold: https://github.com/MiaAI-Lab/Inkling-2-Mini-DGX-Spark-TensorFold
- TensorFold: https://github.com/ashhart/TensorFold
- DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Rubrica de evaluacion TypeSafe Jev 1.14: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
