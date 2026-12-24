# Xylolabs/Sico-GUI-9B-MLX-6bit

## Resumen

Sico-GUI-9B-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo multimodal Sico-GUI-9B de Microsoft Research, un agente GUI disenado para Android. El modelo original parte de Qwen3.5-9B y se ha afinado a lo largo de siete rondas de "co-evolucion datos-modelo", un bucle cerrado en el que las trazas de interaccion del agente alimentan nuevos datos de entrenamiento para la siguiente ronda.

La variante publicada por Xylolabs convierte los pesos a formato MLX con cuantizacion de 6 bits mediante OBS, manteniendo el codificador visual en BF16, para su uso con `mlx-lm` y `mlx-vlm` en hardware Apple. El repositorio ocupa 8,19 GB, frente a los 10,43 GB de la variante de 8 bits y los 5,89 GB de la de 3 bits.

El interes practico de esta ficha radica en que permite ejecutar localmente en un Mac un agente GUI de 9B con ventana de contexto de 262.144 tokens, pensado para interpretar capturas de pantalla y emitir acciones estructuradas (tap, type, scroll, navigate, answer) sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto -> texto) |
| Parametros totales | 9B (etiqueta nominal; el recuento no ha sido verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (MLX, cuantizacion OBS); codificador visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Sico-GUI-9B es un modelo decoder-only multimodal de 9B parametros obtenido por ajuste fino de Qwen3.5-9B. Toma como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y produce un bloque de razonamiento y resumen del paso seguido de una llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento se llevo a cabo entre octubre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 4,5 dias repartidos en siete rondas.

La innovacion central es el esquema de co-evolucion datos-modelo: en cada ronda un modelo mas fuerte explora el entorno, genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion y producen nuevas tareas y datos de correccion y cobertura para la ronda siguiente. No se detalla en la informacion disponible la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La cuantizacion de Xylolabs aplica OBS a 6 bits sobre los pesos del modelo base, dejando el codificador visual en BF16.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre capturas de pantalla.
- Agente GUI para Android: emite acciones estructuradas tap, type, scroll, navigate y answer.
- Salida en formato de bloque de razonamiento seguido de llamada a herramienta con JSON etiquetado en XML.
- Razonamiento multi-paso con resumenes de pasos previos como contexto.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Soporte de tool calling mediante el esquema JSON/XML de acciones.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de pensamiento explicito (bloque de razonamiento previo a la accion).

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo observa la captura actual y emite la siguiente accion, permitiendo recorrer flujos de interfaz sin scripts grabados, gracias a la ventana de 262.144 tokens que conserva el historial completo de pasos.
- Asistentes de accesibilidad en movil: interpreta la pantalla y ejecuta tareas del usuario mediante acciones estructuradas, con el bloque de razonamiento como traza auditable de cada decision.
- Agentes de automatizacion de tareas repetitivas en dispositivo: rellenar formularios, navegar entre pantallas y responder, encadenando llamadas a herramienta paso a paso.
- Evaluacion y benchmarking de agentes GUI: servir como modelo de referencia local para comparar tasas de exito en tareas de AndroidWorld frente a otros agentes.
- Investigacion en co-evolucion datos-modelo: usar el modelo como generador de trayectorias para enriquecer grafos de estados de aplicaciones y sintetizar datos de entrenamiento.
- Prototipado en Mac sin GPU dedicada: la variante MLX de 6 bits (8,19 GB) permite ejecutar el agente con `mlx-lm` y `mlx-vlm` en hardware Apple, reduciendo la barrera para experimentar con agentes GUI.
- Generacion de datos de correccion: a partir de trayectorias fallidas, el modelo puede proponer tareas de correccion dentro del bucle de evolucion de datos.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo base Sico-GUI-9B en AndroidWorld (116 tareas), con tasa de exito en porcentaje y media de tres ejecuciones:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado en la informacion disponible resultados de benchmarks especificos para la variante MLX de 6 bits; los resultados de la tabla corresponden al checkpoint de Sico-GUI-9B evaluado con vLLM 0.24.0 y Transformers 5.12.1.

## Requisitos de hardware

- VRAM/espacio de pesos estimado: 8,19 GB para la variante MLX de 6 bits; el codificador visual permanece en BF16.
- Hardware objetivo: Mac con Apple Silicon (MLX), no GPU NVIDIA; las opciones de cuantizacion publicadas cubren 3 bits (5,89 GB), 4 bits (6,57 GB), 6 bits (8,19 GB) y 8 bits (10,43 GB).
- Cabe en un Mac con memoria unificada de 16 GB o superior; no se proporcionan requisitos minimos exactos.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm`; el modelo base Sico-GUI-9B en BF16 se evalua con vLLM 0.24.0 y Transformers 5.12.1.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado AndroidWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B-MLX-6bit (este) | 9B (nominal) | 262.144 | 61,5 (base BF16) | MIT | Hugging Face, MLX |
| Sico-GUI-4B | 4B | no disponible | 54,3 | MIT | Hugging Face |
| Sico-GUI-2B | 2B | no disponible | 41,1 | MIT | Hugging Face |
| Sico-GUI-0.8B | 0.8B | no disponible | 29,0 | MIT | Hugging Face |
| Qwen3.5-9B (base) | 9B | no disponible | 45,4 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es una cuantizacion de 6 bits: puede degradar ligeramente la precision frente al modelo base en BF16; no se han publicado benchmarks de la variante cuantizada.
- El modelo esta especializado en agentes GUI para Android; su uso fuera de ese dominio no esta validado.
- Riesgo de alucinacion en la identificacion de elementos de pantalla y en la planificacion de acciones, especialmente en interfaces no vistas durante el entrenamiento.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Requiere `mlx-lm` o `mlx-vlm` y hardware Apple; no es directamente desplegable con vLLM, TGI o llama.cpp.
- El recuento de parametros de 9B es la etiqueta nominal y no ha sido verificado por el autor de la cuantizacion.
- Aunque la licencia es MIT, conviene revisar la licencia del modelo base Qwen3.5-9B y las condiciones de microsoft/Sico-GUI-9B antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-6bit/
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Codigo del harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- AndroidWorld: https://github.com/google-research/android_world
- Repositorio tensix-bfp-gptq (branding Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
