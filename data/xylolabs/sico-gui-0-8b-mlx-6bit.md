# Xylolabs/Sico-GUI-0.8B-MLX-6bit

## Resumen

Sico-GUI-0.8B-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo multimodal Sico-GUI-0.8B de Microsoft Research, un agente GUI para Android que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. El modelo original se obtiene por fine-tuning de Qwen3.5-0.8B a lo largo de siete rondas de coevolucion datos-modelo, y esta version la publica Xylolabs para su uso con `mlx-lm` y `mlx-vlm` en Apple Silicon.

La relevancia de esta variante es practica: mantiene el encoder de vision en BF16 y cuantiza los pesos de lenguaje a 6 bits mediante OBS, con un tamano de repo de 0.8 GB y una divergencia KL media muy cercana a BF16 (top-1 del 94,52 % en WikiText-2), lo que permite ejecutar un agente GUI multimodal en portatiles Mac sin depender de una GPU NVIDIA. La ventana de contexto declarada por el modelo base es de 262 144 tokens y la licencia es MIT.

El modelo base fue desarrollado por Microsoft Sico y publicado el 4 de diciembre de 2026, con entrenamiento realizado en 8 x NVIDIA H20 durante 1,5 dias repartidos en 7 rondas. Esta ficha describe la cuantizacion MLX 6-bit, pero los datos de arquitectura, contexto y licencia proceden del modelo base citado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto -> texto), fine-tuned desde Qwen3.5-0.8B |
| Parametros totales | 0,8B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | 6 bits (MLX, OBS); encoder de vision en BF16. Existen variantes 3-bit, 4-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo MLX, un unico archivo `model-00001-of-00001.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un LM multimodal de solo decodificador que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y genera un bloque de razonamiento con resumen de paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Esta variante cuantizada conserva esa topologia: los pesos de lenguaje se cuantizan a 6 bits con OBS y el encoder de vision permanece en BF16 para no degradar la comprension de imagen.

El entrenamiento del modelo base se realizo entre septiembre y noviembre de 2026 sobre 8 x NVIDIA H20 durante 1,5 dias en total, distribuidos en siete rondas de coevolucion datos-modelo: las interacciones del agente alimentan la siguiente ronda de datos y el modelo actualizado se refina con ellos. La cuantizacion se evalua descuantizando los pesos MLX al modelo PyTorch y midiendo la divergencia KL y el acuerdo top-1 frente a BF16 en NVIDIA H200, sobre WikiText-2, chat en texto plano sin plantilla y texto reservado.

## Capacidades

- Generacion de texto y razonamiento multimodal con imagen de entrada (pipeline `image-text-to-text`).
- Interpretacion de capturas de pantalla de Android como observacion del entorno.
- Emision de acciones GUI estructuradas: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso mediante resumenes de pasos previos en el contexto.
- Soporte de llamada a herramienta con salida JSON etiquetada en XML.
- Ejecucion como agente de extremo a extremo para completar tareas en interfaces moviles.
- Conversacion multi-turno segun los tags de la model card.
- Ventana de contexto de 262 144 tokens del modelo base.

## Casos de uso

- Automatizacion de pruebas de apps Android: el agente recibe la captura de pantalla y emite taps y scrolls para recorrer flujos de usuario, util como generador de trazas o como oraculo de comportamiento en pipelines de QA.
- Asistentes de accesibilidad en dispositivo: el modelo traduce instrucciones en lenguaje natural a acciones concretas sobre la pantalla, aprovechando el contexto largo para tareas con muchos pasos.
- Agentes GUI autoalojados en Apple Silicon: al ser una cuantizacion MLX de 0,81 GB, puede ejecutarse localmente con `mlx-lm` o `mlx-vlm` en un Mac, sin enviar capturas de pantalla a un servicio externo.
- Extraccion estructurada de informacion de pantallas: la salida JSON etiquetada en XML permite parsear respuestas del tipo "answer" y consumirlas en un pipeline de automatizacion.
- Investigacion en coevolucion datos-modelo: el modelo sirve como punto de partida para reproducir el bucle de siete rondas descrito en el paper de Sico-GUI.
- Prototipado rapido de agentes moviles en entornos de desarrollo: la variante 6-bit ofrece un compromiso razonable entre fidelidad (top-1 del 94,52 % en WikiText-2) y tamano para iterar sin acceso a GPUs dedicadas.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de KL y top-1 para 3, 4, 6 y 8 bits, lo que permite elegir el punto de operacion segun el presupuesto de memoria.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion frente a BF16, medidos en NVIDIA H200 descuantizando a PyTorch:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat texto plano KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6-bit | 0,81 GB | 0,007760 | 94,52 % | 0,009385 | 0,009140 | 94,66 % |
| Xylolabs MLX 3-bit | 0,66 GB | 0,179535 | 78,05 % | 0,247400 | 0,187169 | 78,07 % |
| Xylolabs MLX 4-bit | 0,70 GB | 0,063494 | 86,38 % | 0,086914 | 0,066821 | 86,71 % |
| Xylolabs MLX 8-bit | 1,00 GB | 0,001632 | 97,57 % | 0,001728 | 0,001879 | 97,46 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni metricas de exito en tareas GUI) en la informacion disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon mediante MLX (`mlx-lm` para texto y `mlx-vlm` para imagen-texto); el repo ocupa 0,8 GB, por lo que el peso en memoria es bajo incluso sumando el encoder de vision en BF16 y la cache KV.
- Cabe en cualquier Mac con chip de la serie M; no requiere GPU NVIDIA para ejecucion.
- Las metricas de fidelidad se midieron en NVIDIA H200 descuantizando a PyTorch, pero el modelo no esta pensado para ejecutarse en CUDA en este formato.
- Despliegue: `pip install -U mlx-lm` y `mlx_lm.generate --model Xylolabs/Sico-GUI-0.8B-MLX-6bit --prompt "Hello"`; para entradas de imagen, `mlx-vlm`.
- Latencia y throughput estimados: no disponible.
- Opciones alternativas de cuantizacion del mismo autor: 3-bit (0,66 GB), 4-bit (0,70 GB) y 8-bit (1,00 GB), utiles si el presupuesto de memoria o la fidelidad son restrictivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-MLX-6bit | 0,8B | 262 144 tokens | MIT | MLX safetensors, 6 bits | Cuantizacion objeto de esta ficha |
| Xylolabs/Sico-GUI-0.8B-MLX-8bit | 0,8B | 262 144 tokens | MIT | MLX safetensors, 8 bits | Mejor fidelidad (top-1 97,57 %), 1,00 GB |
| microsoft/Sico-GUI-0.8B | 0,8B | 262 144 tokens | MIT | safetensors BF16 | Modelo base original de Microsoft |
| microsoft/Sico-GUI-2B / 4B / 9B | 2B / 4B / 9B | no disponible | MIT | safetensors | Misma familia, mayor capacidad |

No se dispone de datos de rendimiento en tareas GUI para comparar con otros agentes GUI moviles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en GUI de Android; fuera de ese dominio su utilidad es limitada y no se garantiza comportamiento general.
- La cuantizacion a 6 bits introduce una divergencia medible frente a BF16 (KL de 0,007760 en WikiText-2, top-1 del 94,52 %), que puede acumularse en tareas de muchos pasos.
- Los idiomas soportados no estan declarados en la model card; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion en acciones GUI: una accion JSON mal formada o un tap sobre un elemento inexistente puede dejar el flujo bloqueado; conviene validar el esquema de salida y anadir reintentos.
- La model card indica un cambio el 2026-12-22 que corrige los nombres de tensores de vision en el safetensors; si se descargo una copia anterior, hay que volver a descargarla.
- La licencia MIT permite uso comercial, pero los pesos derivan de Qwen3.5-0.8B y de Sico-GUI; conviene revisar las condiciones de los modelos base antes de redistribuir.
- No hay resultados publicados de benchmarks de tareas ni de latencia, por lo que las estimaciones de produccion deben medirse en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Familia Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Variantes del autor: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit, https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit, https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
