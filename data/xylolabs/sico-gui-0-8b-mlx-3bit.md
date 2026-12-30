# Xylolabs/Sico-GUI-0.8B-MLX-3bit

## Resumen

Sico-GUI-0.8B-MLX-3bit es una cuantizacion en 3 bits del modelo multimodal microsoft/Sico-GUI-0.8B, desarrollada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX (mlx-lm y mlx-vlm). El modelo original lo publica Microsoft Research dentro del proyecto Sico, una investigacion sobre coevolucion datos-modelo aplicada a agentes de interfaz grafica para Android. Sico-GUI-0.8B observa la pantalla del telefono mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) en formato JSON etiquetado en XML, con un bloque previo de razonamiento y resumen del paso.

La relevancia de esta variante concreta reside en la compresion: pasa de los pesos originales a 0.66 GB en formato de 3 bits, manteniendo el codificador de vision en BF16, de modo que puede ejecutarse en portatiles con Apple Silicon sin GPU dedicada. El modelo base parte de Qwen3.5-0.8B, tiene 0.8B parametros, una ventana de contexto de 262.144 tokens y licencia MIT, lo que permite uso comercial. Esta ficha se centra en el artefacto cuantizado de Xylolabs; los datos de arquitectura y entrenamiento proceden de la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto -> texto), base Qwen3.5-0.8B |
| Parametros totales | 0.8B (recuento sin verificar; no se infiere tamano de pesos a partir de el) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (pesos MLX cuantizados con OBS; codificador de vision en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, fichero unico model-00001-of-00001.safetensors) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-0.8B es un LM decoder-only multimodal derivado de Qwen/Qwen3.5-0.8B, ajustado para la interaccion con interfaces graficas de Android. Su entrada son tres elementos: la tarea del usuario en texto, la captura de pantalla actual y los resumenes de pasos anteriores. La salida es un bloque de razonamiento y resumen del paso seguido de un unico bloque de llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento del modelo original se realizo entre septiembre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 1,5 dias repartidos en 7 rondas de coevolucion datos-modelo, el enfoque central del proyecto Sico (paper Sico-GUI).

La variante de Xylolabs es una conversion y cuantizacion: pesos pasados a 3 bits mediante OBS (quantizacion basada en observacion cada vez que el modelo observa los datos y ajusta sus pesos para reducir el error) dentro del ecosistema MLX, con el codificador de vision mantenido en BF16. El repositorio ocupa 0.7 GB y el fichero cuantizado 0.66 GB. El 22 de diciembre de 2026 se corrigio un problema en los nombres de tensor del codificador de vision, por lo que las descargas anteriores a esa fecha deben repetirse. La model card no detalla mas sobre el dataset de entrenamiento (numero de tokens o composicion).

## Capacidades

- Comprension de capturas de pantalla: el modelo procesa imagenes (screenshots) junto con texto, con pipeline image-text-to-text.
- Razonamiento previo a la accion: emite un bloque de pensamiento y resumen del paso antes de la accion, delimitado con etiquetas think.
- Llamada a herramientas estructurada: genera una unica llamada con accion JSON en XML.
- Acciones de control compatibles declaradas: tap, type, scroll, navigate y answer.
- Agentes multiturno: opera en bucle recibiendo resumenes de los pasos anteriores y la pantalla actual.
- Contexto largo de 262.144 tokens para tareas con muchas capturas y pasos.
- Capacidades multilingues: no disponible de forma explicita; el modelo base procede de Qwen3.5-0.8B.

## Casos de uso

- Automatizacion de tareas en Android: el agente recibe una instruccion en lenguaje natural junto con la captura del telefono y emite acciones tap/type/scroll hasta completarla, ideal para pruebas funcionales de aplicaciones moviles.
- RPA movil en entornos de QA: integrado en una granja de dispositivos Android, el modelo reproduce flujos de registro, compra o navegacion y verifica el estado de cada pantalla.
- Asistentes de accesibilidad: un agente que ejecuta en nombre del usuario tareas repetitivas de la interfaz (rellenar formularios, responder mensajes) leyendo la pantalla, con un bloque de razonamiento auditable antes de cada accion.
- Prototipado rapido de agentes en portatiles Apple Silicon: al ocupar 0.66 GB en 3 bits y ejecutarse con mlx-lm/mlx-vlm, permite iterar sobre prompts y politicas de control sin GPU dedicada.
- Seleccion de acciones en pipelines de evaluacion offline: el formato JSON en XML con un unico tool call simplifica el parseo y la comparacion automatica de trayectorias.
- Extraccion de informacion de pantallas: la salida answer permite devolver respuestas textuales sobre el contenido visible de una captura en un flujo de clasificacion o resumen.

