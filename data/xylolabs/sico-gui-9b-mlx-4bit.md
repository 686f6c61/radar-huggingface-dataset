# Xylolabs/Sico-GUI-9B-MLX-4bit

## Resumen

Sico-GUI-9B-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, del modelo multimodal Sico-GUI-9B desarrollado por Microsoft Research dentro del proyecto Sico. El modelo original es un agente de interfaz grafica (GUI agent) para Android: recibe capturas de pantalla junto con la tarea del usuario y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo en el telefono. Esta version concreta la publica Xylolabs y esta pensada para ejecutarse en hardware Apple Silicon mediante la libreria MLX.

El modelo base parte de Qwen3.5-9B y se afina a lo largo de siete rondas de un proceso de co-evolucion datos-modelo, en el que las trayectorias generadas por el agente alimentan un grafo de maquinas de estado (SMG) por aplicacion que, a su vez, genera nuevas tareas y datos de entrenamiento. El resultado es un salto de 16,1 puntos porcentuales en la tasa de exito sobre AndroidWorld respecto al modelo base (45,4% a 61,5%).

La relevancia de esta ficha radica en dos aspectos: por un lado, Sico-GUI-9B es un agente GUI de referencia para Android con contexto de 262.144 tokens y licencia MIT; por otro, la cuantizacion MLX 4-bit de Xylolabs permite desplegar un modelo de 9.409.813.744 parametros en equipos con memoria unificada Apple, manteniendo un 92,18% de acuerdo top-1 con la referencia BF16 en WikiText-2 segun las metricas del autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), basado en Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4-bit MLX (encoder de vision en BF16); el autor publica tambien variantes 3-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repositorio de 6,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que combina un encoder de vision con un LM de texto, afinado desde Qwen3.5-9B. La entrada es la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos; la salida es un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento se realizo entre octubre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 4,5 dias en total, repartidos en siete rondas de co-evolucion datos-modelo: cada ronda recoge trayectorias, extrae ejemplos de entrenamiento, actualiza el grafo de maquinas de estado por aplicacion y sintetiza tareas de correccion y cobertura para la siguiente iteracion.

La cuantizacion de Xylolabs aplica un esquema de 4 bits con encoder de vision en BF16 y un refit de dos pasadas con OBS full-H y Gauss-Seidel. El autor reporta las metricas de fidelidad frente a la referencia BF16 en GPU completa, con un control de auto-KL de 0,000000. Para la variante 4-bit: KL en WikiText-2 de 0,027531 con 92,18% de acuerdo top-1, KL en chat de 0,026796, y KL en held-out de 0,026708 con 92,83% top-1. Las variantes 3-bit, 6-bit y 8-bit presentan KL de 0,084763, 0,003467 y 0,001109 respectivamente, con tamanos de 5,89 GB, 8,19 GB y 10,43 GB.

## Capacidades

- Generacion de texto y razonamiento multimodal: interpreta capturas de pantalla de Android junto con instrucciones en lenguaje natural.
- Control de interfaz grafica: emite acciones estructuradas de tap, type, scroll, navigate y answer en formato JSON etiquetado en XML.
- Razonamiento multi-paso: produce un bloque de razonamiento y resumen del paso antes de cada accion, lo que permite encadenar pasos hacia un objetivo.
- Soporte de tool calling: cada salida incluye un bloque de llamada a herramienta con la accion a ejecutar.
- Comportamiento de agente: disenado para completar tareas de extremo a extremo en aplicaciones Android, no solo para responder preguntas.
- Contexto largo: ventana de 262.144 tokens, adecuada para historiales extensos de pasos y resumenes acumulados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: el modelo emite un bloque de razonamiento previo a la accion (etiquetas think), segun la descripcion de salidas de la model card.

## Casos de uso

