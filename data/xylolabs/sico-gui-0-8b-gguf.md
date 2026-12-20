# Xylolabs/Sico-GUI-0.8B-GGUF

## Resumen

Sico-GUI-0.8B-GGUF es la version cuantizada en formato GGUF de Sico-GUI-0.8B, un modelo multimodal de tipo image-text-to-text desarrollado por Microsoft Sico y convertido por Xylolabs para su uso con llama.cpp. El modelo original es un agente GUI especializado en Android que observa la pantalla del telefono mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo.

Con 752.393.024 parametros (aproximadamente 0,8B), el modelo deriva de Qwen3.5-0.8B y se ha afinado mediante siete rondas de co-evolucion datos-modelo, una metodologia en la que las interacciones del agente alimentan el siguiente ciclo de entrenamiento. Su longitud de contexto es de 262.144 tokens, lo que permite mantener el historial completo de pasos de una tarea GUI extensa.

La relevancia de esta ficha radica en que ofrece cuantizaciones GGUF optimizadas con OBS/GPTQ e imatrix, acompanadas de proyecciones multimodales (mmproj) en BF16 y Q8_0, lo que facilita el despliegue en hardware modesto con llama.cpp y llama-server. La licencia MIT permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto -> texto) |
| Parametros totales | 752.393.024 (~0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q2_K, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Sico-GUI-0.8B es un modelo de lenguaje multimodal decoder-only que acepta como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de pasos previos. Genera como salida un bloque de razonamiento y resumen de paso, seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El modelo base es Qwen3.5-0.8B y fue afinado por Microsoft Sico entre septiembre y noviembre de 2026.

El entrenamiento se realizo mediante siete rondas de co-evolucion datos-modelo, con un coste computacional de 8 x NVIDIA H20 durante 1,5 dias en total. En cada ronda, un modelo mas fuerte explora el entorno y produce trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion, generando nuevas tareas y datos de entrenamiento paraection la siguiente ronda. La cuantizacion GGUF de Xylolabs emplea OBS/GPTQ con imatrix, y el modelo se publico el 4 de diciembre de 2026.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de capturas de pantalla.
- Acciones GUI estructuradas: tap, type, scroll, navigate y answer, emitidas como llamadas a herramienta con JSON etiquetado en XML.
- Soporte de tool calling / function calling mediante bloques de accion estructurados.
- Razonamiento multi-paso con resumenes de pasos previos para mantener el estado de la tarea.
- Capacidad de agente autonomo para completar tareas de extremo a extremo en Android.
- Soporte multimodal imagen-texto (pipeline image-text-to-text).
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de tareas en Android: el modelo recibe una captura de pantalla y una instruccion en lenguaje natural, y emite la secuencia de acciones (tap, scroll, type) necesaria para completar la tarea. Es adecuado porque su entrenamiento especifico en el dominio GUI le permite interpretar la interfaz y planificar pasos.
- Testing automatizado de aplicaciones moviles: puede integrarse en pipelines de QA para recorrer flujos de usuario y verificar que las pantallas responden correctamente, gracias a su capacidad de emitir acciones estructuradas y resumenes de paso.
- Asistentes de accesibilidad: el modelo puede traducir instrucciones habladas o escritas en acciones concretas sobre la pantalla, ayudando a usuarios con dificultades motoras a operar el telefono.
- Agentes de automatizacion de back-office movil: tareas repetitivas como rellenar formularios, navegar entre menus o responder notificaciones pueden delegarse al agente, que mantiene el contexto de la tarea gracias a su ventana de 262.144 tokens.
- Investigacion en co-evolucion datos-modelo: el modelo sirve como referencia para reproducir el ciclo SMG y evaluar como las trayectorias del agente mejoran el rendimiento en rondas sucesivas.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones Q4_K_M (0,51 GB) y Q5_K_M (0,61 GB) permiten ejecutar el modelo en GPUs consumer o incluso en entornos edge con llama.cpp, manteniendo una fidelidad alta respecto a BF16 (top-1 del 88,33% y 93,52% respectivamente).

## Benchmarks y rendimiento

Los datos disponibles corresponden a la fidelidad de las cuantizaciones GGUF frente a BF16, medidos en NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat y texto retenido.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 0,34 GB | 0,536734 | 64,08% | 0,706117 | 0,575063 | 63,85% | 4/7 |
| IQ3_M | 0,42 GB | 0,135497 | 79,42% | 0,163428 | 0,148101 | 80,64% | 5/7 |
| IQ4_XS | 0,46 GB | 0,068383 | 86,08% | 0,082904 | 0,083923 | 85,23% | 5/7 |
| IQ4_NL | 0,50 GB | 0,046938 | 88,28% | 0,056565 | 0,051812 | 87,55% | 5/7 |
| Q4_K_M | 0,51 GB | 0,043878 | 88,33% | 0,053341 | 0,047594 | 87,90% | 6/7 |
| Q5_K_M | 0,61 GB | 0,011791 | 93,52% | 0,014697 | 0,013062 | 93,79% | 5/7 |
| Q6_K | 0,66 GB | 0,005004 | 95,48% | 0,005927 | 0,005884 | 95,80% | 6/7 |
| Q8_0 | 0,81 GB | 0,002164 | 97,23% | 0,002476 | 0,002741 | 96,92% | 6/7 |

No se han publicado resultados de benchmarks de tareas GUI (por ejemplo, tasas de exito en Android) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,34 GB (Q2_K) y 0,81 GB (Q8_0) para los pesos del modelo, mas la proyeccion multimodal mmproj (BF16 o Q8_0) y el overhead de contexto. Con contexto largo (262.144 tokens) la KV cache puede incrementar sustancialmente el consumo.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100, H200). Los benchmarks de fidelidad se midieron en NVIDIA H200.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM libre segun cuantizacion y longitud de contexto.
- Opciones de despliegue: llama.cpp y llama-server (comando de ejemplo en la model card: `llama-server -hf Xylolabs/Sico-GUI-0.8B-GGUF:Q4_K_M --mmproj mmproj-Q8_0.gguf --jinja`). Compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sico-GUI-0.8B-GGUF (Xylolabs) | 0,8B | 262.144 | MIT | GGUF en Hugging Face |
| Sico-GUI-2B (Microsoft) | 2B | no disponible | MIT | Hugging Face (modelo base) |
| Sico-GUI-4B (Microsoft) | 4B | no disponible | MIT | Hugging Face (modelo base) |
| Sico-GUI-9B (Microsoft) | 9B | no disponible | MIT | Hugging Face (modelo base) |

La familia Sico-GUI se publica en cuatro tamanos (0.8B, 2B, 4B y 9B) con la misma licencia MIT. No se dispone de datos comparativos de rendimiento frente a otros agentes GUI en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en el dominio GUI puede traducirse en acciones erroneas sobre la pantalla, por lo que se recomienda validacion o supervisacion en produccion.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados. El modelo esta especializado en Android; su comportamiento en otras plataformas (iOS, escritorio) no esta garantizado.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribucion y sin garantia.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, IQ3_M) degradan notablemente la fidelidad (top-1 de 64,08% y 79,42% respectivamente); para produccion se recomienda Q4_K_M o superior. La proyeccion multimodal debe descargarse por separado (mmproj-BF16.gguf o mmproj-Q8_0.gguf) y el flag `--jinja` es necesario para el formato de plantilla.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
