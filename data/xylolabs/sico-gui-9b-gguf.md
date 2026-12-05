# Xylolabs/Sico-GUI-9B-GGUF

## Resumen

Sico-GUI-9B-GGUF es una versión cuantizada en formato GGUF del modelo microsoft/Sico-GUI-9B, publicada por Xylolabs el 5 de diciembre de 2026. El modelo base es un agente multimodal para GUI de Android desarrollado por Microsoft, capaz de observar capturas de pantalla de un teléfono y actuar en nombre del usuario emitiendo acciones estructuradas (toques, escritura, desplazamiento, navegación, respuestas) para completar tareas de principio a fin.

El modelo base se obtuvo mediante fine-tuning de Qwen3.5-9B a lo largo de siete rondas de co-evolución datos-modelo, un enfoque de bucle cerrado en el que las interacciones del agente generan nuevas trayectorias que enriquecen los datos de entrenamiento, y los datos actualizados refinan el modelo. La familia Sico-GUI se publica en cuatro tamaños: 0.8B, 2B, 4B y 9B.

Esta release de Xylolabs destaca por su método de cuantización "Full-Hessian Block-OBS + Intra-Block GPTQ", con métricas de divergencia KL medidas contra la referencia BF16 en GPU completa, e incluye el proyector de visión (mmproj-BF16.gguf). Es relevante para quien quiera ejecutar un agente GUI multimodal en hardware de consumo sin sacrificar demasiada precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decodificador-only multimodal (imagen + texto → texto) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica arquitectura MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, IQ3_XS, Q3_K_M, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (método Full-Hessian Block-OBS + Intra-Block GPTQ, con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (incluye mmproj-BF16.gguf para el proyector de visión) |

## Arquitectura y entrenamiento

Sico-GUI-9B es un modelo multimodal de tipo decodificador-only que acepta imagen y texto como entrada y genera texto. Recibe como entradas la tarea del usuario en texto, la captura de pantalla actual y resúmenes de pasos previos; sus salidas constan de un bloque de razonamiento con resumen del paso, seguido de un bloque de tool-call con una acción en JSON etiquetada con XML. El contexto es de 262.144 tokens.

El modelo base se entrenó mediante fine-tuning de Qwen/Qwen3.5-9B durante el periodo de octubre a noviembre de 2026, con un coste computacional de 8 GPUs NVIDIA H20 durante 4,5 días en total repartidos en 7 rondas. El entrenamiento sigue el paradigma de co-evolución datos-modelo: en cada ronda, el modelo ejecuta tareas, se recogen trayectorias y se extraen ejemplos de entrenamiento; en paralelo, se actualiza un grafo de máquina de estados por aplicación (State Machine Graph, SMG) a partir de las trayectorias, que se usa para generar tareas de corrección y cobertura, así como datos sintéticos de capacidades. No se detalla en la información disponible si se aplicaron técnicas como RLHF o DPO.

La cuantización de Xylolabs emplea un método propio denominado Full-Hessian Block-OBS combinado con GPTQ intra-bloque, con matriz de importancia (imatrix), y publica métricas de divergencia KL contra la referencia BF16 completa en GPU.

## Capacidades

- Agente GUI para Android: observa la pantalla mediante capturas de pantalla y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autónoma.
- Comprensión multimodal imagen-texto: procesa capturas de pantalla junto con instrucciones en lenguaje natural.
- Razonamiento por pasos: genera un bloque de razonamiento y un resumen del paso antes de cada acción, lo que facilita la trazabilidad y depuración del agente.
- Emisión de tool calls estructurados: produce acciones en JSON etiquetadas con XML, compatibles con pipelines de agentes.
- Contexto largo: 262.144 tokens, lo que permite incorporar resúmenes de muchos pasos previos en tareas multi-step.
- Familia escalable: existen variantes de 0.8B, 2B, 4B y 9B para distintos presupuestos de hardware.
- Capacidades de tool calling genérico, agentes multi-step más allá del dominio GUI, capacidades de audio y modo thinking dedicado: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas en Android: el modelo puede completar tareas end-to-end en un teléfono (abrir apps, rellenar formularios, navegar menús) interpretando capturas de pantalla y emitiendo acciones JSON ejecutables por un harness de automatización.
- Testing automatizado de aplicaciones móviles: integrado en pipelines de CI/CD, puede navegar la app como lo haría un usuario real y reportar pasos con resúmenes legibles, gracias a su salida estructurada de razonamiento y acción.
- Asistente hands-free para usuarios con dificultades de movilidad: un orchestrador captura la pantalla, el modelo decide el siguiente paso y el sistema ejecuta la acción, permitiendo controlar el dispositivo por voz o instrucciones simples.
- Raspado y verificación de datos en apps móviles: puede recorrer pantallas de una aplicación y extraer o verificar información, aprovechando el contexto de 262.144 tokens para mantener el estado de tareas largas.
- Recolección de datos para entrenar agentes propios: siguiendo la filosofía del proyecto Sico, las trayectorias generadas por el modelo pueden usarse como datos de entrenamiento para versiones propias mejoradas.
- Ejecución local en hardware de consumo: gracias a las cuantizaciones IQ2_M (3,52 GB) e IQ3_XXS (4,14 GB), el agente puede correr en portátiles o mini PCs sin GPU dedicada, útil para demos y prototipado.
- Investigación en co-evolución datos-modelo: el modelo y su harness en GitHub permiten reproducir el bucle de mejora continua en el dominio GUI.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) del modelo base. Sí se publican métricas de calidad de cuantización, medidas contra la referencia BF16 en GPU completa (control self-KL de 0.000000):

