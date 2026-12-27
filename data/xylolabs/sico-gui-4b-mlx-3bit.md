# Xylolabs/Sico-GUI-4B-MLX-3bit

## Resumen
Sico-GUI-4B es un modelo multimodal de tipo decoder-only desarrollado por Microsoft (proyecto Sico) que actúa como agente de interfaz gráfica para Android: recibe una tarea de usuario junto con una captura de pantalla y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completarlas de extremo a extremo. Se construye sobre Qwen3.5-4B y se afina durante siete rondas de «Data–Model Co-Evolution», un bucle cerrado en el que las interacciones del modelo generan los datos de entrenamiento de la ronda siguiente. Su ventana de contexto alcanza 262.144 tokens.

La ficha describe la variante **Sico-GUI-4B-MLX-3bit** publicada por Xylolabs, una conversión a pesos MLX cuantizados a 3 bits mediante OBS (quantization-aware, con el codificador de visión preservado en BF16) para ejecutarse en `mlx-lm` y `mlx-vlm` sobre Apple Silicon. El repositorio ocupa 2,9 GB y mantiene la licencia MIT del modelo base, lo que la convierte en una opción práctica para prototipar agentes GUI en portátiles Mac sin GPU dedicada.

Su relevancia actual radica en dos frentes: por un lado, el proyecto Sico aborda la evolución conjunta de datos y modelo aplicada al dominio GUI, un enfoque pionero en la publicación de Microsoft; por otro, la cuantización a 3 bits permite desplegar un agente de 4B con contexto de 262K en hardware de consumo, un compromiso calidad–tamaño que el autor documenta con datos medidos de divergencia KL frente al modelo BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (imagen + texto → texto); modelo base Qwen3.5-4B con codificador de visión |
| Parametros totales | ~4B (según model card de Sico-GUI-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (MLX, cuantización OBS; codificador de visión en BF16). Existen también variantes MLX de 4, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (MLX, cuantizados), un único archivo `model-00001-of-00001.safetensors`; biblioteca `mlx` |

| Otros datos | Valor |
|---|---|
| Desarrollador de la cuantización | Xylolabs |
| Desarrollador del modelo base | Microsoft (proyecto Sico) |
| Base model | microsoft/Sico-GUI-4B (commit `4761338ce00b`) |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 2,9 GB (pesos 3 bit: 2,93 GB) |
| Fecha de creación en HF | 2026-12-05 |
| Última actualización | 2026-12-27 |
| Descargas / likes | 274 / 0 |

## Arquitectura y entrenamiento
Sico-GUI-4B es un modelo multimodal decoder-only que procesa texto (tarea del usuario y resúmenes de pasos previos) más una imagen (captura de pantalla actual) y genera un bloque de razonamiento seguido de un bloque de tool-call con una acción JSON etiquetada en XML. Se afina a partir de Qwen/Qwen3.5-4B mediante siete rondas de entrenamiento realizadas entre octubre y noviembre de 2026, con 3,4 días acumulados de cómputo en 8 × NVIDIA H20.

El proyecto Sico introduce el concepto de «Data–Model Co-Evolution»: en cada ronda, un modelo más fuerte explora trayectorias adicionales, enriquece el State Machine Graph (SMG) de cada aplicación y genera nuevas tareas y datos de entrenamiento para la siguiente iteración, de modo que datos y modelo se refinan mutuamente. Sobre esa base, la variante MLX 3-bit de Xylolabs aplica cuantización OBS a los pesos del decoder (manteniendo el codificador de visión en BF16) para su consumo con `mlx-lm` y `mlx-vlm` en Apple Silicon. El autor publicó el 2026-12-22 una corrección de los nombres de tensores de visión en el archivo único de safetensors.

## Capacidades
- Comprensión de capturas de pantalla de Android y de texto de tareas de usuario.
- Emisión de acciones estructuradas de agente GUI: tap, type, scroll, navigate y answer, encapsuladas en un bloque tool-call con JSON etiquetado en XML.
- Modo de razonamiento explícito: genera un bloque de razonamiento y un resumen de paso antes de la acción (etiquetas think propias del modelo base, no literales).
- Planificación de tareas multi-paso end-to-end en dispositivos Android.
- Soporte de tool calling / function calling con esquema JSON.
- Contexto muy largo (262.144 tokens), útil para historiales largos de trayectorias y múltiples capturas encadenadas.
- Capacidad conversational marcada en la pipeline (image-text-to-text).
- Capacidades multilingües: no disponibles (no se documentan idiomas en la información proporcionada).

## Casos de uso
- **Automatización de tareas en Android**: el modelo observa la captura de pantalla actual y emite taps, scroll y texto para completar tareas como rellenar formularios, navegar ajustes o lanzar aplicaciones. La ventana de 262K permite mantener el historial completo de la trayectoria.
- **Agente embebido en portátil Mac**: gracias a los 3 bit y a la integración con `mlx-lm`/`mlx-vlm`, se puede ejecutar un agente GUI en Apple Silicon sin GPU dedicada, útil para pruebas de prototipado local y desarrollo offline.
- **Evaluación de estado de pantalla en pipelines de QA**: capturas sucesivas se envían al modelo para decidir el siguiente paso y comprobar si la app ha alcanzado el estado esperado, integrándose en suites de test de UI Android.
- **Asistente personal de productividad**: el modelo recibe la tarea y las capturas de las últimas acciones y propone la siguiente interacción (por ejemplo, «abre el correo, busca facturas y etiqueta las de diciembre»).
- **Recopilación de trayectorias para reentrenamiento**: al generar acciones y resúmenes de paso de forma consistente, el modelo puede servir como agente explorador para alimentar de datos el siguiente ciclo de Data–Model Co-Evolution.
- **Generación de scripts de automatización**: a partir de una tarea y capturas de pantalla, el modelo produce secuencias JSON de acciones que pueden exportarse o transcribirse a scripts de automatización Android.
- **Análisis de accesibilidad y UX**: el agente puede detectar elementos no accesibles o pasos con múltiples taps, ya que su salida incluye razonamiento y resumen del paso.
- **Investigación en agentes multimodales**: la combinación de 3 bit y MLX permite experimentar con agentes GUI en laboratorios sin GPUs NVIDIA, usando el mismo pipeline que el modelo base.

## Benchmarks y rendimiento
La información proporcionada incluye métricas de divergencia KL y coincidencia top-1 medidas en NVIDIA H200 comparando cada cuantización MLX frente al modelo BF16, des-cuantizando a PyTorch. Se muestran resultados sobre WikiText-2, chat en texto plano (sin plantilla de chat) y un conjunto held-out.

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat texto plano KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| **Xylolabs 3bit** | 2,93 GB | 0,114312 | 84,54% | 0,137352 | 0,104636 | 85,06% |
| Xylolabs MLX 4-bit | 3,25 GB | 0,040179 | 90,58% | 0,050589 | 0,036278 | 91,25% |
| Xylolabs MLX 6-bit | 4,08 GB | 0,004768 | 96,45% | 0,005332 | 0,004465 | 96,33% |
| Xylolabs MLX 8-bit | 5,14 GB | 0,001266 | 98,14% | 0,001242 | 0,001087 | 98,24% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni métricas de tareas GUI) en la información disponible.