## Benchmarks y rendimiento

La model card de la variante cuantizada publica metricas de divergencia KL y acuerdo top-1 frente a BF16, medidas en NVIDIA H200 desquantizando los pesos MLX al modelo PyTorch, sobre WikiText-2, chat en texto plano (sin plantilla de chat) y texto reservado (held-out). Son metricas de fidelidad al cuantizar, no benchmarks de tareas GUI.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat plano KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 3bit | 0.66 GB | 0.179535 | 78.05% | 0.247400 | 0.187169 | 78.07% |
| Xylolabs MLX 4-bit | 0.70 GB | 0.063494 | 86.38% | 0.086914 | 0.066821 | 86.71% |
| Xylolabs MLX 6-bit | 0.81 GB | 0.007760 | 94.52% | 0.009385 | 0.009140 | 94.66% |
| Xylolabs MLX 8-bit | 1.00 GB | 0.001632 | 97.57% | 0.001728 | 0.001879 | 97.46% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, tasas de exito GUI) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 0.7 GB y los pesos 3 bits 0.66 GB; el codificador de vision en BF16 anade memoria, pero el total es muy reducido.
- GPU recomendadas: cualquier Mac con chip Apple Silicon (requisito de MLX); no se documentan recomendaciones concretas de modelos de chip.
- GPU consumer: los pesos MLX estan pensados para Apple Silicon, no para GPU NVIDIA o AMD. No consta soporte oficial en CUDA.
- Opciones de despliegue: mlx-lm y mlx-vlm. El ejemplo de la model card instala `mlx-lm` y ejecuta `mlx_lm.generate --model Xylolabs/Sico-GUI-0.8B-MLX-3bit --prompt "Hello"`; para la tarea multimodal (image-text-to-text) debe usarse mlx-vlm segun la propia model card.
- Latencia y throughput: no disponibles. Como referencia, el equipo de Microsoft entrenó el modelo base con 8 NVIDIA H20 durante 1,5 dias, dato de entrenamiento y no de inferencia.

## Comparativa con modelos similares

| Variante | Tamano | top-1 WikiText-2 | Licencia | Formato |
|---|---:|---:|---|---|
| Xylolabs MLX 3bit | 0.66 GB | 78.05% | MIT | MLX safetensors |
| Xylolabs MLX 4bit | 0.70 GB | 86.38% | MIT | MLX safetensors |
| Xylolabs MLX 6bit | 0.81 GB | 94.52% | MIT | MLX safetensors |
| Xylolabs MLX 8bit | 1.00 GB | 97.57% | MIT | MLX safetensors |
| microsoft/Sico-GUI-0.8B (BF16) | no disponible | referencia | MIT | safetensors |

Otras alternativas de la misma categoria (agentes GUI para Android, como Sico-GUI-2B, Sico-GUI-4B y Sico-GUI-9B) existen en la familia Sico, pero la informacion disponible no incluye datos comparativos de rendimiento con ellas.

## Limitaciones y advertencias

- La cuantizacion a 3 bits reduce notablemente la fidelidad: 78.05% de acuerdo top-1 frente al 97.57% de la variante de 8 bits; si el presupuesto de memoria lo permite, conviene valorar 4 o 6 bits.
- El alcance del recuento de parametros no esta verificado por la fuente; no debe usarse para inferir tamano de pesos ni VRAM.
- La model card del modelo base no detalla composicion del dataset ni sesgos; el riesgo de alucinacion en tareas GUI (pasos equivocados o pantallas mal interpretadas) no esta cuantificado.
- Los idiomas soportados no estan documentados de forma explicita.
- Se corrigio un error en los nombres de tensor de vision el 22 de diciembre de 2026: las versiones anteriores del fichero pueden fallar al cargar la parte visual y deben volver a descargarse.
- Los pesos estan en formato MLX y requieren Apple Silicon con mlx-lm/mlx-vlm; no son directamente usables en vLLM, llama.cpp, Ollama o TGI.
- Licencia MIT: permite uso comercial y modificacion, sin restricciones de atribucion adicionales mas alla de conservar el aviso de copyright.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Repositorio mlx-vlm de Neywa Labs: https://github.com/Neywa-Labs/mlx-vlm
- Guia Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-3bit/
- Documento de benchmarks: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit/blob/main/BENCHMARKS.md
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Proyecto Sico (GitHub): https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
