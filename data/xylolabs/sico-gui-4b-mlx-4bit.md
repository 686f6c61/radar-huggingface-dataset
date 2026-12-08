# Xylolabs/Sico-GUI-4B-MLX-4bit

## Resumen

Sico-GUI-4B-MLX-4bit es una cuantizacion en 4 bits del modelo multimodal microsoft/Sico-GUI-4B, publicada por Xylolabs para su uso con la libreria MLX de Apple. El modelo original es un agente de interfaz grafica (GUI) para Android desarrollado por Microsoft Research dentro del proyecto Sico, que explora el concepto de coevolucion datos-modelo: las interacciones del modelo generan nuevos datos de entrenamiento que a su vez refinan el modelo en rondas sucesivas. Sico-GUI-4B se obtiene mediante fine-tuning de Qwen3.5-4B a lo largo de siete rondas de este bucle.

La tarea central del modelo es observar la pantalla de un telefono Android mediante capturas y emitir acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Acepta como entrada la tarea del usuario en texto, la captura actual y resumenes de pasos previos, y produce un bloque de razonamiento seguido de una llamada a herramienta con una accion en JSON etiquetada en XML.

Esta version concreta, cuantizada a 4 bits en formato MLX, reduce el peso a unos 3,25 GB, lo que permite ejecutar el modelo en hardware Apple Silicon con memoria unificada modesta. Es relevante para desarrolladores que quieran prototipar agentes GUI en local sin depender de GPUs dedicadas, a costa de una perdida de fidelidad respecto al modelo BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), basado en Qwen3.5-4B |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (modelo base) |
| Tipos de cuantizacion | 4 bits (MLX), con encoder de vision en BF16; existen variantes 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repo de 3,3 GB; pesos 4-bit de 3,25 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que procesa imagenes y texto para generar texto. La parte de vision se mantiene en BF16 en esta cuantizacion, mientras que el resto de pesos se comprimen a 4 bits mediante una tecnica de cuantizacion post-entrenamiento descrita por Xylolabs como "2-pass full-H OBS & Gauss-Seidel refit", que optimiza la reconstruccion capa por capa para minimizar la divergencia respecto al modelo de referencia.

El entrenamiento original de Microsoft se realizo entre octubre y noviembre de 2026 sobre 8 GPUs NVIDIA H20 durante 3,4 dias en total, repartidos en siete rondas de coevolucion datos-modelo. En cada ronda, un modelo mas fuerte explora el entorno, produce trayectorias que enriquecen el grafo de maquinas de estados (SMG) de cada aplicacion, y de ahi se generan tareas de correccion y cobertura junto con datos sinteticos de capacidad para la siguiente ronda de fine-tuning. No se especifica en la informacion disponible si se empleo RLHF o DPO.

## Capacidades

- Razonamiento y planificacion multimodal: interpreta capturas de pantalla de Android y genera un bloque de razonamiento antes de actuar.
- Emision de acciones GUI estructuradas: tap, type, scroll, navigate y answer en formato JSON etiquetado en XML.
- Soporte de tool calling: cada paso produce una llamada a herramienta con la accion a ejecutar.
- Razonamiento multi-paso: mantiene resumenes de pasos anteriores para tareas de varios turnos.
- Comprension de texto e imagen conjunta (pipeline image-text-to-text).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recorrer flujos de la app emitiendo taps y scrolls sobre capturas, util para generar pruebas end-to-end sin guiones manuales.
- Agente de asistencia en el telefono: dado un objetivo en lenguaje natural, ejecuta la secuencia de acciones para completarlo, apoyandose en el contexto largo de 262.144 tokens para mantener el historial de pasos.
- Prototipado local en Mac: gracias a la cuantizacion 4-bit MLX y sus 3,25 GB, se puede experimentar con agentes GUI en Apple Silicon sin GPU dedicada.
- Extraccion de informacion de pantallas: el modelo puede leer y responder preguntas sobre el contenido visible en una captura mediante la accion "answer".
- Generacion de datos de entrenamiento para agentes GUI: al ejecutar tareas y registrar trayectorias, se pueden recolectar ejemplos para afinar modelos propios, en linea con el enfoque de coevolucion del proyecto Sico.
- Evaluacion comparativa de agentes: sirve como referencia cuantizada para medir el impacto de la compresion frente al modelo BF16 en tareas de AndroidWorld.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia (medidas por Xylolabs):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| Xylolabs MLX 3-bit | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |
| Xylolabs MLX 6-bit | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 0,004465 | 96,33 % |
| Xylolabs MLX 8-bit | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (AndroidWorld u otros) para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 3,3 GB para los pesos 4-bit mas overhead de activaciones; se recomienda al menos 8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores) mediante MLX; no es compatible con CUDA de forma nativa en este formato.
- GPU dedicadas: no aplica a esta variante MLX; para NVIDIA se requeriria el modelo original en safetensors BF16 o una cuantizacion GGUF/AWQ.
- Despliegue: runtime MLX (mlx-lm / mlx-vlm); no se mencionan vLLM, llama.cpp ni Ollama para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-4B-MLX-4bit (este) | 4,54 B | 262.144 | MLX 4-bit | MIT | Hugging Face |
| microsoft/Sico-GUI-4B | 4 B | 262.144 | safetensors BF16 | MIT | Hugging Face |
| Xylolabs/Sico-GUI-4B-MLX-8bit | 4,54 B | 262.144 | MLX 8-bit | MIT | Hugging Face |
| microsoft/Sico-GUI-9B | 9 B | no disponible | safetensors | MIT | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una divergencia medible respecto al BF16 (KL de 0,04 en WikiText-2 y top-1 del 90,58 %), por lo que puede degradar tareas GUI sensibles.
- El modelo esta especializado en Android; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en la interpretacion de capturas y en la seleccion de acciones, especialmente con pantallas poco comunes.
- No se especifican sesgos conocidos ni composicion del dataset de entrenamiento en la informacion disponible.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B del que deriva.
- Requiere un runtime MLX que soporte la arquitectura Qwen3.5; versiones antiguas pueden no cargar los pesos.
- Solo 65 descargas y 0 likes en el momento de la consulta: ecosistema y validacion comunitaria muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
