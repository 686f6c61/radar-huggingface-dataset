# Xylolabs/Sico-GUI-0.8B-MLX-8bit

## Resumen

Sico-GUI-0.8B-MLX-8bit es la version cuantizada a 8 bits en formato MLX de Sico-GUI-0.8B, un modelo multimodal de Microsoft Research disenado como agente de interfaz grafica (GUI agent) para Android. Observa la pantalla del dispositivo mediante capturas de imagen y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. El modelo original esta fine-tuneado a partir de Qwen3.5-0.8B sobre siete rondas de co-evolucion datos-modelo, un enfoque iterativo en el que las trayectorias del agente alimentan un State Machine Graph (SMG) que genera nuevas tareas y datos de entrenamiento para la siguiente ronda.

Esta variante, publicada por Xylolabs el 4 de diciembre de 2026, cuantiza los pesos a 8 bits con OBS dejando el codificador de vision en BF16, y esta pensada para ejecutarse con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon. Con 0,8B de parametros y una ventana de contexto de 262.144 tokens, es relevante porque permite desplegar un agente GUI multimodal completo en un portatil o dispositivo de consumo, con un tamano de repositorio de 1,0 GB y una divergencia KL frente a BF16 de 0,001632 en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (imagen + texto -> texto), derivado de Qwen3.5-0.8B |
| Parametros totales | 0,8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (OBS); el codificador de vision permanece en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal decoder-only que acepta como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y genera un bloque de razonamiento seguido de un bloque de tool call con una accion JSON etiquetada en XML. Sico-GUI-0.8B se obtuvo por fine-tuning de Qwen3.5-0.8B a lo largo de siete rondas de co-evolucion datos-modelo, entrenadas entre septiembre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 1,5 dias en total. En cada ronda un modelo mas potente explora trayectorias adicionales que enriquecen el State Machine Graph de cada aplicacion, generando tareas de cobertura y correccion para la ronda siguiente.

La cuantizacion de Xylolabs aplica cuantizacion 8-bit con OBS sobre los pesos del transformer mientras mantiene el codificador de vision en BF16, lo que preserva la fidelidad de la representacion visual. Las mediciones de precision se realizaron en NVIDIA H200 des-cuantizando los pesos MLX al modelo PyTorch y comparandolos con BF16 sobre WikiText-2, chat en texto plano sin plantilla y texto reservado (held-out).

## Capacidades

- Comprension de capturas de pantalla de Android para interpretar el estado de la interfaz.
- Generacion de acciones estructuradas como tap, type, scroll, navigate y answer en formato JSON etiquetado en XML.
- Razonamiento multi-paso con bloque de razonamiento explicito antes de cada accion (etiquetas think en el formato del modelo base).
- Tool calling y function calling orientado a la ejecucion de acciones sobre el dispositivo.
- Operacion como agente GUI autonomo con resumenes de pasos previos como memoria de corto plazo.
- Ventana de contexto de 262.144 tokens, suficiente para historiales largos de interaccion y pantallas con muchos elementos.
- Capacidad multimodal imagen-texto a texto mediante el pipeline `image-text-to-text`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el agente puede recorrer flujos de usuario reales sobre emuladores o dispositivos fisicos, generando taps y entradas de texto a partir de capturas de pantalla, lo que reduce la escritura de scripts de UI testing manuales.
- Asistente de accesibilidad en movil: con 0,8B de parametros y cuantizacion 8-bit cabe en el dispositivo y puede interpretar la pantalla para guiar a usuarios con dificultades visuales o motoras mediante acciones concretas.
- RPA (automatizacion robotica de procesos) en telefono: tareas repetitivas como rellenar formularios, navegar menus de configuracion o extraer datos de aplicaciones se pueden delegar al modelo, que emite una accion por paso con resumen del estado anterior.
- Agente de atencion al cliente en aplicaciones moviles: puede resolver tareas dentro de la app del usuario (cambiar ajustes, consultar pedidos) interpretando la interfaz, con la ventaja de no requerir integracion via API.
- Generacion de datos sinteticos de interaccion: las trayectorias producidas por el modelo sirven para entrenar o evaluar otros agentes GUI, dado que el proyecto Sico esta disenado para co-evolucion datos-modelo.
- Ejecucion local en Mac con MLX: al estar cuantizado para `mlx-lm` y `mlx-vlm`, permite prototipar agentes GUI en Apple Silicon sin GPU dedicada, con un repositorio de 1,0 GB.
- Investigacion en destilacion de agentes: comparar el comportamiento de la version 0,8B con las variantes 2B, 4B y 9B de la misma familia para estudiar escalado en tareas GUI.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 des-cuantizando los pesos MLX al modelo PyTorch.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Plain-text chat KL | Held-out KL | Top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs 8-bit | 1,00 GB | 0,001632 | 97,57% | 0,001728 | 0,001879 | 97,46% | - |
| Xylolabs MLX 6-bit | 0,81 GB | 0,007760 | 94,52% | 0,009385 | 0,009140 | 94,66% | - |
| Xylolabs MLX 4-bit | 0,70 GB | 0,063494 | 86,38% | 0,086914 | 0,066821 | 86,71% | - |
| Xylolabs MLX 3-bit | 0,66 GB | 0,179535 | 78,05% | 0,247400 | 0,187169 | 78,07% | - |

