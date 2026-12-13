# shail-2512/muse-glimmer-swarm-ft

## Resumen

Muse Glimmer 30B — six-family swarm post-training es un ajuste fino del modelo base `meta-models/Muse-Glimmer-30B` (revision `1297fd7dfeac4598948a5d15886968435c81c2b7`), publicado por el usuario shail-2512. El modelo se ha entrenado con GRPO ambiental dentro del framework Halo (repositorio `whitecircle/halo`) para la competicion White Circle Halo. El objetivo declarado es mejorar el rendimiento en tareas de codigo y flujos de trabajo de agente mediante un protocolo de equipo con dos exploradores independientes y un revisor.

El ajuste se ha realizado sobre 144 problemas verificados repartidos en seis familias de tareas: reparacion de repositorios, flujos de terminal, codigo cientifico, programacion de concurso, servicios simulados y flujos de artefactos. El modelo conserva el template de chat en `chat_template.jinja` y se distribuye en formato safetensors con un total de 29.776.626.688 parametros (aproximadamente 29,8 mil millones).

La relevancia de esta ficha es doble: por un lado, documenta un experimento de post-entrenamiento con GRPO y protocolo multi-agente sobre un modelo de ~30B; por otro, advierte de que la informacion publica es muy limitada (sin pipeline declarado, sin idiomas declarados, sin descargas ni likes) y de que la licencia es "other", lo que exige revisar los terminos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `meta-models/Muse-Glimmer-30B`; no se detalla en la informacion proporcionada) |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base `meta-models/Muse-Glimmer-30B` en la informacion proporcionada; solo se confirma que el ajuste resultante tiene 29.776.626.688 parametros y se distribuye en safetensors. El post-entrenamiento se ha realizado con GRPO ambiental en el framework Halo, sobre 144 problemas verificados agrupados en seis familias: reparacion de repositorios, flujos de terminal, codigo cientifico, programacion de concurso, servicios simulados y flujos de artefactos.

La innovacion metodologica destacable es el protocolo de equipo: dos exploradores independientes y un revisor, evaluado en modo "solo" y en modo "swarm". El autor reporta que el ajuste mejora el pass@1 en LiveCodeBench (`livecodebench/code_generation_lite`, 175 problemas, solo AtCoder y LeetCode) de 0,1524 (base, solo) y 0,1581 (base, swarm) a 0,6210 (entrenado, solo) y 0,6038 (entrenado, swarm), con tres semillas, mismo harness y mismos presupuestos. La ganancia de entrenamiento reportada es de 0,446 con un intervalo bootstrap del 95% de [0,383, 0,509]. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF/DPO adicional.

## Capacidades

- Generacion de codigo y reparacion de repositorios, segun la familia de tareas de entrenamiento declarada.
- Flujos de terminal y automatizacion de comandos (terminal workflows).
- Codigo cientifico y programacion de concurso (contest programming).
- Servicios simulados y flujos de artefactos (artifact workflows).
- Razonamiento multi-paso orientado a agentes, con protocolo de dos exploradores y un revisor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Reparacion automatica de repositorios: el modelo se ha post-entrenado especificamente en esta familia de tareas, por lo que puede emplearse para localizar y corregir fallos en bases de codigo existentes dentro de pipelines de integracion continua.
- Automatizacion de flujos de terminal: adecuado para agentes que ejecutan comandos, interpretan salidas y encadenan pasos en entornos de shell, gracias al entrenamiento en terminal workflows.
- Programacion de concurso y generacion de algoritmos: el salto reportado en LiveCodeBench (pass@1 de ~0,15 a ~0,62) lo hace util para generar soluciones en problemas de tipo AtCoder y LeetCode.
- Codigo cientifico y prototipado numerico: la familia de scientific coding sugiere uso en generacion de scripts de analisis, simulacion o procesamiento de datos.
- Orquestacion multi-agente: el protocolo de dos exploradores y un revisor puede replicarse en produccion para tareas de codigo donde convenga contrastar varias soluciones antes de elegir una.
- Servicios simulados y flujos de artefactos: util para generar y validar artefactos intermedios (ficheros de configuracion, manifiestos, resultados) en entornos de prueba simulados.

## Benchmarks y rendimiento

| Benchmark | Configuracion | pass@1 |
|---|---|---|
| LiveCodeBench (`code_generation_lite`, 175 problemas, AtCoder y LeetCode) | Base, solo | 0,1524 |
| LiveCodeBench (`code_generation_lite`, 175 problemas, AtCoder y LeetCode) | Base, swarm | 0,1581 |
| LiveCodeBench (`code_generation_lite`, 175 problemas, AtCoder y LeetCode) | Entrenado, solo | 0,6210 |
| LiveCodeBench (`code_generation_lite`, 175 problemas, AtCoder y LeetCode) | Entrenado, swarm | 0,6038 |

Ganancia de entrenamiento reportada: 0,446, con intervalo bootstrap del 95% de [0,383, 0,509]. Resultados a tres semillas con harness y presupuestos identicos. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para ~29,8B parametros, en FP16 se necesitarian aproximadamente 60 GB de pesos, lo que exige GPUs de 80 GB o reparto multi-GPU; en cuantizacion de 8 bits, en torno a 30 GB; en 4 bits, en torno a 15-18 GB. Estas cifras son estimaciones por tamano, no datos publicados por el autor.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para FP16. Para cuantizacion 4/8 bits, podrian ser viables RTX 4090 (24 GB) o RTX A6000 (48 GB), segun la implementacion.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 solo con cuantizacion agresiva (4 bits) y verificando compatibilidad; no confirmado por el autor.
- Opciones de despliegue: no se especifican en la model card. Al estar en safetensors, seria compatible con vLLM, TGI o transformers, y con llama.cpp/Ollama solo si se generan conversiones GGUF (no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Glimmer 30B — six-family swarm post-training | ~29,8B | no disponible | other | Hugging Face (0 descargas, 0 likes) |
| Modelo base `meta-models/Muse-Glimmer-30B` | no disponible | no disponible | no disponible | referenciado como base del ajuste |
| Alternativas de ~30B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": es imprescindible revisar los terminos exactos antes de cualquier uso comercial o redistribucion; no se detallan restricciones en la informacion disponible.
- Ausencia de datos sobre idiomas soportados: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas distintos del ingles tecnico.
- Riesgo de alucinacion: inherente a los modelos generativos; el ajuste con GRPO sobre 144 problemas no elimina este riesgo en produccion.
- Sesgos conocidos: no documentados por el autor.
- Contexto maximo no declarado: limita la planificacion de cargas con repositorios o conversaciones largas.
- Validacion limitada: el modelo tiene 0 descargas y 0 likes, y los benchmarks reportados proceden del propio autor (LiveCodeBench con harness propio), sin replicacion independiente.
- El protocolo "swarm" no mejora al modo "solo" en el conjunto reportado (0,6038 frente a 0,6210), lo que sugiere que el beneficio del multi-agente no esta garantizado.
- No se publican variantes cuantizadas ni instrucciones de despliegue, lo que anade coste operativo.

## Enlaces

- Hugging Face: https://huggingface.co/shail-2512/muse-glimmer-swarm-ft
- Framework Halo: https://github.com/whitecircle/halo
- Modelo base referenciado: `meta-models/Muse-Glimmer-30B` (revision `1297fd7dfeac4598948a5d15886968435c81c2b7`), sin URL directa en la informacion proporcionada
- Benchmark LiveCodeBench: `livecodebench/code_generation_lite` (sin URL directa en la informacion proporcionada)