## Requisitos de hardware
- **VRAM estimada (Apple Silicon, memoria unificada)**: los pesos 3 bit ocupan 2,93 GB; el codificador de visión permanece en BF16. Con overhead de inferencia (KV cache para contexto largo, buffers intermedios), el consumo típico quedará por encima de los 4 GB según longitud de contexto. El autor no publica cifras exactas de memoria pico.
- **GPUs recomendadas**: Apple Silicon (M1/M2/M3/M4 con 16 GB o más de memoria unificada) para la variante MLX. El modelo original BF16 se midió en NVIDIA H200.
- **Cabe en GPU de consumo**: sí, en equipos Apple con memoria unificada suficiente para 4–8 GB de pesos más contexto. No aplica a GPUs CUDA para estos pesos MLX.
- **Opciones de despliegue**: `mlx-lm` y `mlx-vlm` (Apple Silicon), con el comando documentado `mlx_lm.generate --model Xylolabs/Sico-GUI-4B-MLX-3bit --prompt "Hello"`. Para arquitecturas CUDA sería necesario usar el modelo base `microsoft/Sico-GUI-4B` en BF16 o generar cuantizaciones GGUF propias (no disponibles).
- **Latencia y throughput**: no disponibles en la información proporcionada; el autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponible en HF |
|---|---:|---:|---|---|---|
| **Sico-GUI-4B-MLX-3bit** (esta ficha) | ~4B | 262.144 | Safetensors MLX 3 bit | MIT | Sí, 2,93 GB |
| Sico-GUI-0.8B | 0,8B | No disponible | No disponible | MIT | Sí |
| Sico-GUI-2B | 2B | No disponible | No disponible | MIT | Sí |
| Sico-GUI-9B | 9B | No disponible | No disponible | MIT | Sí |
| Xylolabs Sico-GUI-4B-MLX-4bit | ~4B | 262.144 | Safetensors MLX 4 bit | MIT | Sí, 3,25 GB |
| Xylolabs Sico-GUI-4B-MLX-8bit | ~4B | 262.144 | Safetensors MLX 8 bit | MIT | Sí, 5,14 GB |

## Limitaciones y advertencias
- Modelo especializado en agente GUI de Android: fuera de ese dominio (tareas generales de texto, código o visión no-GUI) no hay garantía de calidad; no es un modelo generalista.
- Riesgo de alucinación en acciones: puede emitir taps o textos no válidos o referirse a elementos no presentes en la captura; en producción conviene validar los JSON de acción antes de ejecutarlos.
- La cuantización a 3 bit degrada la precisión: la coincidencia top-1 medidа cae al 84,5–85% frente al BF16 (la variante 4-bit alcanza ~90%). La divergencia KL es ~0,10–0,14, muy superior a las variantes de mayor precisión.
- Idiomas no documentados: no se indica el conjunto de idiomas soportados; el modelo base Qwen3.5 cubre múltiples idiomas, pero no hay confirmación oficial para esta variante.
- Licencia MIT heredada del modelo base, que permite uso comercial y modificación; se debe conservar el aviso de copyright.
- Restricción de plataforma: los pesos son MLX y solo funcionan en Apple Silicon; para CUDA hay que usar el modelo base o reconvertir.
- El repo fue actualizado el 2026-12-22 para corregir los nombres de tensores de visión; las descargas anteriores a esa fecha pueden estar corruptas.
- Tamaño del recuento de parámetros sin verificar por el autor de la ficha: no debe usarse para inferir VRAM exacto.

## Enlaces
- Hugging Face (esta variante): https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-3bit/
- Repositorio mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio del proyecto Sico: https://github.com/microsoft/Sico
- Paper Sico-GUI (PDF): https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness/evolver: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Colección Microsoft Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Variantes de la familia: https://huggingface.co/microsoft/Sico-GUI-0.8B, https://huggingface.co/microsoft/Sico-GUI-2B, https://huggingface.co/microsoft/Sico-GUI-9B
- Variantes MLX de Xylolabs: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit, https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit, https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Publicación de Microsoft Research (Agentic Evolution): https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
