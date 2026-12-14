# Xylolabs/Sico-GUI-0.8B-GGUF

## Resumen

Sico-GUI-0.8B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Sico-GUI-0.8B desarrollado por Microsoft Research dentro del proyecto Sico. Se trata de un agente de interfaz gráfica (GUI agent) especializado en Android: recibe capturas de pantalla del teléfono junto con la tarea del usuario en texto y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. El modelo base parte de Qwen3.5-0.8B y se ha afinado mediante siete rondas de coevolución datos-modelo, un bucle cerrado en el que las interacciones del agente generan nuevos datos de entrenamiento que refinan el modelo en la siguiente iteración.

Esta ficha cubre específicamente la conversión GGUF publicada por Xylolabs, pensada para su uso con llama.cpp. Incluye los pesos cuantizados en múltiples niveles (desde Q2_K hasta Q8_0) y los proyectores multimodales `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf` necesarios para procesar imágenes. El tamaño compacto del modelo (0,8B parámetros, entre 0,34 GB y 0,81 GB según cuantización) lo hace adecuado para despliegues en dispositivos con recursos limitados, incluidos entornos de escritorio y potencialmente móviles.

La relevancia actual del modelo radica en su enfoque: un agente GUI pequeño y especializado que demuestra que la coevolución datos-modelo permite obtener capacidades de automatización de interfaz competitivas con un coste computacional muy reducido. La licencia MIT y la disponibilidad de pesos en GGUF facilitan su integración en pipelines de automatización sin las restricciones habituales de modelos propietarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto) |
| Parámetros totales | 752.393.024 (0,8B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Q2_K, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (método OBS/GPTQ); proyectores mmproj-BF16 y mmproj-Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que procesa tres entradas: la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos. La salida se estructura en un bloque de razonamiento y resumen del paso, seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. El modelo base es Qwen3.5-0.8B, sobre el que se aplicó un ajuste fino a lo largo de siete rondas de coevolución datos-modelo entre septiembre y noviembre de 2026, con un coste total de 1,5 días en 8 GPUs NVIDIA H20.

La innovación principal es el bucle de coevolución: en cada ronda, un modelo más potente explora el entorno y genera trayectorias que enriquecen el Grafo de Máquina de Estados (SMG) de cada aplicación. De esas trayectorias se extraen ejemplos de entrenamiento y se sintetizan tareas de corrección y cobertura, de modo que datos y modelo se refinan mutuamente. La cuantización GGUF se realizó con el método OBS/GPTQ, y la model card reporta métricas de divergencia KL frente a BF16 medidas en NVIDIA H200 con llama.cpp (`-ngl 99`).

## Capacidades

- Generación de acciones GUI estructuradas sobre Android: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML.
- Razonamiento multi-paso: produce un bloque de razonamiento y resumen antes de cada acción, lo que facilita la depuración y el seguimiento del agente.
- Comprensión de imágenes: procesa capturas de pantalla mediante el proyector multimodal incluido.
- Soporte de tool calling / function calling mediante el bloque de llamada a herramienta con acción JSON.
- Operación como agente autónomo de extremo a extremo: observa la pantalla, decide y actúa de forma iterativa.
- Contexto largo de 262.144 tokens, útil para mantener el historial de pasos y resúmenes de interacciones prolongadas.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede ejecutar secuencias de interacción sobre una app real a partir de capturas de pantalla, sustituyendo scripts frágiles de UI testing por un agente que interpreta la pantalla y emite taps y scrolls.
- Asistentes de accesibilidad: un usuario con dificultades motoras describe una tarea en texto y el agente la ejecuta sobre el teléfono, leyendo la pantalla y actuando en su nombre.
- RPA móvil en empresas: automatización de flujos repetitivos (rellenar formularios, navegar entre pantallas, consultar datos) sin necesidad de APIs internas, gracias a la interacción puramente visual.
- Generación de datos de entrenamiento para agentes: el modelo puede desplegarse para explorar aplicaciones y producir trayectorias que alimenten el siguiente ciclo de coevolución datos-modelo.
- Prototipado rápido de agentes GUI en local: con cuantizaciones de 0,34 a 0,81 GB, cabe en equipos de desarrollo modestos y permite iterar sobre prompts y flujos sin coste de API.
- Investigación en agentes multimodales: su tamaño reducido y su contexto de 262.144 tokens lo hacen útil como banco de pruebas para estudiar razonamiento multi-paso y planificación sobre interfaces.
- Despliegue en el borde: la cuantización Q4_K_M (0,51 GB) permite integrar el agente en entornos con poca memoria, incluidos dispositivos móviles o sistemas embebidos con llama.cpp.

## Benchmarks y rendimiento

La model card de la versión GGUF reporta métricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) medidas en NVIDIA H200 con llama.cpp. No se han publicado resultados de benchmarks de tareas (AndroidWorld u otros) en la información disponible para esta conversión GGUF.

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q2_K | 0,34 GB | 0,536734 | 64,08% | 0,706117 | 0,575063 | 63,85% |
| IQ3_M | 0,42 GB | 0,135497 | 79,42% | 0,163428 | 0,148101 | 80,64% |
| IQ4_XS | 0,46 GB | 0,068383 | 86,08% | 0,082904 | 0,083923 | 85,23% |
| IQ4_NL | 0,50 GB | 0,046938 | 88,28% | 0,056565 | 0,051812 | 87,55% |
| Q4_K_M | 0,51 GB | 0,043878 | 88,33% | 0,053341 | 0,047594 | 87,90% |
| Q5_K_M | 0,61 GB | 0,011791 | 93,52% | 0,014697 | 0,013062 | 93,79% |
| Q6_K | 0,66 GB | 0,005004 | 95,48% | 0,005927 | 0,005884 | 95,80% |
| Q8_0 | 0,81 GB | 0,002164 | 97,23% | 0,002476 | 0,002741 | 96,92% |

