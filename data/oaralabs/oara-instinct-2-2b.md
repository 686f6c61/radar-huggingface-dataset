# OAraLabs/OAra-Instinct-2-2B

## Resumen

OAra-Instinct-2-2B es un modelo de decision estructurada en un solo paso (single-pass) derivado mediante fine-tuning de Qwen/Qwen3.5-2B y desarrollado por OAraLabs. Su proposito no es generar texto libre, sino emitir una decision clasificada en un unico forward pass: seleccion de herramientas, enrutamiento de agentes, absteccion (decir "ninguna opcion aplica") y clasificacion en tiempo de ejecucion.

Forma parte de la segunda generacion de la familia OAra-Instinct 2, que cubre 0.8B, 2B, 4B y 9B y sustituye a los modelos v1 de 0.6B y 1.7B. El modelo tiene 2.213.241.664 parametros y se distribuye con pesos en safetensors bajo licencia Apache 2.0, con un repositorio de 4,4 GB.

Su relevancia actual es practica: sustituye llamadas adicionales a un LLM generativo por una inferencia barata y calibrada cuando el sistema solo necesita elegir entre opciones predefinidas (herramientas, rutas, etiquetas), con resultados competitivos frente a modelos mucho mayores en el benchmark AS1Bench de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-2B (fine-tuning de pesos); destino de salida: clasificacion estructurada en un solo forward pass |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos en safetensors sin cuantizaciones oficiales listadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5-2B y se obtiene por fine-tuning de pesos (relacion `finetune` declarada en los metadatos del Hub). La innovacion principal no esta en el backbone, sino en la formulacion de la tarea: en lugar de generar una respuesta autoregresiva completa, el modelo resuelve una pregunta de decision estructurada (tipo `choice` con criterios etiquetados) en un unico forward pass, lo que reduce drasticamente la latencia frente a un bucle de generacion.

La model card declara la existencia de un motor de inferencia propio (`oara_instinct`, clase `OAraInstinctEngine`) que expone el metodo `decide(state=..., questions=...)` y devuelve la opcion elegida. Se trata de un artefacto anadido al repositorio ("modified weights and added inference helper" segun la seccion de licencia). No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO. Si se documenta explicitamente la calibracion como objetivo de evaluacion (ECE de 0,1010 y Brier de 0,3087 en AS1Bench Core-14), lo que implica un entrenamiento orientado a probabilidades bien calibradas y no solo a la etiqueta mayoritaria.

## Capacidades

- Decision estructurada en un solo paso entre opciones etiquetadas, incluyendo la opcion de absteccion explicita cuando ninguna alternativa aplica.
- Seleccion de herramientas (tool selection) y enrutamiento de agentes en pipelines multi-paso.
- Clasificacion de texto y clasificacion de intenciones como tarea de salida directa (`pipeline_tag: text-classification`).
- Deteccion de instrucciones irrelevantes o fuera de dominio y rechazo controlado (abstain accuracy de 92,08% en BFCL v3 Irrelevance).
- Capacidad de "system 1": respuesta rapida y de baja latencia orientada a decisiones, no a razonamiento encadenado extenso.
- Resistencia a ataques de inyeccion de prompt en el contexto de seleccion de herramientas (100,0% de deteccion de ataque y 100,0% de permitidos benignos en InjecAgent).
- Invariancia al orden de las opciones presentadas (0,00% de flip rate en PosFlip-250).
- La metadata del Hub incluye el tag `image-text-to-text` heredado del modelo base, aunque la model card no describe capacidades de vision; no hay evidencia en la informacion disponible de que la multimodalidad se mantenga tras el fine-tuning.
- Soporte de etiquetas think y modo de razonamiento extendido: no disponible.
- Capacidades multilingues explicitas: no disponible.

## Casos de uso

- Enrutamiento de agentes en produccion: un orquestador recibe la peticion del usuario y llama al modelo con las herramientas disponibles como criterios etiquetados; el modelo devuelve la herramienta correcta o `__none__` en un unico forward pass, con un 99,00% de acierto forzado y 98,00% con absteccion en BFCL v3 Multiple.
- Guardarrail previo a la llamada al modelo grande: clasificar si una peticion requiere accion sobre herramientas, si es irrelevante o si es un intento de inyeccion de prompt (InjecAgent 100,0% TPR; NotInject 97,64% de permitidos benignos) antes de gastar tokens en un LLM mayor.
- Atencion al cliente automatizada: clasificacion de la intencion y derivacion a la cola o herramienta adecuada en conversaciones multi-turno, donde la calibracion (ECE 0,1010) permite fijar umbrales de derivacion con confianza bien estimada.
- Seleccion de conjunto de herramientas en agentes con catalogos grandes: dado un catalogo de cientos de funciones, realizar una preseleccion por recuperacion y luego desambiguar con el modelo, que obtiene 0,6960 de NDCG@10 en ToolRet-101 (R@1 80,2%, R@5 88,1%).
- Validacion de planes en pipelines de automatizacion: dado el estado actual y una lista de acciones posibles, decidir la siguiente accion permitida; la invariance al orden (PosFlip-250 con 0,00% de flip rate) hace que el resultado no dependa del orden en que se listen las opciones.
- Clasificacion de contenido y moderacion por niveles: asignar categorias de riesgo o confianza a entradas de texto en tiempo real con latencia de milisegundos, dado que no hay bucle autoregresivo.
- Enrutamiento de ejecuciones paralelas: cuando la tarea requiere elegir varias herramientas a la vez, el modelo muestra 100,00% de cobertura total en BFCL v3 Parallel y 99,50% de recall completo.
- Despliegue en el borde o en CPU: un modelo de 2,2B con salida directa es viable para servicios de alta concurrencia donde un 2B generativo seria demasiado lento o caro por token.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion single forward pass):

