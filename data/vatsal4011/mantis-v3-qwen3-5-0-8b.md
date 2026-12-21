# vatsal4011/mantis-v3-qwen3.5-0.8b

## Resumen

Mantis v3 es un modelo especializado en *visual pointer* (señalización visual de objetivos en pantalla) para macOS, desarrollado por VatsalP117 y publicado en Hugging Face bajo el identificador `vatsal4011/mantis-v3-qwen3.5-0.8b`. Se construye sobre el backbone `Qwen/Qwen3.5-0.8B` al que se añade una cabeza ligera de atención cruzada (`CrossAttentionPointerHead`, `proj_dim=256`, 2,5 MB) que predice un mapa de calor 2D de clic en una única pasada directa (*single forward pass*), evitando la decodificación autorregresiva de coordenadas.

El modelo tiene 853,6 M de parámetros (sin `lm_head`) y está pensado para ejecutarse íntegramente en local sobre Apple Silicon, con un objetivo declarado de 16 GB de RAM en un MacBook Air M4. El repositorio distribuye tres formatos: MLX 6-bit (790,4 MB), MLX 4-bit (611,1 MB) y un checkpoint PyTorch bf16 (1,6 GB) para entrenamiento continuado o recuantización. Es relevante ahora porque cubre el nicho de *computer-use* y automatización de GUI en macOS con latencias de decenas de milisegundos y consumo de memoria inferior a 1,5 GB, algo poco común en modelos de *grounding* visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-0.8B + CrossAttentionPointerHead (proj_dim=256, 2,5 MB) |
| Parametros totales | 853,6 M (sin lm_head) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit (g=64), MLX 4-bit (g=64), PyTorch bf16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX y PyTorch bf16) |

## Arquitectura y entrenamiento

El modelo parte del backbone `Qwen/Qwen3.5-0.8B` y le acopla una cabeza de atención cruzada de dimensión de proyección 256 y 2,5 MB de pesos que genera directamente un mapa de calor 2D sobre la pantalla. La innovación principal es la predicción en una sola pasada: en lugar de generar coordenadas token a token (decodificación autorregresiva lenta), la cabeza produce la distribución espacial del clic de forma directa, lo que reduce la latencia a 254,1 ms en frío y 15,5 ms con caché KV y *fuzzy matching*.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Los benchmarks publicados (Everyday macOS 100, ScreenSpot-v2) sugieren un ajuste específico sobre capturas de pantalla de macOS con resolución 640×384 y 640×400, incluyendo evaluación en dos etapas (*2-stage*) con resolución nativa 768×480.

## Capacidades

- Predicción de coordenadas de clic sobre capturas de pantalla de macOS mediante mapa de calor 2D.
- *GUI grounding*: localización de iconos, botones y elementos de interfaz a partir de instrucciones en lenguaje natural.
- *Computer-use*: soporte para automatización de interacción con aplicaciones de escritorio.
- Resolución de objetivos pequeños: 95,0 % de acierto en elementos menores de 24 px y 96,5 % en iconos en el benchmark interno.
- Ejecución 100 % local en Apple Silicon mediante MLX, sin dependencia de la nube.
- Inferencia de una sola pasada con latencia baja (15,5 ms con caché).
- No se documentan capacidades de generación de texto libre, tool calling, agentes multi-paso, visión general ni audio.

## Casos de uso

- Automatización de flujos de trabajo en macOS: el modelo localiza botones y campos de formulario en capturas de pantalla para que un orquestador ejecute clics reales, con latencias de 15-36 ms que permiten bucles de interacción rápidos.
- Asistentes de accesibilidad: personas con movilidad reducida pueden dictar "pulsa el botón de guardar" y el modelo resuelve la coordenada del objetivo en la pantalla activa.
- Pruebas E2E de aplicaciones de escritorio: integrado en pipelines de QA, permite señalar elementos de la GUI sin depender de selectores DOM o accesibilidad del sistema.
- RPA ligero en portátiles: al caber en menos de 1,5 GB de RAM, se puede ejecutar en segundo plano en un MacBook Air M4 junto a otras aplicaciones.
- Agentes de *computer-use* en local: como componente de percepción de un agente que decide acciones sobre la pantalla sin enviar capturas a servicios externos.
- Prototipado de interfaces controladas por voz o lenguaje natural: el modelo actúa como capa de *grounding* entre la instrucción del usuario y el sistema operativo.
- Investigación en *GUI grounding*: el checkpoint PyTorch bf16 permite entrenamiento continuado y recuantización para experimentar con nuevos dominios visuales.

