# Xylolabs/Sico-GUI-9B-GGUF

## Resumen

Sico-GUI-9B es un agente multimodal especializado en la automatización de interfaces gráficas de Android, desarrollado por Microsoft Research dentro del proyecto Sico. El modelo observa la pantalla del dispositivo mediante capturas de imagen y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo en nombre del usuario. Está afinado a partir de Qwen3.5-9B y forma parte de una familia que incluye variantes de 0,8B, 2B y 4B.

La innovación central del proyecto es el enfoque de co-evolución datos-modelo: cada ronda de entrenamiento genera nuevas trayectorias de interacción que enriquecen el grafo de estados de cada aplicación y producen datos de entrenamiento adicionales para la siguiente iteración. El modelo se entrenó a lo largo de siete rondas, entre octubre y noviembre de 2026, con un cómputo total de 4,5 días sobre 8 GPU NVIDIA H20.

Esta ficha describe la versión cuantizada en GGUF publicada por Xylolabs, que permite ejecutar el modelo con llama.cpp tanto en CPU como en GPU, incluyendo el proyector multimodal (mmproj) necesario para el procesamiento de imágenes. El modelo base se publicó el 4 de diciembre de 2026 bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (imagen + texto → texto) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, IQ3_XS, Q3_K_M, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (OBS/GPTQ), mas mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj |
| Modelo base | microsoft/Sico-GUI-9B (a su vez afinado desde Qwen/Qwen3.5-9B) |
| Entradas | Tarea del usuario (texto), captura de pantalla actual, resúmenes de pasos previos |
| Salidas | Bloque de razonamiento y resumen de paso, seguido de un bloque tool-call con accion JSON etiquetada en XML |
| Periodo de entrenamiento | octubre 2026 – noviembre 2026 |
| Computo de entrenamiento | 8 × NVIDIA H20, 4,5 dias en total sobre 7 rondas |
| Fecha de publicacion | 4 de diciembre de 2026 |
| Tamano del repo | 63,7 GB |

## Arquitectura y entrenamiento

Sico-GUI-9B es un modelo decoder-only multimodal que procesa simultáneamente texto e imágenes: recibe la tarea del usuario, la captura de pantalla actual y resúmenes de los pasos anteriores, y emite un bloque de razonamiento seguido de una llamada a herramienta con una acción JSON etiquetada en XML. Está construido sobre Qwen3.5-9B y afinado específicamente para el dominio de automatización de GUI en Android.

El entrenamiento sigue el paradigma de co-evolución datos-modelo del proyecto Sico. En cada una de las siete rondas, un modelo más potente explora nuevas trayectorias que enriquecen el grafo de estados (State Machine Graph) de cada aplicación, generando nuevas tareas y ejemplos de entrenamiento que alimentan la ronda siguiente. Este bucle cerrado permite que datos y modelo mejoren de forma conjunta. El cómputo total fue de 4,5 días sobre 8 GPU NVIDIA H20. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

La versión GGUF de Xylolabs aplica cuantización con OBS/GPTQ sobre los pesos originales, e incluye los proyectores multimodales mmproj-BF16.gguf y mmproj-Q8_0.gguf necesarios para el procesamiento de imágenes en llama.cpp.

## Capacidades

- Comprensión de capturas de pantalla de Android y razonamiento sobre el estado de la interfaz.
- Generación de acciones estructuradas de GUI: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con resúmenes de pasos previos para mantener el contexto de la tarea.
- Tool calling mediante bloques XML con acciones JSON.
- Ejecución de tareas de extremo a extremo en aplicaciones Android.
- Capacidad multimodal imagen-texto a texto (pipeline image-text-to-text).
- Ventana de contexto de 262.144 tokens para tareas largas y múltiples pasos.
- Modo conversacional según las etiquetas del repositorio.
- Soporte de etiquetas think para bloques de razonamiento (según el formato de salida descrito).

## Casos de uso

