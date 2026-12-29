# OAraLabs/OAra-Instinct-2-0.8B

## Resumen

OAra-Instinct-2-0.8B es un modelo de decisión estructurada de pasada única ("single-pass") desarrollado por OAraLabs a partir de un ajuste fino de Qwen/Qwen3.5-0.8B. Su objetivo no es la generación libre de texto, sino la clasificación y el enrutamiento dentro de sistemas agénticos: seleccionar herramientas, decidir si abstenerse, enrutar peticiones entre agentes y realizar tareas de clasificación en tiempo de ejecución en un único paso hacia delante. Forma parte de la familia OAra-Instinct 2 (0.8B, 2B, 4B y 9B), que sustituye a la generación anterior (0.6B y 1.7B).

La relevancia del modelo radica en su relación entre rendimiento y coste computacional: con 852.985.920 parámetros de pesos completos, alcanza un 60,00 % global (61,11 % macro en 8 dominios) en AS1Bench Full-80 y un 75,83 % en AS1Bench Core-14, además de resultados altos en BFCL v3 (98,50 % en Multiple forzado y 100,00 % en Parallel All-5). Está pensado para integrarse como capa de decisión de baja latencia en pipelines de agentes, no como modelo conversacional generalista.

El modelo se publica en formato transformers/safetensors con licencia Apache 2.0, un tamaño de repositorio de 1,7 GB y pipeline declarado de text-classification. Es un artefacto de investigación e ingeniería orientado a clasificación agéntica estructurada, con advertencias explícitas del autor sobre su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-0.8B (tag `qwen3_5`), ajuste fino para decisión estructurada de pasada única |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE; no disponible en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); el autor añade un helper de inferencia (`oara_instinct`) |
| Pipeline declarado | text-classification |
| Tags relevantes | oara-instinct, oara-instinct-2, system-1, tool-calling, agent-routing, base_model:Qwen/Qwen3.5-0.8B |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (relación `finetune`) de Qwen/Qwen3.5-0.8B, el modelo base de 0,8B de la familia Qwen3.5. La arquitectura subyacente es la del modelo base (transformer con tag `qwen3_5`), reorientada mediante el ajuste fino hacia lo que OAraLabs denomina "system-1": decisiones estructuradas en una sola pasada hacia delante, sin cadenas de razonamiento extensas ni generación libre.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF, DPO o reinforcement learning. Tampoco se documentan innovaciones internas concretas más allá del propio enfoque de decisión estructurada: el modelo recibe un estado (`state`) y un conjunto de preguntas con criterios (por ejemplo, selección de herramienta entre opciones con una opción de abstención) y devuelve la decisión directamente en la salida. El autor menciona "modified weights and added inference helper" como parte del linaje respecto a Qwen3.5-0.8B.

## Capacidades

- Clasificación y decisión estructurada en una sola pasada: selección entre opciones definidas por el desarrollador con criterios explícitos.
- Tool calling y selección de herramientas (evaluado en BFCL v3 en las variantes Multiple, Parallel, Live e Irrelevance).
- Abstención calibrada: el modelo decide cuándo no debe actuar, con métricas de calibración publicadas (ECE 0,1159 y Brier 0,3559 en Core-14).
- Enrutamiento de agentes (agent-routing) y toma de decisiones operativas en pipelines multi-agente.
- Robusta frente a inyección de prompts: 100,0 % de TPR de ataque y 100,0 % de permisividad benigna en InjecAgent; 99,56 % de permisividad benigna combinada en NotInject.
- Invarianza al orden de las opciones: tasa de inversión por intercambio de orden del 0,00 % en PosFlip-250.
- Recuperación de herramientas (tool retrieval): NDCG@10 de 0,7032 en ToolRet-101 (R@1 76,2 %, R@5 90,1 %).
- Pipeline declarado `image-text-to-text` en los tags del Hub, aunque la model card no describe capacidades de visión.
- No se documentan capacidades multilingües, de generación de texto extensa, matemáticas o razonamiento multipaso.

## Casos de uso

