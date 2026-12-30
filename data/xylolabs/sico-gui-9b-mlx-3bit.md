# Xylolabs/Sico-GUI-9B-MLX-3bit

## Resumen

Sico-GUI-9B-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo multimodal microsoft/Sico-GUI-9B, publicada por Xylolabs el 5 de diciembre de 2026. El modelo original es un agente GUI para Android desarrollado por Microsoft Research dentro del proyecto Sico: observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Este paquete reduce el peso del modelo base de 9B parametros a un repositorio de 5,9 GB, pensado para ejecutarse en Apple Silicon mediante `mlx-lm` y `mlx-vlm`.

La relevancia de esta version radica en que permite desplegar un agente GUI multimodal de 9B con una ventana de contexto de 262.144 tokens en hardware de consumo Apple, a costa de una perdida de fidelidad respecto al modelo BF16 original. Segun la model card, la cuantizacion se realizo con el metodo OBS (quantization-aware, segun la nomenclatura del autor) mientras que el codificador de vision se mantiene en BF16 para no degradar la interpretacion de capturas.

La ficha describe tanto el modelo cuantizado como las caracteristicas heredadas del modelo base microsoft/Sico-GUI-9B, indicando explicitamente cuando un dato no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto -> texto); cuantizacion MLX con encoder de vision en BF16 |
| Parametros totales | 9B (modelo base); el recuento de parametros del repositorio cuantizado no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (modelo base) |
| Tipos de cuantizacion | 3 bits (MLX); el autor publica tambien variantes 4, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, libreria `mlx`), repartidos en dos shards |
| Tamano del repositorio | 5,9 GB |
| Modelo base | microsoft/Sico-GUI-9B (revision `39b3cf47132f`) |
| Pipeline | image-text-to-text |
| Descargas / likes | 349 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo original Sico-GUI-9B es un LM decoder-only multimodal de 9B parametros derivado de Qwen3.5-9B (etiqueta `qwen3_5` en el repositorio). Recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de pasos previos; produce un bloque de razonamiento y resumen de paso seguido de una llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento se realizo entre octubre y noviembre de 2026 sobre 8 x NVIDIA H20 durante 4,5 dias acumulados en siete rondas, bajo el paradigma de "Data-Model Co-Evolution" del proyecto Sico, en el que las trayectorias generadas por un modelo mas fuerte alimentan el State Machine Graph (SMG) de cada aplicacion y generan nuevas tareas para la siguiente ronda.

La version aquí descrita es exclusivamente una cuantizacion post-entrenamiento: Xylolabs convierte los pesos a MLX y los cuantiza a 3 bits con OBS, manteniendo el encoder de vision en BF16. No se ha reentrenado el modelo, por lo que las capacidades y el comportamiento de agente son los del original. La model card documenta una correccion publicada el 22 de diciembre de 2026 que arreglaba los nombres de los tensores de vision en ambos shards; los ficheros anteriores a esa fecha deben descargarse de nuevo.

## Capacidades

- Comprension de capturas de pantalla de Android e interpretacion de interfaces de usuario.
- Generacion de acciones estructuradas de control: tap, type, scroll, navigate y answer, emitidas como llamadas a herramienta en JSON etiquetado en XML.
- Razonamiento paso a paso con bloque de pensamiento y resumen de cada paso antes de la accion, lo que facilita la trazabilidad de la ejecucion.
- Soporte de tool calling / function calling como mecanismo principal de interaccion con el entorno.
- Ejecucion de tareas multietapa de extremo a extremo (agentes GUI) con memoria del estado a traves del resumen de pasos previos.
- Ventana de contexto de 262.144 tokens, suficiente para incluir historicos largos de trayectorias.
- Capacidad multimodal imagen-texto (no se documentan capacidades de audio).
- Idiomas soportados no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el agente recibe capturas de la app en cada paso y emite taps o entradas de texto para recorrer flujos de registro, compra o configuracion; su razonamiento previo a cada accion permite depurar el fallo paso a paso.
- Asistentes de accesibilidad para movil: el modelo traduce una instruccion en lenguaje natural ("activa el Wi-Fi", "responde a Juan") en acciones concretas sobre la interfaz, aprovechando el contexto largo para mantener el estado de la conversacion y de la pantalla.
- Agentes de automatizacion de tareas administrativas en dispositivo: rellenar formularios, leer notificaciones o recorrer menus repetitivos con acciones estructuradas y verificacion del resultado mediante nuevas capturas.
- Investigacion en agentes GUI y co-evolucion de datos: el paquete facilita experimentar con Sico-GUI-9B en un portatil Apple Silicon a coste bajo, generando trayectorias para alimentar SMGs o evaluar politicas de actuacion.
- Prototipos de copilotos de aplicaciones móviles en desarrollo interno: integracion en pipelines de evaluacion donde el modelo debe inspeccionar la UI y ejecutar acciones sin depender de APIs internas de la app.
- Monitorizacion y respuesta automatizada a eventos de interfaz: detectar una pantalla de error o un dialogo de permiso y decidir la accion (aceptar, cancelar, responder) con contexto de los pasos anteriores.
- Generacion de datasets de instrucciones GUI: uso del bloque de razonamiento y del resumen de paso como etiquetas de entrenamiento o evaluacion para otros modelos de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de la cuantizacion frente al original BF16: divergencia KL en WikiText-2, en el conjunto de chat y en un conjunto held-out, y acuerdo top-1.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,89 GB | 0,0848 | 0,0991 | 0,0812 | 87,45 % |
| Xylolabs MLX 4-bit | 6,57 GB | 0,0282 | 0,0361 | 0,0276 | 92,51 % |
| Xylolabs MLX 6-bit | 8,19 GB | 0,0043 | 0,0041 | 0,0035 | 97,10 % |
| Xylolabs MLX 8-bit | 10,43 GB | 0,0003 | 0,0003 | 0,0002 | 99,19 % |

