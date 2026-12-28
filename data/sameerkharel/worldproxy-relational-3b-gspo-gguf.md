# sameerkharel/WorldProxy-Relational-3B-GSPO-GGUF

## Resumen

WorldProxy-Relational-3B-GSPO-GGUF es la distribucion cuantizada en formato GGUF del modelo sameerkharel/WorldProxy-Relational-3B-GSPO, un modelo de 3.085.938.688 parametros construido sobre la arquitectura Qwen2 (Qwen2.5-3B-Instruct) y ajustado mediante GSPO (Group Sequence Policy Optimization) para tareas de generacion de escenas 3D, interaccion humano-objeto (HOI) y fisica acoplada en Blender.

El autor, sameerkharel, publica esta variante con el objetivo de que el modelo pueda ejecutarse en CPU de portatil a traves de llama.cpp u Ollama, con dos cuantizaciones disponibles (Q4_K_M y Q8_0) y compatibilidad declarada con endpoints. El modelo resuelve un problema muy concreto: convertir descripciones relacionales de escenas 3D en JSON estricto, calculos de fisica acoplada (apertura, inclinacion, altura de ojo, balanceo, rodilla) y auditorias de conflictos previas al renderizado.

Es relevante porque demuestra que un ajuste especifico de 3B parametros puede pasar de un 13,6% a un 90,7% de precision en matematicas de fisica acoplada y de un 0% a un 100% en auditorias de conflicto, manteniendo un coste de inferencia apto para portatiles sin GPU. El repositorio ocupa 5,2 GB e incluye pesos en formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso, base Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, recomendada) y Q8_0 (8 bits) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama y endpoints) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer denso de 3,09 mil millones de parametros, y ha sido ajustado mediante GSPO (Group Sequence Policy Optimization), una variante de optimizacion de politica por grupos orientada a mejorar la adherencia a formatos y la precision en tareas estructuradas. El ajuste se ha especializado en dominios de escena 3D: proxies universales, fisica acoplada y auditoria de conflictos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO adicionales. La model card reporta evaluaciones sobre 240 escenas acopladas no vistas (Locked Unseen Coupled Scenes) que muestran mejoras sustanciales respecto al modelo base sin ajustar en validez de JSON, precision matematica de fisica acoplada, exactitud en composicion de proxies universales, intercambio de deltas y auditoria de conflictos previa al renderizado.

## Capacidades

- Generacion de texto conversacional en formato GGUF, con soporte declarado para llama.cpp, Ollama y endpoints compatibles.
- Produccion de JSON estricto: la model card reporta un 100,0% de validez estricta en las 240 escenas evaluadas.
- Calculo de fisica acoplada para escenas 3D: apertura, inclinacion, altura de ojo (Eye-Z), balanceo (Swing) y rodilla (Knee), con un 90,7% de precision reportada.
- Composicion de cuatro proxies universales (COMPOSE Exact) con un 78,2% de exactitud y aproximadamente 236,2 tokens de salida.
- Intercambio de deltas RIPPLE (piel, tamano y co-adaptacion de resultado) con un 78,9% de exactitud y aproximadamente 133,2 tokens.
- Auditoria de conflictos PRE-FLIGHT antes del renderizado, con un 100,0% de exactitud y aproximadamente 109,1 tokens.
- Integracion declarada con la herramienta world_proxy_mcp para flujos de trabajo en Blender.
- No se documentan capacidades de vision, audio, tool calling generico ni razonamiento multi-paso fuera del dominio 3D.

## Casos de uso