## Benchmarks y rendimiento

| Benchmark (mlx-6bit) | Mantis v1 | Mantis v2 | Mantis v3 |
|---|---|---|---|
| Everyday macOS 100 (640×384, 1-stage) | 83,0 % | 92,0 % (4,48 px) | 95,0 % (3,86 px) |
| Everyday 100 iconos (n=29) | — | 86,2 % | 96,5 % |
| Everyday 100 micro <24 px (n=40) | 67,5 % | 85,0 % | 95,0 % |
| ScreenSpot-v2 zero-shot 1-stage (640×400, n=400) | 53,5 % | 63,0 % | 65,8 % |
| ScreenSpot-v2 Native zero-shot 2-stage (640×400 + 384) | 71,2 % | 80,5 % | 79,5 % (desktop_macos 85,4 %) |
| ScreenSpot-v2 Native zero-shot 2-stage (768×480 + 384) | — | — | 81,0 % (93,3 px, micro 75,0 %) |
| Latencia p50 (frío / fuzzy+KV / E2E Quartz) | 245 ms / — / — | 243 ms / 13 ms / 34 ms | 254,1 ms / 15,5 ms / 36,4 ms |
| Memoria MLX pico | 1,30 GB | 1,31 GB | 1,31 GB |

Mediciones realizadas en Apple M4 Air con GPU Metal en subprocesos aislados.

## Requisitos de hardware

- VRAM/RAM estimada: 1,31 GB de memoria MLX pico en 6-bit; 1,17 GB en 4-bit; 1,71 GB de pesos activos en PyTorch bf16.
- GPU recomendadas: Apple Silicon (M4 Air de 16 GB como objetivo declarado). No se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; no está pensado para GPUs de escritorio NVIDIA.
- Opciones de despliegue: Apple MLX (librería `mlx`), con runner propio en https://github.com/VatsalP117/mantis. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 254,1 ms p50 en frío, 15,5 ms con caché KV y *fuzzy matching*, 36,4 ms extremo a extremo con repetición Quartz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mantis v3 (Qwen3.5-0.8B + Pointer Head) | 853,6 M | No disponible | Everyday macOS 95,0 %; ScreenSpot-v2 65,8 % (1-stage) | No disponible | Hugging Face + GitHub |
| Mantis v2 | No disponible | No disponible | Everyday macOS 92,0 %; ScreenSpot-v2 63,0 % | No disponible | Repositorio del autor |
| Mantis v1 | No disponible | No disponible | Everyday macOS 83,0 %; ScreenSpot-v2 53,5 % | No disponible | Repositorio del autor |

No se dispone de datos de otros modelos de *GUI grounding* comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en *visual pointer* sobre macOS; no es un modelo de propósito general y no genera texto libre.
- Los benchmarks se han medido en un único hardware (Apple M4 Air) y con resoluciones fijas (640×384, 640×400, 768×480); el rendimiento fuera de esas condiciones no está documentado.
- No se especifica la licencia, por lo que el uso comercial queda sujeto a verificación previa con el autor.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio macOS.
- La evaluación ScreenSpot-v2 en dos etapas empeora ligeramente en v3 respecto a v2 (79,5 % frente a 80,5 %), lo que sugiere un compromiso entre precisión en una etapa y en dos etapas.
- El modelo depende de MLX y Apple Silicon; no hay soporte documentado para CUDA ni para despliegue en servidores Linux.
- Riesgo de alucinación de coordenadas en interfaces no vistas durante el entrenamiento; no se documenta ningún mecanismo de calibración de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/vatsal4011/mantis-v3-qwen3.5-0.8b
- Código y runner: https://github.com/VatsalP117/mantis
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
