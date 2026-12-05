# Xylolabs/Sico-GUI-9B-MLX-6bit

## Resumen

Sico-GUI-9B-MLX-6bit es una cuantizacion en 6 bits del modelo multimodal Sico-GUI-9B de Microsoft Research, publicada por Xylolabs en formato MLX para su ejecucion en hardware Apple Silicon. El modelo original es un agente GUI para Android que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma. Esta version cuantizada reduce el peso de 18 GB en BF16 a 8,19 GB manteniendo un 97,21% de acuerdo top-1 con la referencia completa.

El modelo base deriva de Qwen3.5-9B y se entrena mediante un bucle de co-evolucion datos-modelo a lo largo de siete rondas, en el que las trayectorias de interaccion generadas por el agente alimentan un grafo de maquinas de estados por aplicacion que produce nuevas tareas y datos de correccion. Con 9.400 millones de parametros y una ventana de contexto de 262.144 tokens, esta orientado a tareas de automatizacion movil de multiples pasos.

La relevancia de esta ficha radica en que permite ejecutar un agente GUI de 9B en un Mac con memoria unificada, algo inviable con los pesos completos en BF16 en la mayoria de equipos de consumo. La licencia MIT facilita su adopcion comercial, aunque la cuantizacion introduce una degradacion medible que conviene evaluar antes de desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), basado en Qwen3.5-9B |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (esta version); la familia incluye variantes de 3, 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repo | 8,2 GB (pesos 6 bits: 8,19 GB) |
| Encoder de vision | BF16 (sin cuantizar) |
| Metodo de cuantizacion | OBS full-H de dos pasadas con refit Gauss-Seidel |
| Modelo base | microsoft/Sico-GUI-9B (commit 39b3cf47132f) |
| Fecha de publicacion | 5 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo original es un transformer decoder-only multimodal que procesa como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos. Genera como salida un bloque de razonamiento, un resumen del paso y un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Deriva de Qwen3.5-9B y se entrena durante octubre y noviembre de 2026 en 8 GPU NVIDIA H20 durante 4,5 dias repartidos en siete rondas.

El entrenamiento sigue el paradigma de co-evolucion datos-modelo del proyecto Sico: en cada ronda, un modelo mas fuerte explora tareas y genera trayectorias que enriquecen el grafo de maquinas de estados de cada aplicacion, a partir del cual se sintetizan tareas de correccion y cobertura y datos de capacidad para la siguiente ronda. La cuantizacion de esta version aplica un metodo OBS de dos pasadas con refit Gauss-Seidel, manteniendo el encoder de vision en BF16 para preservar la calidad de la representacion visual.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre capturas de pantalla de Android.
- Percepcion visual: interpretacion de la interfaz de usuario a partir de imagenes.
- Emision de acciones estructuradas: tap, type, scroll, navigate y answer en formato JSON con etiquetas XML.
- Razonamiento de multiples pasos con resumen de estado entre acciones.
- Tool calling / function calling mediante el bloque de accion estructurado.
- Comportamiento agentico end-to-end: planificacion y ejecucion de tareas completas en el telefono.
- Capacidad de respuesta directa al usuario (accion answer) cuando la tarea no requiere interaccion con la UI.
- Ventana de contexto larga de 262.144 tokens para historiales extensos de pasos y resumenes.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recorrer flujos de UI de forma autonoma emitiendo taps y scrolls, lo que permite generar pruebas de regresion a partir de descripciones en lenguaje natural.
- Asistentes de accesibilidad: un usuario con dificultades motoras describe una tarea y el agente la ejecuta sobre la pantalla, apoyandose en la ventana de 262.144 tokens para mantener el contexto de pasos previos.
- RPA movil en empresas: automatizacion de procesos repetitivos (rellenar formularios, consultar estados, navegar entre apps) sin necesidad de scripts especificos por aplicacion.
- Extraccion de datos de interfaces: el agente navega hasta una pantalla concreta y responde con la informacion solicitada mediante la accion answer, util para monitorizacion de precios o inventarios.
- Generacion de datos de entrenamiento para agentes GUI: al ejecutarse en local sobre Apple Silicon, permite recopilar trayectorias a bajo coste para alimentar el bucle de co-evolucion.
- Prototipado en estaciones de trabajo Mac: desarrolladores que iteran sobre prompts y flujos de agente sin acceso a GPU NVIDIA pueden validar comportamiento con esta version de 8,19 GB.
- Investigacion en agentes multimodales: la licencia MIT y el formato MLX facilitan experimentos reproducibles y comparaciones con la referencia BF16.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 en GPU completa (control de auto-KL de 0,000000). No se han publicado resultados de benchmarks de tareas (AndroidWorld) para esta version cuantizada en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3 bits | 5,89 GB | 0,084763 | 86,85% | 0,089093 | 0,080437 | 87,86% |
| 4 bits | 6,57 GB | 0,027531 | 92,18% | 0,026796 | 0,026708 | 92,83% |
| 6 bits | 8,19 GB | 0,003467 | 97,21% | 0,002962 | 0,003047 | 97,55% |
| 8 bits | 10,43 GB | 0,001109 | 98,39% | 0,001074 | 0,000842 | 98,60% |