- Automatizacion de pruebas de aceptacion en Android: el modelo puede recorrer flujos de la app a partir de capturas y ejecutar taps y entradas de texto, lo que permite generar pruebas end-to-end sin scripts manuales y aprovechar su contexto de 262.144 tokens para mantener el historial de pasos.
- Asistente de accesibilidad movil: dado que interpreta la pantalla y emite acciones estructuradas, puede ayudar a usuarios con dificultades motoras a completar tareas cotidianas (configurar ajustes, enviar mensajes) mediante instrucciones en lenguaje natural.
- RPA movil en empresas: integrado en un orquestador, puede automatizar tareas repetitivas en apps corporativas (rellenar formularios, consultar estados) con la ventaja de que la licencia MIT permite uso comercial sin restricciones de atribucion adicionales.
- Generacion de datos de entrenamiento para agentes: sus trayectorias y resumenes de pasos pueden reutilizarse como corpus para afinar otros agentes GUI, en linea con el bucle de co-evolucion datos-modelo del proyecto Sico.
- Evaluacion de agentes GUI en investigacion: sirve como referencia para comparar tecnicas de prompting, planificacion o memoria en tareas de AndroidWorld, dado que el modelo base reporta 61,5% de exito en ese benchmark.
- Despliegue en portatiles Apple Silicon: la variante MLX 4-bit (6,57 GB) permite ejecutar el agente en un Mac con memoria unificada, util para desarrollo, depuracion y demos sin GPU dedicada.
- Supervisión de tareas en apps de mensajeria y productividad: puede navegar menus, redactar respuestas y responder preguntas sobre el contenido visible en pantalla, con la salvedad de que la calidad depende de la resolucion de la captura.

## Benchmarks y rendimiento

Resultados de la model card del modelo base sobre AndroidWorld (116 tareas), tasa de exito en porcentaje, media de tres ejecuciones:

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

Metricas de fidelidad de la cuantizacion MLX 4-bit frente a la referencia BF16 en GPU completa (autor de la cuantizacion):

| Metrica | 3-bit | 4-bit | 6-bit | 8-bit |
|---|---:|---:|---:|---:|
| Tamano | 5,89 GB | 6,57 GB | 8,19 GB | 10,43 GB |
| WikiText-2 KL | 0,084763 | 0,027531 | 0,003467 | 0,001109 |
| WikiText-2 top-1 | 86,85% | 92,18% | 97,21% | 98,39% |
| Chat KL | 0,089093 | 0,026796 | 0,002962 | 0,001074 |
| Held-out KL | 0,080437 | 0,026708 | 0,003047 | 0,000842 |
| Held-out top-1 | 87,86% | 92,83% | 97,55% | 98,60% |

No se han publicado resultados de benchmarks de la variante MLX 4-bit sobre AndroidWorld en la informacion disponible; las metricas anteriores miden fidelidad de cuantizacion, no rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada: el repositorio MLX 4-bit ocupa 6,6 GB; con overhead de ejecucion conviene disponer de al menos 8-10 GB de memoria unificada.
- GPU recomendadas: el modelo base se evaluo con vLLM 0.24.0 sobre GPU NVIDIA (el entrenamiento uso 8 x H20); para la variante MLX se requiere hardware Apple Silicon con soporte MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; en NVIDIA, una RTX 4090 (24 GB) puede alojar la variante 4-bit, aunque la ruta MLX no aplica a esas GPU.
- Opciones de despliegue: MLX (libreria nativa del repositorio); el modelo base documenta vLLM 0.24.0 con Transformers 5.12. No se mencionan llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (exito) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-9B (MLX 4-bit) | 9,4B | 262.144 | 61,5% (base BF16) | MIT | Hugging Face (Xylolabs) |
| Sico-GUI-4B | 4B | no disponible | 54,3% | MIT | Hugging Face (Microsoft) |
| Sico-GUI-2B | 2B | no disponible | 41,1% | MIT | Hugging Face (Microsoft) |
| Sico-GUI-0.8B | 0,8B | no disponible | 29,0% | MIT | Hugging Face (Microsoft) |

La comparativa se limita a la propia familia Sico-GUI porque la informacion proporcionada no incluye datos de otros agentes GUI de la competencia.

## Limitaciones y advertencias

- Dominio restringido: el modelo esta especializado en control de interfaz Android; su uso fuera de ese dominio no esta validado.
- Riesgo de alucinacion: al emitir acciones estructuradas sobre una pantalla, puede generar taps o entradas incorrectas si la captura es ambigua o la app cambia de diseno.
- Perdida por cuantizacion: la variante 4-bit presenta un KL de 0,027531 en WikiText-2 y un acuerdo top-1 del 92,18% frente a BF16; en tareas de agente, ese margen puede traducirse en fallos de accion no medidos en la model card.
- Idiomas soportados: no disponibles; no se puede garantizar un comportamiento multilingue solido sin evaluacion adicional.
- Dependencia de runtime: requiere una version de MLX que soporte la arquitectura de Sico-GUI-9B; no se documentan alternativas de despliegue para esta variante.
- Licencia MIT: permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento del modelo cuantizado; conviene validar en el dominio de produccion.
- Trazabilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documentan evaluaciones independientes de la variante MLX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Codigo del harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Publicacion de Microsoft Research sobre agentic evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- vLLM: https://github.com/vllm-project/vllm