La model card incluye además una columna "Ans7" (respuestas correctas sobre 7) con valores de 4/7 a 6/7 según la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,34 GB (Q2_K) y 0,81 GB (Q8_0) para los pesos, más el proyector multimodal (`mmproj-BF16.gguf` o `mmproj-Q8_0.gguf`) y la caché KV del contexto utilizado.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones bajas con contexto moderado; el modelo base se evaluó en NVIDIA H200, pero su tamaño permite GPUs mucho más modestas.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en iGPU con suficiente memoria compartida para las cuantizaciones más pequeñas.
- Opciones de despliegue: llama.cpp (recomendado por el autor), llama-server, Ollama y cualquier runtime compatible con GGUF y proyectores multimodales. El comando de ejemplo es `llama-server -hf Xylolabs/Sico-GUI-0.8B-GGUF:Q4_K_M --mmproj mmproj-BF16.gguf --jinja`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-0.8B (esta ficha, GGUF) | 0,8B | 262.144 | MIT | GGUF | Agente GUI Android, cuantizado por Xylolabs |
| Sico-GUI-2B | 2B | no disponible | MIT | safetensors (no disponible en la información) | Misma familia, mayor tamaño |
| Sico-GUI-4B | 4B | no disponible | MIT | safetensors (no disponible en la información) | Misma familia, mayor tamaño |
| Sico-GUI-9B | 9B | no disponible | MIT | safetensors (no disponible en la información) | Misma familia, mayor tamaño |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. Las alternativas de otras familias de agentes GUI no están disponibles en la información consultada.

## Limitaciones y advertencias

- El modelo está especializado en Android y en interacción GUI; no es un modelo de propósito general y su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación de acciones: puede emitir taps o tipos sobre elementos inexistentes o mal identificados en la pantalla, especialmente con cuantizaciones agresivas (Q2_K muestra un acuerdo top-1 de solo 64,08% frente a BF16).
- Las cuantizaciones bajas (Q2_K, IQ3_M) degradan notablemente la fidelidad; para producción se recomienda Q5_K_M o superior.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe más allá de lo que herede del modelo base.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base Qwen3.5-0.8B y de los datos de entrenamiento antes de un uso comercial a gran escala.
- El uso de un agente que controla la interfaz del teléfono conlleva riesgos de seguridad y privacidad: puede interactuar con datos sensibles o ejecutar acciones no deseadas si no se supervisa.
- No se han publicado resultados de benchmarks de tareas (AndroidWorld) para esta conversión GGUF en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Familia Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Modelo Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico en GitHub: https://github.com/microsoft/Sico
- Harness del modelo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld (benchmark): https://github.com/google-research/androidworld
