# netprojects/Qwen3.8-27B-opencode-MLX-6bit

## Resumen

Qwen3.8-27B-opencode-MLX-6bit es una cuantización en formato MLX (6 bits, afinidad por grupos de 64) del modelo Qwen/Qwen3.8-27B adaptado con un LoRA entrenado por harness-hub para funcionar como el agente de programación detrás de OpenCode. Lo publica el usuario netprojects en Hugging Face y está pensado exclusivamente para Apple Silicon, donde se ejecuta a través de mlx-lm, mlx-vlm o LM Studio en su backend MLX.

El adaptador se entrenó mediante aprendizaje por refuerzo (AsyncGRPO en TRL) sobre tareas de ingeniería de software y de terminal, de modo que el modelo herede la capacidad general de Qwen3.8-27B pero especialice su comportamiento en flujos de agente de código: edición de ficheros, ejecución de comandos, uso de herramientas y razonamiento en varios pasos. El build cuantizado a 6 bits ocupa 23,1 GB en disco, conserva el codificador de visión y la capa MTP del modelo original, y según las métricas del autor coincide en el 98,7 % de los siguientes tokens con el bf16 de referencia (KL de 0,0014).

Es relevante porque lleva un agente de programación de 27B a un Mac de 48 GB de memoria unificada con pérdida de fidelidad mínima, ofreciendo una alternativa local a los agentes en la nube sin salir del ecosistema MLX. El temple de uso recomendado es con el modo de razonamiento desactivado (etiquetas think desactivadas), ya que así se entrenó y evaluó el adaptador.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Qwen3.8-27B) con codificador de visión y capa MTP, adaptado mediante LoRA y convertido a MLX |
| Parametros totales | 27B (según el nombre del modelo base; recuento de parámetros no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits afín con grupos de 64 (linear layers); el repositorio familiar ofrece también 3, 4, 8 bits y bf16 en MLX, y variantes GGUF |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`, tag `safetensors`) |

## Arquitectura y entrenamiento

Sobre una base Qwen/Qwen3.8-27B (revisión `3756181`) se aplicó el LoRA de harness-hub/Qwen3.8-27B-opencode-adapted (revisión `b4171c0`), que harness-hub entrenó con RL (AsyncGRPO en TRL) para ser el modelo de OpenCode en tareas de ingeniería de software y de terminal. La conversión a MLX se hizo con mlx-vlm e incluye el codificador de visión y la capa MTP (multi-token prediction) de Qwen; la cuantización a 6 bits es afín por grupos de 64 en las capas lineales. El tokenizador y la plantilla de chat son los de harness-hub, sin cambios, con el mismo vocabulario y formato de llamadas a herramientas que Qwen3.8-27B (formato XML de Qwen).

El autor reporta que el adaptador, usado con el razonamiento desactivado, iguala al modelo base en modo de razonamiento con el máximo esfuerzo generando aproximadamente una sexta parte de los tokens. La tabla de fidelidad publicada en la model card indica, para este build de 6 bits, un 98,7 % de coincidencia en el siguiente token respecto al bf16 y una KL de 0,0014 (el 8 bits llega a 99,2 % / 0,0004; el 4 bits a 96,7 % / 0,0203; el 3 bits a 93,4 % / 0,0812).

## Capacidades

- Generación de texto, razonamiento, programación y matemáticas heredados del modelo base Qwen3.8-27B.
- Entrada de imagen y texto (`pipeline_tag: image-text-to-text`), con el codificador de visión incluido en el build; se usa con mlx-vlm.
- Agente de programación: edición y depuración de código, ejecución de comandos de terminal y tareas de ingeniería de software en varios pasos.
- Soporte de tool calling / function calling con el formato XML de Qwen.
- Compatibilidad directa con OpenCode como proveedor local compatible con la API de OpenAI (mlx-lm server).
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Modo de razonamiento (etiquetas think) disponible en la plantilla de chat, pero el adaptador se entrenó y recomienda usarse con este desactivado; en mlx-vlm permanece desactivado salvo indicación expresa.

## Casos de uso

- Agente de programación local en Mac: sirviendo el modelo con `mlx_lm.server` en el puerto 8000 y apuntando OpenCode a `http://localhost:8000/v1`, se obtiene un agente que resuelve incidencias (por ejemplo, analizar por qué fallan los tests de un fichero y corregir el bug) sin enviar código a servicios externos.
- Revisión de capturas de terminal o de IDE: con mlx-vlm se puede pasar una captura de pantalla y pedir que interprete el error mostrado en la terminal o en el editor, útil para diagnóstico de fallos de compilación o de tests.
- Integración en un pipeline de CI/CD local: exposición del modelo como endpoint compatible con OpenAI para que los scripts de revisión de PRs y las tareas de parcheo automático se ejecuten en la máquina del desarrollador.
- Adaptación de prototipos de agentes multi-paso: al soportar llamadas a herramientas y generación con pocos tokens en modo sin razonamiento, encaja en flujos donde el coste por paso importa y se prefiera latencia baja.
- Generación y refactorización de código a partir de una imagen de diseño o diagrama: el modelo acepta entrada multimodal y puede generar el código base a partir de una captura o esquema.
- Puesta a punto de un entorno de desarrollo offline en portátiles Apple: para equipos con 48 GB de memoria unificada el build de 6 bits ocupa 23,1 GB y deja margen para macOS y prompts largos, lo que permite trabajar sin conexión.

## Benchmarks y rendimiento

Datos publicados por harness-hub en la model card, en el entorno de OpenCode y con el razonamiento desactivado, como mejora frente al modelo base Qwen3.8-27B:

| Benchmark | Modelo base | Qwen3.8-27B-opencode-adapted |
|---|---|---|
| SWE-bench Pro (hard 51) | 35,3 % | 51,0 % |
| Terminal-Bench 2.1 | 46,4 % | 52,4 % |

Calidad de la cuantización de este build frente al bf16 de referencia:

| Métrica | 6 bits (este build) |
|---|---|
| Coincidencia en siguiente token con bf16 | 98,7 % |
| Divergencia KL vs bf16 | 0,0014 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks multilingües en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el peso pesa 23,1 GB; según la tabla del autor está destinado a Macs de 48 GB, reservando aproximadamente el 40 % de la memoria para macOS y una ventana de prompt larga.
- Mac con 48 GB: build recomendado (6 bits, 23,1 GB). Con 32 GB la opción que sugiere el autor es 4 bits (16,3–16,5 GB) o GGUF Q4_K_M (16,8 GB); con 24 GB, 3 bits (13,8 GB) o GGUF Q3_K_M (13,5 GB); con 64 GB o más, 8 bits (30,0 GB); con 128 GB, bf16 (55,6 GB).
- Solo Apple Silicon: no es un build pensado para GPUs NVIDIA; para ese caso el repositorio familiar ofrece GGUF (llama.cpp/Ollama/LM Studio).
- Despliegue: `mlx-lm` (>= 0.32.2) para texto y servidor compatible con OpenAI, `mlx-vlm` (>= 0.7.11) para multimodal y LM Studio con backend MLX. No aplica vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El autor sí indica que en modo sin razonamiento el adaptador genera aproximadamente una sexta parte de los tokens que el base en máximo esfuerzo de razonamiento, lo que reduce el coste computacional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad/fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-opencode-MLX-6bit (este) | 27B (no verificado) | No disponible | 98,7 % match bf16, KL 0,0014 | Apache 2.0 | Hugging Face (MLX, Apple Silicon) |
| netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit | 27B (no verificado) | No disponible | 99,2 % match bf16, KL 0,0004; 30,0 GB | Apache 2.0 | Hugging Face (MLX) |
| netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit | 27B (no verificado) | No disponible | 96,7 % match bf16, KL 0,0203; 16,3 GB | Apache 2.0 | Hugging Face (MLX) |
| harness-hub/Qwen3.8-27B-opencode-adapted | 27B (no verificado) | No disponible | Adaptador LoRA de referencia (no cuantizado) | Apache 2.0 | Hugging Face |

No se dispone de comparativa frente a modelos de código de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a modelos de 27B: para tareas de código conviene validar las salidas con tests y revisión humana.
- El adaptador se entrenó y evaluó con el razonamiento desactivado; usarlo con las etiquetas think activadas puede degradar el comportamiento esperado.
- Solo disponible en formato MLX: requiere Apple Silicon y no funciona en GPUs NVIDIA, AMD ni en entornos Linux con CUDA.
- Las métricas de fidelidad y calidad de cuantización son las publicadas por el autor en la model card; no se aportan resultados de benchmarks generales (MMLU, HumanEval) ni de idiomas.
- Idiomas soportados y longitud de contexto no disponibles en la información; no asumir cobertura multilingüe sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen y el adaptador de harness-hub tienen sus propias condiciones que conviene revisar en sus fichas.
- El nombre y tamaño declarados (27B) no están verificados por el repositorio; el autor advierte explícitamente de que no hay que inferir tamaño de pesos ni VRAM a partir del recuento.

## Enlaces

- Ficha Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-MLX-6bit
- Adaptador base: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Build 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Build 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Adaptador MLX (LoRA): https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Variantes GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- OpenCode: https://opencode.ai
- Esquema de configuración de OpenCode: https://opencode.ai/config.json