| Cuantizacion | Tamano | KL WikiText-2 | top-1 | KL Chat | KL Held-out | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs IQ2_M | 3,52 GB | 0.199712 | 80.67% | 0.160298 | 0.186978 | 81.41% | 6/7 |
| Xylolabs IQ3_XXS | 4,14 GB | 0.094352 | 86.21% | 0.074334 | 0.089381 | 86.96% | 7/7 |
| Xylolabs IQ3_XS | 4,26 GB | 0.100337 | 85.70% | 0.064530 | 0.081620 | 87.57% | 6/7 |
| Xylolabs Q3_K_M | 4,45 GB | 0.075786 | 87.19% | 0.068145 | 0.073103 | 88.53% | 6/7 |
| Xylolabs IQ3_M | 4,83 GB | 0.054202 | 89.22% | 0.044486 | 0.050598 | 90.08% | 6/7 |
| Xylolabs IQ4_XS | 5,22 GB | 0.027081 | 93.05% | 0.019904 | 0.022109 | 93.36% | 7/7 |
| Xylolabs IQ4_NL | 5,79 GB | 0.019130 | 93.99% | 0.014631 | 0.017040 | 94.43% | 7/7 |
| Xylolabs Q4_K_M | 5,79 GB | 0.017789 | 94.66% | 0.012566 | 0.015337 | 94.88% | 6/7 |
| Xylolabs Q5_K_M | 6,87 GB | 0.007015 | 96.81% | 0.004523 | 0.004830 | 96.91% | 6/7 |
| Xylolabs Q6_K | 7,78 GB | 0.003916 | 97.52% | 0.002961 | 0.002382 | 97.69% | 6/7 |
| Xylolabs Q8_0 | 9,53 GB | 0.002765 | 98.32% | 0.001541 | 0.001251 | 98.23% | 6/7 |

Resultados de benchmarks del modelo base frente a otros agentes GUI: no disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: depende de la cuantización elegida, desde 3,52 GB (IQ2_M) hasta 9,53 GB (Q8_0), más la memoria del proyector de visión (mmproj-BF16.gguf) y el KV cache para contextos largos. El modelo BF16 completo ocuparía en torno a 18 GB.
- Consumer GPUs: con las cuantizaciones de 4 bits (5,2–5,8 GB) cabe cómodamente en GPUs de 8 GB como la RTX 4060 o RTX 3060; con Q8_0 (9,53 GB) se necesita una GPU de 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090). También es viable la ejecución solo en CPU/RAM dado el formato GGUF.
- GPUs de datacenter: cualquier GPU con 16+ GB de VRAM ejecuta todas las cuantizaciones sin dificultad; no se requieren A100/H100 para inferencia cuantizada.
- Despliegue: el formato GGUF indica compatibilidad con llama.cpp y runtimes derivados (Ollama, LM Studio). La model card indica que se necesita una versión del runtime que soporte microsoft/Sico-GUI-9B. Compatibilidad con vLLM o TGI: no disponible para esta release GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Formato |
|---|---|---|---|---|---|
| Sico-GUI-9B (base) | ~9B | 262.144 | Imagen + texto | MIT | safetensors |
| Sico-GUI-4B | ~4B | no disponible | Imagen + texto | MIT | safetensors |
| Sico-GUI-2B | ~2B | no disponible | Imagen + texto | MIT | safetensors |
| Sico-GUI-0.8B | ~0.8B | no disponible | Imagen + texto | MIT | safetensors |

La familia Sico-GUI ofrece cuatro tamaños con la misma especialización en agentes GUI de Android; la variante 9B cuantizada por Xylolabs es la única con formato GGUF y métricas de calidad de cuantización publicadas. Comparativas frente a otros agentes GUI de terceros (por ejemplo, modelos de UI de Qwen u otras familias): no disponibles en la información proporcionada.

## Limitaciones y sesgos conocidos

- Dominio acotado: el modelo está especializado en agentes GUI de Android; su comportamiento fuera de ese dominio (escritura general, código, razonamiento puro) no está documentado y probablemente sea inferior al de modelos generalistas.
- Riesgo de alucinación: como todo modelo de visión-lenguaje, puede malinterpretar capturas de pantalla o emitir acciones incorrectas; en un agente que controla un dispositivo real esto puede provocar toques no deseados, por lo que se recomienda supervisión o sandboxing.
- Sesgos: no se documentan sesgos específicos en la información disponible; dado que se fine-tunea sobre Qwen3.5-9B, pueden heredarse sesgos de su preentrenamiento.
- Idiomas: los idiomas soportados no están especificados en la información disponible.
- Contexto: aunque la ventana es de 262.144 tokens, ejecutar contextos muy largos en GGUF requiere memoria KV considerable, lo que puede ser inviable en hardware de consumo.
- Cuantización: las cuantizaciones agresivas (IQ2_M, IQ3_XXS) muestran divergencias KL apreciables (top-1 de acuerdo en torno al 80–86%), lo que puede degradar la fiabilidad del agente en tareas delicadas.
- Licencia: MIT, sin restricciones para uso comercial, pero conviene revisar también la licencia y avisos del modelo base Qwen/Qwen3.5-9B.
- Runtime: se necesita una versión de llama.cpp u otro runtime GGUF que soporte específicamente microsoft/Sico-GUI-9B; versiones antiguas no cargarán el modelo.

## Enlaces

- Ficha del modelo cuantizado: https://huggingface.co/Xylolabs/Sico-GUI-9B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper de Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness en GitHub: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Publicación de Microsoft Research sobre evolución agéntica: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
