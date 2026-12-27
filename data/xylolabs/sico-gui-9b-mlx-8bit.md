# Xylolabs/Sico-GUI-9B-MLX-8bit

## Resumen

Sico-GUI-9B-MLX-8bit es la version cuantizada a 8 bits en formato MLX del modelo multimodal Sico-GUI-9B de Microsoft Research, un agente de interfaz grafica (GUI agent) especializado en Android. Lo desarrolla Xylolabs, que convierte los pesos originales (commit `39b3cf47132f`) mediante cuantizacion OBS manteniendo el codificador de vision en BF16, y los publica para su uso con las librerias `mlx-lm` y `mlx-vlm` en hardware Apple.

El modelo base, Sico-GUI-9B, es un modelo de lenguaje multimodal decoder-only de 9.000 millones de parametros, con 262.144 tokens de contexto, afinado a partir de Qwen3.5-9B durante siete rondas de "co-evolucion datos-modelo": el agente explora aplicaciones, genera trayectorias que alimentan un grafo de maquina de estados (SMG) por aplicacion, y esas trayectorias se convierten en datos de entrenamiento para la ronda siguiente. El resultado es un agente que observa pantallas de un telefono y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo.

Su relevancia practica reside en dos factores: la licencia MIT, permisiva para uso comercial, y la disponibilidad de pesos cuantizados listos para ejecutarse en Macs con Apple Silicon sin necesidad de GPUs CUDA, algo poco comun en modelos de agentes GUI de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal decoder-only LM (imagen + texto -> texto), base Qwen3.5-9B |
| Parametros totales | 9B (segun model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (MLX, cuantizacion OBS; codificador de vision en BF16). Existen variantes de 3, 4 y 6 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`, compatible con `mlx-lm` y `mlx-vlm`) |
| Tamano del repositorio | 10.4 GB |
| Entradas | Tarea del usuario (texto), captura de pantalla actual, resumenes de pasos previos |
| Salidas | Bloque de razonamiento y resumen del paso, seguido de un bloque tool-call con accion JSON etiquetada en XML |
| Fecha de publicacion | 5 de diciembre de 2026 (modelo base: 4 de diciembre de 2026) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal decoder-only (imagen + texto a texto) derivada de Qwen3.5-9B: un codificador de vision procesa las capturas de pantalla y un decoder de lenguaje genera el texto y la accion estructurada. El entrenamiento del modelo base se llevo a cabo entre octubre y noviembre de 2026 sobre 8 GPUs NVIDIA H20 durante 4,5 dias repartidos en 7 rondas de co-evolucion datos-modelo, un metodo en el que un modelo mas fuerte explora aplicaciones, produce trayectorias que enriquecen el State Machine Graph (SMG) de cada app y generan nuevas tareas y ejemplos de entrenamiento para la siguiente iteracion. No se dispone de datos sobre numero de tokens de entrenamiento, composicion exacta del dataset ni si se aplico RLHF o DPO.

La cuantizacion de Xylolabs aplica cuantizacion OBS (Optimized Bit Selection) sobre los pesos, manteniendo el codificador de vision en BF16. Segun su tabla de fidelidad respecto al original BF16, esta version de 8 bits presenta una KL de 0,0003 en WikiText-2, 0,0003 en Chat y 0,0002 en held-out, con una coincidencia top-1 media del 99,19%. El repositorio fue corregido el 22 de diciembre de 2026 al arreglar los nombres de tensores de vision en los shards 2 y 3 de 3.

## Capacidades

- Interpretacion de capturas de pantalla de Android para inferir el estado de la interfaz y el objetivo del usuario.
- Generacion de acciones estructuradas de GUI: tap, type, scroll, navigate y answer, en JSON etiquetado con XML.
- Razonamiento por pasos con resumen de estado entre acciones, visible en el bloque de razonamiento.
- Soporte de tool calling y de agentes multi-paso mediante el bucle de observacion -> accion -> resumen.
- Capacidad conversacional multi-turno dentro de una tarea, apoyada en el contexto largo de 262.144 tokens.
- Capacidad de multimodalidad imagen-texto (pipeline `image-text-to-text`).
- Capacidad de lectura de texto semiautomatica en interfaces (OCRs implicitos en VLMs), aunque no se documenta OCR dedicado.
- Capacidades multilingues: no disponible.
- No se documentan capacidades de audio, video ni vision de alta resolucion fuera de capturas de pantalla.

## Casos de uso

- Automatizacion de pruebas end-to-end de aplicaciones Android: el modelo puede recibir una captura, decidir una accion y ejecutarla contra un emulador o dispositivo real para validar un flujo concreto (por ejemplo, "abre ajustes y desactiva el Wi-Fi"), sustituyendo o complementando scripts de UiAutomator.
- Agente de asistencia en dispositivo para tareas repetitivas: interpretar una pantalla y encadenar acciones como rellenar formularios, cambiar ajustes o gestionar notificaciones sin intervencion del usuario, apoyandose en resumenes de pasos previos.
- Generacion de datos sinteticos de comportamiento para entrenar otro agente: las trayectorias generadas pueden alimentar un SMG por aplicacion y servir para construir un nuevo conjunto de instrucciones de entrenamiento (la propia propuesta de co-evolucion del proyecto Sico).
- Ejecucion local de agentes GUI en Mac: gracias a los pesos MLX en 8 bits, se puede correr un agente de interfaz grafica en un portatil con Apple Silicon sin GPU CUDA, algo adecuado para desarrollo y pruebas de prototipado.
- Extraccion estructurada de informacion a partir de interfaces: el modelo puede leer un listado, un detalle o un formulario y responder en JSON con el estado observable, por ejemplo para tareas de monitorizacion de precios o inventario.
- Bucle de validacion automatica de apps en CI/CD: al soportar tool calling, puede integrarse en un pipeline donde el resultado de cada accion se loguea y se compara con la pantalla esperada, detectando regresiones de UI.
- Investigacion en agentes GUI: el modelo base publica familia de cuatro tamanos (0.8B, 2B, 4B y 9B), lo que permite estudiar el efecto del tamano y de la cuantizacion (3, 4, 6 y 8 bits) en la fidelidad de las decisiones de navegacion.

## Benchmarks y rendimiento

Unicamente se publican metricas de fidelidad de la cuantizacion respecto al modelo BF16 original (no benchmarks de tareas como MMLU o HumanEval). La tabla comparativa entre las variantes del mismo autor es:

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Coincidencia top-1 media | Respuestas correctas en 7 preguntas |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,89 GB | 0,0848 | 0,0991 | 0,0812 | 87,45% | 6/7 |
| Xylolabs MLX 4-bit | 6,57 GB | 0,0282 | 0,0361 | 0,0276 | 92,51% | 6/7 |
| Xylolabs MLX 6-bit | 8,19 GB | 0,0043 | 0,0041 | 0,0035 | 97,10% | 6/7 |
| Xylolabs MLX 8-bit | 10,43 GB | 0,0003 | 0,0003 | 0,0002 | 99,19% | 6/7 |

Las siete preguntas incluyen una tarea de lectura del interruptor de Wi-Fi en una captura de Android; la version de 3 bits fallo en esa tarea y las otras tres acertaron. No se han publicado resultados de benchmarks especificos de tareas GUI (exito de tarea, accion exacta) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 10,4 GB en disco; se recomienda al menos 12-16 GB de memoria unificada en Apple Silicon para la variante de 8 bits con overhead de MLX.
- GPU recomendadas: la arquitectura MLX esta pensada para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se soporta en GPUs NVIDIA/AMD con este formato.
- Consumidores: cualquier Mac con Apple Silicon y 16 GB o mas de memoria unificada. En Macs de 8 GB se recomienda la variante de 3 o 4 bits (5,89 GB / 6,57 GB), no la de 8 bits.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (segun el autor), con ejecucion desde CLI con `mlx_lm.generate --model Xylolabs/Sico-GUI-9B-MLX-8bit --prompt "Hello"`. No hay soporte documentado de vLLM, TGI, llama.cpp u Ollama para este formato.
- Latencia y throughput: no disponible; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-9B-MLX-8bit | 9B | 262.144 | MIT | Hugging Face (MLX, 8 bits) | Cuantizacion de Sico-GUI-9B para Apple Silicon |
| microsoft/Sico-GUI-9B | 9B | 262.144 | MIT | Hugging Face (BF16) | Modelo base original de Microsoft Research |
| Xylolabs/Sico-GUI-9B-MLX-4bit | 9B | 262.144 | MIT | Hugging Face | Variante 4 bits (6,57 GB) de la misma serie |
| microsoft/Sico-GUI-4B | 4B | no disponible | MIT | Hugging Face | Hermano menor de la familia, menor huella de memoria |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | MIT | Hugging Face | Variante minima de la familia |

No se dispone de comparativas oficiales contra otros agentes GUI Android de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Domino restringido: es un agente GUI para Android; no esta documentado su uso en escritorio, web u otros sistemas operativos.
- Riesgo de alucinacion: como todo VLM, puede describir elementos de interfaz inexistentes o malinterpretar botones; la model card reporta explicitamente que la variante de 3 bits fallo al leer un interruptor de Wi-Fi, aunque la de 8 bits lo leyo correctamente.
- Idiomas: no se especifican; la entrada es texto y captura, pero no hay garantia de comportamiento multilingue fuera del ingles.
- Licencia: MIT, permisiva para uso comercial, siempre que se conserve el aviso de copyright y la atribucion al modelo base de Microsoft.
- Caveat de versionado: el 22 de diciembre de 2026 se corrigieron nombres de tensores de vision en los shards 2 y 3 de 3; descargas anteriores a esa fecha estan defectuosas y deben repetirse.
- Requiere hardware Apple Silicon: la cuantizacion MLX no es portable a CUDA ni a CPU x86 sin conversion adicional.
- No se han publicado mediciones de exito de tarea en benchmarks GUI publicos en la informacion disponible; unicamente la fidelidad frente al modelo BF16.
- El contexto de 262.144 tokens en el modelo base es teoricamente suficiente para tareas muy largas, pero el autor no documenta estabilidad de atencion en longitudes extremas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Familia Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness del modelo evolver: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research sobre agentic evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalle de puntuaciones por archivo: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit/blob/main/BENCHMARKS.md
