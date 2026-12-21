# Xylolabs/Sico-GUI-0.8B-MLX-3bit

## Resumen

Sico-GUI-0.8B-MLX-3bit es una cuantizacion en 3 bits para MLX del modelo multimodal microsoft/Sico-GUI-0.8B, un agente GUI para Android desarrollado por Microsoft Research dentro del proyecto Sico. El modelo original observa la pantalla del telefono mediante capturas de imagen y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta variante, publicada por Xylolabs, reduce el peso a 0,66 GB para ejecucion en Apple Silicon con mlx-lm y mlx-vlm.

La arquitectura subyacente es un LM decoder-only multimodal (imagen + texto a texto) de 0,8B de parametros, afinado a partir de Qwen3.5-0.8B y con una longitud de contexto de 262.144 tokens. La cuantizacion se ha realizado con OBS (quantization-aware), manteniendo el codificador de vision en BF16. El modelo esta liberado bajo licencia MIT.

Su relevancia actual reside en que permite desplegar un agente GUI completo en hardware de consumo Apple con un consumo de memoria muy bajo, a costa de una perdida medible de fidelidad respecto a BF16 (KL de 0,179 en WikiText-2 frente a 0,0016 en la variante 8-bit).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto a texto), base Qwen3.5-0.8B |
| Parametros totales | 0,8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3-bit (OBS); codificador de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 0,7 GB (pesos 3-bit: 0,66 GB) |
| Libreria | mlx (mlx-lm, mlx-vlm) |
| Entradas | Tarea del usuario (texto), captura de pantalla actual, resumen de pasos previos |
| Salidas | Bloque de razonamiento y resumen de paso, seguido de un bloque tool-call con accion JSON etiquetada en XML |
| Modelo base | microsoft/Sico-GUI-0.8B (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo original Sico-GUI-0.8B es un LM decoder-only multimodal que procesa imagenes (capturas de pantalla) y texto para emitir acciones estructuradas. Se obtiene por fine-tuning de Qwen3.5-0.8B mediante siete rondas de "Data-Model Co-Evolution", un bucle cerrado en el que las interacciones del modelo generan nuevas trayectorias que alimentan un State Machine Graph (SMG) por aplicacion; ese grafo produce tareas de correccion y cobertura y datos sinteticos de capacidades para la siguiente ronda. El entrenamiento se realizo en 8 x NVIDIA H20 durante 1,5 dias en total repartidos entre las siete rondas (septiembre-noviembre de 2026). La familia Sico-GUI se publica en cuatro tamanos: 0,8B, 2B, 4B y 9B.

Esta variante concreta es una cuantizacion de Xylolabs en 3 bits con OBS, orientada a MLX. El codificador de vision permanece en BF16, de modo que solo la parte de lenguaje se comprime. La model card no detalla el numero de tokens de entrenamiento del modelo original ni la composicion exacta del dataset; esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto.
- Interpretacion de capturas de pantalla de Android para localizar elementos de interfaz.
- Emision de acciones GUI estructuradas: tap, type, scroll, navigate y answer, en un bloque tool-call con JSON etiquetado en XML.
- Razonamiento multi-paso: el modelo produce un bloque de razonamiento y resumen de paso antes de la accion, usando resumenes de pasos previos como contexto.
- Soporte de tool calling mediante el formato de accion estructurado descrito.
- Capacidad de agente de extremo a extremo en el dominio GUI de Android.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de prueba sobre capturas de pantalla reales emitiendo taps y escrituras, integrándose en pipelines de QA para validar regresiones de interfaz sin scripts de UI fragiles.
- Agente de asistencia en dispositivo: un asistente que recibe una tarea en lenguaje natural ("reserva una mesa", "activa el modo avion") y la ejecuta paso a paso sobre la interfaz, usando el contexto de 262.144 tokens para mantener el historial completo de la sesion.
- Prototipado local en Apple Silicon: gracias a los 0,66 GB de pesos en 3-bit y al soporte de mlx-lm/mlx-vlm, se puede experimentar con agentes GUI en un Mac portatil sin GPU dedicada.
- Investigacion sobre co-evolucion datos-modelo: el modelo sirve como punto de partida para reproducir el bucle SMG del proyecto Sico, generando trayectorias que alimenten nuevos datos de entrenamiento.
- Rellenado de formularios y extraccion de datos de pantalla: el modelo responde con acciones "type" y "answer" tras leer la captura, util para automatizar introduccion de datos en apps legacy sin API.
- Orquestacion de tareas multi-paso con verificacion: al emitir un resumen de paso antes de cada accion, un sistema externo puede auditar el razonamiento del agente y detener la ejecucion si detecta una accion inesperada.
- Despliegue en entornos con memoria restringida: la variante 3-bit es la opcion minima de la familia de cuantizaciones de Xylolabs (0,66 GB frente a 1,00 GB en 8-bit), adecuada para dispositivos con poca memoria unificada.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con mlx-lm sobre WikiText-2, chat y texto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 3-bit (este modelo) | 0,66 GB | 0,179535 | 78,05% | 0,247400 | 0,187169 | 78,07% |
| Xylolabs MLX 4-bit | 0,70 GB | 0,063494 | 86,38% | 0,086914 | 0,066821 | 86,71% |
| Xylolabs MLX 6-bit | 0,81 GB | 0,007760 | 94,52% | 0,009385 | 0,009140 | 94,66% |
| Xylolabs MLX 8-bit | 1,00 GB | 0,001632 | 97,57% | 0,001728 | 0,001879 | 97,46% |

La model card menciona tambien evaluacion de tasa de exito de tareas en AndroidWorld (116 tareas) para el modelo original, pero el fragmento disponible se corta antes de mostrar los valores; no se han publicado resultados completos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos 3-bit ocupan 0,66 GB (repositorio de 0,7 GB); con el codificador de vision en BF16 y el overhead de ejecucion, el consumo real sera algo mayor, pero no se dispone de una cifra medida.
- GPU recomendadas: la cuantizacion esta pensada para MLX, es decir, Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra). Las metricas de la model card se midieron en NVIDIA H200 con mlx-lm, aunque el uso previsto es Apple Silicon.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no hay datos de ejecucion en GPU NVIDIA de consumo.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Sico-GUI-0.8B-MLX-3bit --prompt "Hello"`) y mlx-vlm (repositorio Neywa-Labs/mlx-vlm). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-MLX-3bit | 0,8B | 262.144 | MLX 3-bit | MIT | 0,66 GB, top-1 78,05% en WikiText-2 |
| Xylolabs/Sico-GUI-0.8B-MLX-4bit | 0,8B | 262.144 | MLX 4-bit | MIT | 0,70 GB, top-1 86,38% |
| Xylolabs/Sico-GUI-0.8B-MLX-8bit | 0,8B | 262.144 | MLX 8-bit | MIT | 1,00 GB, top-1 97,57% |
| microsoft/Sico-GUI-0.8B | 0,8B | 262.144 | safetensors (BF16) | MIT | Modelo base sin cuantizar |
| microsoft/Sico-GUI-2B / 4B / 9B | 2B / 4B / 9B | no disponible | safetensors | MIT | Variantes mayores de la misma familia |

No se dispone de datos de otros agentes GUI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: con 3 bits, la KL en WikiText-2 es 0,179535 y el top-1 cae al 78,05%, frente a 0,001632 y 97,57% en 8-bit. Para tareas sensibles a precision conviene usar 4-bit o superior.
- Dominio restringido: el modelo esta especializado en GUI de Android; no es un modelo de proposito general y su comportamiento fuera de ese dominio no esta caracterizado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; en un agente GUI, una accion erronea puede tener efectos reales en el dispositivo, por lo que se recomienda supervision y limites de seguridad.
- Idiomas: no se especifican idiomas soportados; no disponible.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; el modelo deriva de microsoft/Sico-GUI-0.8B y, en ultima instancia, de Qwen3.5-0.8B, cuyas condiciones deben verificarse.
- Dependencia de plataforma: la cuantizacion MLX esta orientada a Apple Silicon; no hay garantia de funcionamiento en otros backends.
- El recuento de parametros del repositorio no esta verificado por Hugging Face; no debe inferirse VRAM a partir de el.
- La model card no detalla la composicion del dataset de entrenamiento ni los resultados completos de AndroidWorld.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-3bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Codigo del harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
