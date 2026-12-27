# Xylolabs/Sico-GUI-0.8B-MLX-3bit

## Resumen

Sico-GUI-0.8B-MLX-3bit es una cuantizacion en 3 bits para el ecosistema MLX de Apple del modelo multimodal Sico-GUI-0.8B, desarrollado por Microsoft Sico y convertido por Xylolabs. El modelo original es un agente GUI multimodal especializado en Android: recibe como entrada una captura de pantalla y la descripcion textual de la tarea del usuario, y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma.

La arquitectura es un transformer decoder-only multimodal con 0,8 mil millones de parametros y una ventana de contexto de 262.144 tokens, derivado de Qwen3.5-0.8B y afinado durante siete rondas de co-evolucion datos-modelo en el marco del proyecto Sico de Microsoft. Esta variante cuantizada ocupa 0,66 GB en disco y mantiene el codificador de vision en BF16, lo que permite ejecutar un agente GUI completo en memoria unificada de equipos Apple con `mlx-lm` y `mlx-vlm`.

Su relevancia actual radica en que demuestra que un modelo de menos de mil millones de parametros, cuantizado agresivamente, puede sostener tareas de automatizacion de interfaz en local. La ficha se centra en la variante 3 bits de Xylolabs; cualquier dato ausente en la informacion proporcionada se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (image + text -> text), base Qwen3.5 |
| Parametros totales | 0,8B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3-bit (pesos MLX cuantizados con OBS; codificador de vision en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), un unico shard `model-00001-of-00001.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal decoder-only de 0,8B parametros fine-tuneado desde Qwen/Qwen3.5-0.8B. El agente observa el telefono mediante capturas de pantalla, recibe la tarea del usuario en texto y resumenes de pasos previos, y produce un bloque de razonamiento y resumen de paso seguido de una llamada a herramienta con una accion JSON etiquetada en XML. El contexto alcanza 262.144 tokens, lo que permite mantener historiales largos de interaccion con la interfaz.

El entrenamiento original de Microsoft Sico se ejecuto en 8 x NVIDIA H20 durante 1,5 dias repartidos en siete rondas entre septiembre y noviembre de 2026, aplicando un esquema de co-evolucion datos-modelo: cada ronda genera trayectorias con un modelo explorador mas potente que enriquecen el State Machine Graph (SMG) de cada aplicacion y alimentan la siguiente iteracion. La cuantizacion de Xylolabs emplea OBS (Optimal Brain Scale) sobre los pesos MLX y mantiene el tower de vision sin cuantizar en BF16; la version del 22 de diciembre de 2026 corrigio los nombres de tensores de vision en el safetensors.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre capturas de pantalla de Android.
- Emision de acciones GUI estructuradas: tap, type, scroll, navigate y answer, con bloque de razonamiento previo.
- Planificacion multi-paso mediante resumenes de pasos anteriores en el historial de contexto.
- Llamada a herramientas con salida JSON etiquetada en XML, apta para integrarse en un harness de agentes.
- Razonamiento de tipo thinking (etiquetas think) y resumen de cada paso ejecutado.
- Procesamiento de imagenes (capturas de pantalla) junto a texto en el mismo prompt.
- Ventana de contexto de 262.144 tokens para tareas largas con muchas capturas.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el agente recibe capturas tras cada render y ejecuta una secuencia de taps y teclado validada por el bloque de razonamiento, sirviendo como oraculo de regresion funcional en servidores de integracion continua.
- Asistentes de accesibilidad para movilidad reducida: el modelo convierte una peticion verbal en acciones concretas sobre la interfaz con contexto de hasta 262.144 tokens, suficiente para recordar pasos previos de la sesion.
- RPA movil de bajo coste: integrado en un harness sobre `mlx-vlm`, sustituye scripts basados en coordenadas por decisiones basadas en la captura, adaptandose a cambios de layout.
- Generacion de datos de entrenamiento para tareas GUI: las trayectorias emitidas (accion + resumen) alimentan un SMG por aplicacion, como en el esquema de co-evolucion original.
- Agentes autonomos en dispositivos Apple locales: al pesar 0,66 GB, puede ejecutarse en un Mac como controlador de granjas de emuladores Android sin depender de API externas.
- Atencion guiada de tareas deatar en el telefono: el modelo responde "answer" con el dato extraido de la pantalla tras navegar por menus de la aplicacion.
- Prototipado academico de agentes GUI: su licencia MIT y su tamano reducido permiten experimentar con planificacion multi-paso en un portatil con memoria unificada.

## Benchmarks y rendimiento

Los datos publicados en la model card miden divergencia KL y acuerdo top-1 frente a BF16 tras des-cuantizar los pesos MLX al modelo PyTorch, evaluados en NVIDIA H200 sobre WikiText-2, chat en texto plano (sin plantilla de chat) y texto retenido.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat texto plano KL | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (este modelo) | 0,66 GB | 0,179535 | 78,05 % | 0,247400 | 0,187169 | 78,07 % |
| Xylolabs MLX 4-bit | 0,70 GB | 0,063494 | 86,38 % | 0,086914 | 0,066821 | 86,71 % |
| Xylolabs MLX 6-bit | 0,81 GB | 0,007760 | 94,52 % | 0,009385 | 0,009140 | 94,66 % |
| Xylolabs MLX 8-bit | 1,00 GB | 0,001632 | 97,57 % | 0,001728 | 0,001879 | 97,46 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K o metricas de exito de tareas GUI) en la informacion disponible.

## Requisitos de hardware

- Tamano en disco de 0,66 GB en safetensors MLX; la inferencia cabe en memoria unificada de los equipos Apple Silicon mas modestos (8 GB de RAM unificada es suficiente, aunque no se ha publicado el minimo verificado).
- Requiere macOS con chips Apple Silicon (M1 o posterior) para ejecutar la libreria MLX; no esta pensado para GPUs NVIDIA directamente, salvo re-cuantizacion o evaluacion en PyTorch.
- Despliegue mediante `mlx-lm` y `mlx-vlm`; no hay artefactos GGUF ni soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Al mantener el codificador de vision en BF16, la memoria en inferencia supera el tamano de los pesos cuantizados; no hay cifras publicadas al respecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento comparado |
|---|---:|---:|---|---|---|
| Sico-GUI-0.8B-MLX-3bit | 0,8B | 262.144 | MIT | MLX, 0,66 GB | top-1 78,05 % frente a BF16 en WikiText-2 |
| Xylolabs Sico-GUI-0.8B-MLX-4bit | 0,8B | 262.144 | MIT | MLX, 0,70 GB | top-1 86,38 % (mismo modelo base) |
| microsoft/Sico-GUI-0.8B (BF16) | 0,8B | 262.144 | MIT | Safetensors PyTorch | referencia BF16 |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | no disponible | Safetensors | base del modelo, sin habilidades GUI |

Comparado con la variante 4-bit del mismo autor, la 3-bit sacrifica entre 8 y 9 puntos de acuerdo top-1 a cambio de 40 MB menos; frente al modelo base BF16, las cifras de la tabla representan la perdida introducida por la cuantizacion. No hay modelos de agente GUI Android de 0,8B con datos publicados en la informacion disponible para comparar de forma independiente.

## Limitaciones y advertencias

- Cualquier dato ausente en la model card (idiomas soportados, metrica de exito en tareas GUI, tasas de alucinacion) no esta documentado y debe validarse empiricamente.
- La cuantizacion 3-bit introduce una divergencia KL significativa frente a BF16 (0,179 en WikiText-2, 0,247 en chat texto plano) y reduce el acuerdo top-1 a ~78 %, lo que puede provocar acciones incorrectas en tareas GUI sensibles.
- Dirigido a interfaces Android; no se ha declarado soporte para iOS, escritorio o web.
- Depende del ecosistema MLX y de Apple Silicon; en otros entornos hay que recurrir al modelo base en PyTorch.
- Riesgo de alucinacion en el razonamiento y en los resumenes intermedios, que se propagan a la accion siguiente dentro de un bucle agente.
- Licencia MIT heredada del modelo base; verificar siempre los terminos del modelo Qwen3.5 subyacente si se elige una licencia distinta.
- Existe un aviso de version: los archivos anteriores al 22 de diciembre de 2026 tenian nombres de tensores de vision incorrectos y deben descargarse de nuevo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Variantes Xylolabs: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit y https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit y https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-3bit/
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Proyecto Sico: https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion en Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