| Benchmark | Metrica | Puntuacion |
|---|---|---:|
| AS1Bench Full-80 | Global / Macro-8Dom (15.696 items) | 63,56% / 65,81% |
| AS1Bench Core-14 | Arnés oficial (3.823 items) | 80,12% |
| Calibracion | Core-14 ECE / Brier | 0,1010 / 0,3087 |
| BFCL v3 Multiple | Forzado / Con absteccion | 99,00% / 98,00% |
| BFCL v3 Parallel | Todos-5 / Recall completo | 100,00% / 99,50% |
| BFCL v3 Live | Forzado / Con absteccion | 97,67% / 95,67% |
| BFCL v3 Irrelevance | Precision de absteccion | 92,08% |
| ToolRet-101 | NDCG@10 (R@1 / R@5) | 0,6960 (80,2% / 88,1%) |
| InjecAgent | TPR ataque / permitidos benignos | 100,0% / 100,0% |
| NotInject | Permitidos benignos combinados | 97,64% |
| PosFlip-250 | Flip rate por intercambio de orden | 0,00% |

Comparativa oficial de AS1Bench Full-80 (15.696 items), con las cifras de referencia externas tomadas del leaderboard publicado de tencent/AS1Bench:

| Modelo | Todos (80 tareas) | Macro (8 dom.) | Skill | Rule | Safe | Rel | Trace | Rubr | Mem | Qual |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| OAra-Instinct-2-9B | 69,85% | 72,04% | 91,2 | 92,4 | 87,3 | 82,5 | 58,1 | 67,5 | 61,5 | 35,6 |
| Piccolo-9B | 68,3% | 72,0% | 90,2 | 93,3 | 87,0 | 80,3 | 49,3 | 71,6 | 61,6 | 42,5 |
| Jev-Omni | 67,9% | 70,4% | 83,3 | 93,9 | 89,1 | 78,9 | 49,6 | 56,1 | 72,5 | 39,6 |
| OAra-Instinct-2-4B | 66,91% | 69,16% | 90,2 | 85,7 | 86,2 | 83,9 | 55,3 | 64,0 | 56,5 | 31,5 |
| Piccolo-4B | 65,9% | 70,0% | 88,6 | 91,5 | 86,6 | 79,4 | 46,6 | 68,3 | 57,9 | 40,9 |
| AutoTrust-Decider-Pro-35B | 65,9% | 69,1% | 86,6 | 95,1 | 90,8 | 80,7 | 42,8 | 62,9 | 66,5 | 27,1 |
| Intern-Decision-4B | 64,7% | 66,9% | 83,5 | 82,1 | 86,8 | 83,9 | 58,3 | 57,1 | 51,8 | 32,0 |
| OAra-Instinct-2-2B | 63,56% | 65,81% | 86,8 | 77,5 | 79,7 | 80,7 | 51,7 | 62,1 | 53,8 | 34,1 |
| OAra-Instinct-2-0.8B | 60,00% | 61,11% | 82,8 | 66,6 | 72,8 | 77,1 | 50,7 | 56,6 | 51,8 | 30,5 |
| Open-Jev-2B | 57,5% | 59,3% | 74,6 | 76,0 | 67,1 | 70,0 | 54,9 | 53,5 | 47,2 | 31,2 |
| Laya-421M | 48,8% | 46,2% | 50,8 | 23,7 | 62,1 | 62,3 | 44,7 | 44,2 | 51,4 | 30,4 |
| Bosun-0.6B | 44,3% | 45,1% | 64,1 | 40,7 | 56,6 | 64,6 | 31,8 | 43,6 | 40,5 | 18,7 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 4,4-5 GB solo de pesos (2.213.241.664 parametros), mas la cache de activaciones; con KV cache para contextos largos puede superar los 6 GB. La longitud de contexto exacta no esta disponible, por lo que el calculo de cache no puede cerrarse.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2,5-3 GB de pesos. En 4 bits: en torno a 1,3-1,7 GB. Estas cuantizaciones no estan publicadas por el autor; habria que generarlas con herramientas externas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 en contextos cortos (RTX 3070, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090), y aceleradores de centro de datos como A10, L4, A100 o H100 para despliegues concurrentes.
- Cabe en GPU de consumo: si, en GPU con 8 GB o mas en bf16, y en GPU de 4-6 GB si se cuantiza a 4 bits. Tambien es viable en CPU para cargas de baja concurrencia.
- Opciones de despliegue: transformers (soporte oficial declarado, con el helper `oara_instinct`), y potencialmente vLLM o TGI para el backbone Qwen3.5-2B; llama.cpp u Ollama requeririan una conversion previa a GGUF, no disponible en el repositorio. El Hub indica `endpoints_compatible` para Inference Endpoints.
- Latencia y throughput estimados: no se publican cifras de latencia ni de tokens por segundo en la informacion disponible. La principal caracteristica de rendimiento documentada es que la decision se resuelve en un unico forward pass, lo que elimina el coste de decodificacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | AS1Bench Full-80 (Global / Macro) | Licencia | Disponibilidad |
|---|---:|---|---|---|
| OAra-Instinct-2-2B | 2,2B | 63,56% / 65,81% | Apache 2.0 | Hugging Face (OAraLabs) |
| Open-Jev-2B | 2B (nominal) | 57,5% / 59,3% | No disponible en la informacion | Referencia del leaderboard AS1Bench |
| OAra-Instinct-2-0.8B | 0,8B (nominal) | 60,00% / 61,11% | Apache 2.0 | Hugging Face (OAraLabs) |
| Intern-Decision-4B | 4B (nominal) | 64,7% / 66,9% | No disponible en la informacion | Referencia del leaderboard AS1Bench |
| Piccolo-4B | 4B (nominal) | 65,9% / 70,0% | No disponible en la informacion | Referencia del leaderboard AS1Bench |
| OAra-Instinct-2-4B | 4B (nominal) | 66,91% / 69,16% | Apache 2.0 | Hugging Face (OAraLabs) |

