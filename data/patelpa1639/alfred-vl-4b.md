# patelpa1639/Alfred-VL-4B

## Resumen
Alfred-VL-4B es un modelo vision-language de 4.000 millones de parámetros obtenido por ajuste fino LoRA de Qwen/Qwen3.5-4B, publicado por patelpa1639. Su propósito concreto es servir como cerebro local de Alfred, un agente de escritorio para macOS con voz continua, orientado a la interacción con interfaces gráficas (GUI) y a la ejecución de acciones sobre el sistema operativo.

El modelo resuelve un problema muy específico: convertir capturas de pantalla y árboles de accesibilidad de macOS en JSON ejecutable con coordenadas de clic, además de gestionar instrucciones habladas, cambios de tarea a mitad de ejecución y conversaciones paralelas. El ajuste se hizo con 4.400 ejemplos (1.800 del dataset Screen2AX-Tree, 1.600 de ShowUI-desktop y 1.000 de voz y control) y se publica en tres formatos: checkpoint fusionado en bf16 de 8,5 GB, adaptador LoRA de 182 MB y una variante MLX de 4 bits orientada a Apple Silicon.

Su relevancia actual radica en que demuestra que un modelo de 4B de parámetros, cuantizado a 4 bits y ejecutándose en un Mac con chip M5 Pro a 98 tok/s y 2,8 GB de huella, puede superar ampliamente a su base en tareas de grounding de GUI y cumplimiento estricto de esquemas JSON, un requisito crítico para cualquier agente que deba actuar sobre el escritorio sin alucinar coordenadas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language derivado de Qwen3.5-4B (etiqueta de librería `qwen3_5`, pipeline `image-text-to-text`); detalles internos de capas y atención no disponibles |
| Parametros totales | 4.000 millones (según el nombre y la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (checkpoint fusionado, 8,5 GB), MLX 4-bit (2,8 GB), y soporte para cuantización personalizada vía adaptador LoRA |
| Idiomas soportados | No disponible (la model card no enumera idiomas; la base Qwen3.5-4B es multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint completo), LoRA en subcarpeta `adapter/`, formato MLX en el repositorio hermano `Alfred-VL-4B-MLX-4bit` |

## Arquitectura y entrenamiento
Alfred-VL-4B parte de Qwen/Qwen3.5-4B, un modelo denso de 4B de parámetros con capacidad de procesamiento de imagen y texto. El ajuste se realizó con LoRA de rango 32 y alpha 64, en precisión bf16, durante 2 épocas (550 pasos de optimizador) sobre una NVIDIA DGX Spark con GPU GB10. La salida es un checkpoint fusionado de 8,5 GB en safetensors; el adaptador LoRA original (182 MB) se conserva en la subcarpeta `adapter/` para quien necesite aplicar el ajuste sobre la base o cuantizar manualmente.

El conjunto de entrenamiento combina 4.400 ejemplos: 1.800 de grounding sobre el árbol de accesibilidad de macOS (dataset `macpaw-research/Screen2AX-Tree`), 1.600 de grounding visual de escritorio (`showlab/ShowUI-desktop`) y 1.000 de voz continua, cambio de tarea a mitad de ejecución, filtrado de conversación lateral y desplazamiento suave (smooth-scroll). No se documenta en la información disponible si hubo RLHF, DPO ni desglose de tokens de entrenamiento. La innovación reside en el objetivo de entrenamiento: forzar una salida JSON válida con coordenadas de píxeles para el esquema `execute_batch` de Alfred, tarea en la que la base falla de forma sistemática.

## Capacidades
- Generación de texto y razonamiento multimodal a partir de capturas de pantalla.
- Grounding visual de elementos de interfaz: devuelve coordenadas de píxeles dentro de un JSON estructurado (`execute_batch`).
- Comprensión del árbol de accesibilidad (AX-Tree) de macOS para localizar controles y validar el estado de la UI.
- Cumplimiento estricto de esquemas JSON: 94,83 % de JSON válido en AX-Tree y 97,5 % en ScreenSpot.
- Gestión de voz continua: interpretación de instrucciones habladas, cambios de tarea en medio de una ejecución y filtrado de conversación lateral.
- Soporte de tool calling / function calling mediante la salida estructurada JSON que el agente Alfred ejecuta.
- Comportamiento de agente multi-paso: ejecución de lotes de acciones derivadas de un plan.
- Capacidades multilingües: no disponible (no se documenta).
- Capacidad especial: modo vision sobre capturas de pantalla de escritorio y móvil, integrado con voz y control de UI.

## Casos de uso
- Automatización de escritorio en macOS: el modelo recibe una captura y el AX-Tree y devuelve un JSON `execute_batch` con las coordenadas de clic y las acciones; su 94,83 % de precisión en AX-Tree lo hace viable como planificador de clics sin supervisión humana por paso.
- Agente por voz en local: con 470 ms de latencia total en MLX 4-bit y 98 tok/s, se usa como backend de un asistente que escucha, decide y actúa en la misma máquina sin dependencia de la nube.
- Automatización de aplicaciones web y de escritorio: el 60,0 % de grounding en ScreenSpot (vistas no vistas) permite localizar botones y campos en interfaces cambiantes, útil para RPA ligero.
- Agentes con cambio de instrucción en caliente: la precisión del 100 % en la Alfred Suite permite reorientar una tarea en curso ("espera, mejor abre el correo") sin reiniciar el plan.
- Filtrado de conversación lateral: el modelo distingue instrucciones dirigidas al agente de charla de fondo, lo que evita acciones accidentales en entornos abiertos con micrófono activo.
- Generación de JSON de acciones para pipelines de automatización de QA: el 94,83 % de JSON válido en AX-Tree reduce la necesidad de reintentos y parsers tolerantes a fallos.
- Asistente en dispositivos con recursos limitados: con 2,8 GB de huella en cuantización 4-bit cabe en MacBook con 8 GB de RAM unificada, permitiendo despliegue local sin GPU dedicada.
- Control de scroll y navegación continua: entrenado específicamente para smooth-scroll y lotes de desplazamiento, se usaría en tareas de revisión documental o de listados largos.

## Benchmarks y rendimiento
Se presentan los únicos datos publicados por el autor, comparados con el modelo base Qwen/Qwen3.5-4B:

| Benchmark | Base Qwen3.5-4B | Alfred-VL-4B | Ganancia |
|---|---:|---:|---:|
| Real macOS AX-Tree Accuracy (`Screen2AX-Tree`, n=116) | 18,1 % | 94,83 % | +76,7 pts |
| macOS AX-Tree JSON válido | 67,24 % | 94,83 % | +27,6 pts |
| Desktop + Web Vision Grounding (`ScreenSpot`, n=120, no vistas) | 0,0 % | 60,0 % | +60,0 pts |
| ScreenSpot JSON válido | 69,17 % | 97,5 % | +28,3 pts |
| Voice & Mid-Task Steering Accuracy (Alfred Suite, n=150) | 4,0 % | 100,0 % | +96,0 pts |
| Voice Exact JSON Match (n=150) | 0,0 % | 100,0 % | +100,0 pts |

El asterisco del autor indica que la base no cumple el esquema JSON `execute_batch` con coordenadas de píxeles. No hay datos publicados de MMLU, HumanEval, GSM8K u otros benchmarks generalistas en la información disponible.

Latencia medida en hardware real:

| Carga de trabajo | Alfred-VL-4B (4-bit MLX, M5 Pro) | Qwen4-35B-FP8 (DGX Spark) | Alfred-VL-4B bf16 (DGX Spark) |
|---|---:|---:|---:|
| Voz y steering | 470 ms (81 ms TTFT, 98 tok/s) | 485 ms | 1.444 ms |
| AX-Tree, primer turno | 561 ms (154 ms TTFT, 98 tok/s) | 473 ms | 1.511 ms |
| Clic sobre captura (visión) | 743 ms (322 ms TTFT, 97 tok/s) | 959 ms | 1.818 ms |
| Huella de memoria | 2,8 GB (4,2 GB pico RAM) | ~38 GB | 8,5 GB |

## Requisitos de hardware
- VRAM estimada: 2,8 GB en MLX 4-bit (4,2 GB pico de RAM unificada); 8,5 GB en bf16 para el checkpoint fusionado.
- GPU recomendadas: NVIDIA DGX Spark (GB10) para bf16, vLLM y cuantizaciones personalizadas; Apple Silicon (validado en M5 Pro) para MLX 4-bit; CUDA genérica vía adaptador LoRA.
- Cabe en consumer GPU: sí, en configuraciones Apple Silicon con al menos 8 GB de memoria unificada en cuantización 4-bit; en bf16 requiere al menos 10 GB de VRAM, lo que incluye tarjetas como RTX 4080/4090.
- Opciones de despliegue: MLX (variante 4-bit), vLLM, TensorFold y cuantización personalizada con el adaptador LoRA; el autor menciona CUDA. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 98 tok/s en MLX 4-bit en M5 Pro; 81 ms de TTFT para voz y 322 ms de TTFT para visión; 8,5 GB bf16 en DGX Spark rinde 1,4-1,8 s por turno.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento en grounding de GUI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alfred-VL-4B | 4B (denso) | No disponible | 94,83 % AX-Tree, 60,0 % ScreenSpot | Apache 2.0 | HF + app macOS + variante MLX |
| Qwen/Qwen3.5-4B (base) | 4B (denso) | No disponible | 18,1 % AX-Tree, 0,0 % ScreenSpot | Apache 2.0 | HF |
| Qwen4-35B-FP8 | ~35B | No disponible | No medido en esta ficha; citado como referencia de latencia en DGX Spark | No disponible | No disponible |
| ShowUI-desktop (fuente de datos) | No disponible | No disponible | No disponible | No disponible | Usado como dataset en el entrenamiento |

No se dispone en la información proporcionada de otros modelos de agente de escritorio comparables con métricas publicadas.

## Limitaciones y advertencias
- Modelo ajustado exclusivamente para macOS y para el esquema JSON de Alfred (`execute_batch`); fuera de ese dominio de tareas el rendimiento no está caracterizado más allá de los benchmarks publicados.
- No hay datos sobre sesgos, idiomas soportados ni comportamiento fuera del Inglés y del entorno macOS.
- Riesgo de alucinación relevante en grounding: el 60,0 % de ScreenSpot implica que aproximadamente 4 de cada 10 clics en interfaces no vistas no se aciertan.
- Longitud de contexto no documentada; no se recomienda usar el modelo para conversaciones largas o documentos extensos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no publica evaluación de seguridad, toxicidad ni cumplimiento normativo.
- El adaptador LoRA se entrenó con 550 pasos y 2 épocas; el ajuste es estrecho y el autor no documenta evaluación de regresión sobre capacidades generales de Qwen3.5-4B (razonamiento, código o matemáticas).
- El modelo base Qwen3.5-4B no está verificado como disponible en todos los entornos de despliegue; algunos pipelines de vLLM o TGI podrían requerir la variante MLX o cuantización manual.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente de terceros de lo publicado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/patelpa1639/Alfred-VL-4B
- Repositorio de la app macOS Alfred: https://github.com/patelpa1639/alfred
- Variante MLX 4-bit: https://huggingface.co/patelpa1639/Alfred-VL-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset Screen2AX-Tree: `macpaw-research/Screen2AX-Tree` (no se proporciona URL directa)
- Dataset ShowUI-desktop: `showlab/ShowUI-desktop` (no se proporciona URL directa)
