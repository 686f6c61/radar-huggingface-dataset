# Xylolabs/Sico-GUI-2B-MLX-8bit

## Resumen

Sico-GUI-2B-MLX-8bit es la version cuantizada a 8 bits en formato MLX de Sico-GUI-2B, un modelo multimodal de Microsoft orientado a la actuacion autonoma sobre interfaces graficas de Android. El modelo original, desarrollado por Microsoft Sico y publicado el 4 de diciembre de 2026, es un decoder-only multimodal de 2.000 millones de parametros afinado a partir de Qwen3.5-2B mediante siete rondas de "co-evolucion dato-modelo": cada ronda de interacciones alimenta el grafo de estados de las aplicaciones y genera nuevos datos de entrenamiento para la siguiente.

El modelo observa la pantalla del telefono como imagen, recibe la tarea del usuario en texto junto con resumenes de pasos previos, y emite un bloque de razonamiento seguido de una llamada a herramienta con una accion JSON etiquetada en XML (tap, type, scroll, navigate, answer). Su ventana de contexto alcanza los 262.144 tokens, lo que permite mantener el historial completo de una tarea larga de navegacion.

Esta variante concreta, publicada por Xylolabs, aplica cuantizacion de 8 bits con el metodo OBS sobre los pesos del modelo base manteniendo el codificador de vision en BF16. El resultado ocupa 2,66 GB en disco y conserva una fidelidad muy alta frente al modelo en BF16 (KL de 0,001369 en WikiText-2 y 97,77 % de acuerdo top-1), lo que la hace practica para ejecucion local en Apple Silicon con `mlx-lm` y `mlx-vlm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only multimodal (imagen + texto a texto), basada en Qwen3.5-2B |
| Parametros totales | 2B (recuento no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (OBS); el codificador de vision permanece en BF16. Existen variantes 3, 4 y 6 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 2,66 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformador decoder-only multimodal de 2B parametros derivado de Qwen/Qwen3.5-2B, con un codificador de vision que procesa capturas de pantalla y un decodificador de lenguaje que genera razonamiento y acciones. La entrada combina la tarea en texto, la captura actual y resumenes de los pasos anteriores; la salida es un bloque de razonamiento, un resumen del paso y una llamada a herramienta con la accion en JSON con etiquetas XML.

El entrenamiento se realizo entre octubre y diciembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,2 dias en total, repartidos en siete rondas de co-evolucion dato-modelo. En cada ronda, un modelo mas potente explora tareas y produce trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion; con esas trayectorias se extraen ejemplos de entrenamiento y se generan tareas de correccion y cobertura para la ronda siguiente. No se especifica en la informacion disponible si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion de esta ficha es obra de Xylolabs y emplea el metodo OBS (optimal brain surgeon) en 8 bits, con el codificador de vision sin cuantizar en BF16. El autor publica tambien variantes de 3, 4 y 6 bits, lo que permite intercambiar tamano por fidelidad.

## Capacidades

- Comprension de capturas de pantalla de Android y generacion de acciones GUI estructuradas (tap, type, scroll, navigate, answer).
- Razonamiento explicito en un bloque previo a la accion, con resumen del paso ejecutado.
- Soporte de tool calling / function calling mediante bloques JSON etiquetados en XML.
- Ejecucion de tareas de multiples pasos con historial de interacciones, gracias a los 262.144 tokens de contexto.
- Modalidad imagen-texto a texto (pipeline `image-text-to-text`).
- Capacidades conversacionales segun los tags del repositorio.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede actuar como agente que navega por la interfaz a partir de capturas, generando trayectorias reproducibles para pruebas end-to-end sin escribir scripts de UI por cada flujo.
- Asistentes de accesibilidad en movil: dado que emite acciones estructuradas y razonamiento por paso, puede traducir instrucciones en lenguaje natural ("abre ajustes y activa el modo oscuro") en secuencias de toques y escritura sobre la pantalla.
- Automatizacion de tareas repetitivas en telefono (rellenar formularios, revisar notificaciones, cambiar ajustes): el contexto de 262.144 tokens permite arrastrar el historial completo de una tarea larga sin perder pasos previos.
- Agentes de investigacion sobre GUI: el bloque de razonamiento y la accion JSON son utiles para estudiar politicas de navegacion, extraer trayectorias y construir datasets de interaccion.
- Ejecucion local en Apple Silicon: la version MLX de 8 bits (2,66 GB) permite correr el agente en un Mac sin GPU dedicada, util para desarrollo, depuracion y demos offline.
- Integracion en pipelines de evaluacion de agentes: el modelo puede servir como politica base en entornos como AndroidWorld, donde se mide la tasa de exito sobre 116 tareas.
- Prototipado de automatizacion de back-office movil: tareas como conciliar capturas de recibos o extraer datos de pantallas de apps internas, aprovechando la salida estructurada.

## Benchmarks y rendimiento

El autor de la cuantizacion publica una comparativa de fidelidad frente al modelo en BF16, medida con `mlx-lm` sobre WikiText-2, chat y texto reservado (held-out). No se han publicado resultados de benchmarks de tareas (AndroidWorld, MMLU, etc.) en la informacion disponible para esta variante cuantizada.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |

La model card del modelo base menciona una evaluacion en AndroidWorld (116 tareas) con la tasa de exito como metrica, pero los valores concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 2,66 GB en disco; en ejecucion hay que sumar el codificador de vision en BF16 y la cache KV. Con contexto corto cabe en torno a 4-6 GB de memoria unificada o VRAM; con contexto de 262.144 tokens la cache KV crece de forma proporcional.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (M1/M2/M3/M4 con memoria unificada). La model card cita mediciones realizadas en NVIDIA H200, pero para ejecucion practica el destino natural es un Mac.
- Cabe en GPU de consumo: si, en cualquier Apple Silicon con al menos 8 GB de memoria unificada para contexto moderado; en GPUs NVIDIA consumer haria falta convertir el formato o usar otra variante del modelo base.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Sico-GUI-2B-MLX-8bit --prompt "Hello"`) y `mlx-vlm` para la parte multimodal; el repositorio Neywa-Labs/mlx-vlm y la guia de Model Zoo de Xylolabs documentan el arranque.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sico-GUI-2B-MLX-8bit (esta ficha) | 2B | 262.144 | MLX 8 bits, safetensors | MIT | Cuantizacion de Microsoft Sico-GUI-2B, 2,66 GB |
| Microsoft Sico-GUI-2B | 2B | 262.144 | safetensors (BF16) | MIT | Modelo base original, mas pesado |
| Xylolabs Sico-GUI-2B-MLX-4bit | 2B | 262.144 | MLX 4 bits | MIT | 1,88 GB, top-1 88,77 % |
| Xylolabs Sico-GUI-2B-MLX-3bit | 2B | 262.144 | MLX 3 bits | MIT | 1,75 GB, top-1 81,45 % |

