# THUSI-Lab/GameScaling

## Resumen

GameScaling es una familia de modelos de lenguaje y vision-lenguaje desarrollada por THUSI-Lab en colaboracion con el equipo de I+D de Honkai AI de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekin. El modelo se presenta como un trabajo de investigacion aceptado en ICLR 2027 titulado "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds".

La propuesta central es el entrenamiento continuado (continued pre-training) de modelos base Qwen3.5 (0.8B, 2B, 9B y 27B) sobre datos de videojuegos para construir agentes encarnados capaces de operar en multiples mundos virtuales mediante entradas de teclado y raton. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo procesa observaciones visuales del juego junto con texto para producir acciones.

La relevancia actual radica en que se publican checkpoints para cuatro escalas de parametros y dos variantes de entrenamiento (S1 y S3), lo que permite estudiar el escalado de agentes encarnados en entornos virtuales con un modelo de licencia Apache 2.0 y pesos abiertos. El repositorio principal ocupa 162,4 GB y acumula 1100 descargas y 92 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5; detalles internos no disponibles |
| Parametros totales | Cuatro escalas: 0.8B, 2B, 9B y 27B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de transformers (safetensors presumiblemente; no confirmado explicitamente) |

## Arquitectura y entrenamiento

GameScaling se construye mediante fine-tuning y entrenamiento continuado sobre la familia Qwen3.5 en cuatro tamanos (0.8B, 2B, 9B y 27B), segun los campos `base_model` y `base_model_relation: finetune` de la model card. El pipeline declarado es `image-text-to-text`, lo que implica un modelo multimodal que recibe imagenes (observaciones del videojuego) y texto (instrucciones, historial) y genera texto (acciones de teclado y raton). La model card no detalla la arquitectura interna concreta (atencion, capas, mecanismos de vision), por lo que esos datos quedan como no disponibles.

El entrenamiento se describe como continued pre-training para agentes encarnados en diversos mundos virtuales, con etiquetas que mencionan `game-agent`, `embodied-agent`, `keyboard-mouse` y `continued-pretraining`. Se publican dos variantes por escala, etiquetadas S1 y S3 (GameScaling-0.8B-S1, GameScaling-0.8B-S3, GameScaling-2B-S1, GameScaling-2B-S3, GameScaling-9B-S1, GameScaling-9B-S3, GameScaling-27B-S1 y GameScaling-27B-S3), lo que sugiere dos configuraciones o etapas de entrenamiento distintas, aunque la model card no explica en detalle la diferencia entre S1 y S3. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de observaciones visuales y texto.
- Control de agentes en videojuegos mediante entradas de teclado y raton (etiqueta `keyboard-mouse`).
- Razonamiento encarnado en entornos virtuales (etiqueta `embodied-agent`).
- Procesamiento de imagen y texto conjuntamente (pipeline `image-text-to-text`).
- Capacidad de operar en multiples mundos virtuales diversos, segun el titulo del trabajo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: parcialmente implicito por la naturaleza de agente encarnado, pero no detallado.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Agentes autonomos en videojuegos: el modelo recibe capturas de pantalla del juego y genera secuencias de teclado y raton para completar tareas, aprovechando el entrenamiento continuado sobre datos de multiples mundos virtuales.
- Investigacion en agentes encarnados: sirve como base para estudiar el escalado de agentes en entornos virtuales, comparando el rendimiento entre las escalas 0.8B, 2B, 9B y 27B y entre las variantes S1 y S3.
- Automatizacion de pruebas de videojuegos (QA): un agente basado en GameScaling puede ejecutar rutas de prueba repetitivas en entornos de desarrollo, detectando fallos de interaccion mediante observacion visual.
- Generacion de demostraciones y replay: el modelo puede producir trayectorias de acciones a partir de observaciones, utiles para generar datos sinteticos de entrenamiento o demostraciones para otros agentes.
- Prototipado de NPCs con control reactivo: integrado en un bucle de percepcion-accion, el modelo puede controlar personajes en entornos simulados con entradas de teclado y raton.
- Investigacion multimodal: como modelo image-text-to-text con licencia Apache 2.0, puede reutilizarse como base para experimentos de vision-lenguaje en dominios distintos a los videojuegos.
- Despliegue en entornos con recursos limitados: las variantes 0.8B y 2B permiten ejecutar agentes en hardware modesto, mientras que 9B y 27B cubren escenarios de mayor capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de agentes en videojuegos. Los articulos referenciados (arXiv:2610.28698, arXiv:2611.30771, arXiv:2605.09965, arXiv:2611.18397) podrian contener dichos resultados, pero no se han proporcionado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa por tamano y cuantizacion en FP16/BF16: 0.8B requiere aproximadamente 2 GB, 2B aproximadamente 4-5 GB, 9B aproximadamente 18-20 GB y 27B aproximadamente 54-56 GB; en cuantizacion de 4 bits las cifras se reducen aproximadamente a la mitad o menos. Estos calculos son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, las variantes 0.8B y 2B caben en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090; la variante 9B cabe en RTX 4090 en cuantizacion; la variante 27B requiere GPUs de datacenter como A100 80GB o H100 en precision completa.
- Cabe en consumer GPU: si para 0.8B, 2B y 9B (con cuantizacion); 27B requiere hardware profesional.
- Opciones de despliegue: transformers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling (THUSI-Lab) | 0.8B / 2B / 9B / 27B | No disponible | No disponible | Apache 2.0 | Hugging Face, pesos abiertos |
| Qwen3.5 (base) | 0.8B / 2B / 9B / 27B | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Alternativas de agentes encarnados en videojuegos | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de rendimiento ni de contexto que permitan una comparativa cuantitativa con alternativas. El modelo base Qwen3.5 es el referente directo, pero no se dispone de sus especificaciones detalladas en esta ficha. No se identifican otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la model card.
- Riesgo de alucinacion: no cuantificado; al ser un modelo multimodal orientado a agentes, puede generar acciones incorrectas o incoherentes con el estado del entorno.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta disponible, lo que impide evaluar su idoneidad para tareas de largo horizonte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5, cuyas condiciones deben verificarse por separado.
- Caveat para produccion: la model card no documenta el dataset de entrenamiento, los datos de benchmarks ni los requisitos de hardware, lo que dificulta una evaluacion rigurosa antes de desplegarlo. Las variantes S1 y S3 no se explican en detalle.
- El repositorio ocupa 162,4 GB, lo que implica costes de almacenamiento y descarga considerables.
- La informacion de la model card esta parcialmente truncada en la fuente, por lo que pueden faltar secciones relevantes.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling
- Paper (Daily Paper): https://huggingface.co/papers/2610.28698
- arXiv: https://arxiv.org/abs/2610.28698
- GitHub: https://github.com/THUSI-Lab/GameScaling
- Project Page: https://gamescaling.github.io/
- Variantes publicadas:
  - https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1
  - https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3
  - https://huggingface.co/THUSI-Lab/GameScaling-2B-S1
  - https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
  - https://huggingface.co/THUSI-Lab/GameScaling-9B-S1
  - https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
  - https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
  - https://huggingface.co/THUSI-Lab/GameScaling-27B-S3