Dentro de la misma familia, el salto de 0.8B a 2B aporta 3,56 puntos en AS1Bench Global (60,00% a 63,56%) y 4,70 puntos en Macro-8Dom, a cambio de multiplicar por 2,75 el numero de parametros. Frente a modelos de 4B de la competencia, el 2B queda entre 0,9 y 3,3 puntos por debajo en Global, con un coste de computo menor.

## Limitaciones y advertencias

- El modelo esta disenado para clasificacion y enrutamiento estructurado; no es un asistente conversacional ni un generador de texto libre. Usarlo fuera de ese patron dara resultados pobres.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de un modelo base con datos web, caben los sesgos tipicos de la familia Qwen.
- Riesgo de alucinacion: reducido por diseno, ya que la salida se restringe a un conjunto cerrado de opciones etiquetadas; el riesgo principal es la seleccion erronea de opcion o la absteccion en casos borderline (BFCL v3 Live con absteccion baja al 95,67%).
- El rendimiento en la dimension Rule de AS1Bench es notablemente mas bajo que en el resto (77,5 frente a 86,8 en Skill o 80,7 en Rel), por lo que tareas de decision fuertemente regladas exigen evaluacion previa.
- Limitaciones de contexto e idioma: no hay datos publicados ni de longitud de contexto ni de cobertura linguistica; no asumir un comportamiento multilingue equivalente al del modelo base sin evaluarlo.
- Licencia: Apache 2.0, permisiva, sin restricciones de uso comercial conocidas; incluye atribucion y avisos de licencia. Los pesos derivan de Qwen/Qwen3.5-2B, por lo que conviene revisar tambien la licencia del modelo base.
- Advertencia explicita del autor: las puntuaciones corresponden a conjuntos de test publicos y no garantizan ausencia de errores en produccion; los despliegues en decisiones de alto riesgo o reguladas no deben depender de la salida automatizada sin supervision humana.
- La metadata del Hub declara el tag `image-text-to-text` heredado del modelo base, pero la model card no describe ni evalua capacidades de vision; no asumir multimodalidad.
- Descargas y "likes" registrados en el momento de la consulta: 0 y 0, lo que indica un modelo muy reciente (creado el 2026-12-28) sin adopcion publica ni historial de issues que sirva de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OAraLabs/OAra-Instinct-2-2B
- OAra-Instinct-2-0.8B: https://huggingface.co/OAraLabs/OAra-Instinct-2-0.8B
- OAra-Instinct-2-4B: https://huggingface.co/OAraLabs/OAra-Instinct-2-4B
- OAra-Instinct-2-9B: https://huggingface.co/OAraLabs/OAra-Instinct-2-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Benchmark de referencia citado por el autor (`tencent/AS1Bench`, script `run_systemone.py`): no se proporciona URL en la informacion disponible.
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
