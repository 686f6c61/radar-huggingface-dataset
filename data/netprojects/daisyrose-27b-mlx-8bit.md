# netprojects/DaisyRose-27B-MLX-8bit

## Resumen

DaisyRose-27B-MLX-8bit es la conversión a MLX (Apple Silicon) en cuantización de 8 bits del modelo RadixArk/DaisyRose-27B, un modelo de 27.781 millones de parámetros derivado de Qwen3.8-27B. RadixArk lo ha entrenado exclusivamente con aprendizaje por refuerzo (sin SFT ni destilación) sobre aproximadamente 1.200 tareas de agente de horizonte largo, manteniendo la arquitectura, tokenizador, plantilla de chat, comprensión de imágenes y contexto de 256K del modelo base. Esta build concreta, publicada por netprojects, incluye el codificador visual y la capa de predicción multi-token (MTP) propia del modelo, con las capas lineales cuantizadas a 8 bits afines con grupo de 64.

El interés de esta ficha reside en dos factores. Primero, el modelo base está optimizado para razonamiento con modo thinking por defecto y para tareas agénticas de terminal y de ingeniería de software, con mejoras notables frente a Qwen3.8-27B en benchmarks como Terminal Bench 4.1 (12,0 frente a 5,6) o SWE Bench Pro v2 (94,7 frente a 91,3). Segundo, la conversión a MLX permite ejecutar un modelo multimodal de 27B en Macs con memoria unificada, con un tamaño de 29,9 GB y un pico de memoria medido de 29,7 GB para prompts de 8K tokens.

La build está pensada para Macs de 48 GB o más, aunque con límites de memoria GPU elevados puede funcionar en equipos de 32 GB con contextos cortos. Emplea la licencia Apache 2.0 y se distribuye en formato safetensors con pesos MLX, lista para mlx-lm y mlx-vlm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.8-27B), con capa MTP propia para decodificación especulativa |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens (heredada del modelo base) |
| Tipos de cuantizacion | 8 bits afín, grupo de 64 (esta build); el autor publica también 6, 4, 3, 2.5 bits y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), con `model-mtp.safetensors` separado para la capa MTP |
| Tamano del repo | 30,0 GB (29,9 GB de pesos) |
| Bits por peso | 8,63 |
| Modelo base | RadixArk/DaisyRose-27B (revisión `293a7a2`) |
| Pipeline | image-text-to-text |
| Libreria | mlx (mlx-lm >= 0.32.2, mlx-vlm >= 0.7.11) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer multimodal con codificador visual y comprensión de imágenes, tokenizador y plantilla de chat idénticos al modelo base. La conversión a MLX mantiene tanto el codificador visual como la capa de predicción multi-token (MTP) propia de DaisyRose, cuantizada también a 8 bits, que actúa como modelo borrador integrado para decodificación especulativa. Según la model card, la configuración y la lista de tensores de RadixArk/DaisyRose-27B son idénticas a las de Qwen3.8-27B.

El entrenamiento del modelo base es destacable: RadixArk aplicó únicamente aprendizaje por refuerzo, sin supervisión fina ni destilación, sobre unas 1.200 tareas de agente de horizonte largo. El resultado conserva las capacidades del Qwen3.8-27B original (visión, contexto de 256K, plantilla de chat) y añade un modo de razonamiento por defecto con niveles de esfuerzo (`xhigh`, `medium`, `low`) configurables mediante la plantilla de chat. La build MLX ha sido validada verificando que todos los ficheros del modelo base coinciden con los hashes SHA-256 del Hub y que cada build cuantizada es exactamente reproducible.

## Capacidades

- Generación de texto y razonamiento con modo thinking por defecto, con niveles de esfuerzo configurables (`xhigh` por defecto, `medium`, `low`) y posibilidad de desactivarlo con `enable_thinking=False`.
- Comprensión de imágenes (image-text-to-text) mediante el codificador visual incluido en la build.
- Tool calling y function calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que mlx-lm expone como `tool_calls` compatibles con OpenAI.
- Razonamiento agéntico multi-paso, orientado a tareas de terminal, ingeniería de software y flujos de horizonte largo.
- Capacidades de código y matemáticas reforzadas por el entrenamiento con RL sobre tareas de agente.
- Decodificación especulativa mediante la capa MTP integrada, que actúa como modelo borrador cuando se pasa el mismo repositorio como `--draft-model` con `--draft-kind mtp`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas de terminal y shell: el modelo está entrenado específicamente sobre tareas agénticas de horizonte largo y obtiene 12,0 en Terminal Bench 4.1 frente a 5,6 del base, por lo que es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en sesiones prolongadas.
- Asistencia en ingeniería de software: con 94,7 en SWE Bench Pro v2 y 46,2 en DeepSWE v1.1, puede integrarse en flujos de resolución de issues, generación de parches y revisión de código dentro de pipelines de CI/CD.
- Análisis de capturas de terminal o de interfaz: gracias al codificador visual y al pipeline image-text-to-text, puede recibir una captura y responder preguntas sobre el error mostrado, útil en herramientas de soporte técnico.
- Agentes autónomos con tool calling: la plantilla devuelve `tool_calls` en formato OpenAI, lo que permite conectarlo a frameworks de agentes que orquestan APIs, bases de datos o sistemas de ficheros.
- Razonamiento matemático y científico asistido: con 90,7 en GPQA Diamond y 34,3 en HLE (solo texto), es adecuado para asistencia en problemas de nivel experto donde se requiere cadena de razonamiento larga.
- Despliegue local en Mac para desarrollo y prototipado: al ejecutarse con mlx-lm y mlx-vlm sobre Apple Silicon, permite probar un modelo de 27B multimodal sin depender de GPU dedicadas ni de servicios en la nube.
- Generación de código con decodificación acelerada: el uso de la capa MTP como borrador reduce la latencia en tareas de generación de código con decodificación greedy, manteniendo la verificación por el modelo completo.

