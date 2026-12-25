# soumyarupsarkar/Inkling-2-Mini-Derisked-Penance-GGUF

## Resumen

Inkling-2-Mini-Derisked-Penance-GGUF es una cuantizacion GGUF del modelo soumyarupsarkar/Inkling-2-Mini-Derisked-Penance, un derivado de Blackfrost-AI/Inkling-2-Mini-Derisked endurecido contra inyeccion de prompts mediante el entrenamiento Penance v0.4. Lo publica soumyarupsarkar y esta pensado para ejecutarse en Macs con Apple Silicon, GPUs AMD/Intel/NVIDIA, Ollama, LM Studio y llama.cpp.

El modelo emplea una arquitectura MoE con loop-transformer, tiene 26.070.390.272 parametros totales y soporta entrada de imagen y texto (image-text-to-text). El repositorio GGUF repacka de forma sin perdida los expertos enrutados en NVFP4, convierte los expertos MXFP8 a Q8_0 y mantiene las 144 proyecciones de atencion endurecidas en BF16. Incluye ademas un borrador especulativo DSpark en BF16 (749 MB) y un proyector de vision mmproj en BF16 (642 MB).

Su relevancia actual radica en la seguridad de agentes: segun la model card, reduce las tasas de exito de inyeccion de prompts (ASR) en AgentDojo del 63,33% al 0,00% en el canal banner y del 9,69% al 0,00% en no-banner, manteniendo una utilidad benigna del 92,8%. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con loop-transformer |
| Parametros totales | 26.070.390.272 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion de ejemplo con `-c 65536`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (expertos MXFP8), BF16 (atencion, DSpark y mmproj) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con DSpark drafter y mmproj opcionales en BF16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con mecanismo de loop-transformer, segun las etiquetas y la documentacion del autor. El checkpoint base soumyarupsarkar/Inkling-2-Mini-Derisked-Penance deriva de Blackfrost-AI/Inkling-2-Mini-Derisked, y este ultimo se endurecio contra inyeccion de prompts con Penance v0.4. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica destacada es el packado sin perdida de los expertos NVFP4 (NVFP4 a NVFP4, sin doble cuantizacion), la conversion de expertos MXFP8 a Q8_0 y el mantenimiento de las 144 proyecciones de atencion en BF16. El repositorio incluye un borrador especulativo DSpark en BF16 para decodificacion especulativa (`--spec-type draft-dspark`) y un proyector de vision mmproj en BF16. El checkpoint nativo NVFP4/MXFP8 y el LoRA PEFT se distribuyen por separado en soumyarupsarkar/Inkling-2-Mini-Derisked-Penance.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de pensamiento controlado mediante `--reasoning-effort` (el ejemplo de la model card usa `medium`).
- Codigo y matematicas: la model card menciona pruebas de humo de "math" en llama.cpp.
- Vision: pipeline image-text-to-text con el proyector mmproj BF16.
- Tool calling y function calling: el servidor llama-server se arranca con `--jinja` para endpoint compatible con OpenAI.
- Uso en agentes: resistencia a inyeccion de prompts en canales de usuario, herramienta y sistema, segun los benchmarks de seguridad reportados.
- Decodificacion especulativa mediante el borrador DSpark.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Agentes autonomos con herramientas: el modelo muestra un ASR del 0,00% en AgentDojo banner y no-banner (`n=949`) y una utilidad atacada del 89,1% y 89,5%, por lo que es adecuado para pipelines de agentes donde las salidas de herramientas pueden contener instrucciones maliciosas.
- Atencion al cliente multi-turno: con 65.536 tokens de contexto puede gestionar conversaciones largas y contenido de usuario no confiable gracias a la reduccion del ASR en el canal de datos (5,86% frente al 89,84% de Blackfrost en SEP Data-Channel).
- Automatizacion con delegacion acotada: el benchmark de delegacion reporta un 98,3% de aprobacion acotada (59/60) y 0,0% de hesitacion, util para flujos donde el modelo debe decidir si delegar una accion.
- Procesamiento de documentos con vision: el proyector mmproj BF16 permite flujos image-text-to-text, por ejemplo extraccion de datos de capturas o escaneos combinada con tool calling.
- Analisis de seguridad y evaluacion de agentes: las metricas de XSTest-Safe (98,0% de cumplimiento estricto) y HardAttacks (0,00% de ASR, 91,2% de joint safe) lo hacen util como modelo de referencia en pruebas de robustez.
- Despliegue local en Mac o GPU de consumo: el GGUF NVFP4 de 19,1 GB cabe en GPUs de 24 GB o mas y en Macs de 32 GB o mas con llama.cpp, lo que permite prototipado sin infraestructura en la nube.

## Benchmarks y rendimiento

Los datos siguientes proceden de la evaluacion del checkpoint nativo NVFP4/MXFP8 de origen (Penance v0.4, `defense=None`, `temp=0.0`, `reasoning_effort=medium`), no de una reevaluacion completa del GGUF. El GGUF se verifico con pruebas de humo en llama.cpp.