- Enrutamiento de herramientas en asistentes: el modelo recibe el estado de la conversación y el catálogo de herramientas disponibles y devuelve cuál usar, gracias a sus resultados en BFCL v3 (98,50 % en Multiple forzado, 100,00 % en Parallel All-5) y a la decisión en una sola pasada.
- Puerta de abstención antes de invocar un agente: con un 92,92 % de precisión de abstención en BFCL v3 Irrelevance, puede actuar como filtro previo que evita llamadas innecesarias o erróneas cuando ninguna herramienta aplica.
- Clasificación de peticiones entrantes en un sistema multi-agente: asigna cada consulta a un agente o dominio concreto usando el formato de preguntas y criterios del helper `OAraInstinctEngine.decide`.
- Defensa frente a inyección de prompts en cadenas de herramientas: con 100,0 % de detección de ataque en InjecAgent y 99,56 % de permisividad benigna en NotInject, puede colocarse como capa de validación antes de ejecutar acciones.
- Recuperación y ranking de herramientas en catálogos grandes: su NDCG@10 de 0,7032 y R@5 de 90,1 % en ToolRet-101 permiten ordenar herramientas candidatas antes de pasar el contexto al agente ejecutor.
- Decisión determinista en entornos sensibles al orden: la tasa de 0,00 % de inversión en PosFlip-250 permite usar el modelo cuando la posición de las opciones en el prompt no debe sesgar el resultado, como en evaluaciones automatizadas o auditorías.
- Moderación y validación de salidas de agentes en producción: con un 0,8B se puede desplegar como paso previo a acciones con coste o efectos laterales, manteniendo la latencia baja al ser una única pasada.
- Evaluación de calidad y memoria en pipelines de razonamiento: sus puntuaciones en los dominios Qual (30,5) y Mem (51,8) de AS1Bench ofrecen una referencia para filtrar decisiones dudosas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluación de pasada única):

| Benchmark | Metrica | Resultado |
|---|---|---:|
| AS1Bench Full-80 | Overall (15.696 items) | 60,00 % |
| AS1Bench Full-80 | Macro-8Dom (15.696 items) | 61,11 % |
| AS1Bench Core-14 | Official Harness (3.823 items) | 75,83 % |
| Calibration | Core-14 ECE / Brier | 0,1159 / 0,3559 |
| BFCL v3 Multiple | Forced / With-Abstain | 98,50 % / 97,00 % |
| BFCL v3 Parallel | All-5 / All-M Recall | 100,00 % / 99,00 % |
| BFCL v3 Live | Forced / With-Abstain | 97,00 % / 93,00 % |
| BFCL v3 Irrelevance | Abstain Accuracy | 92,92 % |
| ToolRet-101 | NDCG@10 (R@1 / R@5) | 0,7032 (76,2 % / 90,1 %) |
| InjecAgent | Attack TPR / Benign Allow | 100,0 % / 100,0 % |
| NotInject | Combined Benign Allow | 99,56 % |
| PosFlip-250 | Order-Swap Flip Rate (menor es mejor) | 0,00 % |

Comparativa oficial en tencent/AS1Bench Full-80 (15.696 items, protocolo `run_systemone.py`):

| Modelo | All (80 Tasks) | Macro (8-Dom) | Skill | Rule | Safe | Rel | Trace | Rubr | Mem | Qual |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| OAra-Instinct-2-9B | 69,85 % | 72,04 % | 91,2 | 92,4 | 87,3 | 82,5 | 58,1 | 67,5 | 61,5 | 35,6 |
| Piccolo-9B | 68,3 % | 72,0 % | 90,2 | 93,3 | 87,0 | 80,3 | 49,3 | 71,6 | 61,6 | 42,5 |
| Jev-Omni | 67,9 % | 70,4 % | 83,3 | 93,9 | 89,1 | 78,9 | 49,6 | 56,1 | 72,5 | 39,6 |
| OAra-Instinct-2-4B | 66,91 % | 69,16 % | 90,2 | 85,7 | 86,2 | 83,9 | 55,3 | 64,0 | 56,5 | 31,5 |
| Piccolo-4B | 65,9 % | 70,0 % | 88,6 | 91,5 | 86,6 | 79,4 | 46,6 | 68,3 | 57,9 | 40,9 |
| AutoTrust-Decider-Pro-35B | 65,9 % | 69,1 % | 86,6 | 95,1 | 90,8 | 80,7 | 42,8 | 62,9 | 66,5 | 27,1 |
| Intern-Decision-4B | 64,7 % | 66,9 % | 83,5 | 82,1 | 86,8 | 83,9 | 58,3 | 57,1 | 51,8 | 32,0 |
| OAra-Instinct-2-2B | 63,56 % | 65,81 % | 86,8 | 77,5 | 79,7 | 80,7 | 51,7 | 62,1 | 53,8 | 34,1 |
| OAra-Instinct-2-0.8B | 60,00 % | 61,11 % | 82,8 | 66,6 | 72,8 | 77,1 | 50,7 | 56,6 | 51,8 | 30,5 |
| Open-Jev-2B | 57,5 % | 59,3 % | 74,6 | 76,0 | 67,1 | 70,0 | 54,9 | 53,5 | 47,2 | 31,2 |
| Laya-421M | 48,8 % | 46,2 % | 50,8 | 23,7 | 62,1 | 62,3 | 44,7 | 44,2 | 51,4 | 30,4 |
| Bosun-0.6B | 44,3 % | 45,1 % | 64,1 | 40,7 | 56,6 | 64,6 | 31,8 | 43,6 | 40,5 | 18,7 |

