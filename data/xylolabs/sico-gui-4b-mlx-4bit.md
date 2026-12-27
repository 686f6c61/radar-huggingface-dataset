# Xylolabs/Sico-GUI-4B-MLX-4bit

## Resumen

Sico-GUI-4B-MLX-4bit es la version cuantizada a 4 bits en formato MLX de Sico-GUI-4B, un modelo multimodal desarrollado por Microsoft Sico para actuar como agente de interfaz grafica en Android. El modelo original parte de Qwen3.5-4B y ha sido afinado durante siete rondas de un proceso de co-evolucion datos-modelo descrito en el paper de Sico-GUI. Recibe como entrada una tarea en texto, una captura de pantalla y resumenes de pasos previos, y emite un bloque de razonamiento seguido de una llamada a herramienta con una accion JSON etiquetada en XML (tap, type, scroll, navigate, answer).

Esta variante concreta la publica Xylolabs para su uso con `mlx-lm` y `mlx-vlm`, con pesos cuantizados a 4 bits mediante OBS mientras el codificador de vision permanece en BF16. El repositorio ocupa 3,3 GB y la cuantizacion se evalua contra el modelo BF16 con metricas de divergencia KL y acuerdo top-1 en WikiText-2, chat en texto plano y texto reservado.

Su relevancia practica radica en que permite ejecutar localmente en hardware Apple Silicon un agente GUI multimodal de 4.000 millones de parametros con una ventana de contexto de 262.144 tokens, manteniendo un acuerdo top-1 del 90,58% en WikiText-2 y del 91,25% en texto reservado respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), base Qwen3.5-4B |
| Parametros totales | 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4-bit (MLX, cuantizacion OBS; codificador de vision en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repo de 3,3 GB |

## Arquitectura y entrenamiento

El modelo base es un LM multimodal decoder-only que combina un codificador de vision con un LLM derivado de Qwen3.5-4B. La entrada consta de la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos anteriores; la salida es un bloque de razonamiento y resumen de paso seguido de una unica llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento original se realizo entre octubre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 3,4 dias en total repartidos en siete rondas, dentro del esquema de co-evolucion datos-modelo de Sico, donde las trayectorias generadas por un modelo mas fuerte alimentan el grafo de maquina de estados (SMG) de cada aplicacion y generan nuevas tareas y datos para la siguiente ronda. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si se empleo RLHF o DPO.

La cuantizacion a 4 bits la realiza Xylolabs sobre el checkpoint `4761338ce00b` de microsoft/Sico-GUI-4B mediante OBS, manteniendo el codificador de vision en BF16. La evaluacion de fidelidad se hizo en una NVIDIA H200 des-cuantizando los pesos MLX al modelo PyTorch y comparando frente a BF16. Existe un cambio registrado el 22 de diciembre de 2026 que corrige los nombres de los tensores de vision en `model-00001-of-00001.safetensors`, por lo que las descargas anteriores deben repetirse.

## Capacidades

- Control de interfaz grafica en Android mediante capturas de pantalla: acciones estructuradas de tap, type, scroll, navigate y answer.
- Razonamiento multimodal imagen + texto con salida en bloque de razonamiento y resumen de paso.
- Llamada a herramienta (tool calling) con accion JSON etiquetada en XML como formato de salida.
- Ejecucion de tareas de multiples pasos con memoria de pasos previos mediante resumenes.
- Contexto largo de 262.144 tokens, apto para historiales extensos de interaccion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision y salida estructurada especificas del dominio GUI; no se documentan otras modalidades.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el agente recibe la captura de pantalla y emite acciones concretas (tap, type, scroll), lo que permite generar flujos de prueba end-to-end sin scripts manuales y con trazabilidad en forma de resumen de pasos.
- Asistentes de accesibilidad en movil: el modelo puede interpretar la pantalla actual y ejecutar tareas solicitadas por el usuario en lenguaje natural, emitiendo acciones estructuradas verificables.
- Automatizacion de tareas repetitivas en dispositivos: por ejemplo, rellenar formularios o navegar entre pantallas, con el contexto de 262.144 tokens para mantener el estado de tareas largas.
- Orquestacion de agentes con tool calling: el formato de salida con llamada a herramienta y JSON etiquetado en XML se integra en un bucle de agente que ejecuta la accion, recibe la nueva captura y continua.
- Prototipado local en Apple Silicon: al ser MLX 4-bit con 3,3 GB de repo, permite experimentar con un agente GUI multimodal en un Mac sin depender de servidores remotos.
- Investigacion en agente GUI y evaluacion de politicas: sirve como politica base para generar trayectorias y comparar frente a modelos mayores, dentro de un pipeline de co-evolucion datos-modelo.
- Extraccion de informacion de pantallas: la salida de respuesta ("answer") permite responder preguntas sobre el contenido de la interfaz capturada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card publica unicamente metricas de fidelidad de cuantizacion frente a BF16, medidas en NVIDIA H200:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat texto plano KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4bit | 3,25 GB | 0,040179 | 90,58% | 0,050589 | 0,036278 | 91,25% |
| Xylolabs MLX 3-bit | 2,93 GB | 0,114312 | 84,54% | 0,137352 | 0,104636 | 85,06% |
| Xylolabs MLX 6-bit | 4,08 GB | 0,004768 | 96,45% | 0,005332 | 0,004465 | 96,33% |
| Xylolabs MLX 8-bit | 5,14 GB | 0,001266 | 98,14% | 0,001242 | 0,001087 | 98,24% |

## Requisitos de hardware

- Inferencia en Apple Silicon mediante `mlx-lm` y `mlx-vlm`: el repo de 4-bit ocupa 3,3 GB, con pesos de 3,25 GB segun la tabla de la model card; el codificador de vision permanece en BF16.
- Al ser formato MLX, el despliegue recomendado es en chips Apple (M-series) con memoria unificada suficiente para pesos, vision y KV cache; no se proporcionan requisitos minimos exactos de VRAM o memoria unificada.
- No se documenta compatibilidad con GPU NVIDIA para ejecucion directa en MLX; la H200 solo se usa para evaluar la fidelidad des-cuantizando a PyTorch.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm`. La model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sico-GUI-4B-MLX-4bit (este) | 4B | 262.144 | MLX safetensors 4-bit | MIT | Variante 4-bit de Xylolabs, 3,3 GB de repo |
| Xylolabs Sico-GUI-4B-MLX-3bit | 4B | 262.144 | MLX safetensors 3-bit | MIT | 2,93 GB, top-1 84,54% en WikiText-2 |
| Xylolabs Sico-GUI-4B-MLX-6bit | 4B | 262.144 | MLX safetensors 6-bit | MIT | 4,08 GB, top-1 96,45% en WikiText-2 |
| microsoft/Sico-GUI-4B | 4B | 262.144 | no disponible | MIT | Modelo original BF16, base de todas las cuantizaciones |
| Sico-GUI-2B / Sico-GUI-9B | 2B / 9B | no disponible | no disponible | MIT (segun la familia) | Alternativas de menor y mayor tamano de la misma familia |

## Limitaciones y advertencias

- El modelo esta especializado en GUI Android; fuera de ese dominio su utilidad no esta documentada.
- Riesgo de alucinacion en la identificacion de elementos de pantalla y en la generacion de acciones incorrectas: no hay datos publicados sobre tasas de exito en tareas GUI.
- No se documentan los idiomas soportados, por lo que el comportamiento multilingue es desconocido.
- La cuantizacion 4-bit introduce divergencia respecto a BF16 (KL 0,040179 y acuerdo top-1 del 90,58% en WikiText-2); para aplicaciones sensibles a fidelidad puede ser preferible la variante 6-bit u 8-bit.
- Requiere hardware Apple Silicon por el formato MLX; no es directamente desplegable en flujos basados en CUDA.
- Existe un cambio de 22 de diciembre de 2026 que corrige nombres de tensores de vision: las copias anteriores a esa fecha deben re-descargarse.
- La licencia indicada es MIT, pero conviene revisar las condiciones del modelo base microsoft/Sico-GUI-4B y de Qwen3.5-4B para uso comercial en produccion.
- El recuento de parametros no esta verificado por el recuento de pesos; no se deben inferir requisitos de memoria a partir del tamano del repo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Modelo base del afinado: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Benchmarks: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit/blob/main/BENCHMARKS.md
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-4bit/
- Neywa-Labs/mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repo de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research sobre Agentic Evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
