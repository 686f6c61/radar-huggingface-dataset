# YF0808/ActView-Qwen3-8B-KQAPro

## Resumen

ActView-Qwen3-8B-KQAPro es un adaptador LoRA de rango 96 entrenado sobre el modelo base Qwen3-8B para la tarea de question answering sobre grafos de conocimiento (knowledge graph QA) en el benchmark KQA Pro. Lo publica Yifeng Chen (usuario YF0808) como material asociado al articulo *ActView: Policy-Controlled Evidence Exposure for Knowledge Graph Agents* (AAAI 2027). El adaptador ensena al agente a decidir que evidencia solicitar y, una vez obtenida, a formular consultas contra un grafo de conocimiento local.

El paquete contiene unicamente los deltas entrenables (1,0 GB en safetensors con libreria PEFT), no los pesos completos de Qwen3-8B, que deben descargarse por separado junto con el tokenizer del modelo base y el runtime ActView. El entrenamiento uso 28.292 preguntas aceptadas y 224.339 etiquetas de siguiente accion derivadas de KQA Pro, con rango 96, alpha 384 y un historial detallado de dos acciones.

Es relevante porque ejemplifica un patron de adaptacion ligera (LoRA) para agentes que operan sobre grafos de conocimiento con exposicion controlada de evidencia, un enfoque distinto al RAG clasico. No obstante, el propio autor advierte que las instrucciones de inferencia del runtime publico difieren de los prompts de entrenamiento originales y que el adaptador depende de informacion inicial del benchmark y de un grafo externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) rango 96, alpha 384 sobre Qwen3-8B (transformer decoder-only) |
| Parametros totales | No disponible (adaptador; el modelo base Qwen3-8B tiene 8.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, 1,0 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros. La configuracion LoRA usa rango 96 y alpha 384, y el entrenamiento emplea un historial detallado de dos acciones (two-action detailed history). El conjunto de entrenamiento supervisado consta de 28.292 preguntas aceptadas y 224.339 etiquetas de siguiente accion extraidas de KQA Pro. El pool de entrenamiento cubrio 30.000 preguntas, mientras que el articulo describe un experimento separado de 10.000 preguntas.

La innovacion tecnica central es el esquema ActView de exposicion controlada de evidencia: el agente aprende una politica que decide que evidencia pedir antes de consultar el grafo de conocimiento, en lugar de recibir todo el contexto de golpe. El adaptador no incluye el grafo ni el benchmark; ambos son descargas independientes con sus propios terminos. El SHA-256 del adaptador es `faebeb69100e6094abba34070d85a29d846bc2b512085027438499a23ec0046e`.

## Capacidades

- Question answering sobre grafos de conocimiento locales en formato JSON (KQA Pro).
- Seleccion de evidencia: el agente decide que informacion solicitar antes de responder.
- Generacion de acciones de siguiente paso (next-action) sobre el grafo, con historial de dos acciones.
- Razonamiento multi-paso orientado a consultas encadenadas contra el grafo.
- Soporte de tool calling implicito a traves de las acciones del runtime ActView.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) especificas del adaptador.

## Casos de uso

- Evaluacion de agentes sobre KQA Pro: el adaptador se ejecuta con `./actview eval KQAPro --pretrained --sample-size 1` para medir la politica de exposicion de evidencia frente al benchmark local.
- Investigacion en politicas de exposicion de evidencia: permite reproducir y comparar variantes del esquema ActView sin reentrenar el modelo base, gracias al bajo coste del adaptador LoRA.
- Sistemas de QA sobre bases de conocimiento estructuradas: el agente consulta un grafo JSON local para responder preguntas factuales multi-salto.
- Prototipado de agentes con seleccion activa de contexto: util para estudiar como reducir tokens de contexto solicitando solo la evidencia necesaria.
- Benchmarking de adaptadores LoRA sobre Qwen3-8B: sirve como referencia de configuracion (rango 96, alpha 384) para tareas de agentes sobre grafos.
- Docencia e investigacion academica: el codigo y el articulo (AAAI 2027) permiten estudiar el diseno de politicas de evidencia en agentes de knowledge graph.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones del articulo corresponden a los experimentos originales y recomienda evaluar el adaptador en un split held-out antes de comparar con el paper, ya que las instrucciones de inferencia del runtime publico difieren de los prompts de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 1,0 GB y requiere cargar Qwen3-8B completo (aproximadamente 16 GB en FP16, 8-10 GB en cuantizacion de 8 bits, 5-6 GB en 4 bits, estimaciones orientativas).
- GPU recomendadas: no disponibles en la model card; por tamano del modelo base, GPUs de 16-24 GB de VRAM como RTX 4090 o A100 40 GB son adecuadas en precision completa o cuantizada.
- Cabe en GPU consumer: previsiblemente si en RTX 4090 (24 GB) y en GPUs de 16 GB con cuantizacion, aunque no hay confirmacion del autor.
- Opciones de despliegue: runtime ActView (repositorio GitHub del autor); al ser un adaptador PEFT sobre Qwen3-8B, es compatible en teoria con vLLM, TGI o llama.cpp tras fusionar el adaptador, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ActView-Qwen3-8B-KQAPro | LoRA rango 96 sobre 8B | No disponible | KG QA (KQA Pro) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3-8B (base) | 8B | No disponible | Proposito general | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA para KQA Pro | No disponible | No disponible | KG QA | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador depende de informacion inicial del benchmark y de un grafo externo; una sesion de chat generica no puede ejecutar las acciones sobre el grafo por si sola.
- Riesgo de eleccion incorrecta de relaciones y de respuestas incompletas, segun advierte el autor.
- Las instrucciones de inferencia del runtime publico difieren de los prompts de entrenamiento originales; hay que evaluar en un split held-out antes de comparar con el articulo.
- Idioma limitado al ingles.
- Licencia Apache 2.0 para el adaptador, pero el grafo, el benchmark y el modelo base son descargas separadas con sus propios terminos.
- Repositorio con 0 descargas y 0 likes; es un checkpoint de investigacion, no un modelo validado para produccion.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos mas alla de los errores de relacion e incompletitud mencionados.

## Enlaces

- Hugging Face: https://huggingface.co/YF0808/ActView-Qwen3-8B-KQAPro
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Runtime ActView (GitHub): https://github.com/esen113/ActView
- Guia de instalacion: https://github.com/esen113/ActView/blob/main/docs/installation.md
- Preparacion de benchmark: https://github.com/esen113/ActView/blob/main/docs/synthesis.md#benchmark-inputs
- KQA Pro Baselines: https://github.com/shijx12/KQAPro_Baselines