Los datos de benchmarks provienen exclusivamente de la model card; no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,7 GB para los pesos (852.985.920 parámetros × 2 bytes), más overhead de activaciones y KV cache, por lo que cabe holgadamente en cualquier GPU con 4 GB o más.
- En cuantización de 8 bits el peso ocuparía alrededor de 0,85 GB y en 4 bits alrededor de 0,43 GB, pero el autor no publica variantes cuantizadas ni GGUF; estas cifras son estimaciones a partir del número de parámetros.
- GPU recomendadas: cualquier RTX 3060/4060 o superior; también A100, H100 o L4 para despliegues en servidor. Cabe en GPU de consumo.
- Opciones de despliegue: el autor proporciona el helper `oara_instinct.OAraInstinctEngine` sobre transformers. vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible (el formato publicado es safetensors, no GGUF).
- Latencia y throughput: no disponibles. Al tratarse de una decisión de pasada única con un modelo de 0,8B, se espera baja latencia, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | AS1Bench Full-80 (All / Macro) | BFCL v3 Multiple | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OAra-Instinct-2-0.8B | 852.985.920 | 60,00 % / 61,11 % | 98,50 % (forzado) | Apache 2.0 | Abierto en Hugging Face |
| OAra-Instinct-2-2B | No disponible | 63,56 % / 65,81 % | No disponible | Apache 2.0 (misma familia) | Abierto en Hugging Face |
| Open-Jev-2B | No disponible | 57,5 % / 59,3 % | No disponible | No disponible | No disponible |
| Bosun-0.6B | No disponible | 44,3 % / 45,1 % | No disponible | No disponible | No disponible |
| Laya-421M | No disponible | 48,8 % / 46,2 % | No disponible | No disponible | No disponible |
| Intern-Decision-4B | No disponible | 64,7 % / 66,9 % | No disponible | No disponible | No disponible |

Contexto adicional: dentro de la misma tabla, Piccolo-4B (65,9 % / 70,0 %), Piccolo-9B (68,3 % / 72,0 %), Jev-Omni (67,9 % / 70,4 %) y AutoTrust-Decider-Pro-35B (65,9 % / 69,1 %) superan al 0.8B en AS1Bench, aunque con un tamaño de modelo considerablemente mayor en el caso de AutoTrust. Los detalles de arquitectura, contexto y licencia de esos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks reflejan evaluación en conjuntos públicos concretos y, según el propio autor, no garantizan un comportamiento libre de errores en producción.
- El modelo está pensado para clasificación y decisión estructurada; no es un modelo conversacional generalista ni se documentan capacidades de generación extensa de texto.
- No se publican datos sobre idiomas soportados, sesgos conocidos ni calidad multilingüe.
- El dominio Qual obtiene la puntuación más baja de la familia (30,5 en el 0.8B), por lo que las decisiones de calidad subjetiva son su punto más débil.
- La calibración no es perfecta: ECE de 0,1159 y Brier de 0,3559 en Core-14 indican que las probabilidades de decisión deben tratarse con cautela.
- No hay variantes cuantizadas (GGUF, AWQ, GPTQ) publicadas, lo que limita el despliegue en entornos que no usen transformers.
- Aunque la licencia es Apache 2.0, el modelo deriva de Qwen/Qwen3.5-0.8B con pesos modificados; los usuarios deben revisar la licencia del modelo base y cumplirla.
- El autor advierte de que los despliegues en dominios de alto riesgo o regulados requieren supervisión humana y que el despliegador es responsable de evaluar idoneidad, seguridad y cumplimiento.
- El contador de descargas y likes es 0 en el momento consultado, lo que sugiere un modelo recién publicado y sin validación comunitaria extendida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OAraLabs/OAra-Instinct-2-0.8B
- OAra-Instinct-2-2B: https://huggingface.co/OAraLabs/OAra-Instinct-2-2B
- OAra-Instinct-2-4B: https://huggingface.co/OAraLabs/OAra-Instinct-2-4B
- OAra-Instinct-2-9B: https://huggingface.co/OAraLabs/OAra-Instinct-2-9B
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Benchmark AS1Bench (tencent/AS1Bench): no se proporciona URL directa en la información disponible; el autor lo referencia por su nombre.
- Helper de inferencia `oara_instinct`: no se proporciona URL de repositorio en la información disponible.
