# Xylolabs/Sico-GUI-9B-GGUF

## Resumen

Sico-GUI-9B-GGUF es la version cuantizada en formato GGUF de Sico-GUI-9B, un agente GUI multimodal para Android desarrollado por Microsoft Sico y publicado originalmente el 4 de diciembre de 2026. El modelo base observa la pantalla mediante capturas (screenshots) y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo en un telefono. Esta version GGUF, producida por Xylolabs con cuantizacion OBS/GPTQ e imatrix, permite ejecutar el modelo con llama.cpp en hardware de consumo.

El modelo deriva de Qwen3.5-9B y se ha afinado a lo largo de siete rondas de "co-evolucion datos-modelo", un bucle cerrado en el que las interacciones del modelo alimentan la siguiente ronda de datos de entrenamiento. Con 8.953.803.264 parametros y una longitud de contexto de 262.144 tokens, esta pensado para tareas de automatizacion movil con historial largo de pasos previos.

La relevancia actual de esta ficha radica en que ofrece cuantizaciones desde 3,52 GB (IQ2_M) hasta 9,53 GB (Q8_0), con datos de fidelidad medidos frente a BF16 (divergencia KL y top-1) sobre WikiText-2, chat y texto reservado, lo que facilita elegir el compromiso tamano-calidad adecuado para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto -> texto) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, IQ3_XS, Q3_K_M, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyeccion multimodal mmproj-BF16 y mmproj-Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Sico-GUI-9B es un modelo de lenguaje multimodal decoder-only que recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y genera un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El modelo base es Qwen3.5-9B, sobre el que se aplico un ajuste fino en siete rondas de co-evolucion datos-modelo: en cada ronda un modelo mas fuerte explora trayectorias adicionales que enriquecen el State Machine Graph (SMG) de cada aplicacion, generando mas tareas y datos para la ronda siguiente. El entrenamiento se realizo entre octubre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 4,5 dias en total.

La version GGUF ha sido convertida y cuantizada por Xylolabs con OBS/GPTQ e imatrix, e incluye los ficheros de proyeccion multimodal mmproj-BF16.gguf y mmproj-Q8_0.gguf necesarios para el pipeline image-text-to-text en llama.cpp. No se dispone de informacion sobre la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Interaccion multimodal: procesa capturas de pantalla junto con texto para interpretar el estado de la interfaz de Android.
- Generacion de acciones estructuradas: emite bloques de razonamiento y llamadas a herramienta con acciones JSON etiquetadas en XML (tap, type, scroll, navigate, answer).
- Razonamiento multi-paso: mantiene resumenes de pasos previos para planificar y ejecutar tareas de extremo a extremo.
- Soporte de tool calling / function calling mediante el formato de accion JSON.
- Comportamiento de agente: disenado explicitamente como agente GUI autonomo para Android.
- Contexto largo de 262.144 tokens, adecuado para historiales extensos de interaccion.
- Capacidades multilingues: no disponible.
- Modo thinking: el modelo genera un bloque de razonamiento antes de la accion (etiquetas think segun la model card).
- Vision: si, mediante la proyeccion multimodal incluida en los ficheros mmproj.

## Casos de uso

- Automatizacion de tareas en Android: el modelo puede ejecutar flujos completos (abrir una app, rellenar formularios, navegar menus) emitiendo acciones tap/type/scroll a partir de capturas de pantalla, gracias a su ventana de 262.144 tokens que permite mantener el historial de pasos.
- Testing automatizado de aplicaciones moviles: integrado en pipelines de QA, el agente puede recorrer pantallas y verificar estados de la UI sin scripts fragiles basados en coordenadas fijas.
- Asistentes de accesibilidad: un usuario con dificultades motoras dicta una tarea en texto y el modelo la traduce en acciones concretas sobre la pantalla.
- Agente de compras o reservas: el modelo interpreta la interfaz de tiendas y apps de reserva y completa el flujo con acciones estructuradas verificables.
- Investigacion en agentes GUI: la familia Sico-GUI (0.8B, 2B, 4B, 9B) y el harness publicado permiten reproducir experimentos de co-evolucion datos-modelo y comparar escalas.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ4_XS (5,22 GB) o Q4_K_M (5,79 GB) caben en GPU de consumo y permiten prototipar agentes GUI sin infraestructura cloud.
- Evaluacion de fidelidad de cuantizaciones: los datos de KL y top-1 frente a BF16 permiten seleccionar la cuantizacion adecuada para un presupuesto de VRAM concreto en produccion.

