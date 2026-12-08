# Xylolabs/Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Sico-GUI-4B desarrollado por Microsoft Sico, un agente de interfaz gráfica (GUI) especializado en Android. El modelo observa la pantalla del teléfono mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Está afinado a partir de Qwen3.5-4B mediante siete rondas de un proceso de coevolución datos-modelo que Microsoft denomina Data-Model Co-Evolution.

La relevancia de esta publicación de Xylolabs radica en que ofrece los pesos del modelo original en múltiples niveles de cuantización GGUF (desde IQ2_M de 1,58 GB hasta Q8_0 de 4,48 GB), junto con los proyectores multimodales mmproj en BF16 y Q8_0. Esto permite ejecutar un agente GUI de 4B parámetros en hardware de consumo, algo inviable con los pesos originales en precisión completa.

El modelo cuenta con 4.205.751.296 parámetros totales y una ventana de contexto de 262.144 tokens, lo que le permite mantener el historial completo de interacciones con la pantalla a lo largo de tareas largas. La licencia es MIT, tanto para el modelo base como para esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, IQ3_XS, Q3_K_M, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Sico-GUI-4B es un modelo multimodal decoder-only que procesa como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos, y genera como salida un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. Está afinado a partir de Qwen/Qwen3.5-4B y se entrenó entre octubre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 3,4 días en total a lo largo de siete rondas.

La innovación principal es el bucle de coevolución datos-modelo: en cada ronda, un modelo más fuerte explora nuevas trayectorias que enriquecen el grafo de máquina de estados (State Machine Graph, SMG) de cada aplicación, generando más tareas y datos de entrenamiento para la ronda siguiente. El modelo forma parte de la familia Sico-GUI, que incluye variantes de 0,8B, 2B, 4B y 9B. La conversión de Xylolabs emplea una técnica de cuantización Full-Hessian Block-OBS combinada con GPTQ intra-bloque, con métricas de divergencia KL medidas contra la referencia BF16 completa en GPU.

## Capacidades

- Percepción visual de capturas de pantalla de Android para interpretar el estado de la interfaz.
- Generación de acciones estructuradas: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con bloque de pensamiento y resumen de cada paso antes de emitir la acción.
- Llamada a herramientas mediante bloques JSON etiquetados en XML.
- Gestión de tareas de extremo a extremo en aplicaciones Android sin intervención humana.
- Ventana de contexto de 262.144 tokens para mantener historiales largos de interacción.
- Capacidades conversacionales según la etiqueta del repositorio.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas repetitivas en Android: el modelo puede encadenar acciones sobre la interfaz (abrir una app, rellenar un formulario, enviar un mensaje) observando capturas en cada paso, gracias a su contexto de 262.144 tokens que conserva el historial completo.
- Testing automatizado de aplicaciones móviles: integrado en pipelines de CI, el modelo puede recorrer flujos de usuario y verificar que la interfaz responde según lo esperado, emitiendo acciones estructuradas verificables.
- Asistencia a usuarios con dificultades de accesibilidad: el agente interpreta la pantalla y ejecuta acciones en nombre del usuario, traduciendo una tarea en lenguaje natural a una secuencia de toques y escritura.
- Extracción de datos de aplicaciones sin API: cuando una app no expone interfaz programática, el modelo puede navegar por ella y responder preguntas (acción answer) con la información visible en pantalla.
- Despliegue en dispositivos de gama media: con cuantizaciones IQ3 o Q4 (entre 1,9 y 2,7 GB) el modelo cabe en memoria de móviles y equipos con recursos limitados, manteniendo una fidelidad top-1 superior al 90 % en IQ4_XS.
- Investigación en agentes GUI: al estar bajo licencia MIT y disponible en GGUF, sirve como base reproducible para experimentar con bucles de coevolución datos-modelo o para comparar estrategias de cuantización en tareas de agente visual.
- Prototipado rápido en local: con llama.cpp u Ollama y una GPU de consumo, un desarrollador puede validar flujos de automatización Android sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

