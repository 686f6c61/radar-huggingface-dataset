# Xylolabs/Sico-GUI-4B-MLX-3bit

## Resumen

Sico-GUI-4B-MLX-3bit es una cuantizacion en 3 bits del modelo multimodal microsoft/Sico-GUI-4B, publicada por Xylolabs para su uso con las librerias `mlx-lm` y `mlx-vlm` de Apple. El modelo original es un agente GUI para Android desarrollado por Microsoft Research dentro del proyecto Sico, que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version cuantizada reduce el peso del repositorio a 2,9 GB manteniendo el codificador de vision en BF16, lo que facilita su despliegue en equipos con memoria unificada de Apple Silicon.

El modelo base deriva de Qwen3.5-4B y se ha afinado a lo largo de siete rondas de "co-evolucion datos-modelo", un bucle cerrado en el que las trayectorias de interaccion del modelo alimentan la generacion de nuevos datos de entrenamiento. La ficha original declara una longitud de contexto de 262.144 tokens, lo que permite mantener el historial completo de pasos de una tarea GUI sin truncar. La relevancia de esta version concreta radica en que ofrece una alternativa ligera para prototipar agentes de interfaz en local, aunque la cuantizacion a 3 bits introduce una perdida de fidelidad medible respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto -> texto), derivado de Qwen3.5-4B |
| Parametros totales | 4B (segun la model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3-bit MLX (pesos cuantizados con OBS; codificador de vision en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal decoder-only que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y produce un bloque de razonamiento seguido de una llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 dias repartidos en siete rondas de co-evolucion datos-modelo: en cada ronda el modelo explora tareas, se recogen trayectorias, se actualiza el State Machine Graph (SMG) de cada aplicacion y se sintetizan tareas de correccion y cobertura para la siguiente iteracion.

La cuantizacion de esta variante la ha realizado Xylolabs con el metodo OBS (Optimal Brain Surgeon) aplicado solo a los pesos del lenguaje, dejando el codificador de vision en BF16. La model card reporta metricas de fidelidad frente a BF16 medidas en una NVIDIA H200 con `mlx-lm`: KL de 0,114312 en WikiText-2 con un top-1 del 84,54 %, KL de 0,137352 en chat y KL de 0,104636 en texto held-out con top-1 del 85,06 %. La comparativa interna de Xylolabs muestra que la version de 3 bits es la mas agresiva de la serie y la que mayor divergencia introduce: la de 4 bits baja el KL de WikiText-2 a 0,040179 y la de 8 bits a 0,001266.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de capturas de pantalla.
- Comprension de imagen y texto combinados (pipeline `image-text-to-text`).
- Emision de acciones GUI estructuradas: tap, type, scroll, navigate y answer, en formato JSON con etiquetas XML.
- Soporte de tool calling / function calling mediante el bloque de accion estructurado.
- Ejecucion de tareas de agente multi-paso con historial de resumenes de pasos previos.
- Capacidad de respuesta directa al usuario ("answer") dentro del bucle de agente.
- Contexto largo de 262.144 tokens para mantener trazas extensas de interaccion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas en Android en local: el modelo puede ejecutar flujos completos (abrir una app, rellenar un formulario, navegar por menus) emitiendo acciones estructuradas a partir de capturas, y su contexto de 262.144 tokens permite conservar el historial de pasos sin truncar.
- Prototipado de agentes GUI en Apple Silicon: al estar en formato MLX con 2,9 GB de pesos, se puede cargar en un Mac con memoria unificada para iterar sobre prompts y politicas de actuacion sin depender de GPU dedicada.
- Evaluacion de politicas de agente en pipelines de investigacion: el modelo sirve como politica de referencia ligera para comparar contra checkpoints mayores de la familia Sico-GUI (0.8B, 2B, 9B) en entornos como AndroidWorld.
- Generacion de datos sinteticos de interaccion: las trayectorias producidas por el agente pueden alimentar bucles de co-evolucion datos-modelo similares a los descritos por Microsoft, actualizando grafos de estado de aplicaciones.
- Asistencia a usuarios con discapacidad motriz: el modelo traduce una instruccion en lenguaje natural en una secuencia de acciones sobre la pantalla, actuando como capa de accesibilidad en dispositivos Android.
- Integracion en harness de pruebas de regresion de apps: el agente puede recorrer rutas criticas de una aplicacion y reportar exito o fallo, aprovechando la salida estructurada para verificar cada paso.
- Despliegue en entornos con restricciones de memoria: la cuantizacion de 3 bits reduce el peso a 2,9 GB, lo que permite ejecutar el agente en dispositivos con 8 GB de memoria unificada donde las variantes de 6 u 8 bits no cabrian con holgura.

## Benchmarks y rendimiento

La model card de esta cuantizacion reporta metricas de fidelidad frente a BF16 (no de tarea) medidas en NVIDIA H200 con `mlx-lm`:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 3-bit | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |
| Xylolabs MLX 4-bit | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| Xylolabs MLX 6-bit | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 0,004465 | 96,33 % |
| Xylolabs MLX 8-bit | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |

La model card del modelo base menciona evaluacion de tasa de exito en AndroidWorld (116 tareas), pero los valores numericos no estan disponibles en la informacion proporcionada. Tampoco se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 2,9 GB de pesos en 3 bits, mas el codificador de vision en BF16 y las activaciones; en la practica se recomienda al menos 6-8 GB de memoria unificada para margen operativo.
- GPU recomendadas: no se especifican; el formato MLX esta orientado a Apple Silicon (series M1 a M4). La model card reporta mediciones en NVIDIA H200 con `mlx-lm`, lo que indica que tambien puede ejecutarse en GPU dedicadas mediante esa ruta.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada; en GPU NVIDIA de consumo la viabilidad depende del soporte de MLX en ese hardware, no confirmado en la informacion disponible.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `mlx_lm.generate --model Xylolabs/Sico-GUI-4B-MLX-3bit --prompt "Hello"`), con guia adicional en el Model Zoo de Xylolabs. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-4B-MLX-3bit | 4B | 262.144 | 3-bit MLX | MIT | Hugging Face (168 descargas) |
| Xylolabs/Sico-GUI-4B-MLX-4bit | 4B | 262.144 | 4-bit MLX | MIT | Hugging Face |
| Xylolabs/Sico-GUI-4B-MLX-6bit | 4B | 262.144 | 6-bit MLX | MIT | Hugging Face |
| Xylolabs/Sico-GUI-4B-MLX-8bit | 4B | 262.144 | 8-bit MLX | MIT | Hugging Face |
| microsoft/Sico-GUI-4B | 4B | 262.144 | BF16 | MIT | Hugging Face |
| microsoft/Sico-GUI-2B | 2B | no disponible | no disponible | MIT | Hugging Face |
| microsoft/Sico-GUI-9B | 9B | no disponible | no disponible | MIT | Hugging Face |

La comparativa mas directa es con las otras cuantizaciones de la misma serie de Xylolabs: la de 3 bits es la mas compacta (2,93 GB) pero la que mayor divergencia presenta frente a BF16 (KL de 0,114 en WikiText-2 frente a 0,0013 en la de 8 bits). Frente a los modelos base de Microsoft, esta variante sacrifica fidelidad numerica a cambio de reducir el peso a menos de la mitad respecto a la de 8 bits.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una divergencia notable frente a BF16: top-1 del 84,54 % en WikiText-2 y del 85,06 % en held-out, lo que puede degradar la precision de las acciones emitidas en tareas GUI sensibles.
- El modelo esta especializado en Android; no se declara soporte para otras plataformas (iOS, escritorio) en la informacion disponible.
- Riesgo de alucinacion en la generacion de acciones: al ser un agente que actua sobre pantallas reales, una accion erronea puede tener efectos no deseados en el dispositivo.
- La model card del modelo base no detalla composicion del dataset de entrenamiento ni sesgos conocidos; no disponible.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento en castellano ni en otros idiomas distintos del ingles.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero se recomienda revisar los avisos del modelo base microsoft/Sico-GUI-4B.
- El formato MLX limita el despliegue fuera del ecosistema Apple o de las rutas que lo soporten; no se mencionan conversiones a GGUF u otros formatos.
- El codificador de vision permanece en BF16, por lo que el ahorro de memoria de la cuantizacion se concentra en el modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-3bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
