# Xylolabs/Sico-GUI-4B-MLX-8bit

## Resumen

Sico-GUI-4B-MLX-8bit es una cuantizacion en 8 bits del modelo multimodal Sico-GUI-4B de Microsoft, publicada por Xylolabs en formato MLX para su uso en Apple Silicon con las librerias `mlx-lm` y `mlx-vlm`. El modelo original es un agente GUI para Android que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo.

Sico-GUI-4B deriva de Qwen3.5-4B y se ha afinado mediante siete rondas de co-evolucion datos-modelo dentro del proyecto Sico de Microsoft Research, con una longitud de contexto de 262.144 tokens. Esta version cuantizada mantiene el codificador de vision en BF16 y aplica cuantizacion de 8 bits con OBS sobre los pesos del decodificador, ocupando 5,14 GB en disco.

Su relevancia practica radica en que permite ejecutar un agente GUI multimodal de 4B en hardware Apple Silicon con una degradacion de calidad muy baja respecto al modelo en BF16 (98,14 % de acuerdo top-1 en WikiText-2), lo que facilita prototipado y despliegue local de automatizacion de tareas en Android.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), base Qwen3.5-4B |
| Parametros totales | 4B (segun model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (OBS); codificador de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 5,14 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento, un resumen de paso y un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El modelo se ha afinado a partir de Qwen3.5-4B durante siete rondas de co-evolucion datos-modelo, en las que cada ronda genera trayectorias con un modelo mas fuerte, actualiza un grafo de maquinas de estado (SMG) por aplicacion y sintetiza nuevas tareas de cobertura y correccion para la siguiente ronda.

El entrenamiento se realizo entre octubre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 3,4 dias en total repartidos entre las siete rondas. La version publicada por Xylolabs aplica cuantizacion de 8 bits con OBS sobre los pesos del modelo, manteniendo el codificador de vision en BF16. No se detalla en la informacion disponible si hubo RLHF o DPO, ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de capturas de pantalla.
- Agente GUI para Android: emite acciones estructuradas tap, type, scroll, navigate y answer.
- Soporte de tool calling y function calling mediante bloques JSON etiquetados en XML.
- Razonamiento multi-paso con resumenes de pasos previos como contexto.
- Ventana de contexto de 262.144 tokens para trayectorias largas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito con bloque de pensamiento antes de la accion.

## Casos de uso

- Automatizacion de pruebas en Android: el modelo puede actuar sobre la interfaz real de una aplicacion emitiendo taps y scrolls, integrandose en pipelines de QA para recorrer flujos de usuario de extremo a extremo.
- Asistente personal en dispositivo: ejecucion local en Mac con Apple Silicon para automatizar tareas repetitivas del telefono (navegacion, formularios, busquedas) sin enviar capturas a la nube.
- Agente de accesibilidad: interpretar la pantalla y ejecutar acciones dictadas por el usuario para personas con dificultades motoras.
- Prototipado de agentes GUI: gracias a la cuantizacion de 8 bits y a la ventana de 262.144 tokens, permite iterar rapidamente sobre politicas de actuacion con trayectorias largas en un portatil.
- Extraccion estructurada desde interfaces: leer pantallas y devolver acciones JSON etiquetadas en XML que se pueden parsear en un orquestador.
- Evaluacion comparativa de cuantizaciones: la model card publica metricas de divergencia KL frente a BF16 en WikiText-2, chat y texto retenido, util para decidir el nivel de cuantizacion en produccion.
- Automatizacion de tareas en movilidad: combinado con un emulador Android, puede ejecutar tareas sobre apps de terceros en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (AndroidWorld, MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye unicamente metricas de fidelidad de la cuantizacion frente al modelo en BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8-bit | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |
| Xylolabs MLX 6-bit | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 0,004465 | 96,33 % |
| Xylolabs MLX 4-bit | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| Xylolabs MLX 3-bit | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 5,2-6 GB en 8 bits, segun el tamano del repo (5,2 GB) mas overhead de ejecucion. El codificador de vision permanece en BF16.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (M1/M2/M3/M4 con 8 GB o mas); el modelo esta empaquetado para MLX, no para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada. No se distribuye en formato CUDA.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm`; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-4B-MLX-8bit | 4B | 262.144 | MIT | MLX safetensors | Cuantizacion 8 bits, codificador vision BF16 |
| microsoft/Sico-GUI-4B | 4B | 262.144 | MIT | no disponible | Modelo base en BF16 |
| Xylolabs/Sico-GUI-4B-MLX-6bit | 4B | 262.144 | MIT | MLX safetensors | 4,08 GB, top-1 96,45 % |
| Xylolabs/Sico-GUI-4B-MLX-4bit | 4B | 262.144 | MIT | MLX safetensors | 3,25 GB, top-1 90,58 % |
| Xylolabs/Sico-GUI-4B-MLX-3bit | 4B | 262.144 | MIT | MLX safetensors | 2,93 GB, top-1 84,54 % |

Alternativas de otros desarrolladores en la misma categoria (agentes GUI para Android): no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta orientado especificamente a GUI de Android; su rendimiento fuera de ese dominio no esta documentado.
- La cuantizacion de 8 bits introduce divergencia respecto a BF16 (KL de 0,001266 en WikiText-2), aunque el acuerdo top-1 se mantiene por encima del 98 %.
- El codificador de vision se mantiene en BF16, por lo que el ahorro de memoria es menor que si se cuantizara tambien.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la generacion de acciones: no se han publicado tasas de exito en AndroidWorld en la informacion disponible.
- Idiomas soportados no disponibles; no se puede garantizar comportamiento multilingue.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y del modelo original de Microsoft.
- El recuento de parametros no esta verificado y no debe inferirse de los pesos ni usarse para estimar VRAM.
- Requiere entorno MLX (Apple Silicon); no hay pesos CUDA ni GGUF publicados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-8bit/
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- AndroidWorld: https://github.com/google-research/android_world
- Cuantizacion 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