Las métricas publicadas por Xylolabs miden la fidelidad de cada cuantización frente a la referencia BF16 completa en GPU (control de auto-KL 0.000000). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 1,58 GB | 0,323347 | 72,92 % | 0,326866 | 0,302638 | 75,40 % | 5/7 |
| IQ3_XXS | 1,90 GB | 0,147295 | 81,84 % | 0,162959 | 0,136951 | 83,37 % | 7/7 |
| IQ3_XS | 1,97 GB | 0,132618 | 82,78 % | 0,146472 | 0,121225 | 84,30 % | 6/7 |
| Q3_K_M | 2,07 GB | 0,102208 | 84,76 % | 0,114052 | 0,097359 | 85,22 % | 6/7 |
| IQ3_M | 2,26 GB | 0,082597 | 86,00 % | 0,097127 | 0,075497 | 86,96 % | 6/7 |
| IQ4_XS | 2,43 GB | 0,036981 | 90,90 % | 0,047838 | 0,034470 | 91,13 % | 6/7 |
| IQ4_NL | 2,71 GB | 0,031695 | 91,78 % | 0,036927 | 0,026775 | 92,22 % | 6/7 |
| Q4_K_M | 2,73 GB | 0,027114 | 92,21 % | 0,032966 | 0,023646 | 92,85 % | 6/7 |
| Q5_K_M | 3,28 GB | 0,007478 | 95,94 % | 0,014745 | 0,006645 | 96,08 % | 6/7 |
| Q6_K | 3,68 GB | 0,003774 | 97,18 % | 0,006540 | 0,002962 | 97,12 % | 6/7 |
| Q8_0 | 4,48 GB | 0,001720 | 98,13 % | 0,004830 | 0,001417 | 98,23 % | 6/7 |

## Requisitos de hardware

- VRAM estimada: entre 1,6 GB (IQ2_M) y 4,5 GB (Q8_0) solo para los pesos; hay que sumar el proyector multimodal mmproj (BF16 o Q8_0) y la caché KV, que con 262.144 tokens de contexto puede crecer de forma significativa.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones bajas; una RTX 3060 de 12 GB o RTX 4090 permite ejecutar Q8_0 con holgura y contexto amplio. Para el modelo base en BF16 (no esta conversión) se necesitarían alrededor de 8-9 GB.
- Cabe en GPU de consumo: sí, desde una GTX 1660 de 6 GB con IQ3 hasta una RTX 4090 con Q8_0.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y runtimes compatibles con modelos GGUF multimodales que soporten microsoft/Sico-GUI-4B. El repositorio incluye los proyectores mmproj necesarios para la parte visual.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Sico-GUI-4B-GGUF (este) | 4,2 B | 262.144 | MIT | GGUF | Agente GUI Android, cuantizado por Xylolabs |
| Sico-GUI-9B | 9 B (aprox.) | no disponible | MIT | safetensors | Misma familia, mayor tamaño; requiere más VRAM |
| Sico-GUI-2B | 2 B (aprox.) | no disponible | MIT | safetensors | Misma familia, menor tamaño; menor capacidad |
| Qwen3.5-4B | 4 B (aprox.) | no disponible | no disponible | safetensors | Modelo base del que deriva Sico-GUI-4B; no especializado en GUI |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en automatización de interfaz Android; su uso fuera de ese dominio no está validado y probablemente degrade su rendimiento.
- Riesgo de alucinación en la interpretación de capturas de pantalla: puede emitir acciones sobre elementos que no existen o malinterpretar el estado de la interfaz, especialmente con cuantizaciones bajas (IQ2_M baja al 72,92 % de top-1).
- Las cuantizaciones por debajo de Q4 pierden fidelidad de forma notable; para producción se recomienda Q5_K_M o superior si el hardware lo permite.
- El contexto de 262.144 tokens implica un consumo de memoria elevado en la caché KV; en dispositivos con poca VRAM habrá que limitar la longitud efectiva del contexto.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento correcto en castellano u otros idiomas distintos del inglés sin validación previa.
- Aunque la licencia es MIT y permite uso comercial, la conversión GGUF la realiza un tercero (Xylolabs); conviene verificar la procedencia y las condiciones del modelo base microsoft/Sico-GUI-4B antes de desplegar en producción.
- No se han publicado benchmarks estándar de capacidad (razonamiento, código, matemáticas) en la información disponible, por lo que la evaluación debe hacerse sobre tareas GUI reales.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/Xylolabs/Sico-GUI-4B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/microsoft/Sico-GUI-4B
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub de Sico: https://github.com/microsoft/Sico
- Código del harness de evolución: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación de Microsoft Research sobre evolución agéntica: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Repositorio de la herramienta de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
