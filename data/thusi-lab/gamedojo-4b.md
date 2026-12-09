# THUSI-Lab/GameDojo-4B

## Resumen

GameDojo-4B es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab, un grupo de investigacion con participacion de la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Macao, la Universidad Nacional de Singapur y la Universidad de Hong Kong. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B, orientado especificamente a la actuacion como agente interactivo en videojuegos en tiempo real y en entornos de uso de ordenador (computer-use).

El modelo resuelve el problema de dotar a un modelo de lenguaje y vision de capacidad para interpretar el estado visual de un juego o interfaz, razonar sobre los objetivos y emitir acciones de control de forma conversacional y multi-turno. Acompana al benchmark GameDojo, presentado en el paper arXiv:2611.30771, que evalua agentes interactivos en videojuegos, y se distribuye junto con el dataset THUSI-Lab/GameDojo.

Con 4.539.265.536 parametros totales y un repositorio de 9,1 GB en formato safetensors, es un modelo de tamano medio que puede desplegarse en hardware relativamente asequible. Su relevancia actual radica en la creciente demanda de agentes capaces de operar interfaces graficas y juegos, un dominio donde los modelos generalistas suelen fallar por falta de especializacion en la percepcion de estado y la seleccion de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (derivada de Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 9,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5, y se ha ajustado mediante finetune sobre el dataset THUSI-Lab/GameDojo. La model card no detalla la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. La arquitectura interna concreta (mecanismos de atencion, encoder visual, etc.) no se especifica mas alla de su naturaleza image-text-to-text.

La innovacion principal reside en la especializacion del ajuste: el modelo ha sido entrenado para el paradigma de agente interactivo en videojuegos y computer-use, donde debe procesar observaciones visuales sucesivas y emitir acciones de control. El trabajo se apoya en el benchmark GameDojo y en varios papers asociados (arXiv:2611.30771, arXiv:2605.09965, arXiv:2610.28698, arXiv:2611.18397), aunque los detalles tecnicos de dichos papers no se recogen en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (image-text-to-text) para interpretar el estado visual de juegos e interfaces.
- Actuacion como agente de juego (game-agent) y de uso de ordenador (computer-use): seleccion de acciones a partir de observaciones visuales.
- Razonamiento multi-paso orientado a objetivos dentro de entornos interactivos.
- Integracion con endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte explicito de tool calling / function calling: no disponible.
- Capacidades especiales (vision, audio, thinking mode): vision confirmada por el pipeline; el resto no disponible.

## Casos de uso

- Agente de juego automatizado: el modelo interpreta fotogramas del juego y emite acciones de control, adecuado por su entrenamiento especifico en el benchmark GameDojo para tareas de juego en tiempo real.
- Automatizacion de pruebas de videojuegos (QA): puede actuar como jugador sintetico que recorre escenarios y detecta comportamientos anomalos, gracias a su percepcion visual y su capacidad de decision secuencial.
- Agente de uso de ordenador (computer-use): interpreta capturas de pantalla de interfaces de escritorio y propone clics o entradas de texto, util para automatizar flujos de trabajo repetitivos.
- Asistente de accesibilidad en juegos: describe el estado visual de la partida y sugiere acciones a usuarios con dificultades visuales o motoras.
- Investigacion en agentes interactivos: sirve como linea base reproducible para experimentos sobre razonamiento visual y planificacion en entornos dinamicos, al estar vinculado a un benchmark publico.
- Generacion de tutoriales y guias de juego: a partir de observaciones visuales, el modelo puede narrar estrategias y pasos a seguir en una partida.
- Prototipado de agentes multimodales en entornos simulados: su tamano de 4B permite iterar rapidamente en laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 16 GB o mas.
- Cuantizacion a 8 bits: en torno a 5-6 GB de pesos; a 4 bits: en torno a 3-4 GB, aunque los formatos de cuantizacion disponibles no se especifican en la informacion.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con throughput alto; RTX 4090 o RTX 3090 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090, RTX 3090, RTX 4080 y posiblemente en GPUs de 12-16 GB con cuantizacion, si bien los formatos cuantizados no estan confirmados.
- Opciones de despliegue: transformers (libreria declarada) y, previsiblemente, vLLM, TGI, llama.cpp u Ollama si se generan los formatos correspondientes; no confirmado en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameDojo-4B | 4.539 M | no disponible | image-text-to-text | no disponible | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | image-text-to-text | no disponible | Hugging Face |
| Alternativas especializadas en game-agents | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento ni de contexto que permitan una comparacion cuantitativa con alternativas. El unico comparable directo identificable es su modelo base Qwen/Qwen3.5-4B, del que hereda arquitectura y tamano, diferenciandose por el ajuste fino especializado en agentes de juego y computer-use.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Qwen3.5-4B, podria heredar sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; en tareas de agente visual puede traducirse en acciones incorrectas o interpretaciones erroneas del estado del juego.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se especifican, lo que impide garantizar su comportamiento multilingue o en conversaciones muy largas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede confirmarse su uso comercial; es imprescindible verificar los terminos antes de desplegarlo en produccion.
- Especializacion estrecha: el ajuste fino esta orientado a juegos y computer-use, por lo que su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Madurez: el modelo tiene pocas descargas (396) y likes (7), lo que sugiere una validacion comunitaria limitada.
- Caveat de produccion: al no documentarse cuantizaciones ni formatos de despliegue, la integracion en pipelines de inferencia optimizados requiere trabajo adicional de conversion y validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THUSI-Lab/GameDojo-4B
- Dataset y benchmark: https://huggingface.co/datasets/THUSI-Lab/GameDojo
- Paper (arXiv): https://arxiv.org/abs/2611.30771
- Paper en Hugging Face: https://huggingface.co/papers/2611.30771
- Pagina del proyecto: https://gamedojo-benchmark.github.io/
- Repositorio GitHub: https://github.com/THUSI-Lab/GameDojo
- Papers adicionales citados: https://arxiv.org/abs/2605.09965, https://arxiv.org/abs/2610.28698, https://arxiv.org/abs/2611.18397
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
