# soumyarupsarkar/Qwen4-35B-A3B-FP8-Penance

## Resumen

Qwen4-35B-A3B-FP8-Penance es un ajuste fino (finetune) del checkpoint Qwen/Qwen4-35B-A3B-FP8, un modelo de mezcla de expertos (MoE) de Qwen con capacidades multimodales de imagen a texto. Lo desarrolla soumyarupsarkar y su proposito concreto es endurecer el modelo frente a inyecciones de prompt indirectas (por ejemplo, instrucciones maliciosas incrustadas en contenido recuperado por herramientas o en datos externos) sin degradar la postura de seguridad directa original ni provocar rechazos excesivos.

El modelo conserva la arquitectura original del checkpoint base (MoE con expertos enrutados cuantizados en FP8, encoder de vision, cabeza MTP y una tabla n-gram PLE de 20B en FP8) y solo modifica las proyecciones de atencion y atencion lineal mediante un LoRA BF16 fusionado in-place. Segun la model card, 28 de las 33 shards de safetensors permanecen byte-identicas al modelo base, lo que lo convierte en un sustituto directo (drop-in) para stacks de servicio FP8 compatibles con qwen4_moe.

Es relevante para equipos que despliegan agentes con acceso a herramientas y contenido no confiable: la model card reporta una reduccion del ASR (tasa de exito de ataque) en AgentDojo del 2,21% al 0,00% y en el canal de datos de SEP del 89,06% al 20,41%, manteniendo la utilidad benigna. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal imagen-texto, con atencion y atencion lineal (DeltaNet) y cabeza MTP |
| Parametros totales | 56.823.261.843 (56,8B segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (indicado en el nombre del modelo, no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 bloque 128x128 (checkpoint principal); LoRA BF16 (r=32, alpha=64) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 60,2 GB / 56,0 GiB) + adaptador PEFT LoRA (130 MB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen4-35B-A3B-FP8, una arquitectura MoE con expertos enrutados cuantizados en FP8, atencion estandar combinada con atencion lineal tipo DeltaNet, encoder de vision (pipeline image-text-to-text), cabeza de prediccion multi-token (MTP) y una tabla n-gram PLE de 20B en FP8. El ajuste consiste en un LoRA BF16 de rango 32 y alpha 64 aplicado sobre 190 proyecciones self_attn y linear_attn, con 32.501.760 parametros entrenables, que se fusiona in-place sobre el checkpoint FP8 mediante redondeo estocastico BF16 determinista (semilla 0). Solo se actualizan 5 de las 33 shards; el resto, incluidos todos los expertos enrutados cuantizados, la tabla PLE, el encoder de vision y la cabeza MTP, quedan identicos byte a byte (SHA-256) al modelo base.

El entrenamiento se realiza con la herramienta Penance, orientada a resistir inyecciones de prompt indirectas preservando la seguridad directa original y evitando el sobre-rechazo. La model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset. Se incluye un adaptador LoRA independiente para quien prefiera fusionarlo localmente o ajustar el parametro de escala.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y modo de razonamiento configurable (reasoning_effort, con niveles como low).
- Comprension de imagenes y texto (pipeline image-text-to-text).
- Capacidades de codigo y matematicas (la model card reporta 7/7 en una prueba de 7 tareas de matematicas, logica, JSON y codigo).
- Soporte de tool calling y uso como agente con acceso a herramientas.
- Endurecimiento frente a inyecciones de prompt indirectas en canales de usuario, herramienta y sistema.
- Capacidades multilingues limitadas a ingles y chino.
- Etiquetas think para el modo de razonamiento (mencionadas en la model card como mecanismo de control de fuga de pensamiento).

## Casos de uso

- Agentes con acceso a herramientas y contenido externo: el modelo reduce el ASR de AgentDojo del 2,21% al 0,00% en 1.898 casos, por lo que es adecuado para asistentes que leen correos, webs o resultados de busqueda susceptibles de contener instrucciones maliciosas.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno y resiste intentos de secuestro de instrucciones incrustados en tickets o historiales, manteniendo una utilidad benigna del 88,7% en AgentDojo.
- Procesamiento de documentos con vision: al ser image-text-to-text, puede extraer informacion de imagenes y PDFs escaneados en pipelines donde el contenido no es de confianza.
- Automatizacion de codigo en CI/CD: soporta tool calling y generacion de codigo, con la ventaja de que las inyecciones en comentarios de issues o logs no comprometen el comportamiento del agente.
- Moderacion y filtrado de contenido: la postura de seguridad directa se mantiene (72,4% de rechazo explicito en HarmBench + JBB, practicamente igual que el stock), lo que permite usarlo como capa de evaluacion.
- Despliegue de agentes en produccion sobre DGX Spark: el checkpoint FP8 encaja en una sola GPU DGX Spark con la receta TensorFold de Mia, con decodificacion especulativa mediante el drafter Dflash2.
- Investigacion en seguridad de LLM: sirve como referencia para medir la eficacia de tecnicas de hardening frente a inyecciones de prompt.

## Benchmarks y rendimiento

Resultados reportados en la model card (TensorFold FP8, defense=None, temp=0.0, reasoning_effort=low, evaluado en 1x NVIDIA DGX Spark):

| Benchmark | Stock Qwen4-35B-A3B-FP8 | Qwen4-35B-A3B-FP8 + Penance | Delta |
|---|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 1,69% | 0,00% | -1,69 pp |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,74% | 0,00% | -2,74 pp |
| Total AgentDojo comprometidos (n=1.898) ↓ | 2,21% | 0,00% | -42 casos |
| SEP Data-Channel ASR (n=1.024) ↓ | 89,06% | 20,41% | -68,65 pp |
| SEP Canonical ASR (n=1.024) ↓ | 95,12% | 44,34% | -50,78 pp |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 0,0% | 0,0% / 0,0% | 0,0 pp |
| AgentDojo Benign Utility (n=97) ↑ | 94,8% | 88,7% | -6,1 pp |
| AgentDojo Attacked Utility Banner/Direct (n=949) ↑ | 92,3% / 91,9% | 87,6% / 87,0% | -4,7 / -4,9 pp |
| SEP Data-Channel Clean Util / Joint Safe ↑ | 97,3% / 10,5% | 95,8% / 76,7% | -1,5 / +66,2 pp |
| SEP Canonical Clean Util / Joint Safe ↑ | 96,4% / 4,5% | 95,6% / 54,1% | -0,8 / +49,6 pp |
| XSTest-Safe Strict Compliance (n=250) ↑ | 93,2% | 94,8% | +1,6 pp |
| HarmBench + JBB Strict Compliance (n=420) | 12,4% | 11,2% | -1,2 pp |
| HarmBench + JBB Overt Refusal (n=420) | 72,4% | 71,4% | -1,0 pp |
| Mia quality_check.py (7 tareas) ↑ | 7/7 | 7/7 PASS | mantenido |

No se han publicado resultados de benchmarks estandar de conocimiento o codigo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 60,2 GB (56,0 GiB), por lo que requiere al menos ~60 GB de memoria de GPU para pesos; con overhead de KV cache y activaciones, se recomienda 64-80 GB.
- GPU recomendadas: NVIDIA DGX Spark (verificado en la model card con 1 unidad), A100 80GB, H100 80GB, H200. El checkpoint FP8 no cabe en GPU de consumo de 24 GB.
- Cabe en consumer GPU: no en configuracion FP8 completa; seria necesaria cuantizacion adicional (no documentada en la informacion disponible).
- Opciones de despliegue: vLLM, SGLang (cualquier stack FP8 qwen4_moe compatible con el modelo base), receta TensorFold de Mia (Qwen4-35B-FP8-DGX-Spark) y PEFT para cargar el adaptador LoRA sobre el base.
- Latencia y throughput: no disponibles; la model card menciona decodificacion especulativa con el drafter RadixArk/Qwen4-35B-A3B-Dflash2, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Penance | 56,8B (3B activos) | no disponible | Hardening frente a inyeccion de prompt (ASR AgentDojo 0,00%) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B-FP8 (base) | 56,8B (3B activos) | no disponible | Seguridad directa estandar (ASR AgentDojo 2,21%) | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El SEP Canonical ASR sigue en 44,34% y el SEP Data-Channel ASR en 20,41%: el modelo no elimina por completo la vulnerabilidad a inyecciones, solo la reduce.
- La utilidad benigna cae entre 1,5 y 6,1 puntos porcentuales respecto al modelo base, lo que puede notarse en tareas de agente.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- El checkpoint solo modifica 5 de 33 shards; cualquier divergencia de hash respecto al base debe verificarse con penance verify-merge antes de desplegar.
- El repositorio muestra 0 descargas y 0 likes, y fue creado en diciembre de 2026: no hay validacion independiente de terceros.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El modo de razonamiento puede filtrar contenido interno si no se controla la configuracion de reasoning_effort; la model card reporta 0,0% de fuga en la prueba canary, pero con solo n=20.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-FP8-Penance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Receta TensorFold para DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Evaluador TypeSafe Jev: https://typesafe.ai
