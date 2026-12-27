# Xylolabs/Sico-GUI-4B-MLX-8bit

## Resumen

Sico-GUI-4B-MLX-8bit es una cuantizacion en 8 bits para el framework MLX de Apple del modelo microsoft/Sico-GUI-4B, publicado por Xylolabs. El modelo original es un agente GUI multimodal para Android desarrollado por Microsoft dentro del proyecto Sico, un esfuerzo de investigacion sobre "Data-Model Co-Evolution" en el que las interacciones del modelo alimentan rondas sucesivas de datos de entrenamiento. El modelo observa la pantalla del telefono mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo.

La relevancia de esta variante concreta es practica: permite ejecutar el agente en hardware Apple Silicon con el runtime nativo MLX (librerias `mlx-lm` y `mlx-vlm`), manteniendo el codificador de vision en BF16 y cuantizando a 8 bits con OBS. El modelo base se fine-tuneo desde Qwen3.5-4B a lo largo de siete rondas de co-evolucion datos-modelo, con una ventana de contexto de 262.144 tokens, licencia MIT y una familia de modelos hermanos de 0,8B, 2B y 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), base Qwen3.5-4B |
| Parametros totales | 4B (segun model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits MLX con OBS; variantes adicionales de 3, 4 y 6 bits disponibles en el mismo autor |
| Idiomas soportados | solo ingles implicito (no disponible explicitamente) |
| Licencia | MIT |
| Formato de pesos | safetensors MLX (dos shards de pesos; tamano de repo 5,2 GB) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-4B es un language model decoder-only multimodal que procesa imagenes (capturas de pantalla) y texto. Fine-tuneado desde Qwen3.5-4B, se entreno entre octubre y noviembre de 2026 en 8 x NVIDIA H20 durante 3,4 dias acumulados a lo largo de siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas fuerte explora el espacio de tareas, enriquece el State Machine Graph (SMG) de cada aplicacion y genera nuevas tareas y trayectorias para la siguiente ronda. El modelo produce un bloque de razonamiento y resumen de paso, seguido de un bloque de tool call con una accion JSON etiquetada en XML.

Esta version concreta es una cuantizacion post-entrenamiento realizada por Xylolabs con el algoritmo OBS: los pesos se cuantizan a 8 bits mientras que el codificador de vision permanece en BF16. La libreria de inferencia es MLX (Apple) y el modelo es compatible con `mlx-lm` y `mlx-vlm`.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre capturas de pantalla de Android.
- Ejecucion de acciones GUI estructuradas: tap, type, scroll, navigate y answer.
- Tool calling con bloque de accion JSON etiquetado en XML.
- Razonamiento multi-paso con resumen de pasos previos como contexto.
- Agente de extremo a extremo para tareas de telefonia movil.
- Contexto muy largo (262.144 tokens) apto para historiales largos de interaccion.
- No dispone de capacidades de audio ni de herramientas fuera del dominio GUI segun la informacion disponible.

## Casos de uso

- Automatizacion de pruebas de UI en Android: el modelo interpreta capturas y emite acciones estructuradas para recorrer pantallas y validar flujos de aplicacion.
- RPA movil sobre Mac: al estar empaquetado en MLX, se puede ejecutar en un Mac Studio o MacBook para orquestar tareas sobre dispositivos Android conectados.
- Asistentes domesticos que realizan tareas en el telefono en nombre del usuario, como configurar ajustes o completar formularios.
- Agentes de exploracion de apps: recorrer pantallas para mapear flujos y construir grafos de estado utiles para entrenamiento posterior (coherente con el proyecto Sico).
- Evaluacion y depuracion de agentes GUI en local: comparar cuantizaciones (3, 4, 6 y 8 bits) del mismo modelo para medir tradeoffs de calidad frente a tamano.
- Asistentes para usuarios con movilidad reducida que necesitan ejecutar tareas complejas en el telefono mediante instrucciones en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni benchmarks especificos de GUI). La model card si publica datos de fidelidad de cuantizacion frente a BF16, medidos en H200 des-cuantizando los pesos MLX al modelo PyTorch:

| Version | Tamano | WikiText-2 KL | top-1 | Chat texto plano KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8bit | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |
| Xylolabs MLX 6bit | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 0,004465 | 96,33 % |
| Xylolabs MLX 4bit | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| Xylolabs MLX 3bit | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |

## Requisitos de hardware

- La cuantizacion 8 bits ocupa 5,14 GB en disco y pesos; el repositorio completo son 5,2 GB.
- Para inferencia en Apple Silicon se recomienda un equipo con memoria unificada de 16 GB o mas (Mac M1/M2/M3/M4); 8 GB es ajustado.
- No se han publicado requisitos de VRAM para GPUs NVIDIA, pero al ser pesos MLX la ejecucion es nativa en Apple Silicon; el codificador de vision permanece en BF16.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (indicadas por el autor), y el runtime `modelzoo.xylolabs.com`. vLLM, llama.cpp o Ollama no estan soportados por ser formato MLX.
- Latencia y throughput: no disponibles.
- Advertencia sobre el recuento de parametros: el repositorio indica que el recuento es sin verificar; no infieras tamano de pesos ni VRAM a partir de el (aunque aqui si se publica el tamano exacto de los archivos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-4B-MLX-8bit | 4B | 262.144 | 8-bit MLX | MIT | HF (296 descargas) |
| Xylolabs/Sico-GUI-4B-MLX-6bit | 4B | 262.144 | 6-bit MLX | MIT | HF |
| Xylolabs/Sico-GUI-4B-MLX-4bit | 4B | 262.144 | 4-bit MLX | MIT | HF |
| Xylolabs/Sico-GUI-4B-MLX-3bit | 4B | 262.144 | 3-bit MLX | MIT | HF |
| microsoft/Sico-GUI-4B (BF16) | 4B | 262.144 | BF16 | MIT | HF |
| microsoft/Sico-GUI-0.8B / 2B / 9B | 0,8B / 2B / 9B | no disponible | BF16 | MIT | HF |

No se conocen benchmarks comparativos con otros modelos GUI para incluir en la tabla.

## Limitaciones y advertencias

- El modelo esta especializado en agentes GUI para Android; su uso fuera de ese dominio puede degradar la calidad.
- Los benchmarks de rendimiento de tareas GUI no estan publicados; no hay evidencia publicada de su tasa de exito frente a competidores.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas largas y con muchos pasos.
- La cuantizacion 8-bit tiene ligerisima perdida de fidelidad (KL 0,0013, top-1 98,1 %), aunque es la mas fiel de la familia.
- El modelo no reporta idiomas soportados; el prompt y las instrucciones deben ir probablemente en ingles.
- Requiere runtime MLX, por lo que no es portable a GPUs NVIDIA sin reconversion.
- Existe un changelog de 2026-12-22 que corrige nombres de tensores de vision en ambos shards; si se descargo antes, hay que volver a bajar los pesos.
- Los datos de cuantizacion estan medidos des-cuantizando al modelo PyTorch en H200, no en ejecucion nativa MLX sobre Apple Silicon.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-8bit/
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Sico: https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI en HF: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Variantes MLX: 3-bit https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit ; 4-bit https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit ; 6-bit https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