## Benchmarks y rendimiento

Fidelidad de las cuantizaciones medida en NVIDIA H200 con llama.cpp (-ngl 99) frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 3,52 GB | 0,199712 | 80,67% | 0,160298 | 0,186978 | 81,41% | 6/7 |
| IQ3_XXS | 4,14 GB | 0,094352 | 86,21% | 0,074334 | 0,089381 | 86,96% | 7/7 |
| IQ3_XS | 4,25 GB | 0,091607 | 86,22% | 0,071783 | 0,086133 | 87,30% | 7/7 |
| Q3_K_M | 4,43 GB | 0,084603 | 86,71% | 0,067749 | 0,078424 | 87,58% | 7/7 |
| IQ3_M | 4,83 GB | 0,054202 | 89,22% | 0,044486 | 0,050598 | 90,08% | 6/7 |
| IQ4_XS | 5,22 GB | 0,027081 | 93,05% | 0,019904 | 0,022109 | 93,36% | 7/7 |
| IQ4_NL | 5,79 GB | 0,019130 | 93,99% | 0,014631 | 0,017040 | 94,43% | 7/7 |
| Q4_K_M | 5,79 GB | 0,017789 | 94,66% | 0,012566 | 0,015337 | 94,88% | 6/7 |
| Q5_K_M | 6,87 GB | 0,007015 | 96,81% | 0,004523 | 0,004830 | 96,91% | 6/7 |
| Q6_K | 7,78 GB | 0,003916 | 97,52% | 0,002961 | 0,002382 | 97,69% | 6/7 |
| Q8_0 | 9,53 GB | 0,002765 | 98,32% | 0,001541 | 0,001251 | 98,23% | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni metricas de exito en tareas GUI).

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~3,5 GB (IQ2_M) y ~9,5 GB (Q8_0) para los pesos, mas la proyeccion multimodal (mmproj-Q8_0 o mmproj-BF16) y la cache KV, que crece con el contexto (hasta 262.144 tokens).
- GPU recomendadas: el autor ha medido con NVIDIA H200; para inferencia local son adecuadas GPU con 8-12 GB de VRAM o superiores segun cuantizacion y contexto.
- Cabe en GPU de consumo: si, con cuantizaciones IQ4_XS (5,22 GB) o Q4_K_M (5,79 GB) en tarjetas de 8 GB o mas; IQ2_M e IQ3_XXS permiten ir por debajo de 6 GB.
- Opciones de despliegue: llama.cpp (llama-server con --mmproj y --jinja); no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sico-GUI-9B-GGUF | ~9B | 262.144 tokens | MIT | GGUF en Hugging Face (Xylolabs) |
| Sico-GUI-4B | ~4B | no disponible | MIT | Hugging Face (microsoft) |
| Sico-GUI-2B | ~2B | no disponible | MIT | Hugging Face (microsoft) |
| Sico-GUI-0.8B | ~0,8B | no disponible | MIT | Hugging Face (microsoft) |

La comparativa natural es dentro de la propia familia Sico-GUI, que ofrece cuatro escalas con la misma licencia MIT y el mismo enfoque de agente GUI para Android. No se dispone de datos de rendimiento comparativo entre escalas ni frente a otros agentes GUI en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo esta especializado en agentes GUI para Android; su uso fuera de ese dominio no esta respaldado por datos publicados.
- Riesgo de alucinacion en la interpretacion de pantallas: al depender de capturas, puede emitir acciones incorrectas o sobre elementos inexistentes; se recomienda validacion y mecanismos de recuperacion en produccion.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingue.
- Contexto: aunque la ventana es de 262.144 tokens, el coste de cache KV a contextos muy largos puede ser elevado en GPU de consumo.
- Licencia MIT: permite uso comercial, pero el modelo base y los ficheros mmproj deben conservarse junto con los avisos de licencia correspondientes.
- La cuantizacion IQ2_M muestra una fidelidad notablemente inferior (top-1 80,67% en WikiText-2) y Ans7 de 6/7; para tareas criticas se recomienda IQ4_XS o superior.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sico-GUI-9B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-9b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