La model card menciona ademas un caso concreto de error en la variante 3-bit: el modelo leyo incorrectamente un interruptor de Wi-Fi en una captura de Android, mientras que las otras tres cuantizaciones lo leyeron correctamente.

## Requisitos de hardware

- El repositorio ocupa 5,9 GB, por lo que se necesita al menos esa memoria en disco y en memoria unificada para cargar los pesos.
- Diseñado para Apple Silicon con MLX: el requisito de memoria unificada no se especifica en la informacion disponible, pero el tamano de pesos indica que equipos con 16 GB de memoria unificada pueden cargarlo con margen para el contexto.
- No utilizable en GPU NVIDIA/AMD mediante esta libreria: requiere `mlx-lm` / `mlx-vlm`. Para CUDA habria que usar el modelo original microsoft/Sico-GUI-9B u otra conversion (no disponible en la informacion).
- Opciones de despliegue: `mlx_lm.generate` (ejemplo en la model card) y `mlx-vlm` mediante el repositorio Neywa-Labs/mlx-vlm. No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-9B-MLX-3bit | 9B (base) | 262.144 tokens | Mean top-1 87,45 % frente a BF16; KL 0,0812-0,0991 | MIT | Hugging Face, MLX |
| Xylolabs/Sico-GUI-9B-MLX-4bit | 9B (base) | 262.144 tokens | Mean top-1 92,51 %; KL 0,0276-0,0361 | MIT | Hugging Face, MLX |
| Xylolabs/Sico-GUI-9B-MLX-6bit | 9B (base) | 262.144 tokens | Mean top-1 97,10 %; KL 0,0035-0,0043 | MIT | Hugging Face, MLX |
| microsoft/Sico-GUI-9B (BF16) | 9B | 262.144 tokens | Referencia de fidelidad | MIT | Hugging Face |
| microsoft/Sico-GUI-4B / 2B / 0.8B | 0,8B-4B | No disponible | No disponible | MIT (model card del 9B) | Hugging Face |

No se dispone de datos comparativos de otros agentes GUI Android de distintos desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada de forma apreciable la fidelidad: KL de 0,08-0,10 y un 12,55 % de discrepancia en el token top-1 frente al BF16. Se documenta un fallo real (interruptor de Wi-Fi mal leido) y no se recomienda para acciones criticas sin verificacion.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla, especialmente con texto pequeño o denso, acentuado por la cuantizacion.
- Restringido a GUI de Android: no se documenta soporte para escritorio, iOS ni web.
- Idiomas soportados no disponibles; no se puede garantizar un comportamiento multilingue.
- El paquete depende exclusivamente de MLX, por lo que no se ejecuta directamente en GPUs NVIDIA/A100/H100 sin conversion.
- Debe descargarse la revision posterior al 22 de diciembre de 2026: las versiones anteriores tenian los nombres de los tensores de vision incorrectos.
- Licencia MIT heredada del modelo base: permite uso comercial con atribucion, pero se mantiene la licencia original de Qwen3.5-9B, cuyos terminos no se detallan en la informacion proporcionada.
- El recuento de parametros del repositorio no esta verificado por la plataforma; no inferir VRAM a partir de ese dato.
- No hay resultados de benchmarks de tareas GUI (tasa de exito en tareas) en la informacion disponible, ni informes de sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Model card del modelo base (revision citada): https://huggingface.co/microsoft/Sico-GUI-9B/resolve/39b3cf47132ffb837139c27dc3aab51ab57e48d0/
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-3bit/
- Repositorio mlx-vlm usado: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio del proyecto Tensix BFP/GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio del proyecto Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research sobre agentic evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