La evaluacion del modelo base en AndroidWorld (tasa de exito de tareas) aparece referenciada en la model card, pero los valores no estan incluidos en la informacion proporcionada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, AndroidWorld) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,0 GB en 8 bits; en memoria unificada de Apple Silicon se recomienda reservar al menos 2 GB para pesos, cache KV y overhead del runtime.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1, M2, M3 y M4); la medicion de fidelidad se hizo en NVIDIA H200 tras des-cuantizar, pero no es el entorno de ejecucion previsto.
- Cabe en GPU de consumo: si, en cualquier Mac con chip de la serie M y memoria unificada de 8 GB o superior; en GPUs NVIDIA no es ejecutable directamente en formato MLX sin conversion.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (libreria declarada `mlx`); para otros entornos habria que convertir los pesos a safetensors estandar o GGUF, algo no documentado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-MLX-8bit | 0,8B | 262.144 | 8-bit MLX | MIT | Hugging Face, 250 descargas |
| Xylolabs/Sico-GUI-0.8B-MLX-6bit | 0,8B | 262.144 | 6-bit MLX | MIT | Hugging Face |
| Xylolabs/Sico-GUI-0.8B-MLX-4bit | 0,8B | 262.144 | 4-bit MLX | MIT | Hugging Face |
| microsoft/Sico-GUI-0.8B | 0,8B | 262.144 | BF16 | MIT | Hugging Face |
| microsoft/Sico-GUI-2B / 4B / 9B | 2B / 4B / 9B | no disponible | BF16 | MIT | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con modelos GUI de otros desarrolladores (por ejemplo, familias tipo UI-TARS o Qwen-VL ajustadas a agentes). La comparativa se limita a variantes de cuantizacion y tamanos de la misma familia Sico-GUI.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar orientado exclusivamente a Android, el comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: como todo modelo de 0,8B, puede emitir acciones o coordenadas de tap incorrectas sobre la pantalla; en produccion conviene validar cada accion antes de ejecutarla en un dispositivo real.
- Limitaciones de contexto o idioma: la ventana es amplia (262.144 tokens), pero los idiomas soportados no estan documentados y el entrenamiento GUI se centra en aplicaciones Android.
- Restricciones de licencia: MIT, permite uso comercial y modificacion; se recomienda conservar el aviso de licencia y el credito a Xylolabs y Microsoft.
- El formato MLX solo es ejecutable en Apple Silicon; en otros entornos requiere conversion y no hay guia publicada en la informacion disponible.
- La cuantizacion a 8 bits introduce una divergencia pequena pero no nula (KL 0,001632 en WikiText-2); para tareas criticas se recomienda valorar la version 6-bit o el modelo base BF16.
- El repositorio tiene solo 250 descargas y 0 likes, por lo que la comunidad y el soporte son limitados.
- El campo de parametros no ha sido verificado por Hugging Face; el dato de 0,8B procede de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Modelo base (arquitectura): https://huggingface.co/Qwen/Qwen3.5-0.8B
- Familia Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Microsoft Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Blog Microsoft Research (Agentic Evolution): https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Guia de ejecucion Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- AndroidWorld: https://github.com/googl (enlace truncado en la model card)
