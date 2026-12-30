# Xylolabs/Sico-GUI-2B-MLX-6bit

## Resumen

Sico-GUI-2B-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo multimodal Sico-GUI-2B de Microsoft Research, un agente GUI disenado para controlar dispositivos Android a partir de capturas de pantalla y texto. Xylolabs publica estos pesos convertidos al formato de Apple MLX (safetensors), cuantizados con OBS, manteniendo el codificador de vision en BF16. El modelo resuelve la automatizacion de tareas en interfaces moviles mediante acciones estructuradas (tap, type, scroll, navigate, answer) emitidas como bloques JSON con etiquetas XML.

El modelo base pertenece a la familia Sico-GUI (0.8B, 2B, 4B y 9B), derivada de Qwen3.5-2B mediante siete rondas de co-evolucion datos-modelo, e incluye una ventana de contexto de 262.144 tokens que permite mantener resumenes de pasos previos en tareas de varios turnos. Esta variante 6-bit reduce el peso de 2.19 GB frente a los 2.66 GB de la version 8-bit, con una divergencia KL media de 0.0059 y un 95,3% de coincidencia top-1 respecto al BF16, un compromiso util para desplegar agentes GUI en Macs con Apple Silicon.

La relevancia actual reside en que Microsoft ha liberado la familia completa bajo licencia MIT, cosa poco frecuente en agentes GUI, y en que Xylolabs ofrece un abanico de cuantizaciones MLX (3, 4, 6 y 8 bits) con mediciones de fidelidad documentadas, lo que facilita la evaluacion rapida antes de integrar el modelo en pipelines de automatizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decodificador multimodal (imagen + texto -> texto), base Qwen3.5 |
| Parametros totales | 2B (segun model card del base; no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (MLX, OBS), codificador de vision en BF16; familia MLX en 3, 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, libreria mlx-lm / mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es un transformer decodificador multimodal de 2.000 millones de parametros, orientado a entrada imagen mas texto y salida de texto. Sico-GUI-2B se obtiene por fine-tuning de Qwen/Qwen3.5-2B sobre siete rondas de co-evolucion datos-modelo, un esquema en el que las interacciones del agente alimentan el siguiente lote de datos y el modelo actualizado refina la recoleccion posterior. El entrenamiento se realizo entre octubre y diciembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,2 dias acumulados, y el modelo se publico el 4 de diciembre de 2026. No se dispone en la informacion proporcionada de datos sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO.

La variante Xylolabs aplica cuantizacion de 6 bits con OBS al conjunto de pesos, exportada a MLX para su uso con mlx-lm y mlx-vlm, y conserva el codificador visual en BF16 para no degradar la lectura de capturas. La fidelidad frente al modelo BF16 se midio en un H200 des-cuantizando los pesos MLX a PyTorch: KL de 0.005921 en WikiText-2, 0.006376 en chat de texto plano y 0.006089 en datos held-out, con acuerdo top-1 del 95,31% y 95,29% respectivamente. El 22 de diciembre de 2026 se corrigieron los nombres de tensores de vision, por lo que conviene redescargar si la copia local es anterior a esa fecha.

## Capacidades

- Interpretacion de capturas de pantalla de Android y emision de acciones GUI estructuradas (tap, type, scroll, navigate, answer).
- Razonamiento y resumen de pasos: el modelo genera un bloque de razonamiento con resumen de paso antes de la accion.
- Tool calling y function calling mediante bloque JSON con etiquetas XML como unica accion por turno.
- Agentes multipaso con memoria compacta en forma de resumenes de pasos anteriores, soportados por un contexto de 262.144 tokens.
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text), con codificador de vision en BF16 en esta cuantizacion.
- Soporte multilingue: no disponible.

## Casos de uso

- Automatizacion de tareas repetitivas en Android: el agente recibe una instruccion en lenguaje natural y la captura de pantalla actual, y emite taps y scrolls hasta completar el flujo; es adecuado porque esta entrenado en siete rondas de trayectos reales de GUI.
- Pruebas de regresion de aplicaciones moviles: integrar el modelo en un harness que ejecute los pasos de un test manual y verifique el estado de la interfaz; su salida JSON estructurada simplifica la verificacion automatica.
- Asistentes para accesibilidad: un usuario con dificultades motoras dicta una tarea y el modelo la traduce en gestos sobre la pantalla, usando la captura como contexto visual.
- Automatizacion de rellenado de formularios y datos: las acciones type y navigate permiten introducir informacion en pantallas consecutivas, y los resumenes de pasos evitan repetir entradas ya hechas.
- Investigacion en aprendizaje por interaccion: el modelo sirve como punto de partida reproducible (licencia MIT) para estudiar la co-evolucion datos-modelo en dominios GUI con hardware de consumo Apple.
- Evaluacion rapida de agentes GUI en Mac: al cargarse con mlx-lm y mlx-vlm en 2.19 GB de pesos, se puede comparar la fidelidad 6-bit frente a otros niveles de cuantizacion antes de decidir el despliegue definitivo.

