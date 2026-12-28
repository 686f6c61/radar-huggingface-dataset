# teamwalk-anon/TeamWalk

## Resumen

TeamWalk es un conjunto de checkpoints publicados por el usuario anonimo `teamwalk-anon` para el sistema de recuperacion multi-salto descrito en el repositorio de codigo anonimizado https://anonymous.4open.science/r/TeamWalk. No es un modelo generativo al uso: se compone de dos walkers (politicas de grafos, `walker_main.pt` y `walker_gtsqa.pt`) y dos weighters de historias (`weighter_main/` y `weighter_gtsqa/`) que ponderan pasos de razonamiento sobre grafos de conocimiento para responder preguntas multi-salto.

El componente con pesos de red neuronal es el weighter, afinado a partir de `Qwen/Qwen3-Reranker-0.6B` (licencia Apache 2.0) con cabezas adicionales de historia y de camino (`heads.pt`), entrenado con minimum-risk training. Los walkers operan sobre vectores NV-Embed-v2 (CC BY-NC 4.0) que el propio codigo calcula a partir de cada grafo.

Su relevancia es metodologica: propone un enfoque de recuperacion multi-salto para RAG sobre MuSiQue, 2WikiMultiHopQA, HotpotQA y GTSQA, con checkpoints reproducibles para evaluar el pipeline. El repo ocupa 4,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Weighter basado en `Qwen/Qwen3-Reranker-0.6B` con cabezas de historia y camino; walkers como politicas (`teamwalk.model.policy.TeamPolicy`) sobre grafos |
| Parametros totales | 0,6 B en el weighter (modelo base Qwen3-Reranker-0.6B); walkers: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos del weighter); el codigo usa NV-Embed-v2 con CC BY-NC 4.0 |
| Formato de pesos | Safetensors para el weighter; `walker_main.pt` y `walker_gtsqa.pt` en PyTorch; `heads.pt` para las cabezas |

## Arquitectura y entrenamiento

TeamWalk separa el pipeline en dos piezas. Por un lado, un weighter de "historias" derivado de `Qwen/Qwen3-Reranker-0.6B`, al que se anaden cabezas especificas (`heads.pt`) para puntuar historias y caminos sobre el grafo; este weighter se entrena con minimum-risk training, una tecnica de optimizacion orientada a metricas de recuperacion. Por otro lado, un walker (`TeamPolicy`) que decide los pasos de recorrido por el grafo y consume vectores NV-Embed-v2 calculados por el codigo del repositorio.

Los checkpoints se dividen por conjunto de datos: `walker_main.pt` y `weighter_main/` para MuSiQue, 2WikiMultiHopQA y HotpotQA, y `walker_gtsqa.pt` y `weighter_gtsqa/` para GTSQA. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; el autor remite al README del codigo y a `docs/reproduce.md` para los comandos y resultados numericos.

## Capacidades

- Recuperacion multi-salto sobre grafos de conocimiento para responder preguntas que requieren encadenar varias evidencias.
- Puntuacion y ponderacion de historias y caminos de razonamiento mediante el weighter afinado.
- Recorrido guiado del grafo mediante el walker (`TeamPolicy`).
- Integracion en pipelines RAG: los tags del repo incluyen `retrieval`, `rag`, `knowledge-graph` y `multi-hop-question-answering`.
- Soporte para cuatro benchmarks: MuSiQue, 2WikiMultiHopQA, HotpotQA y GTSQA.
- No es un modelo generativo de texto libre; no se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- RAG multi-salto en dominios documentales: el weighter puntua cadenas de evidencias y el walker selecciona el camino, permitiendo responder preguntas cuya respuesta exige combinar dos o tres pasajes.
- Evaluacion reproducible de sistemas de recuperacion: los checkpoints y el codigo permiten replicar resultados sobre MuSiQue, 2WikiMultiHopQA, HotpotQA y GTSQA.
- Asistentes sobre grafos de conocimiento corporativos: el walker puede recorrerse sobre grafos construidos a partir de documentacion interna para localizar entidades relacionadas.
- Analisis de preguntas complejas en dominios cientificos o legales: el weighter prioriza historias con mayor probabilidad de contener la cadena de evidencia correcta.
- Investigacion academica en recuperacion multi-salto: el repo sirve como linea base para comparar tecnicas de minimum-risk training y politicas de recorrido.
- Construccion de pipelines de verificacion de hechos: la ponderacion de historias permite ordenar cadenas de evidencia candidatas antes de pasar a un modulo de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al README del codigo y a `docs/reproduce.md` para las cifras.

## Requisitos de hardware

- VRAM estimada: el weighter de 0,6 B en precision completa ocupa aproximadamente 1,2-2,4 GB; en cuantizacion de 8 o 4 bits cabria por debajo de 1 GB. Los walkers y el coste de computar NV-Embed-v2 no estan documentados.
- GPU recomendadas: no hay recomendaciones del autor; por tamano del weighter, una GPU consumer con 8 GB o mas (RTX 3060, RTX 4070, RTX 4090) es suficiente para el weighter. El coste adicional de NV-Embed-v2 y del recorrido del grafo depende de la implementacion.
- Cabe en GPU consumer: si, al menos el weighter.
- Opciones de despliegue: el autor proporciona scripts propios (`scripts/walk.py`, `scripts/rank.py`) con configuraciones `configs/main.json` y `configs/gtsqa.json`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TeamWalk | 0,6 B (weighter) + walkers no disponibles | No disponible | Recuperacion multi-salto sobre grafos | Apache 2.0 (pesos); NV-Embed-v2 CC BY-NC 4.0 | Hugging Face (repo `teamwalk-anon/TeamWalk`) |
| Qwen/Qwen3-Reranker-0.6B | 0,6 B | No disponible | Reranking de pasajes | Apache 2.0 | Hugging Face |
| NV-Embed-v2 | No disponible | No disponible | Embeddings de recuperacion | CC BY-NC 4.0 | Hugging Face |

TeamWalk se distingue de los rerankers convencionales por anadir cabezas de historia y camino y un walker sobre grafo, orientado a preguntas multi-salto. La dependencia de NV-Embed-v2 limita su uso comercial por la clausula no comercial de esa licencia.

## Limitaciones y advertencias

- Repositorio anonimo con 0 descargas y 0 likes: no hay validacion de la comunidad ni mantenimiento documentado.
- La model card no documenta sesgos, idiomas, contexto ni regimen de entrenamiento.
- El uso comercial puede verse restringido por la dependencia de NV-Embed-v2 (CC BY-NC 4.0), aunque los pesos del weighter sean Apache 2.0.
- No es un modelo generativo: no puede usarse directamente para producir respuestas en lenguaje natural sin un modulo adicional.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Los checkpoints estan especializados por dataset (main para MuSiQue/2WikiMultiHopQA/HotpotQA y gtsqa para GTSQA); usar el checkpoint equivocado puede degradar el rendimiento.
- No se documentan requisitos de hardware, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/teamwalk-anon/TeamWalk
- Codigo anonimizado: https://anonymous.4open.science/r/TeamWalk
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Repositorio de NV-Embed-v2 (dependencia de embeddings): no disponible en la informacion proporcionada
