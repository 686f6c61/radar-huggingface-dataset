# Xylolabs/Sico-GUI-0.8B-MLX-4bit

## Resumen

Sico-GUI-0.8B-MLX-4bit es una cuantizacion en 4 bits para el framework MLX del modelo microsoft/Sico-GUI-0.8B, publicada por Xylolabs. El modelo original es un agente multimodal para interfaces graficas de Android desarrollado por Microsoft Sico: observa la pantalla mediante capturas, razona sobre la tarea y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completarla de extremo a extremo. Deriva de Qwen3.5-0.8B tras siete rondas de entrenamiento con el metodo de coevolucion datos-modelo del proyecto Sico.

Esta variante reduce el peso a unos 0,70 GB manteniendo el codificador visual en BF16, lo que permite ejecutar el agente en equipos con Apple Silicon usando mlx-lm y mlx-vlm. Es relevante ahora porque publica medidas de degradacion frente al modelo BF16 original (divergencia KL y acuerdo top-1 sobre WikiText-2, chat en texto plano y datos retenidos), lo que facilita evaluar el compromiso entre tamano y fidelidad antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), familia qwen3_5 |
| Parametros totales | 0,8B (modelo base; alcance de parametros sin verificar) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (modelo base) |
| Tipos de cuantizacion | 4 bits (MLX); el codificador visual permanece en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 1 fichero; tamano del repo 0,7 GB |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-0.8B es un transformer multimodal de tipo decoder-only: recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y genera un bloque de razonamiento y resumen de paso seguido de un unico bloque de llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento se realizo entre septiembre y noviembre de 2026 sobre 8 x NVIDIA H20 durante 1,5 dias en total a lo largo de siete rondas de coevolucion datos-modelo, en las que las trayectorias generadas enriquecen el grafo de maquinas de estado (SMG) de cada aplicacion y alimentan la siguiente ronda de datos.

Esta version de Xylolabs cuantiza los pesos del modelo base con un procedimiento denominado OBS, manteniendo el encoder visual en BF16. La model card registra una correccion el 22 de diciembre de 2026 de los nombres de tensores de vision en el safetensors y recomienda volver a descargar copias anteriores a esa fecha.

## Capacidades

- Percepcion de capturas de pantalla de Android y comprension de la tarea en texto.
- Razonamiento en bloque explicito seguido de una accion estructurada en JSON (tap, type, scroll, navigate, answer).
- Ejecucion de tareas GUI end-to-end de varios pasos mediante llamada a herramienta.
- Resumenes de pasos previos para mantener el estado de la interaccion.
- Inferencia sobre Apple Silicon mediante mlx-lm y mlx-vlm.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: produce un bloque de razonamiento antes de la accion, segun la model card del modelo base.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el agente recorre pantallas y valida flujos emitiendo taps y entradas de texto, con 262.144 tokens de contexto para mantener el historial de pasos.
- Automatizacion personal en macOS en pruebas locales: con 0,70 GB y MLX puede ejecutarse en un Mac con Apple Silicon para prototipar agentes GUI sin GPU dedicada.
- Asistencia en tareas repetitivas del telefono: rellenar formularios, navegar menus o buscar ajustes a partir de una instruccion en lenguaje natural.
- Investigacion en agentes multimodales: el tamanio de 0,8B y la licencia MIT permiten iterar rapidamente y comparar variantes de cuantizacion 3, 4, 6 y 8 bits publicadas por el mismo autor.
- Evaluacion comparativa de cuantizacion: las metricas KL y top-1 publicadas permiten decidir entre la variante 4 bits (0,70 GB, top-1 86,38% en WikiText-2) y la 8 bits (1,00 GB, top-1 97,57%).
- Despliegue en entornos con memoria limitada: sustituir el modelo BF16 por esta version cuando el dispositivo no admite el peso completo, aceptando la degradacion medida (KL 0,063494 en WikiText-2 frente a BF16).

## Benchmarks y rendimiento

Medido en NVIDIA H200 desquantizando los pesos MLX al modelo PyTorch y comparando con BF16. No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat texto plano KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4 bits (este modelo) | 0,70 GB | 0,063494 | 86,38% | 0,086914 | 0,066821 | 86,71% |
| Xylolabs MLX 3 bits | 0,66 GB | 0,179535 | 78,05% | 0,247400 | 0,187169 | 78,07% |
| Xylolabs MLX 6 bits | 0,81 GB | 0,007760 | 94,52% | 0,009385 | 0,009140 | 94,66% |
| Xylolabs MLX 8 bits | 1,00 GB | 0,001632 | 97,57% | 0,001728 | 0,001879 | 97,46% |

## Requisitos de hardware

- VRAM: el repo ocupa 0,7 GB en 4 bits, con el encoder visual en BF16; no se ha publicado la memoria de pico en inferencia.
- GPU recomendadas: el modelo no publica recomendaciones; la evaluacion de fidelidad se hizo en NVIDIA H200 tras dequantizar, pero el despliegue nativo es via MLX.
- Consumer GPU: al ser MLX, el destino previsto son equipos con Apple Silicon; no se indica compatibilidad con GPUs NVIDIA consumer.
- Despliegue: mlx-lm y mlx-vlm (por ejemplo, `mlx_lm.generate --model Xylolabs/Sico-GUI-0.8B-MLX-4bit --prompt "Hello"`); no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-MLX-4bit | 0,8B (4 bits, 0,70 GB) | 262.144 tokens | KL 0,063494 y top-1 86,38% en WikiText-2 frente al BF16 | MIT | Hugging Face, MLX |
| Xylolabs/Sico-GUI-0.8B-MLX-8bit | 0,8B (8 bits, 1,00 GB) | 262.144 tokens | KL 0,001632 y top-1 97,57% en WikiText-2 | MIT | Hugging Face, MLX |
| microsoft/Sico-GUI-0.8B | 0,8B (BF16) | 262.144 tokens | Referencia BF16 | MIT | Hugging Face |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | Modelo base del que deriva Sico-GUI | No disponible | Hugging Face |

## Limitaciones y advertencias

- Enfocado a pantallas de Android; no se documenta su comportamiento en otras plataformas GUI.
- Riesgo de alucinacion en la interpretacion de capturas y en la seleccion de acciones: el agente actua sobre la interfaz del usuario y los errores pueden tener efectos reales.
- La cuantizacion a 4 bits introduce una degradacion medible (top-1 86,38% frente a BF16; la variante 8 bits alcanza 97,57%).
- Idiomas soportados no disponibles; no se garantiza rendimiento fuera de los datos de entrenamiento.
- Fichero corregido el 22 de diciembre de 2026: las copias descargadas antes tienen nombres de tensores de vision incorrectos.
- El recuento de parametros del repo no esta verificado; no debe usarse para derivar VRAM.
- Licencia MIT: uso comercial permitido, con atribucion y aviso de licencia segun los terminos del fichero LICENSE.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Variante 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-4bit/
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Sico: https://github.com/microsoft/Sico
- Paper: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Codigo del harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
