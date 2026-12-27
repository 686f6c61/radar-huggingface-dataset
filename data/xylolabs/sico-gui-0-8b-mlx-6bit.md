# Xylolabs/Sico-GUI-0.8B-MLX-6bit

## Resumen

Sico-GUI-0.8B-MLX-6bit es una cuantizacion en 6 bits para MLX de Sico-GUI-0.8B, un modelo multimodal imagen-texto-a-texto desarrollado por Microsoft Sico y convertido por Xylolabs. El modelo original es un agente de interfaz grafica (GUI) para Android: observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta variante concreta redistribuye los pesos en formato MLX cuantizado a 6 bits para ejecutarse en silicio de Apple con `mlx-lm` y `mlx-vlm`, manteniendo el codificador visual en BF16.

El modelo base parte de Qwen3.5-0.8B y se entrena mediante un bucle de co-evolucion datos-modelo en siete rondas, donde las trayectorias generadas por un modelo mas fuerte alimentan los grafos de maquinas de estados de cada aplicacion y generan nuevos datos de entrenamiento. Gracias a esta aproximacion, el modelo soporta 262.144 tokens de contexto, lo que permite mantener historiales largos de interacciones GUI. La licencia MIT y su tamano compacto (0,81 GB en disco) lo hacen atractivo para prototipar agentes moviles en portatiles con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (imagen + texto -> texto) |
| Parametros totales | 0.8B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MLX 6 bits (pesos del LM); codificador visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Modelo base | microsoft/Sico-GUI-0.8B (derivado de Qwen/Qwen3.5-0.8B) |
| Libreria | mlx-lm, mlx-vlm |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 0.81 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal de 0.8B parametros que combina un codificador de vision (para procesar capturas de pantalla) con un LM de texto. Su salida sigue un formato estructurado: un bloque de razonamiento y resumen del paso, seguido de un bloque tool-call con una accion JSON etiquetada en XML. El entrenamiento se realizo entre septiembre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 1.5 dias distribuidos en siete rondas, partiendo de Qwen3.5-0.8B.

La innovacion principal es el bucle de co-evolucion datos-modelo: en cada ronda un modelo mas capaz explora tareas adicionales, enriquece el State Machine Graph (SMG) de cada aplicacion y produce mas trayectorias que alimentan la siguiente ronda. Esta cuantizacion MLX-6bit se ha generado con OBS (quantizacion optimizada por bloques) y se ha validado midiendo la divergencia KL frente a BF16 tras de-cuantizar los pesos a PyTorch.

## Capacidades

- Generacion de texto y razonamiento multimodal: recibe texto de tarea, captura de pantalla y resumenes de pasos previos.
- Planificacion de acciones GUI estructuradas: emite bloques tool-call con JSON de acciones (tap, type, scroll, navigate, answer).
- Razonamiento multi-paso: produce bloque de razonamiento y resumen por paso antes de cada accion.
- Soporte de tool calling en formato XML etiquetado.
- Contexto largo (262.144 tokens) para mantener historiales extensos de interacciones con la interfaz.
- Ejecucion local en Apple Silicon mediante MLX (`mlx-lm` y `mlx-vlm`).
- Capacidad de vision integrada por codificador visual en BF16.

## Casos de uso

- Automatizacion de pruebas E2E en Android: conectar el modelo a un entorno instrumentado (emulador o dispositivo) y dejar que ejecute flujos de prueba navegando pantallas a partir de capturas.
- Asistentes de accesibilidad: interpretar la pantalla y ejecutar acciones dictadas por voz o texto para usuarios con movilidad reducida.
- Agentes de tareas en movil (reservas, compras, configuracion): el modelo planifica y ejecuta pasos en apps cuando la ventana de 262k tokens permite conservar el contexto de sesiones largas.
- Grabacion y reproduccion de flujos: usar trayectorias generadas por el modelo para sintetizar datos de entrenamiento adicionales en una pipeline de co-evolucion.
- Prototipado local en portatiles Apple Silicon: 0.81 GB y licencia MIT permiten iterar sobre agentes GUI sin infraestructura GPU en la nube.
- Investigacion en agentes GUI: evaluar el modelo como baseline en entornos personalizados y compararlo con variantes 2B/4B/9B de la misma familia.

