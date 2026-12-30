# Xylolabs/Sico-GUI-0.8B-MLX-4bit

## Resumen

Sico-GUI-0.8B-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo multimodal Sico-GUI-0.8B de Microsoft Research, un agente GUI especializado en Android que observa la pantalla mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Este repositorio concreto, publicado por Xylolabs, convierte los pesos originales para su uso con `mlx-lm` y `mlx-vlm` en Apple Silicon, con el codificador visual mantenido en BF16.

El modelo base se construye sobre Qwen3.5-0.8B y se afina durante siete rondas de "Data-Model Co-Evolution", un bucle cerrado en el que las interacciones del agente generan los datos de la siguiente ronda de entrenamiento. La cuantizacion se ha realizado con OBS y produce un repositorio de 0,7 GB, lo que permite ejecutar un agente de interfaz grafica multimodal en portatiles con chip Apple de gama alta.

Es relevante ahora porque demuestra que un modelo de menos de mil millones de parametros, con 262.144 tokens de contexto, puede operar como agente GUI local con licencia MIT, sin depender de APIs externas de vision ni de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto -> texto), base Qwen3.5-0.8B |
| Parametros totales | 0.8B (familia Sico-GUI-0.8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits (MLX, realizada con OBS); el codificador visual permanece en BF16. La misma autoria publica variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), un unico shard `model-00001-of-00001.safetensors` |

## Arquitectura y entrenamiento

Sico-GUI-0.8B es un modelo decoder-only multimodal derivado de Qwen3.5-0.8B que admite como entrada la tarea del usuario en texto, la captura de pantalla actual y los resumenes de los pasos previos. La salida combina un bloque de razonamiento y resumen de paso seguido de un bloque de tool-call con una accion en JSON etiquetada en XML. El modelo base se entreno entre septiembre y noviembre de 2026 en 8 GPUs NVIDIA H20 durante 1,5 dias repartidos en siete rondas de co-evolucion datos-modelo, y se publico el 4 de diciembre de 2026.

La cuantizacion a 4 bits la ha realizado Xylolabs con OBS y se ha validado deshaciendo la cuantizacion de los pesos MLX y evaluando el modelo resultante en PyTorch sobre NVIDIA H200 frente a la referencia BF16. La model card del modelo base no detalla composicion del dataset ni si hubo RLHF o DPO; esa informacion es "no disponible".

## Capacidades

- Agente GUI para Android: interpreta capturas de pantalla y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas end-to-end.
- Razonamiento de multiples pasos: genera un bloque de razonamiento y un resumen de cada paso antes de la accion.
- Tool calling / function calling en formato JSON con etiquetado XML.
- Acepta contexto conversacional con resumenes de pasos previos, lo que favorece tareas largas de interfaz.
- Ventana de contexto de 262.144 tokens, adecuada para historial extenso de interacciones.
- Entrada image-text-to-text (pipeline `image-text-to-text`).
- No se han documentado capacidades de vision general, audio, codigo o matematicas fuera del ambito GUI, y la model card no especifica soporte multilingue.

## Casos de uso

- Automatizacion de pruebas de apps Android: el modelo ejecuta secuencias de acciones sobre emuladores a partir de una tarea en lenguaje natural, valido para generar flujos de regresion reproducibles en CI.
- Asistentes de accesibilidad en dispositivos Android: interpreta la pantalla y sugiere o ejecuta acciones (tap, type, navigate) para usuarios con dificultades motoras o visuales, ejecutandose en local en Apple Silicon.
- Prototipado rapido de agentes GUI en estaciones de trabajo Mac: gracias al repositorio de 0,7 GB y a `mlx-lm`/`mlx-vlm`, se puede iterar sobre politicas de interaccion sin GPU NVIDIA.
- Automatizacion de tareas repetitivas de navegador o movil en entornos aislados: rellenado de formularios, extraccion de datos de pantallas y navegacion guiada con la accion `answer` como salida estructurada.
- Investigacion en co-evolucion datos-modelo: el modelo base se publica junto al harness de Microsoft Sico, util para reproducir el bucle de entrenamiento y evaluar nuevas politicas sobre el modelo de 0,8B antes de escalar a 2B, 4B o 9B.
- Comparativa de precision entre cuantizaciones: el repositorio incluye metricas KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que permite elegir el equilibrio tamano/precision en despliegues reales.
- Agentes conversacionales con historial largo: los 262.144 tokens de contexto permiten mantener el resumen de decenas de pasos anteriores sin truncar, util en flujos de compra o configuracion con muchas pantallas.

