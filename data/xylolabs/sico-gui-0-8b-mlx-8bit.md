# Xylolabs/Sico-GUI-0.8B-MLX-8bit

## Resumen

Sico-GUI-0.8B-MLX-8bit es una cuantización de 8 bits en formato MLX de Sico-GUI-0.8B, un agente GUI multimodal para Android desarrollado por Microsoft Sico. El modelo observa la pantalla del teléfono mediante capturas de pantalla y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Deriva de Qwen3.5-0.8B tras siete rondas de evolución conjunta de datos y modelo, y se publica bajo licencia MIT.

Esta variante, mantenida por Xylolabs, está pensada para ejecutarse en Apple Silicon con `mlx-lm` y `mlx-vlm`. Los pesos del decodificador se cuantizan a 8 bits con OBS, mientras que el codificador visual permanece en BF16. El repositorio ocupa 1,0 GB y conserva una fidelidad muy alta respecto al modelo BF16 original: 97,57 % de coincidencia top-1 en WikiText-2.

Su relevancia radica en dos factores: por un lado, la familia Sico-GUI demuestra un bucle cerrado de co-evolución datos-modelo aplicado al dominio GUI; por otro, esta versión cuantizada permite desplegar un agente de interfaz de aproximadamente 0,8B parámetros en equipos Mac sin depender de GPUs de centro de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), basada en Qwen3.5 |
| Parámetros totales | 0,8B (recuento sin verificar según la plataforma) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | 8 bits en MLX (quantized con OBS); codificador visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), fichero único `model-00001-of-00001.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un LM multimodal decoder-only que acepta como entrada una tarea de usuario en texto, la captura de pantalla actual y resúmenes de pasos previos, y produce un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. Sico-GUI-0.8B se obtuvo por ajuste fino de Qwen3.5-0.8B durante siete rondas de co-evolución datos-modelo, con un entrenamiento desarrollado entre septiembre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 1,5 días en total.

La innovación principal de la familia Sico es el enfoque de "Data–Model Co-Evolution": las interacciones del modelo alimentan la siguiente ronda de datos y los datos refinados mejoran el modelo en la ronda siguiente. Esta versión de Xylolabs no introduce cambios arquitectónicos, sino una cuantización de 8 bits con OBS sobre los pesos del decodificador, desplegable con `mlx-lm` y `mlx-vlm`. Según los datos del autor, medida en NVIDIA H200 dequantizando los pesos MLX al modelo PyTorch, la cuantización de 8 bits mantiene 97,57 % de top-1 en WikiText-2 y 97,46 % en texto reservado.

## Capacidades

- Control de interfaces Android mediante capturas de pantalla y acciones estructuradas: tap, type, scroll, navigate y answer.
- Razonamiento multimodal imagen-texto con emisión de un bloque de razonamiento y resumen de paso antes de la acción.
- Tool calling mediante bloques de llamada a herramienta con acción JSON etiquetada en XML.
- Ejecución de tareas multi-paso con resúmenes de pasos anteriores como memoria.
- Generación de texto conversacional y procesamiento de contexto largo: hasta 262.144 tokens.
- Soporte de cuantización de 8 bits orientada a Apple Silicon vía MLX; disponibles variantes de 3, 4 y 6 bits del mismo autor.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Automatización de tareas en Android: el modelo recibe una tarea en lenguaje natural y ejecuta taps, escrituras y desplazamientos sobre la pantalla hasta completarla.
- Investigación en agentes GUI: permite evaluar agentes co-evolucionados localmente en Mac, reproduciendo los experimentos del proyecto Sico sin infraestructura GPU.
- Prototipado de asistentes de accesibilidad: un asistente que observa la pantalla y guía al usuario mediante acciones sugeridas con resumen de pasos.
- Testing end-to-end de aplicaciones Android: el modelo puede generar secuencias de interacción para recorrer flujos de la interfaz.
- Procesamiento de contexto largo: su ventana de 262.144 tokens permite mantener historiales de interacción y trazas extensas en el bucle del agente.
- Despliegue embebido en equipos Apple Silicon: el formato MLX de 1,0 GB permite ejecutar el agente en portátiles Mac con cuantización 8 bits y fidelidad del 97,57 % top-1 frente a BF16.
- Experimentos de replicación de cuantización: los datos de fidelidad de las variantes de 3, 4, 6 y 8 bits permiten estudiar el compromiso tamaño-fidelidad en modelos multimodales pequeños.

## Benchmarks y rendimiento

Datos publicados por Xylolabs, medidos en NVIDIA H200 frente a BF16 dequantizando los pesos MLX al modelo PyTorch:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Plain-text chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8bit | 1,00 GB | 0,001632 | 97,57 % | 0,001728 | 0,001879 | 97,46 % |
| Xylolabs MLX 3-bit | 0,66 GB | 0,179535 | 78,05 % | 0,247400 | 0,187169 | 78,07 % |
| Xylolabs MLX 4-bit | 0,70 GB | 0,063494 | 86,38 % | 0,086914 | 0,066821 | 86,71 % |
| Xylolabs MLX 6-bit | 0,81 GB | 0,007760 | 94,52 % | 0,009385 | 0,009140 | 94,66 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K ni métricas de éxito en tareas GUI) en la información disponible.

## Requisitos de hardware

- Entorno objetivo: Apple Silicon con MLX (`mlx-lm` y `mlx-vlm`); no es un formato ejecutable directamente con llama.cpp ni vLLM en el estado actual.
- Tamaño del repositorio: 1,0 GB, lo que permite ejecutarlo en portátiles Mac con memoria unificada moderada; el codificador visual permanece en BF16.
- Inferencia en GPU NVIDIA: las pruebas de precisión se midieron en H200 dequantizando a PyTorch, pero la model card no documenta un flujo de despliegue con CUDA.
- Opciones de cuantización alternativas del mismo autor: 3-bit (0,66 GB), 4-bit (0,70 GB) y 6-bit (0,81 GB).
- VRAM estimada: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Cuantización | Licencia |
|---|---|---|---|---|
| Sico-GUI-0.8B-MLX-8bit (esta variante) | 0,8B | 262.144 | MLX 8-bit | MIT |
| Sico-GUI-0.8B-MLX-6bit | 0,8B | 262.144 | MLX 6-bit | MIT |
| Sico-GUI-0.8B-MLX-4bit | 0,8B | 262.144 | MLX 4-bit | MIT |
| Sico-GUI-0.8B-MLX-3bit | 0,8B | 262.144 | MLX 3-bit | MIT |
| microsoft/Sico-GUI-0.8B | 0,8B | 262.144 | BF16 | no disponible |

No hay datos de benchmarks de tarea publicados para comparar frente a otros agentes GUI de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Dominio restringido: es un agente GUI para Android; no se documentan capacidades de agente para escritorio, web u otros entornos.
- Idiomas soportados no disponibles: se desconoce su cobertura multilingüe fuera del inglés.
- Riesgo de alucinación: como todo LM que emite acciones estructuradas, puede generar acciones erróneas o no ejecutables sobre la pantalla; no hay métricas publicadas de tasa de éxito en tareas.
- Solo MLX: el formato no es directamente compatible con llama.cpp, Ollama, vLLM ni TGI; requiere Apple Silicon y `mlx-lm`/`mlx-vlm`.
- El codificador visual permanece en BF16 y no se cuantiza a 8 bits.
- Cambio en el repositorio el 2026-12-22: se corrigieron los nombres de tensores de visión en `model-00001-of-00001.safetensors`; las descargas anteriores deben repetirse.
- Parámetros: el recuento de 0,8B procede del modelo base y está marcado como sin verificar por la plataforma.
- Licencia MIT: permite uso comercial, pero se recomienda revisar el aviso de licencia del modelo base Qwen3.5-0.8B y el de microsoft/Sico-GUI-0.8B (licencia no disponible en la información).

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit/blob/main/BENCHMARKS.md
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-8bit/
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper de Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Publicación Microsoft Research sobre agentic evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
