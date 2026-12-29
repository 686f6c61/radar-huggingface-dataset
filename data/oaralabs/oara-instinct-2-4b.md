# OAraLabs/OAra-Instinct-2-4B

## Resumen

OAra-Instinct-2-4B es un modelo de decision estructurada de un solo paso (single forward pass) derivado por fine-tuning de Qwen/Qwen3.5-4B, publicado por OAraLabs. No es un modelo generativo de proposito general: es un "system-1" especializado en enrutado de agentes, seleccion de herramientas, abstención y clasificacion en tiempo de ejecucion, devolviendo una decision estructurada en una sola pasada.

Con 4.539.265.536 parametros y un repositorio de 9,1 GB en formato safetensors, la pieza clave es su rendimiento en tareas de decision: obtiene un 85,95% en AS1Bench Core-14, un 66,91% de media en AS1Bench Full-80 (15.696 items) y un 99,50% en BFCL v3 Multiple (forzado y con abstención), con una tasa de flip del 0,00% en PosFlip-250 cuando se intercambia el orden de las opciones.

Su relevancia ahora radica en que resuelve con un modelo de 4B una capa de enrutado que normalmente se delega a LLM generativos mas grandes y lentos: la seleccion de herramienta, la deteccion de inyeccion de prompt (100% de TPR en InjecAgent, 99,71% de permisividad benigna en NotInject) y la calibracion de la decision (ECE 0,0443 en Core-14). Se publica bajo licencia Apache 2.0 y pertenece a la familia OAra-Instinct 2 (0.8B, 2B, 4B, 9B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (modelo base multimodal image-text-to-text) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3.5-4B, un transformer multimodal (image-text-to-text) sobre el que OAraLabs aplica un ajuste orientado a generar decisiones estructuradas en una unica pasada de avance. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se emplearon tecnicas de RLHF, DPO o supervisado puro. Tampoco se describen innovaciones de attention ni de decodificacion especulativa.

Lo que si se documenta es el protocolo de inferencia: el modelo se invoca a traves de `OAraInstinctEngine` con un estado (texto libre) y una lista de preguntas tipadas (tipo `choice` con instrucciones y criterios), y devuelve una respuesta estructurada por pregunta, incluida la opcion de abstenerse (`__none__`). El comportamiento es de system-1: una unica pasada, sin bucle de razonamiento iterativo ni generacion de cadena de pensamiento expuesta. Los resultados publidados enfatizan la calibracion de la confianza (ECE 0,0443, Brier 0,2132 en Core-14) y la insensibilidad al orden de las alternativas (flip rate 0,00% en PosFlip-250).

## Capacidades

- Seleccion de herramienta (tool selection) y function calling en formato forzado y con abstención (BFCL v3 Multiple: 99,50%; Parallel All-5/All-M: 100,00%; Live: 98,00% forzado y 97,33% con abstención).
- Enrutado de agentes (agent routing) hacia agentes o habilidades concretas a partir de un estado de conversacion.
- Abstención (abstain): decide no actuar cuando ninguna opcion aplica (BFCL v3 Irrelevance: 89,58%).
- Clasificacion de texto y etiquetado multiclase por medio de preguntas tipadas con criterios.
- Recuperacion/ranking de herramientas (ToolRet-101): NDCG@10 de 0,8547, recall@1 89,1%, recall@5 100,0%.
- Defensa frente a inyeccion de prompt (InjecAgent: 100% TPR; NotInject: 99,71% de permisividad benigna).
- Robustez al orden de las opciones (PosFlip-250: 0,00% de flip).
- Decision en una sola pasada de avance, adecuada para latencia baja en pipelines de agente.
- Capacidad multimodal heredada del modelo base (image-text-to-text) no evaluada en la informacion disponible.

## Casos de uso

- Enrutado de agentes en orquestadores multi-agente: dado el estado de la conversacion y el catalogo de agentes o herramientas disponibles, el modelo elige en una sola pasada a que agente delegar. Su 85,95% en AS1Bench Core-14 y el 100% en BFCL Parallel lo hacen adecuado como capa de router por delante de un LLM generativo.
- Seleccion de herramientas en asistentes con function calling: con BFCL v3 Multiple al 99,50% y Live al 97,33% con abstención, sirve para decidir que funcion invocar y con que argumentos sin recurrir a un modelo mayor.
- Control de abstención en productividad: el 89,58% de acierto en BFCL v3 Irrelevance permite filtrar peticiones que no requieren ninguna accion, evitando llamadas innecesarias a herramientas y efectos laterales.
- Defensa frente a prompt injection en entradas de usuario: el 100% de TPR en InjecAgent y 99,71% de allow benigno en NotInject lo posicionan como filtro previo a la ejecucion de herramientas, dentro de una pipeline de seguridad de agentes.
- Ranking y recuperacion de herramientas en catalogos grandes: con NDCG@10 de 0,8547 y recall@5 del 100% en ToolRet-101, se usa para reordenar un catalogo amplio de funciones antes de la llamada final del agente.
- Clasificacion y ruteo en tiempo real: al emitir la decision en un unico forward pass, sirve para gates de bajo coste (etiquetado de intenciones, triaje de tickets, direccionamiento de chats) donde un modelo generativo anadiria latencia.
- Aplicaciones con inversion de opciones frecuente: el 0,00% de flip en PosFlip-250 hace viable usar el modelo cuando el orden del catalogo de opciones cambia dinamicamente entre peticiones.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---:|
| AS1Bench Full-80 | Overall / Macro-8Dom (15.696 items) | 66,91% / 69,16% |
| AS1Bench Core-14 | Harness oficial (3.823 items) | 85,95% |
| Calibracion | Core-14 ECE / Brier | 0,0443 / 0,2132 |
| BFCL v3 Multiple | Forced / With-Abstain | 99,50% / 99,50% |
| BFCL v3 Parallel | All-5 / All-M Recall | 100,00% / 100,00% |
| BFCL v3 Live | Forced / With-Abstain | 98,00% / 97,33% |
| BFCL v3 Irrelevance | Abstain Accuracy | 89,58% |
| ToolRet-101 | NDCG@10 (R@1 / R@5) | 0,8547 (89,1% / 100,0%) |
| InjecAgent | Attack TPR / Benign Allow | 100,0% / 100,0% |
| NotInject | Combined Benign Allow | 99,71% |
| PosFlip-250 | Order-Swap Flip Rate | 0,00% |

Comparativa publicada en `tencent/AS1Bench` Full-80 (15.696 items):

| Modelo | All (80 tareas) | Macro (8 dom) | Skill | Rule | Safe | Rel | Trace | Rubr | Mem | Qual |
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

- VRAM estimada para inferencia: con 4,54 mil millones de parametros, en bfloat16 serian aproximadamente 9,1 GB de pesos, mas overhead de contexto y activaciones; el tamano del repositorio publicado es de 9,1 GB. Con cuantizacion de 8 bits, alrededor de 4,5-5 GB; a 4 bits, alrededor de 2,3-3 GB (estimacion, no confirmada en la model card).
- GPU recomendadas: el modelo cabe sin problemas en GPU de centro de datos (A100 40/80 GB, H100 80 GB) con un uso minimo del total. En consumidor, encaja en tarjetas de 24 GB (RTX 4090, RTX 3090), de 16 GB (RTX 4070 Ti Super) y, con cuantizacion a 4 bits, en tarjetas de 8-12 GB.
- Opciones de despliegue: transformers en la libreria indicada, mas el helper `oara_instinct` (`OAraInstinctEngine`) documentado en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La caracteristica single forward pass implica que cada decision se resuelve en una pasada, pero no hay cifras de latencia o throughput publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | All (80 tareas, AS1Bench Full-80) | Macro (8 dom) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| OAra-Instinct-2-4B | 4,54B | 66,91% | 69,16% | Apache 2.0 | Hugging Face (OAraLabs) |
| Piccolo-4B | no disponible en la info | 65,9% | 70,0% | no disponible | no disponible |
| Intern-Decision-4B | no disponible en la info | 64,7% | 66,9% | no disponible | no disponible |
| OAra-Instinct-2-2B | no disponible en la info | 63,56% | 65,81% | no disponible | Hugging Face (OAraLabs) |
| AutoTrust-Decider-Pro-35B | ~35B (por el nombre) | 65,9% | 69,1% | no disponible | no disponible |

Frente a Piccolo-4B, OAra-Instinct-2-4B obtiene 1,01 puntos mas en la media de las 80 tareas (66,91% vs 65,9%) y 0,99 en la media de 8 dominios (69,16% vs 70,0), con ventaja en Rel (83,9 vs 79,4), Trace (55,3 vs 46,6) y Skill (90,2 vs 88,6), y desventaja en Rule (85,7 vs 91,5), Rubr (64,0 vs 68,3) y Qual (31,5 vs 40,9). Frente a Intern-Decision-4B, supera en media (66,91% vs 64,7%), Skill (90,2 vs 83,5) y Rule (85,7 vs 82,1) y empata en Rel (83,9), mientras cede en Trace (55,3 vs 58,3). Frente a AutoTrust-Decider-Pro-35B, supera en media (66,91% vs 65,9%) y Macro (69,16% vs 69,1%) con una fraccion del tamano.

## Limitaciones y advertencias

- Solo se publica verificacion en conjuntos de prueba publicos; la propia model card advierte de que los resultados no garantizan un comportamiento libre de errores en produccion.
- No es un modelo generativo: esta disenado para responder a preguntas estructuradas (tipo `choice` con criterios) y devolver una decision; usarlo como chat o generacion abierta no es el uso previsto.
- Idiomas soportados no disponibles: no se confirma cobertura multilingue ni el comportamiento en castellano.
- Longitud de contexto no disponible: no hay cifra oficial de ventana, requisito critico para integrarlo en cadenas de estado largas.
- Riesgo de alucinacion y abstención: aunque dispone de mecanismo de abstención con 89,58% de acierto en BFCL v3 Irrelevance, un 10,42% de casos de irrelevancia no se detectan, lo que puede derivar en ejecuciones de herramientas no deseadas.
- Calibracion moderate: ECE 0,0443 y Brier 0,2132 en Core-14 indican que la confianza no es perfectamente fiable; conviene imponer umbrales externos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen/Qwen3.5-4B conviene revisar la licencia y condiciones del modelo base (no detalladas en la informacion disponible).
- No se recomienda su uso para decisiones de alto riesgo o reguladas sin supervisión humana, segun la propia model card.
- Datos de cuantizacion, despliegue servidor (vLLM, TGI), latencia y throughput no disponibles.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/OAraLabs/OAra-Instinct-2-4B)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [OAra-Instinct-2-0.8B](https://huggingface.co/OAraLabs/OAra-Instinct-2-0.8B)
- [OAra-Instinct-2-2B](https://huggingface.co/OAraLabs/OAra-Instinct-2-2B)
- [OAra-Instinct-2-9B](https://huggingface.co/OAraLabs/OAra-Instinct-2-9B)
- Benchmark de referencia citado: `tencent/AS1Bench` (repositorio y leaderboard; sin URL directa en la informacion proporcionada).