## Benchmarks y rendimiento

La model card del repositorio cuantizado publica metricas de fidelidad frente al modelo BF16, medidas deshaciendo la cuantizacion sobre NVIDIA H200 en WikiText-2, chat en texto plano (sin plantilla de chat) y texto retenido:

| Version | Tamano | WikiText-2 KL | Top-1 | Chat texto plano KL | Retenido KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4bit | 0.70 GB | 0.063494 | 86.38% | 0.086914 | 0.066821 | 86.71% |
| Xylolabs MLX 3-bit | 0.66 GB | 0.179535 | 78.05% | 0.247400 | 0.187169 | 78.07% |
| Xylolabs MLX 6-bit | 0.81 GB | 0.007760 | 94.52% | 0.009385 | 0.009140 | 94.66% |
| Xylolabs MLX 8-bit | 1.00 GB | 0.001632 | 97.57% | 0.001728 | 0.001879 | 97.46% |

No se han publicado resultados de benchmarks de tareas (tipo MMLU, HumanEval, GSM8K o metricas de exito en tareas GUI) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: ~0,7 GB de pesos para la variante 4 bits; el codificador visual en BF16 anade una cantidad no especificada en la model card.
- GPU recomendadas: no disponibles en la model card para la variante MLX; el hardware objetivo es Apple Silicon con memoria unificada. Los pesos base se validaron en NVIDIA H200 y se entrenaron en NVIDIA H20.
- Cabe en GPU de consumo y en Mac con chip Apple; la model card no enumera modelos concretos (M1/M2/M3/M4) ni memoria minima.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` en Apple Silicon, segun la model card. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Nota: la model card advierte de una correccion (2026-12-22) en los nombres de tensores de vision de `model-00001-of-00001.safetensors`; las descargas anteriores pueden presentar fallos y deben renovarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| Sico-GUI-0.8B-MLX-4bit | 0.8B | 262.144 | MIT | safetensors MLX, Apple Silicon |
| Sico-GUI-0.8B (base) | 0.8B | 262.144 | MIT | safetensors (PyTorch) |
| Sico-GUI-2B / 4B / 9B | 2B / 4B / 9B | no disponible | MIT | safetensors (PyTorch) |
| Xylolabs Sico-GUI-0.8B-MLX-3bit / 6-bit / 8-bit | 0.8B | 262.144 | MIT | safetensors MLX |

No se dispone de datos publicados en la informacion disponible que permitan comparar el rendimiento del modelo con agentes GUI externos de otros autores.

## Limitaciones y advertencias

- Ambito estrecho: es un agente GUI para Android; no se documentan capacidades fuera de este dominio.
- La cuantizacion a 4 bits reduce la fidelidad frente a BF16 (86,38% de acuerdo top-1 en WikiText-2 y 86,71% en texto retenido); para tareas criticas conviene usar 6 u 8 bits.
- Los pesos son MLX y estan orientados a Apple Silicon; su uso en NVIDIA requiere deshacer la cuantizacion, como han hecho los propios autores para validar.
- Riesgo de alucinacion en acciones no disponible en la model card; los agentes GUI son sensibles a errores acumulados en cadenas de acciones.
- Idiomas soportados no documentados: no hay garantia de comportamiento fuera del ingles.
- Licencia MIT: permite uso comercial, pero el usuario debe verificarse los avisos de la model card y el `LICENSE` del repositorio.
- Bugs conocidos: los archivos anteriores al 22 de diciembre de 2026 tenian nombres de tensores de vision incorrectos; hay que redescargar el modelo.
- Sin datos de latencia, throughput ni tasa de exito en tareas, imprescindibles para evaluar produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Variantes cuantizadas: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit · https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit · https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-4bit/
- Codigo MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Proyecto Sico: https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Familia Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper de investigacion de Microsoft: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