- Automatización de pruebas de interfaz en Android: el modelo puede recorrer aplicaciones emitiendo acciones estructuradas y verificar flujos de usuario de extremo a extremo, reduciendo la necesidad de scripts manuales de UI testing.
- Asistentes de accesibilidad: interpretar la pantalla y ejecutar acciones en nombre de usuarios con dificultades motoras o visuales, traduciendo instrucciones en lenguaje natural en secuencias de tap, type y scroll.
- RPA móvil en empresas: automatizar tareas repetitivas en aplicaciones Android (rellenar formularios, navegar menús, extraer datos) con un agente que razona sobre capturas de pantalla en lugar de depender de coordenadas fijas.
- Agentes de soporte técnico guiado: acompañar al usuario paso a paso en la resolución de problemas dentro de una aplicación, observando la pantalla y sugiriendo o ejecutando la siguiente acción.
- Investigación en agentes autónomos: servir como banco de pruebas para estudiar co-evolución datos-modelo y planificación multi-paso en entornos GUI, gracias a su contexto de 262.144 tokens y su formato de salida estructurado.
- Despliegue local en dispositivos o estaciones de trabajo: las cuantizaciones GGUF desde IQ2_M (3,52 GB) hasta Q8_0 (9,53 GB) permiten ejecutar el agente en hardware de consumo o en entornos sin GPU dedicada mediante llama.cpp.
- Generación de datos sintéticos de interacción: usar el modelo para producir trayectorias etiquetadas sobre aplicaciones que alimenten posteriores rondas de entrenamiento o evaluación de otros agentes.

## Benchmarks y rendimiento

La model card de la versión GGUF publica métricas de fidelidad de cuantización medidas sobre NVIDIA H200 con llama.cpp (`-ngl 99`) frente a BF16, sobre WikiText-2, chat y texto reservado (held-out). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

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

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo de cuantización más el proyector multimodal (mmproj-BF16 o mmproj-Q8_0) y el contexto. Con Q4_K_M (5,79 GB) más mmproj, cabe en GPU de 8 GB; con Q8_0 (9,53 GB) se requiere al menos 12-16 GB.
- GPU recomendadas: para cuantizaciones altas y contexto largo, A100 o H100; para cuantizaciones medias, RTX 4090, RTX 4080 o RTX 3090. La model card cita mediciones sobre NVIDIA H200.
- Cabe en GPU de consumo: sí, con cuantizaciones desde IQ2_M hasta Q5_K_M en tarjetas de 8-12 GB; Q6_K y Q8_0 requieren 12-16 GB.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj` y `--jinja`), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de la misma categoría en la información disponible. Como referencia interna, la familia Sico-GUI incluye variantes de 0,8B, 2B y 4B con la misma arquitectura y enfoque de entrenamiento, pero la model card no aporta datos comparativos de rendimiento entre ellas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sico-GUI-9B | 9B | 262.144 | MIT | Hugging Face (original y GGUF) |
| Sico-GUI-4B | 4B | no disponible | MIT | Hugging Face |
| Sico-GUI-2B | 2B | no disponible | MIT | Hugging Face |
| Sico-GUI-0.8B | 0,8B | no disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado en GUI de Android; su rendimiento fuera de ese dominio (texto general, otras plataformas) no está documentado y probablemente sea limitado.
- Riesgo de alucinación en la interpretación de capturas de pantalla: puede identificar mal elementos de la interfaz o emitir acciones incorrectas sobre la pantalla.
- No se especifican los idiomas soportados; la cobertura multilingüe es desconocida.
- Las acciones generadas (tap, type, etc.) pueden tener efectos irreversibles en el dispositivo; se recomienda supervisión humana en producción.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que limita la evaluación de riesgos.
- Las cuantizaciones bajas (IQ2_M, IQ3_XXS) degradan notablemente la fidelidad (top-1 de 80,67% y 86,21% frente a BF16); para uso en producción se recomiendan Q4_K_M o superiores.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propias condiciones que conviene revisar.
- El contexto de 262.144 tokens es teórico; el rendimiento real con contextos muy largos en llama.cpp puede degradarse y consumir grandes cantidades de memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sico-GUI-9B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Familia Sico-GUI (coleccion): https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub de Sico: https://github.com/microsoft/Sico
- Harness de evolucion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Benchmarks completos: https://huggingface.co/Xylolabs/Sico-GUI-9B-GGUF/blob/main/BENCHMARKS.md
