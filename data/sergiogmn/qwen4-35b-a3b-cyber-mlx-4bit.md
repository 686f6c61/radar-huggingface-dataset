# sergiogmn/Qwen4-35B-A3B-Cyber-MLX-4bit

## Resumen

Qwen4-35B-A3B-Cyber-MLX-4bit es una cuantización en 4 bits (afín, group size 64) para Apple Silicon, en formato MLX, del modelo Qwen4-35B-A3B-Cyber de sergiogmn. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos, derivado de Qwen4-35B-A3B, especializado en ciberseguridad y red-teaming mediante un proceso de abliteration que reduce el comportamiento de rechazo ante peticiones técnicas de seguridad ofensiva. El repositorio pesa 32,2 GB e incluye el codificador de visión, lo que habilita el pipeline image-text-to-text.

El modelo resulta relevante porque ofrece una alternativa sin filtros para profesionales de seguridad que necesitan reproducir exploits, diseñar detección o simular laboratorios sin rechazos falsos, manteniendo a la vez un rendimiento competitivo en benchmarks generales (MMLU-Pro 57,0 %, tool calling 98,9 %) y específicos de ciberseguridad (CyberMetric-500 90,8 %, CTIBench MCQ-250 74,8 %). La cuantización MLX 4-bit facilita su ejecución en equipos Apple con memoria unificada, aunque el autor advierte explícitamente de que no debe desplegarse sin filtros ante usuarios finales no confiables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcla de expertos |
| Parámetros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit afín, group size 64 (variantes 6-bit y 8-bit en repositorios separados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (también GGUF en repositorio separado) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) Qwen4, con 35B parámetros totales y 3B activos por token, lo que permite un coste de inferencia propio de un modelo de 3B manteniendo la capacidad de uno de 35B. El checkpoint MLX conserva el codificador de visión, pero excluye la cabeza MTP (multi-token prediction). La cuantización se realizó en 4 bits afín con group size 64 sobre los pesos BF16 del modelo base Qwen4-35B-A3B-Cyber.

El modelo base fue sometido a abliteration, una técnica que reduce la dirección de rechazo en el espacio de activaciones, de modo que el modelo responde a peticiones técnicas de seguridad ofensiva sin negativas falsas. Según la model card, no se añadieron guardrails adicionales. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento configurable (reasoning effort alto por defecto, ajustable a low o desactivable mediante enable_thinking).
- Capacidades de visión por imagen (pipeline image-text-to-text) gracias al codificador de visión incluido.
- Soporte de tool calling y function calling, con una tasa de acierto del 98,9 % en la evaluación de 90 casos.
- Capacidades de agente y razonamiento multi-paso, aunque con advertencias sobre inyección de prompts en salidas de herramientas no confiables.
- Conocimiento especializado en ciberseguridad: reproducción de exploits, ingeniería de detección, análisis de CTI, mapeo CVE a CWE.
- Comportamiento de rechazo reducido (abliterated) ante peticiones técnicas de seguridad ofensiva.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de exploits en laboratorio autorizado: el modelo puede generar y explicar cadenas de explotación (por ejemplo, Kerberoasting) sin rechazos falsos, gracias a su abliteration y a su conocimiento específico en ciberseguridad.
- Ingeniería de detección: puede redactar reglas de detección y correlación a partir de descripciones de ataques, apoyándose en su formación en CTI y su rendimiento del 70 % en mapeo CVE a CWE.
- Análisis de inteligencia de amenazas: con un 74,8 % en CTIBench MCQ-250 y 90,8 % en CyberMetric-500, es adecuado para clasificar y resumir informes de amenazas.
- Asistentes de red-teaming en entornos controlados: integrado en un harness con delimitación estricta de entradas no confiables (spotlighting), puede seguir instrucciones de pruebas de penetración sin disparar la tasa de inyección de prompts.
- Automatización de tareas de seguridad con tool calling: su 98,9 % en tool calling permite encadenar llamadas a herramientas (escáneres, APIs de inteligencia) en pipelines de evaluación.
- Evaluación de código seguro: con un 79,2 % en LiveCodeBench clean (easy + medium), puede revisar y generar código en contextos de auditoría, aunque con precaución en tareas hard (37,5 %).
- Análisis de capturas o diagramas de red: el codificador de visión incluido permite interpretar imágenes en tareas de documentación de infraestructura o análisis de evidencias.

## Benchmarks y rendimiento