## Benchmarks y rendimiento

Resultados publicados por Xylolabs medidos en NVIDIA H200 contra BF16 (tras de-cuantizar los pesos MLX a PyTorch), en WikiText-2, chat de texto plano (sin plantilla) y texto reservado (held-out):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Plain-text chat KL | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6bit | 0.81 GB | 0.007760 | 94.52% | 0.009385 | 0.009140 | 94.66% |
| Xylolabs MLX 8bit | 1.00 GB | 0.001632 | 97.57% | 0.001728 | 0.001879 | 97.46% |
| Xylolabs MLX 4bit | 0.70 GB | 0.063494 | 86.38% | 0.086914 | 0.066821 | 86.71% |
| Xylolabs MLX 3bit | 0.66 GB | 0.179535 | 78.05% | 0.247400 | 0.187169 | 78.07% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K o evaluaciones especificas de agentes GUI) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory: aproximadamente 0.81 GB solo para los pesos en 6 bits, mas overhead de runtime MLX y cache KV para contextos largos. Con 262k tokens de contexto la memoria necesaria crece de forma significativa, especialmente en atencion.
- GPU recomendadas: Apple Silicon (M-series) es el objetivo principal por el backend MLX. Para validar/preprocesar los pesos en otro entorno se han usado NVIDIA H200.
- Consumer GPU: si, cabe en cualquier Mac con Apple Silicon moderno (M1 o superior) y en GPUs consumer con >= 4 GB de VRAM si se convierte a otro formato, aunque no es el caso por defecto en este repo.
- Despliegue: `mlx-lm` y `mlx-vlm` (librerias objetivo), via `mlx_lm.generate --model Xylolabs/Sico-GUI-0.8B-MLX-6bit --prompt "Hello"`. Otras herramientas (llama.cpp, vLLM, Ollama, TGI) no estan documentadas para esta variante MLX.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tamano | Disponibilidad |
|---|---:|---:|---|---:|---|
| Sico-GUI-0.8B-MLX-6bit (esta ficha) | 0.8B | 262,144 | MIT | 0.81 GB | HF, MLX |
| microsoft/Sico-GUI-0.8B (BF16) | 0.8B | 262,144 | MIT | no disponible | HF |
| microsoft/Sico-GUI-2B | 2B | 262,144 | MIT | no disponible | HF |
| microsoft/Sico-GUI-4B | 4B | 262,144 | MIT | no disponible | HF |
| microsoft/Sico-GUI-9B | 9B | 262,144 | MIT | no disponible | HF |

Alternativas del mismo dominio (agentes GUI para Android) fuera de la familia Sico no estan recogidas en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta entrenado especificamente para GUI Android; su rendimiento fuera de ese dominio no esta documentado.
- El 6-bit introduce una degradacion medible frente a BF16/8bit (KL en WikiText-2 pasa de 0.001632 en 8-bit a 0.007760 en 6-bit; top-1 cae ~3 puntos).
- La cuantizacion solo existe en formato MLX; ejecutarlo en CUDA requiere reconvertir o usar el modelo base en PyTorch.
- No hay informacion publica sobre idiomas soportados; la evaluacion se ha hecho sobre texto en ingles ("Hello", WikiText-2, chat en texto plano).
- El modelo se presenta como agente de accion: errores en acciones como `tap` o `navigate` pueden tener efectos reales en un dispositivo, por lo que se recomienda ejecutar en un entorno aislado o emulador durante el desarrollo.
- Como modelo de 0.8B entrenado con datos generados en bucle cerrado, puede heredar sesgos del modelo maestro usado en la co-evolucion; no se aportan detalles sobre mitigaciones.
- Aunque la licencia MIT es permisiva, las dependencias del ecosistema (lm-vlm, toolchains Android) tienen sus propias condiciones que deberian revisarse antes de uso comercial.
- Los pesos se actualizaron el 2026-12-22 corrigiendo los nombres de tensores de vision en `model-00001-of-00001.safetensors`; descargas anteriores estan obsoletas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Modelo de la familia 2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Modelo de la familia 4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Modelo de la familia 9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Runner MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-6bit/
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Codigo harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- Publicacion relacionada de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Cuantizaciones alternativas: 3-bit https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit · 4-bit https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit · 8-bit https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
