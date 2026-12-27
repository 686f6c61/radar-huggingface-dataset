# Xylolabs/Sico-GUI-0.8B-MLX-8bit

## Resumen

Sico-GUI-0.8B-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo multimodal Sico-GUI-0.8B de Microsoft Sico, un agente GUI para Android de 0,8B de parametros que observa la pantalla del telefono mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. El modelo original esta construido sobre Qwen3.5-0.8B y se ha afinado a lo largo de siete rondas de "co-evolucion datos-modelo", el marco de investigacion del proyecto Sico en el que las interacciones del modelo alimentan la siguiente ronda de datos de entrenamiento.

Esta variante concreta la publica Xylolabs para su uso en Apple Silicon con `mlx-lm` y `mlx-vlm`: pesa 1,00 GB en disco (repo de 1,0 GB), cuantiza con OBS los pesos del decoder mientras mantiene el codificador de vision en BF16, y conserva la licencia MIT del modelo base. La relevancia es practica: permite ejecutar un agente GUI multimodal con contexto de 262.144 tokens en portatiles y equipos de sobremesa con Apple Silicon, sin depender de GPUs dedicadas.

El proyecto se enmarca en la linea de investigacion "Agentic Evolution" de Microsoft Research, orientada a que un agente genere su propia experiencia de interaccion como datos de entrenamiento para seguir mejorando el modelo. La familia Sico-GUI se publica en cuatro tamanos: 0.8B, 2B, 4B y 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto -> texto); base Qwen3.5-0.8B; vision encoder en BF16 |
| Parametros totales | 0,8B (segun el modelo base y la model card; recuento no verificado en Hugging Face) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (MLX), cuantizado con OBS; existen variantes 3, 4 y 6 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, un solo archivo `model-00001-of-00001.safetensors`) |

Otros datos: `library_name: mlx`, `pipeline_tag: image-text-to-text`, tamano del repo 1,0 GB, base `microsoft/Sico-GUI-0.8B` (commit `38c4a817a311`), 271 descargas y 0 likes en Hugging Face en el momento de la consulta, actualizado el 22 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y emite un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. La arquitectura deriva de Qwen3.5-0.8B, con un codificador de vision que Xylolabs mantiene en BF16 tras la cuantizacion a 8 bits del resto de pesos.

El entrenamiento se realizo con 8 GPU NVIDIA H20 durante 1,5 dias en total repartidos en 7 rondas, entre septiembre y noviembre de 2026. Cada ronda de co-evolucion acopla dos procesos: un modelo mas fuerte explora mas trayectorias, que enriquecen el State Machine Graph (SMG) de cada aplicacion y generan nuevas tareas y datos de entrenamiento para la ronda siguiente. No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion de Xylolabs se midio en una NVIDIA H200 dequantizando los pesos MLX al modelo PyTorch y comparando frente a BF16 sobre WikiText-2, chat en texto plano sin plantilla y texto reservado (held-out). Para la version de 8 bits los resultados son: tamaño 1,00 GB, KL en WikiText-2 de 0,001632 con top-1 del 97,57 %; KL en chat de 0,001728; KL en held-out de 0,001879 con top-1 del 97,46 %. Las variantes de 6, 4 y 3 bits obtienen KL en WikiText-2 de 0,007760, 0,063494 y 0,179535, respectivamente, con top-1 del 94,52 %, 86,38 % y 78,05 %.

## Capacidades

- Generacion de texto multimodal: interpreta capturas de pantalla de Android junto con instrucciones en lenguaje natural.
- Agente GUI: emite acciones estructuradas (tap, type, scroll, navigate, answer) en formato JSON con etiquetado XML, pensadas para ejecutarse sobre el dispositivo.
- Razonamiento de varios pasos: produce un bloque de razonamiento y un resumen de paso antes de cada llamada a herramienta, lo que permite encadenar acciones con estado.
- Uso de herramienta (tool calling) integrado en el bucle del agente.
- Ventana de contexto de 262.144 tokens, suficiente para mantener el historial de capturas y resumenes de una tarea larga.
- Soporte multilingue: no disponible; no se documentan los idiomas cubiertos.
- Capacidades de vision: si (entrada image-text-to-text), con encoder en BF16.
- No se documentan capacidades de audio, thinking mode explicito ni generacion de imagenes.

## Casos de uso

- Automatizacion de tareas en Android: el modelo recibe la captura actual y puede emitir la secuencia tap/type/scroll para completar flujos como rellenar formularios o cambiar ajustes; el contexto de 262.144 tokens permite mantener el historial de pasos sin truncarlo.
- Agentes de prueba end-to-end sobre aplicaciones: usarse como controlador de un harness de pruebas que interactua con apps reales y valida que el flujo de UI funcione; su tamano de 0,8B reduce el coste por paso en bucles largos.
- Asistencia de accesibilidad: ejecutar acciones en nombre del usuario a partir de la pantalla visible y de resumenes de pasos previos, sirviendo de puente para personas que prefieren instrucciones verbales o textuales.
- Prototipado local en Apple Silicon: al distribuirse en MLX para `mlx-lm` y `mlx-vlm`, permite desarrollar y depurar agentes GUI en un Mac sin GPU dedicada, con 1,00 GB de disco.
- Generacion de datos sinteticos de interaccion: las trayectorias producidas por el agente pueden alimentar el State Machine Graph de las apps y convertirse en nuevos datos de entrenamiento, siguiendo el ciclo de co-evolucion del proyecto.
- Investigacion reproducible en co-evolucion datos-modelo: la familia publica los cuatro tamanos (0.8B, 2B, 4B, 9B) y el codigo del harness, lo que permite comparar el efecto de distintas rondas y tamanos sobre la misma tarea.
- Rastreo y extraccion de informacion de pantalla: la salida incluye un bloque de razonamiento y un resumen de paso, util para registrar por que el agente eligio cada accion en auditorias de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos publicados son las metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200:

