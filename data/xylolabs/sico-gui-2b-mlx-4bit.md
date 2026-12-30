# Xylolabs/Sico-GUI-2B-MLX-4bit

## Resumen

Sico-GUI-2B-MLX-4bit es una cuantizacion en 4 bits para MLX de microsoft/Sico-GUI-2B, un modelo multimodal de 2B parametros desarrollado por Microsoft Sico como agente GUI para Android. El modelo recibe una captura de pantalla del dispositivo y una instruccion en lenguaje natural, y emite razonamiento mas una llamada a herramienta con una accion JSON estructurada (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo en el telefono.

Esta variante, publicada por Xylolabs el 5 de diciembre de 2026, convierte los pesos originales a formato MLX con cuantizacion 4-bit mediante OBS, manteniendo el encoder de vision en BF16. El modelo base se obtiene por fine-tuning de Qwen3.5-2B a lo largo de siete rondas de co-evolucion datos-modelo, con una ventana de contexto de 262.144 tokens y licencia MIT, lo que facilita su uso comercial y su despliegue en Apple Silicon.

Su relevancia actual radica en que permite ejecutar un agente GUI multimodal directamente en equipos con Apple Silicon mediante mlx-lm y mlx-vlm, con un tamano de repositorio de 1,9 GB, sin necesidad de GPU dedicada y con una perdida de precision moderada frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), derivada de Qwen3.5-2B |
| Parametros totales | 2B (segun el modelo base; recuento de parametros del repo sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4-bit MLX (OBS); el encoder de vision permanece en BF16. Existen variantes del mismo autor en 3-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), archivo `model-00001-of-00001.safetensors` |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-2B es un LM multimodal decoder-only que procesa texto e imagen y genera texto, fine-tuneado desde Qwen/Qwen3.5-2B. Se entreno entre octubre y diciembre de 2026 con 8 GPU NVIDIA H20 durante 3,2 dias repartidos en siete rondas del bucle de co-evolucion datos-modelo del proyecto Sico, en el que las interacciones del modelo alimentan la siguiente ronda de datos y estos refinan el modelo. La entrada combina la tarea del usuario, la captura de pantalla actual y resumenes de pasos previos; la salida es un bloque de razonamiento y resumen de paso seguido de una llamada a herramienta con una accion JSON etiquetada en XML.

La version MLX-4bit fue cuantizada por Xylolabs con OBS a partir del commit `35e4b1941e5b` del modelo base, dejando el encoder de vision en BF16. Segun la model card del cuantizador, la evaluacion se realizo en NVIDIA H200 comparando frente a BF16 tras de-cuantizar los pesos MLX al modelo PyTorch, sobre WikiText-2, chat en texto plano sin plantilla y texto retenido.

## Capacidades

- Comprension de capturas de pantalla de Android y generacion de acciones GUI estructuradas en JSON.
- Razonamiento intermedio explicito (bloque de razonamiento y resumen de paso) antes de la accion.
- Llamada a herramientas y function calling mediante bloques con etiquetas XML.
- Ejecucion de tareas GUI de varios pasos: tap, type, scroll, navigate y answer, con resumenes de pasos previos como contexto.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Capacidad multimodal imagen-texto a texto en tarea de agente; no se documentan otras modalidades.
- Soporte en castellano y otros idiomas: no disponible.

## Casos de uso

- Automatizacion de pruebas E2E en Android: el modelo observa la captura y emite la siguiente accion tap/type/scroll, integrándose en un entorno de ejecucion que ejecuta la accion via ADB y realimenta la nueva captura.
- Asistentes de accesibilidad que ejecutan instrucciones habladas o escritas sobre la interfaz del telefono, con razonamiento visible para revision humana.
- Grabacion y reproducion de flujos de trabajo repetitivos (comprobacion de formularios, cambios de ajustes) como agente de escritorio movil.
- Rellenado de formularios y respuesta a dialogos en pantallas de terceros, usando la salida JSON estructurada para mapear campos.
- Evaluacion de telefonos o versiones de aplicaciones en dispositivos reales o emulados, generando trazas de acciones y pasos.
- Ejecucion local en Macs con Apple Silicon para desarrollo y prototipado de agentes GUI sin dependencia de la nube, usando mlx-lm y mlx-vlm.
- Investigacion en co-evolucion datos-modelo: registrar las interacciones del agente en el dispositivo para iterar el entrenamiento sobre datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para el modelo base. La model card del cuantizador publica metricas de fidelidad frente a BF16, no de rendimiento en tareas GUI. Estas son las cifras de la model card:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat texto plano KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 8-bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |

Medido en NVIDIA H200 de-cuantizando los pesos MLX al modelo PyTorch y comparando con BF16. No hay datos de MMLU, HumanEval, GSM8K ni benchmarks de tareas GUI.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repo ocupa 1,9 GB en disco; la inferencia en MLX necesita cargar esos pesos mas el encoder de vision en BF16 y la cache KV, por lo que conviene reservar en torno a 3-4 GB de memoria unificada (estimacion; no estan disponibles cifras oficiales).
- GPU objetivo: Apple Silicon (M1 o superior) por ser formato MLX. La model card no publica requisitos minimos de hardware.
- No cabe en GPU NVIDIA consumer de forma nativa con MLX; para esas GPU habria que usar el modelo base en safetensors/PyTorch.
- Opciones de despliegue: mlx-lm para generacion (`mlx_lm.generate --model Xylolabs/Sico-GUI-2B-MLX-4bit --prompt "Hello"`) y mlx-vlm para la parte visual; el repositorio Neywa-Labs/mlx-vlm esta enlazado en la model card. No se documenta vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-2B-MLX-4bit | 2B | 262.144 tokens | 4-bit MLX | MIT | Hugging Face |
| microsoft/Sico-GUI-2B | 2B | 262.144 tokens | BF16 (original) | MIT | Hugging Face |
| Xylolabs/Sico-GUI-2B-MLX-3bit | 2B | 262.144 tokens | 3-bit MLX | MIT | Hugging Face |
| Xylolabs/Sico-GUI-2B-MLX-8bit | 2B | 262.144 tokens | 8-bit MLX | MIT | Hugging Face |

Otras alternativas de agente GUI o modelos comparables (Sico-GUI-0.8B, Sico-GUI-4B, Sico-GUI-9B) existen en la familia, pero no hay datos de rendimiento en la informacion disponible para comparar por calidad.

## Limitaciones y advertencias

- El alcance del recuento de parametros del repositorio no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de ese dato.
- La model card del cuantizador avisa de un cambio el 22-12-2026: se corrigieron los nombres de tensores de vision en `model-00001-of-00001.safetensors`; los archivos descargados antes deben volver a descargarse.
- El modelo base esta disenado para Android; no hay informacion de uso en otras plataformas.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion en la informacion disponible.
- La cuantizacion 4-bit introduce divergencia respecto a BF16 (KL en WikiText-2 de 0,044413 y acuerdo top-1 del 88,77 %); para tareas sensibles a la precision puede ser preferible 6-bit u 8-bit.
- El formato MLX limita el despliegue fuera del ecosistema Apple Silicon; en GPU NVIDIA o CPU se necesita el modelo base.
- Aunque la licencia es MIT, la model card remite a `LICENSE` y a los avisos de microsoft/Sico-GUI-2B; conviene revisar ambos antes de uso comercial.
- No hay datos de latencia, throughput ni benchmarks de tareas GUI que permitan fijar expectativas de rendimiento en produccion.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness sico-gui: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
