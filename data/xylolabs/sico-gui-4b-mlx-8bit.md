# Xylolabs/Sico-GUI-4B-MLX-8bit

## Resumen
Sico-GUI-4B-MLX-8bit es una cuantización en 8 bits para Apple MLX de Sico-GUI-4B, un modelo multimodal de tipo decoder-only (imagen + texto → texto) desarrollado por Microsoft Sico para actuar como agente de interfaz gráfica en Android. El modelo original observa la pantalla del dispositivo mediante capturas y ejecuta acciones estructuradas (tap, escribir, desplazar, navegar, responder) para completar tareas de extremo a extremo. Esta versión ha sido convertida y cuantizada por Xylolabs manteniendo el codificador visual en BF16, con un tamaño de repositorio de 5,2 GB.

El modelo base se obtiene por ajuste fino de Qwen3.5-4B a lo largo de siete rondas de co-evolución datos-modelo, una metodología del proyecto Sico en la que las interacciones del agente alimentan la siguiente iteración de datos de entrenamiento. Con 4.000 millones de parámetros y una ventana de contexto de 262.144 tokens, está pensado para ejecutarse localmente en hardware Apple Silicon mediante `mlx-lm` y `mlx-vlm`. Su relevancia actual radica en que permite desplegar un agente GUI de código abierto con licencia MIT en un portátil Mac, sin depender de servicios en la nube.

La cuantización emplea OBS (optimal brain surgeon) y declara una divergencia KL de 0,001266 frente a BF16 en WikiText-2, con un 98,14 % de coincidencia top-1, lo que la sitúa muy cerca del modelo sin cuantizar a un coste de memoria sustancialmente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (imagen + texto → texto), base Qwen3.5-4B |
| Parametros totales | 4B (según model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MLX 8-bit (OBS); el codificador visual permanece en BF16. Existen variantes MLX de 3, 4 y 6 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), cuantizado en 8 bits |

## Arquitectura y entrenamiento
Sico-GUI-4B es un modelo multimodal decoder-only construido sobre Qwen3.5-4B, con entrada de imagen (captura de pantalla) y texto (tarea del usuario y resúmenes de pasos previos) y salida de texto estructurado: un bloque de razonamiento seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. El entrenamiento se llevó a cabo entre octubre y noviembre de 2026 en 8 × NVIDIA H20 durante 3,4 días repartidos en siete rondas.

La innovación central es la co-evolución datos-modelo: en cada ronda, un modelo más fuerte explora entornos y genera datos que refinan al modelo, y las interacciones del modelo actualizado alimentan la ronda siguiente. El modelo se publicó el 4 de diciembre de 2026 dentro de la familia Sico-GUI (0.8B, 2B, 4B y 9B). No se detalla en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

La conversión a MLX 8 bits se realizó con OBS sobre el checkpoint `4761338ce00b` de microsoft/Sico-GUI-4B, y existe una corrección de nombres de tensores de visión publicada el 22 de diciembre de 2026.

## Capacidades
- Comprensión de capturas de pantalla de Android y generación de acciones GUI estructuradas (tap, type, scroll, navigate, answer) en JSON etiquetado con XML.
- Razonamiento multi-paso con bloque de razonamiento explícito y resumen de cada paso antes de emitir la acción.
- Llamada a herramientas (tool calling) mediante un bloque de tool-call con acción JSON, adecuado para bucles de agente.
- Ejecución de tareas de extremo a extremo en un entorno móvil: el modelo encadena observaciones y acciones hasta completar el objetivo.
- Entrada multimodal imagen + texto con contexto largo de 262.144 tokens, útil para historiales extensos de pasos y capturas.
- Soporte de cuantización MLX en 8 bits con codificador visual en BF16, compatible con `mlx-lm` y `mlx-vlm`.
- Capacidades multilingües: no disponible.

## Casos de uso
- Automatización de pruebas de aplicaciones Android: el modelo recibe la captura actual y la tarea de prueba, y emite la secuencia de taps y escrituras necesaria para recorrer un flujo de UI; su formato de acción JSON facilita la integración con frameworks de testing que ejecutan las acciones vía ADB.
- Asistente de accesibilidad en dispositivo: con 262.144 tokens de contexto puede mantener el historial de pasos de una tarea larga y proponer la siguiente acción al usuario en un Mac conectado al teléfono, sin enviar capturas a la nube.
- Agente GUI local para prototipado en Apple Silicon: la cuantización 8 bits permite cargar el modelo con `mlx-lm`/`mlx-vlm` en un Mac para iterar sobre prompts y políticas de agente sin coste de GPU remota.
- Investigación en co-evolución datos-modelo: el modelo sirve como punto de partida para reproducir el bucle de siete rondas del proyecto Sico y generar nuevos datos de interacción GUI con fines de investigación.
- Automatización de tareas repetitivas de configuración en Android: el modelo puede encadenar navegación por ajustes y escritura de valores, con el resumen de pasos previos como memoria de trabajo.
- Evaluación comparativa de cuantizaciones MLX: las variantes 3/4/6/8 bits con métricas KL y top-1 publicadas permiten estudiar el compromiso precisión-memoria en modelos multimodales, usando `mlx-lm.generate` como punto de entrada.
- Extracción de información de pantallas: ante una captura, el modelo puede responder preguntas sobre el contenido visible y devolver una acción "answer" estructurada, útil en pipelines de atención al cliente sobre aplicaciones móviles.