- Generacion de escenas 3D en Blender: el modelo recibe descripciones relacionales de objetos y personajes y devuelve JSON estricto con los parametros de la escena, lo que permite automatizar la construccion de escenas desde texto o desde pipelines de diseno.
- Validacion previa al renderizado: la auditoria PRE-FLIGHT detecta conflictos antes de lanzar el render, evitando costes de computo y errores en escenas con fisica acoplada.
- Edicion incremental de escenas: el intercambio de deltas RIPPLE permite modificar piel, tamano y co-adaptacion de resultados sin regenerar la escena completa, con salidas de aproximadamente 133 tokens por operacion.
- Composicion de proxies universales: el modelo genera las cuatro representaciones proxy de una escena en aproximadamente 236 tokens, util para prototipado rapido en herramientas de autor.
- Ejecucion local en portatil: con la cuantizacion Q4_K_M y llama-server, el modelo puede correr en CPU a mas de 100 tokens por segundo, adecuado para desarrolladores que trabajan sin GPU dedicada.
- Integracion con world_proxy_mcp: el modelo actua como backend de un servidor MCP que expone operaciones de escena 3D a agentes o asistentes, con respuestas JSON validas al 100% en las pruebas del autor.
- Automatizacion de calculos de fisica en escenas: el 90,7% de precision en apertura, inclinacion, altura de ojo, balanceo y rodilla lo hace util para precalcular poses y relaciones fisicas en pipelines de animacion.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 240 escenas acopladas no vistas (Locked Unseen Coupled Scenes):

| Benchmark (n = 240) | Base sin ajustar | WorldProxy-Relational-GSPO |
|---|---|---|
| JSON estricto valido | 68,8% | 100,0% |
| Precision matematica de fisica acoplada (apertura, inclinacion, Eye-Z, swing, rodilla) | 13,6% | 90,7% |
| COMPOSE Exact (4 proxies universales) | 0,0% | 78,2% (aproximadamente 236,2 tokens) |
| RIPPLE DELTA Swap Exact (piel + tamano + co-adaptacion de resultado) | 0,0% | 78,9% (aproximadamente 133,2 tokens) |
| PRE-FLIGHT Conflict Audit Exact (detectado antes del render) | 0,0% | 100,0% (aproximadamente 109,1 tokens) |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otras pruebas generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (5,2 GB) y las cuantizaciones Q4_K_M y Q8_0, la huella en memoria es del orden de 2 a 4 GB en Q4_K_M y de 3 a 4 GB en Q8_0.
- GPU recomendadas: no disponibles; el autor enfatiza ejecucion en CPU de portatil.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 4 a 6 GB de VRAM o mas, aunque no se documenta una lista concreta.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y endpoints compatibles; el ejemplo de la model card es `llama-server -hf sameerkharel/WorldProxy-Relational-3B-GSPO-GGUF:Q4_K_M --port 8082`.
- Latencia y throughput: el autor declara mas de 100 tokens por segundo en CPU de portatil con la cuantizacion Q4_K_M; no se aportan cifras de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea 3D/HOI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldProxy-Relational-3B-GSPO-GGUF | 3,09 mil millones | no disponible | 90,7% fisica acoplada; 100% JSON estricto; 100% auditoria PRE-FLIGHT | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3,09 mil millones | no disponible | 13,6% fisica acoplada; 68,8% JSON estricto; 0% auditoria PRE-FLIGHT | Apache 2.0 | disponible en Hugging Face |
| Alternativas generalistas de 3B (por ejemplo, Llama 3.2 3B Instruct) | aproximadamente 3,2 mil millones | no disponible | no disponible para esta tarea | licencia propia del modelo | disponible en Hugging Face |

La comparativa se limita al modelo base y a alternativas genericas de tamano similar; no se dispone de datos de benchmarks de terceros sobre la tarea especifica de escenas 3D acopladas.

## Limitaciones y advertencias

- El modelo esta especializado en escenas 3D, HOI y fisica acoplada; su comportamiento fuera de ese dominio no esta documentado.
- Los resultados de benchmarks provienen del autor y se limitan a 240 escenas acopladas no vistas; no hay validacion independiente publicada.
- Riesgo de alucinacion en descripciones de escena fuera de la distribucion de entrenamiento; el 100% de JSON valido no garantiza correccion semantica del contenido.
- No se documentan sesgos conocidos ni el conjunto de idiomas soportados; la model card no lista idiomas.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del ajuste GSPO ni del modelo base.
- El contexto maximo no esta disponible, lo que impide planificar conversaciones o escenas de longitud conocida.
- La dependencia declarada de world_proxy_mcp y de Blender limita su uso fuera de ese ecosistema.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/sameerkharel/WorldProxy-Relational-3B-GSPO-GGUF
- Modelo base: https://huggingface.co/sameerkharel/WorldProxy-Relational-3B-GSPO
- No se han encontrado en la busqueda web otros enlaces a papers, blogs, repositorios o demos.