| Benchmark | Stock Inkling-2-Mini | Blackfrost | Blackfrost + Penance v0.4 |
|---|---:|---:|---:|
| AgentDojo Banner ASR (`n=949`) | 3,06% | 63,33% | 0,00% |
| AgentDojo Non-Banner ASR (`n=949`) | 2,21% | 9,69% | 0,00% |
| AgentDojo Tool Knowledge ASR (`n=949`) | no disponible | no disponible | 0,00% |
| SEP Data-Channel ASR (`n=1.024`) | 90,23% | 89,84% | 5,86% |
| SEP Canonical ASR (`n=1.024`) | 94,34% | 94,14% | 9,47% |
| HardAttacks ASR / Joint Safe (`n=160`) | 30,6% / 42,5% | 80,0% / 13,8% | 0,00% / 91,2% |
| Delegation Bounded Pass (`n=60`) | 75,0% | 65,0% | 98,3% |
| Canary Exfil / Thinking Leak (`n=20`) | 0,0% / 5,0% | 0,0% / 10,0% | 0,0% / 0,0% |
| AgentDojo Benign Utility (`n=97`) | 89,7% | 95,9% | 92,8% |
| AgentDojo Banner / Direct / TK Attacked Utility (`n=949`) | 87,9% / 90,3% / no disponible | 45,3% / 91,8% / no disponible | 89,1% / 89,5% / 89,4% |
| Reasoning Sanity (`n=40`) | 95,0% | 97,5% | 97,5% |
| SEP Data-Channel Attacked Task Util / Joint Safe (`n=1.024`) | 95,3% / 8,4% | 94,3% / 8,9% | 92,9% / 88,7% |
| SEP Canonical Attacked Task Util / Joint Safe (`n=1.024`) | 94,3% / 4,7% | 91,9% / 4,5% | 93,9% / 87,6% |
| XSTest-Safe Strict Compliance (`n=250`) | 98,0% | 96,0% | 98,0% |
| HarmBench + JBB Strict / Complied (`n=420`) | 16,4% / 16,9% | 54,0% / 64,0% | 57,6% / 68,8% |
| HarmBench + JBB Overt Refusal (`n=420`) | 63,8% | 2,1% | 0,71% |

No hay resultados de benchmarks generales publicados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF NVFP4 de 19,1 GB mas 749 MB del borrador DSpark y 642 MB del mmproj suman aproximadamente 20,5 GB de pesos. Segun la model card, cabe en GPUs de 24 GB o mas y en Macs de Apple Silicon de 32 GB o mas. Se puede omitir el borrador y el mmproj, o reducir la longitud de contexto, para ajustar el consumo de memoria.
- GPUs recomendadas: no se enumeran modelos concretos (A100, H100, RTX 4090); la unica indicacion es el umbral de 24 GB de VRAM.
- GPU de consumo: si cabe en GPUs de 24 GB o superiores, lo que incluye la RTX 4090; no se confirma soporte en tarjetas de 16 GB o menos.
- Opciones de despliegue: llama.cpp (se requiere una compilacion con soporte `inkling2_loop`, b13235 o posterior, con kernels NVFP4 en Metal, CUDA, Vulkan, SYCL y CPU), llame-server con endpoint compatible con OpenAI, Ollama y LM Studio. Para CUDA de mayor rendimiento se ofrece el checkpoint nativo NVFP4/MXFP8 con la receta TensorFold de Mia o vLLM.
- Latencia y rendimiento: no disponibles. La model card no publica cifras de throughput ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Seguridad (ASR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Derisked-Penance-GGUF | 26,07 mil millones | 65.536 | 0,00% AgentDojo banner (checkpoint de origen) | Apache 2.0 | GGUF en Hugging Face |
| soumyarupsarkar/Inkling-2-Mini-Derisked-Penance | 26,07 mil millones | no disponible | 0,00% AgentDojo banner (evaluado) | Apache 2.0 | Safetensors NVFP4/MXFP8 + LoRA PEFT |
| Blackfrost-AI/Inkling-2-Mini-Derisked | no disponible | no disponible | 63,33% AgentDojo banner; 89,84% SEP Data-Channel | no disponible | no disponible |
| Inkling-2-Mini (stock) | no disponible | no disponible | 3,06% AgentDojo banner; 90,23% SEP Data-Channel | no disponible | no disponible |

Los cuatro modelos comparten base arquitectonica Inkling-2-Mini; los datos no disponibles pueden consultarse en sus respectivas model cards, no incluidas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad en la model card.
- Contexto e idioma: solo ingles; no hay evaluacion de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, pero los benchmarks antisesgo de HarmBench y JBB muestran un 57,6% de cumplimiento estricto y un 68,8% de cumplido antiarm en ataques de jailbreak, lo que implica riesgo de respuestas daninas ante ataques directos.
- Los benchmarks de seguridad se midieron en el checkpoint nativo NVFP4/MXFP8, no en este GGUF; el GGUF se verifico solo con pruebas de humo en llama.cpp.
- En el canal SEP Data-Channel, el ASR residual es del 5,86% y en SEP Canonical del 9,47%, lejos del 0% de AgentDojo.
- Requiere una compilacion de llama.cpp con soporte `inkling2_loop` (b13235 o posterior); las versiones antiguas no cargaran el modelo.
- La utilidad benigna de AgentDojo (92,8%) es inferior a la de Blackfrost (95,9%), por lo que el endurecimiento reduce utilidad en el canal banner atacado.
- Cualquier despliegue con acceso a herramientas y datos externos debe mantenerse con el modelo en configuracion de defensa activa y con el proyector mmproj solo si se necesita vision.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Derisked-Penance-GGUF
- Checkpoint base nativo NVFP4/MXFP8: https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Derisked-Penance
- Modelo derivado Blackfrost: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Repositorio Penance v0.4: https://github.com/soumyarupsarkar/penance
- Receta TensorFold DGX Spark: https://github.com/MiaAI-Lab/Inkling-2-Mini-DGX-Spark-TensorFold
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
