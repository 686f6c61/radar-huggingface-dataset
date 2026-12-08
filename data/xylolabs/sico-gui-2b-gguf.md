# Xylolabs/Sico-GUI-2B-GGUF

## Resumen

Sico-GUI-2B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Sico-GUI-2B, desarrollado por Microsoft Sico y convertido por Xylolabs. Se trata de un agente de interfaz gráfica (GUI agent) especializado en Android que observa la pantalla del dispositivo mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. El modelo base parte de Qwen3.5-2B y ha sido afinado a lo largo de siete rondas de un proceso de coevolución datos-modelo.

La relevancia de esta publicación radica en dos aspectos. Por un lado, el modelo original explora una metodología de "Data-Model Co-Evolution" en la que las interacciones del agente generan nuevos datos de entrenamiento que refinan el modelo en rondas sucesivas. Por otro, esta versión GGUF de Xylolabs aplica una técnica de cuantización basada en Full-Hessian Block-OBS combinada con GPTQ intra-bloque, publicando métricas de divergencia KL frente a la referencia BF16 en GPU completa, lo que permite evaluar con rigor la pérdida de precisión por cuantización.

El modelo tiene 1.881.825.088 parámetros (~2B), una longitud de contexto de 262.144 tokens y licencia MIT, lo que facilita su uso comercial y su despliegue en entornos de investigación sobre automatización de dispositivos móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto) |
| Parametros totales | 1.881.825.088 (~2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q2_K, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (proyector multimodal en BF16 y Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con mmproj-BF16.gguf y mmproj-Q8_0.gguf) |

## Arquitectura y entrenamiento

Sico-GUI-2B es un modelo multimodal decoder-only que recibe como entrada la tarea del usuario en texto, una captura de pantalla del dispositivo y resúmenes de los pasos previos, y produce un bloque de razonamiento seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. Está afinado a partir de Qwen3.5-2B y se entrenó entre octubre y diciembre de 2026 sobre 8 GPUs NVIDIA H20 durante 3,2 días en total a lo largo de siete rondas.

La innovación metodológica principal es la coevolución datos-modelo: en cada ronda, un modelo más fuerte explora el entorno y genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación, produciendo nuevas tareas y datos de entrenamiento para la ronda siguiente. Paralelamente, el modelo se afina sobre los datos acumulados. La versión GGUF de Xylolabs se generó con una técnica de cuantización Full-Hessian Block-OBS más GPTQ intra-bloque, y se publican métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en GPU completa, con un control de auto-KL de 0,000000.

## Capacidades

- Comprensión de capturas de pantalla de Android como entrada visual.
- Generación de acciones estructuradas de interfaz: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con resumen de pasos previos para mantener el estado de la tarea.
- Emisión de bloques de razonamiento y de llamada a herramienta en formato JSON etiquetado en XML.
- Ejecución de tareas de extremo a extremo en aplicaciones Android.
- Soporte de contexto largo (262.144 tokens) para trayectorias extensas.
- Capacidades conversacionales según la etiqueta del repositorio.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de pruebas de interfaz en Android: el modelo puede ejecutar secuencias de acciones sobre capturas de pantalla para validar flujos de usuario en pipelines de QA, sustituyendo scripts frágiles basados en coordenadas por acciones semánticas.
- Asistentes de accesibilidad: interpretar la pantalla y ejecutar acciones en nombre de usuarios con dificultades motoras, emitiendo taps y escritura de forma estructurada.
- RPA móvil en empresas: completar tareas repetitivas en aplicaciones corporativas (rellenar formularios, navegar menús) mediante el bucle observación-acción con resúmenes de estado.
- Investigación en agentes GUI: servir como modelo de referencia de 2B para experimentos de coevolución datos-modelo y comparación con las variantes de 0.8B, 4B y 9B de la familia.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones Q2_K (0,81 GB) e IQ3_M (1,04 GB) permiten ejecutar el agente en hardware modesto manteniendo un acuerdo top-1 del 70,90% y 84,62% respectivamente.
- Generación de datos sintéticos de interacción: usar el agente para producir trayectorias que alimenten el State Machine Graph de aplicaciones y generen nuevas tareas de entrenamiento.
- Prototipado de asistentes de atención al cliente dentro de apps móviles: el modelo puede responder preguntas (acción answer) y navegar la interfaz para resolver consultas multi-turno.

## Benchmarks y rendimiento

Métricas de cuantización publicadas por Xylolabs frente a la referencia BF16 en GPU completa (control de auto-KL 0,000000):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 0,81 GB | 0,357883 | 70,90% | 0,508826 | 0,342310 | 72,34% | 5/7 |
| IQ3_M | 1,04 GB | 0,084936 | 84,62% | 0,114182 | 0,086560 | 84,42% | 6/7 |
| IQ4_XS | 1,11 GB | 0,044363 | 88,95% | 0,067400 | 0,047889 | 88,94% | 6/7 |
| IQ4_NL | 1,23 GB | 0,030678 | 90,86% | 0,046868 | 0,031341 | 90,56% | 6/7 |
| Q4_K_M | 1,23 GB | 0,026833 | 91,22% | 0,042757 | 0,027232 | 91,23% | 6/7 |
| Q5_K_M | 1,49 GB | 0,008156 | 95,02% | 0,012730 | 0,007880 | 95,38% | 6/7 |
| Q6_K | 1,64 GB | 0,003654 | 96,33% | 0,005114 | 0,003739 | 96,55% | 6/7 |
| Q8_0 | 2,01 GB | 0,001676 | 97,54% | 0,002638 | 0,001901 | 97,36% | 6/7 |

Los resultados de tasa de éxito en tareas del benchmark del modelo original (evaluación en Android) no están completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q2_K, 1,3 GB con Q4_K_M, 1,7 GB con Q6_K y 2,2 GB con Q8_0, más el proyector multimodal (BF16 o Q8_0) y el contexto KV cache.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente para las cuantizaciones bajas; para contexto largo de 262.144 tokens se requiere memoria adicional significativa para la caché KV.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 y equivalentes; también en GPUs integradas con suficiente memoria compartida para cuantizaciones Q2_K e IQ3_M.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF que soporten el modelo base microsoft/Sico-GUI-2B y el proyector multimodal.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sico-GUI-2B-GGUF (Xylolabs) | ~2B | 262.144 | MIT | GGUF cuantizado |
| Sico-GUI-0.8B (Microsoft) | 0,8B | no disponible | MIT | Hugging Face |
| Sico-GUI-4B (Microsoft) | 4B | no disponible | MIT | Hugging Face |
| Sico-GUI-9B (Microsoft) | 9B | no disponible | MIT | Hugging Face |

La comparación con modelos de otras familias orientados a agentes GUI no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en Android; su comportamiento en otras plataformas (iOS, escritorio) no está validado.
- Las cuantizaciones bajas (Q2_K, IQ3_M) muestran una degradación notable: Q2_K baja al 70,90% de acuerdo top-1 y solo resuelve 5 de 7 tareas Ans7, frente al 97,54% de Q8_0.
- Riesgo de alucinación en la interpretación de capturas de pantalla y en la generación de acciones, especialmente con cuantizaciones agresivas.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingüe uniforme.
- El contexto de 262.144 tokens requiere memoria considerable para la caché KV en despliegues locales.
- Aunque la licencia es MIT, conviene revisar los términos del modelo base Qwen3.5-2B y de Microsoft Sico-GUI-2B para uso comercial en producción.
- Los datos de benchmarks de tareas del modelo original no están completos en la información disponible, por lo que la evaluación de éxito en tareas reales queda pendiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Harness de evolución: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