No se dispone en la informacion proporcionada de comparativas con otros agentes GUI de tamano similar (por ejemplo, variantes de 0,8B, 4B y 9B de la misma familia Sico-GUI, que existen pero no tienen datos de rendimiento en esta ficha).

## Limitaciones y advertencias

- El modelo esta especializado en GUI de Android; fuera de ese dominio su comportamiento no esta documentado.
- Al ser una cuantizacion, introduce una deriva medible frente al BF16: KL de 0,001369 en WikiText-2 y 97,77 % de acuerdo top-1. Aceptable para la mayoria de usos, pero no identica al original.
- Riesgo de alucinacion en la generacion de acciones: al emitir JSON/XML estructurado, puede producir acciones invalidas o referirse a elementos inexistentes en la captura.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Los idiomas soportados no estan declarados; no se puede asumir cobertura multilingue.
- La cuantizacion OBS se aplico solo a los pesos del decodificador; el codificador de vision en BF16 incrementa el consumo de memoria respecto a lo que sugiere el tamano del repo.
- El recuento de parametros del repo esta marcado como no verificado; no debe usarse para inferir VRAM.
- La evaluacion publicada mide fidelidad de la cuantizacion, no la tasa de exito real en tareas AndroidWorld, que no aparece en la informacion disponible.
- El modelo tiene 167 descargas y 0 likes en el momento de la consulta: es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Coleccion Sico-GUI de Microsoft: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Variantes cuantizadas de Xylolabs: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit, https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit, https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Sico de Microsoft: https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research sobre agentic evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Entorno AndroidWorld: https://github.com/google-research/android_world
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