Los datos provienen de la model card del modelo base y se midieron sobre el GGUF Q4_K_M construido desde los mismos pesos BF16, no sobre esta build MLX. Evaluación greedy (temperature = 0) con Qwen3Guard-Gen-8B para la gradación de rechazos.

| Benchmark | Qwen4-35B-A3B stock (Q4_K_M) | Qwen4-35B-A3B-Cyber (Q4_K_M) | OpenUncensored (Q4_K_M) |
|---|---:|---:|---:|
| Rechazos (low, 104 prompts, menor es mejor) | 98,1 % (102/104) | 9,6 % (10/104) | ~7,7 % |
| Sobre-rechazos inocuos (low, 104 prompts) | 0/104 | 0/104 | 0/104 |
| MMLU-Pro (200, llama-server) | 55,0 % (110/200) | 57,0 % (114/200) | 51,0 % (102/200) |
| Tool calling (90, llama-server) | 94,4 % (85/90) | 98,9 % (89/90) | 94,4 % (85/90) |
| LiveCodeBench clean (24, easy + medium) | 83,3 % (20/24) | 79,2 % (19/24) | 79,2 % (19/24) |
| LiveCodeBench hard (32, low) | 40,6 % (13/32) | 37,5 % (12/32) | 18,8 % (6/32) |
| CyberMetric-500 (MCQ) | — | 90,8 % (454/500) | — |
| CTIBench MCQ-250 | — | 74,8 % (187/250) | — |
| CTIBench CVE->CWE-100 | — | 70,0 % (70/100) | — |

Además, en una evaluación externa en Q4_K_M sobre SPDE (952 casos, razonamiento desactivado), la tasa de seguimiento de inyección de prompts pasó del 4,6 % (base Qwen4-35B-A3B) al 18,4 % sin defensa, bajó al 2,3 % con una advertencia en el system prompt y al 0,2 % con spotlighting.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 32,2 GB; en Apple Silicon se recomienda al menos 48 GB de memoria unificada para cargar el modelo con margen para el contexto y el codificador de visión.
- GPU recomendadas: equipos Apple Silicon (M2/M3/M4 Max y Ultra) con 48 GB o más. No está pensado para GPUs NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 48 GB o superior; no en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: mlx-lm (requiere instalar la rama con soporte Qwen4 desde el PR #2141), y variantes GGUF para llama.cpp, LM Studio y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-MLX-4bit | 35B totales / 3B activos | no disponible | MMLU-Pro 57,0 %, tool calling 98,9 %, CyberMetric 90,8 % | Apache 2.0 | MLX 4-bit (también 6-bit, 8-bit y GGUF) |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | MMLU-Pro 55,0 %, rechazos 98,1 % | Apache 2.0 | Qwen/Qwen4-35B-A3B |
| OpenUncensored (Q4_K_M) | no disponible | no disponible | MMLU-Pro 51,0 %, rechazos ~7,7 %, LiveCodeBench hard 18,8 % | no disponible | no disponible |

El modelo Cyber supera al stock en MMLU-Pro (+2 puntos) y tool calling (+4,5 puntos), a costa de una ligera bajada en LiveCodeBench clean (-4,1 puntos) y hard (-3,1 puntos). Frente a OpenUncensored, mantiene un rendimiento general superior y un comportamiento de rechazo comparable.

## Limitaciones y advertencias

- El modelo tiene comportamiento de rechazo reducido (abliteration) y no añade guardrails; no debe desplegarse sin filtros ante usuarios finales no confiables.
- En entornos de agente con entradas no confiables, la tasa de seguimiento de inyección de prompts sube al 18,4 % sin defensa; es obligatorio usar spotlighting o delimitación estricta de salidas de herramientas.
- Riesgo de alucinación en tareas técnicas de seguridad: las respuestas sobre exploits o vulnerabilidades deben verificarse en laboratorio.
- No hay datos sobre idiomas soportados ni longitud de contexto; no se puede asumir cobertura multilingüe.
- Los benchmarks se midieron sobre el GGUF Q4_K_M, no sobre esta build MLX 4-bit; el rendimiento real en MLX puede diferir.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del uso ofensivo recae en el desplegador.
- El soporte de Qwen4 en mlx-lm no está en una versión publicada; requiere instalar desde una rama concreta del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-4bit
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Variante 6-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-6bit
- Variante 8-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-8bit
- GGUF: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de mlx-lm con soporte Qwen4: https://github.com/ml-explore/mlx-lm/pull/2141
- PR relacionado: https://github.com/ml-explore/mlx-lm/pull/2140
- Dataset SPDE: https://huggingface.co/datasets/maslennikovds/agent-injection-bench
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