## Benchmarks y rendimiento

Resultados publicados por RadixArk para los pesos BF16/FP8 originales (no para esta build MLX):

| Benchmark | DaisyRose-27B | Qwen3.8-27B |
|---|---:|---:|
| Terminal Bench 4.1 | 12,0 | 5,6 |
| Terminal Bench 2.1 | 75,5 | 73,0 |
| DeepSWE v1.1 | 46,2 | 42,2 |
| SWE Bench Pro v2 | 94,7 | 91,3 |
| HLE (solo texto) | 34,3 | 33,9 |
| IFBench | 82,4 | 79,5 |
| GPQA Diamond | 90,7 | 89,2 |

Métricas de fidelidad de la cuantización de esta build (8 bits), medidas por el autor de la conversión:

| Metrica | Valor |
|---|---|
| Bits por peso | 8,63 |
| Mismo siguiente token que bf16 | 99,5% |
| KL frente a bf16 | 0,0004 |
| GSM8K (50 preguntas, thinking off, greedy) | 45/50 |
| Pico de memoria con prompt de 8K tokens | 29,7 GB |
| Tool call / coding / thinking / vision | pass / 3/3 / 2/2 / pass |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 29,9 GB de pesos y 29,7 GB de pico medido con prompt de 8K tokens en mlx-lm (texto). Contextos más largos requieren más memoria.
- Mac recomendado: 48 GB o más según el criterio del autor (el límite de memoria GPU por defecto es aproximadamente dos tercios de la RAM hasta 36 GB y tres cuartos por encima).
- En Macs de 32 GB puede ejecutarse elevando el límite de memoria GPU, por ejemplo `sudo sysctl iogpu.wired_limit_mb=27000`, dejando varios GB para macOS y aplicaciones; en ese caso conviene usar contextos cortos o la build de 6 bits.
- GPU dedicadas: no aplica; esta build es específica para Apple Silicon (MLX). Para CUDA habría que usar los pesos originales de RadixArk.
- Opciones de despliegue: `mlx_lm.server` (servidor compatible con OpenAI), `mlx_lm.generate` en Python, `mlx_vlm.generate` para entradas con imagen y `mlx_vlm.generate` con `--draft-model` y `--draft-kind mtp` para decodificación especulativa. También se menciona compatibilidad con LM Studio en las etiquetas.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que la capa MTP acelera la decodificación y que con decodificación greedy el texto coincide con la decodificación normal salvo en empates cercanos.
- Verificado en MacBook Pro M5 Max de 128 GB con mlx 0.32.4, mlx-lm 0.32.2 y mlx-vlm 0.7.11.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---:|---|---|---|---|
| DaisyRose-27B-MLX-8bit | 27,78B | 256K | Apache 2.0 | MLX, Apple Silicon | Esta build; 8,63 bits por peso, 99,5% de coincidencia con bf16 |
| DaisyRose-27B-MLX-6bit | 27,78B | 256K | Apache 2.0 | MLX, Apple Silicon | 23,1 GB, 98,7% de coincidencia, recomendada por el autor para 36 GB+ |
| DaisyRose-27B-MLX-4bit | 27,78B | 256K | Apache 2.0 | MLX, Apple Silicon | 16,3 GB, 95,8% de coincidencia, para 32 GB+ |
| Qwen3.8-27B | 27B (aprox.) | 256K | No disponible en la información | Pesos originales | Modelo base; peor en Terminal Bench 4.1, DeepSWE y SWE Bench Pro v2 según RadixArk |

## Limitaciones y advertencias

- La cuantización a 8 bits introduce una divergencia mínima frente a bf16 (99,5% de mismo siguiente token, KL 0,0004), pero no es idéntica al modelo original; para máxima fidelidad existe la build bf16 de 55,6 GB.
- El modo thinking está activado por defecto en mlx-lm y consume tokens adicionales; en mlx-vlm está desactivado salvo que se pase `--enable-thinking`, lo que puede producir respuestas menos elaboradas si no se configura.
- Con decodificación especulativa MTP y decodificación greedy, las respuestas largas pueden divergir ligeramente del decodificado normal en empates cercanos.
- El modelo base se entrenó exclusivamente con RL sobre tareas de agente; no se dispone de información sobre sesgos, composición del dataset ni filtrado de datos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingüe homogéneo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE del repositorio y las condiciones del modelo base RadixArk/DaisyRose-27B.
- Esta build está limitada a Apple Silicon con MLX; no es desplegable en CUDA, ROCm ni TPU sin reconversión.
- El contexto de 256K es teórico: la memoria necesaria crece con la longitud del prompt y el pico medido de 29,7 GB corresponde a 8K tokens, no a la ventana completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/DaisyRose-27B-MLX-8bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Build de 6 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-6bit
- Build de 4 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-3bit
- Build de 2.5 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/DaisyRose-27B-MLX-bf16
