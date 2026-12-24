# Xylolabs/Sico-GUI-9B-MLX-3bit

## Resumen

Sico-GUI-9B-MLX-3bit es una cuantizacion en 3 bits en formato MLX del modelo multimodal microsoft/Sico-GUI-9B, publicada por Xylolabs. El modelo original es un agente GUI para Android desarrollado por Microsoft Sico, disenado para observar la pantalla del telefono mediante capturas y emitir acciones estructuradas (tap, type, scroll, navigate, answer) que completan tareas de extremo a extremo.

La version cuantizada reduce el peso del repositorio a 5,89 GB, lo que facilita su ejecucion en equipos Apple Silicon mediante mlx-lm y mlx-vlm. El codificador de vision se mantiene en BF16, mientras que los pesos del modelo de lenguaje se comprimen a 3 bits usando cuantizacion OBS. El modelo base tiene 9B parametros y una ventana de contexto de 262.144 tokens, y se distribuye bajo licencia MIT.

Su relevancia actual radica en que permite ejecutar localmente un agente GUI multimodal de 9B con un consumo de memoria reducido, manteniendo la capacidad de razonamiento y llamada a herramientas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (imagen + texto -> texto), familia qwen3_5 |
| Parametros totales | 9B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (modelo base) |
| Tipos de cuantizacion | 3 bits (MLX, cuantizacion OBS); el codificador de vision permanece en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-9B es un transformer multimodal decoder-only derivado de Qwen3.5-9B. Recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento seguido de una llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 4,5 dias, distribuidos en siete rondas de co-evolucion datos-modelo: cada ronda genera trayectorias que actualizan un grafo de maquinas de estados (SMG) por aplicacion y producen nuevas tareas y datos de correccion para la siguiente ronda.

La cuantizacion a 3 bits de esta ficha fue realizada por Xylolabs con OBS (Optimization-Based Quantization) sobre el checkpoint `39b3cf47132f` del modelo base, manteniendo el codificador de vision en BF16 para preservar la calidad de la percepcion visual. Existen tambien versiones de 4, 6 y 8 bits publicadas por el mismo autor.

## Capacidades

- Agente GUI para Android: observa capturas de pantalla y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer).
- Razonamiento multimodal: genera un bloque de razonamiento y un resumen de paso antes de la accion.
- Llamada a herramientas (tool calling): emite acciones en JSON etiquetadas en XML.
- Razonamiento multi-paso: gestiona tareas de extremo a extremo con contexto de hasta 262.144 tokens.
- Procesamiento de imagen y texto: pipeline image-text-to-text.
- Conversacional: etiqueta conversational en el modelo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de prueba sobre emuladores o dispositivos reales interpretando capturas de pantalla y emitiendo acciones, lo que reduce el mantenimiento de scripts fragiles basados en selectores.
- Asistentes personales en movil: integrado en un agente local, puede completar tareas cotidianas como configurar ajustes, navegar por menus o rellenar formularios a partir de instrucciones en lenguaje natural.
- Ejecucion local en Apple Silicon: gracias a la cuantizacion de 3 bits y al formato MLX, puede desplegarse en un Mac con memoria unificada moderada usando mlx-lm y mlx-vlm, sin depender de la nube.
- Investigacion en agentes GUI: sirve como punto de partida para experimentos de co-evolucion datos-modelo o para evaluar tecnicas de cuantizacion en modelos multimodales de 9B.
- Evaluacion comparativa de cuantizacion: al existir versiones de 3, 4, 6 y 8 bits del mismo modelo, permite medir el impacto de la precision en la tasa de exito de tareas GUI.
- Prototipado de agentes con tool calling: su salida estructurada en JSON facilita la integracion en pipelines de orquestacion que requieran acciones verificables y auditables.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base Sico-GUI-9B en AndroidWorld (116 tareas), no a la version cuantizada a 3 bits. No se han publicado resultados de benchmarks especificos para esta cuantizacion en la informacion disponible.

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

Tasa de exito (%) en AndroidWorld; media de tres ejecuciones del checkpoint final.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,89 GB en 3 bits, por lo que se requiere al menos ese espacio mas overhead de ejecucion (estimacion no verificada).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para alojar los pesos y el codificador de vision en BF16; el modelo base se evaluo con vLLM 0.24.0 sobre GPU NVIDIA.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada adecuada; en GPU NVIDIA consumer depende de la VRAM disponible, no confirmado.
- Opciones de despliegue: mlx-lm y mlx-vlm (formato nativo MLX); el modelo base usa vLLM 0.24.0 con Transformers 5.12.1.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld TSR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B-MLX-3bit | 9B (3 bits) | 262.144 | no disponible (cuantizado) | MIT | Hugging Face |
| Sico-GUI-9B (base) | 9B | 262.144 | 61,5% | MIT | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | 54,3% | MIT | Hugging Face |
| Sico-GUI-2B | 2B | no disponible | 41,1% | MIT | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 3 bits puede degradar la precision respecto al modelo base; no hay benchmarks publicados para esta version.
- El modelo esta especializado en GUI de Android; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la generacion de acciones, especialmente con interfaces no vistas durante el entrenamiento.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los avisos del modelo base.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El codificador de vision en BF16 incrementa el consumo de memoria respecto a una cuantizacion completa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Version 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Version 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Version 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-3bit/
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Codigo Harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