## Benchmarks y rendimiento

Unica tabla disponible en la informacion proporcionada: fidelidad frente a BF16 medida en un H200 des-cuantizando los pesos MLX a PyTorch.

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat plano KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6-bit (esta) | 2.19 GB | 0.005921 | 95.31% | 0.006376 | 0.006089 | 95.29% |
| Xylolabs MLX 3-bit | 1.75 GB | 0.135475 | 81.45% | 0.194375 | 0.135396 | 81.19% |
| Xylolabs MLX 4-bit | 1.88 GB | 0.044413 | 88.77% | 0.064657 | 0.045332 | 89.16% |
| Xylolabs MLX 8-bit | 2.66 GB | 0.001369 | 97.77% | 0.001343 | 0.001313 | 97.94% |

No se han publicado en la informacion disponible resultados de benchmarks de tarea (tasa de exito en Android, MMLU, HumanEval u otros) para el modelo.

## Requisitos de hardware

- Peso del repositorio: 2.2 GB; la variante 6-bit ocupa 2.19 GB en disco.
- Inferencia en Apple Silicon con MLX (requiere entorno Metal); no esta pensada para CUDA.
- VRAM o memoria unificada estimada: no disponible; con 2.19 GB de pesos y el codificador visual en BF16 cabe con holgura en Macs con 8 GB o mas de memoria unificada, sujeta a la KV cache para contextos de hasta 262.144 tokens.
- GPU recomendadas: no aplica CUDA; el modelo esta orientado a Apple Silicon (M-series). Los resultados de fidelidad se midieron en un NVIDIA H200 pero solo para evaluar la cuantizacion.
- Runtime: mlx-lm (generacion) y mlx-vlm (vision-lenguaje); no se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y runtime | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-2B-MLX-6bit | 2B | 262.144 | MLX safetensors 6-bit | MIT | 95,31% top-1 frente a BF16, 2.19 GB |
| Xylolabs/Sico-GUI-2B-MLX-3bit | 2B | 262.144 | MLX safetensors 3-bit | MIT | 81,45% top-1, 1.75 GB |
| Xylolabs/Sico-GUI-2B-MLX-8bit | 2B | 262.144 | MLX safetensors 8-bit | MIT | 97,77% top-1, 2.66 GB |
| microsoft/Sico-GUI-2B | 2B | 262.144 | pesos originales (PyTorch) | MIT | Modelo base sin cuantizar |
| Sico-GUI-0.8B / 4B / 9B | 0.8B / 4B / 9B | 262.144 (base) | no disponible en esta ficha | MIT | Destinados al mismo dominio GUI Android |

No se dispone de comparativa con modelos equivalentes de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al emitir acciones estructuradas el riesgo se manifiesta como acciones incorrectas sobre la interfaz, por lo que se recomienda validacion en produccion.
- Dominio restringido a agentes GUI de Android; no hay informacion de uso fuera de ese escenario.
- Idiomas soportados no documentados.
- Restricciones de licencia: MIT permite uso comercial con atribucion; el colofon del modelo Y no documenta cargo alguno adicional.
- El 22 de diciembre de 2026 se corrigio el nombre de los tensores de vision en model-00001-of-00001.safetensors; descartar descargas anteriores a esa fecha.
- Requiere entorno Apple/MLX; si el destino es CUDA, usar la version original de Microsoft.
- No se han publicado tasas de exito de tareas GUI ni benchmarks estandar en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-6bit/
- Proyecto mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Variantes MLX: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit, https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit, https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Proyecto Sico en GitHub: https://github.com/microsoft/Sico
- Harness de evaluacion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Familia: https://huggingface.co/microsoft/Sico-GUI-0.8B, https://huggingface.co/microsoft/Sico-GUI-4B, https://huggingface.co/microsoft/Sico-GUI-9B
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