Del modelo base, la model card reporta la tasa de exito en AndroidWorld (116 tareas):

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 8,19 GB solo para los pesos en 6 bits; con cache KV para contexto largo la huella crece de forma significativa (la ventana maxima de 262.144 tokens requiere varios GB adicionales).
- Hardware objetivo: Apple Silicon con memoria unificada (M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max). Un equipo con 16 GB unificados puede cargar el modelo con contexto moderado; 24 GB o mas es recomendable para contexto largo.
- GPU NVIDIA: esta version en formato MLX no esta pensada para CUDA; para A100, H100 o RTX 4090 conviene usar los pesos originales en BF16 con vLLM 0.24.0 y Transformers 5.12.
- Opciones de despliegue: runtime MLX (libreria mlx); el modelo base documenta vLLM 0.24.0. No se indica soporte de llama.cpp, Ollama ni TGI para esta version.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (TSR) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Sico-GUI-9B-MLX-6bit | 9,4B | 262.144 | no disponible (base: 61,5%) | MIT | MLX safetensors 6 bits |
| Sico-GUI-9B (BF16) | 9B | 262.144 | 61,5% | MIT | safetensors BF16 |
| Sico-GUI-4B | 4B | no disponible | 54,3% | MIT | safetensors |
| Sico-GUI-2B | 2B | no disponible | 41,1% | MIT | safetensors |

La comparativa con agentes GUI de otros fabricantes (por ejemplo, familias basadas en Qwen-VL o Gemini) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una divergencia KL de 0,003467 frente a BF16 y un 2,79% de desacuerdo top-1; en tareas de agente, un solo paso erroneo puede invalidar la tarea completa, por lo que conviene validar la tasa de exito real en AndroidWorld antes de produccion.
- El modelo esta especializado en Android; no se garantiza su comportamiento en iOS, escritorio u otras plataformas.
- No se documentan los idiomas soportados; la model card no especifica cobertura multilingue.
- Riesgo de alucinacion en la interpretacion de capturas ambiguas o con cambios dinamicos de UI; el agente puede emitir acciones sobre elementos inexistentes.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- El contexto maximo de 262.144 tokens exige memoria adicional considerable; en equipos con 16 GB unificados habra que limitar la ventana practica.
- Aunque la licencia es MIT, el uso comercial de un agente que opera cuentas y datos de terceros requiere cumplir las condiciones de servicio de las aplicaciones objetivo.
- El modelo se publico en diciembre de 2026; su ecosistema de herramientas y su validacion independiente son todavia limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Codigo del harness de evolucion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