| Quant | Tamano | WikiText-2 KL | top-1 | Plain-text chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,00 GB | 0,001632 | 97,57 % | 0,001728 | 0,001879 | 97,46 % |
| Xylolabs MLX 6-bit | 0,81 GB | 0,007760 | 94,52 % | 0,009385 | 0,009140 | 94,66 % |
| Xylolabs MLX 4-bit | 0,70 GB | 0,063494 | 86,38 % | 0,086914 | 0,066821 | 86,71 % |
| Xylolabs MLX 3-bit | 0,66 GB | 0,179535 | 78,05 % | 0,247400 | 0,187169 | 78,07 % |

La columna Ans7 aparece en la tabla original sin valor en ninguna fila. No hay datos de MMLU, HumanEval, GSM8K ni de exito de tareas GUI (tasa de finalizacion de tareas en Android).

## Requisitos de hardware

- VRAM/espacio de pesos: el repo ocupa 1,0 GB y el archivo de pesos es de 1,00 GB en 8 bits; el codificador de vision permanece en BF16. No se documentan picos de memoria durante la inferencia.
- Apple Silicon: es el objetivo declarado, al usar MLX con `mlx-lm` y `mlx-vlm`; se ejecuta en unificada y no requiere GPU dedicada.
- GPU NVIDIA: solo se menciona una H200 para medir la cuantizacion frente a BF16; el uso en NVIDIA implicaria dequantizar al modelo PyTorch y no es el formato nativo publicado.
- Cabe en GPU de consumo? No hay datos especificos para las GPUs de consumo con la formula habitual; por tamano de pesos (1,00 GB) es viable en tarjetas con pocos GB de VRAM siempre que se disponga de un backend compatible.
- Motores de despliegue：`mlx-lm` y `mlx-vlm` (libreria declarada); el modelo base de Microsoft usa Qwen3.5-0.8B, por lo que otras runners dependerian de soporte para ese formato. No hay datos de despliegue con vLLM, llama.cpp, Ollama o TGI para esta variante MLX.
- Latencia y throughput: no disponible. No se publican cifras en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/formato | Licencia | Entorno |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-0.8B-MLX-8bit | 0,8B | 262.144 | MLX 8 bits, safetensors, 1,00 GB | MIT | `mlx-lm` / `mlx-vlm` (Apple Silicon) |
| Xylolabs/Sico-GUI-0.8B-MLX-6bit | 0,8B | 262.144 | MLX 6 bits, 0,81 GB | MIT | Apple Silicon |
| Xylolabs/Sico-GUI-0.8B-MLX-4bit | 0,8B | 262.144 | MLX 4 bits, 0,70 GB | MIT | Apple Silicon |
| Xylolabs/Sico-GUI-0.8B-MLX-3bit | 0,8B | 262.144 | MLX 3 bits, 0,66 GB | MIT | Apple Silicon |
| microsoft/Sico-GUI-0.8B | 0,8B | 262.144 | original (BF16) | MIT | sin restricciones a MLX |
| microsoft/Sico-GUI-2B / 4B / 9B | 2B / 4B / 9B | no disponible | original | MIT | misma familia, mayores |

No se dispone de datos comparativos de rendimiento (tasa de exito en tareas GUI) frente a otros agentes GUI de la misma categoria, como modelos de 1B o inferiores de otros proveedores.

## Limitaciones y advertencias

- Sesgos: no hay informacion publicada sobre sesgos demograficos, linguisticos o de accion de la version 0.8B; al tratarse de un agente que ejecuta acciones sobre un dispositivo, cualquier sesgo en la seleccion de acciones tiene impacto directo.
- Alucinacion: no se documentan tasas de error ni de acciones fallidas. Al generar acciones JSON en XML, una accion incorrecta puede modificar estado del telefono; en produccion conviene validar el esquema y pedir confirmacion en acciones destructivas.
- Idioma: la lista de idiomas soportados figura como no disponible; la model card del modelo base no detalla cobertura multilingue.
- Licencia: MIT; la model card declara que los pesos son una conversion y cuantizacion de `microsoft/Sico-GUI-0.8B` y que la licencia es MIT. Conviene conservar la atribucion.
- Fiabilidad de pesos: hubo una correccion el 22 de diciembre de 2026 en los nombres de tensores de vision de `model-00001-of-00001.safetensors`; hay que descargar de nuevo si la copia local es anterior a esa fecha.
- Cuantizacion: la variante de 8 bits preserva el comportamiento BF16 (top-1 del 97,57 % en WikiText-2), pero las variantes de 3 y 4 bits degradan sustancialmente (78,05 % y 86,38 % de top-1); no se recomienda bajar de 6 bits sin evaluacion en la tarea GUI objetivo.
- Alcance limitado: es un agente GUI para Android segun la model card; no se documentan capacidades de escritorio, web ni otro sistema operativo.
- Datos faltantes en Hugging Face: idiomas, parametros activos y rendimiento de tareas no estan disponibles; el recuento de parametros no esta verificado por la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Base de Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-8bit/
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- Repositorio tensix-bfp-gptq (branding): https://github.com/XylolabsInc/tensix-bfp-gptq
- Articulo Microsoft Research "Agentic Evolution": https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Archivo de benchmarks de la cuantizacion: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit/blob/main/BENCHMARKS.md