## Benchmarks y rendimiento
La model card del autor publica métricas de fidelidad de cuantización medidas en NVIDIA H200 frente a BF16, des-cuantizando los pesos MLX al modelo PyTorch:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Plain-text chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8bit | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |
| Xylolabs MLX 6-bit | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 0,004465 | 96,33 % |
| Xylolabs MLX 4-bit | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| Xylolabs MLX 3-bit | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K o métricas de éxito en GUI) en la información disponible.

## Requisitos de hardware
- VRAM o memoria unificada estimada: aproximadamente 5,2-6 GB para inferencia en 8 bits (tamaño del repositorio 5,2 GB, pesos 5,14 GB); debe sumarse el espacio de la caché KV para 262.144 tokens de contexto, que crece de forma apreciable.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (M1/M2/M3/M4 con memoria unificada); en las métricas de fidelidad el autor usó NVIDIA H200 como referencia de evaluación, no como destino de ejecución.
- Cabe en GPU de consumo: sí en Mac con al menos 16 GB de memoria unificada para contexto moderado; el contexto completo de 262.144 tokens requiere bastante más memoria.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Sico-GUI-4B-MLX-8bit --prompt "Hello"`), `mlx-vlm` (fork Neywa-Labs/mlx-vlm) y la guía Model Zoo de Xylolabs. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponible (no se publican cifras en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sico-GUI-4B-MLX-8bit (este) | 4B | 262.144 | MLX 8-bit, safetensors | MIT | Cuantización 8 bits, codificador visual BF16, 5,14 GB |
| Sico-GUI-4B (microsoft, base) | 4B | 262.144 | Original (safetensors PyTorch) | MIT | Modelo sin cuantizar; requiere más memoria y no MLX |
| Xylolabs MLX 4-bit / 6-bit / 3-bit | 4B | 262.144 | MLX 3-6 bit | MIT | Mismas capacidades; 3,25 GB (4-bit), 4,08 GB (6-bit), 2,93 GB (3-bit) |
| Sico-GUI-2B / Sico-GUI-9B | 2B / 9B | 262.144 (familia) | Safetensors original | MIT | Alternativas de la misma familia Sico-GUI en tamaño menor y mayor |

Comparativa de rendimiento frente a otros agentes GUI de terceros: no disponible en la información proporcionada.

## Limitaciones y advertencias
- Sesgos: no disponible; el modelo no documenta análisis de sesgos.
- Riesgo de alucinación: no se publican tasas; el formato de salida exige una acción JSON estructuralmente válida, pero el modelo puede proponer acciones incorrectas sobre la UI, por lo que se recomienda validación y, en entornos de producción, un bucle de control con comprobación de estado posterior.
- Limitación de dominio: Sico-GUI-4B está diseñado específicamente para GUI de Android; su uso fuera de ese dominio no está validado.
- Idiomas: no se especifica cobertura lingüística; el comportamiento en idiomas distintos de los usados en su entrenamiento es desconocido.
- Contexto: la ventana de 262.144 tokens existe, pero en MLX el coste de la caché KV a longitudes extremas puede hacer inviable el despliegue en equipos con poca memoria.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar las obligaciones de atribución y el LICENSE del repositorio.
- Caveat de producción: el 22 de diciembre de 2026 se corrigieron los nombres de tensores de visión en ambos shards; si se descargó antes de esa fecha hay que volver a bajar los pesos. Además, la cuantización se evaluó sobre tasas de fidelidad de tokens y no sobre tasa de éxito de tareas GUI.
- El formato MLX limita el despliegue a hardware Apple; para servidores NVIDIA/AMD se debe usar Sico-GUI-4B original en PyTorch.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-8bit/
- Repositorio mlx-vlm (fork): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio del proyecto tensor de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit/blob/main/BENCHMARKS.md
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Harness de código: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio GitHub de Sico: https://github.com/microsoft/Sico
- Publicación de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Familia Sico-GUI: https://huggingface.co/microsoft/Sico-GUI-0.8B · https://huggingface.co/microsoft/Sico-GUI-2B · https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
