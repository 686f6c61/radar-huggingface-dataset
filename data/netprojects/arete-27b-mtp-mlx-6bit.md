# netprojects/Arete-27B-MTP-MLX-6bit

## Resumen

Arete-27B-MTP-MLX-6bit es una conversión al formato MLX de NousResearch/Arete-27B, un ajuste fino supervisado completo de Qwen3.8-27B orientado a respuestas factuales y directas sobre temas políticamente sensibles en siete áreas, preservando capacidades generales y agénticas. La conversión la publica el usuario netprojects y está pensada exclusivamente para Apple Silicon, con el modelo de lenguaje cuantizado a 6 bits (afín, grupo 64) y la torre de visión mantenida en bfloat16. El repositorio ocupa 23,1 GB y declara 27.781.427.952 parámetros en los safetensors.

La particularidad de este build es que incorpora una cabeza MTP (multi-token prediction) empaquetada, procedente del modelo base Qwen3.8-27B y cuantizada al mismo ancho de bits, que actúa como modelo borrador integrado para decodificación especulativa. Según el autor, esto acelera la decodificación aproximadamente 1,9 veces en código y 1,5 veces en prosa en el build de 4 bits con decodificación voraz. El pipeline declarado es image-text-to-text, por lo que conserva entrada de imágenes pese a que el entrenamiento de Arete-27B fue solo de texto y con el codificador visual congelado.

Es relevante ahora porque combina tres piezas poco habituales en un solo artefacto: un ajuste fino de alineación factual sobre un modelo de 27B, una cuantización de 6 bits que retiene el 98,7% de coincidencia en el siguiente token respecto a bf16, y decodificación especulativa lista para usar en mlx-vlm. Todo ello bajo licencia Apache 2.0 y con un tamaño que cabe en Macs de 32 GB o más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8) con cabeza MTP empaquetada; vision tower en bfloat16 |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6 bits afín, grupo 64 (LM); vision tower en bfloat16; existen builds 8, 4, 3, 2.5 bits y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 23,1 GB en el repo |

## Arquitectura y entrenamiento

El modelo subyacente, NousResearch/Arete-27B, es un ajuste fino supervisado completo de Qwen3.8-27B. Según la model card, el entrenamiento se centró en respuestas factuales y directas sobre temas políticamente sensibles en siete áreas, manteniendo habilidades generales y agénticas. Los datos de entrenamiento fueron solo de texto y el codificador visual se congeló, de modo que la capacidad de visión proviene íntegramente del modelo base sin ajuste específico. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo fases de RLHF o DPO adicionales.

La innovación técnica de este build concreto es doble. Por un lado, la cuantización afín de 6 bits con grupo 64 sobre el LM, que según el autor retiene el 98,7% de coincidencia en el siguiente token frente a bf16 con una divergencia KL de 0,0018. Por otro, la inclusión de `model-mtp.safetensors`, la cabeza MTP sin modificar de Qwen/Qwen3.8-27B (revisión `37561816`) cuantizada al ancho del build, que mlx-vlm utiliza como modelo borrador integrado al pasar el mismo repositorio como `--draft-model` con `--draft-kind mtp`. Como la cabeza se entrenó contra el modelo base y no contra Arete-27B, su tasa de aceptación es mayor en código (84%) que en prosa libre (55%). El `config.json` del build fija `mtp_num_hidden_layers` a 1 para que los cargadores detecten la cabeza, ya que el config original de Arete-27B lo pone a 0.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat de Nous Research sin modificar.
- Razonamiento y respuestas factuales sobre temas políticamente sensibles, con menor tasa de propaganda según las cifras del autor (0,9% frente a 22% del base en 803 prompts con thinking off).
- Generación de código, verificada en el build con 3/3 en pruebas de coding y 46/50 en GSM8K (thinking off, greedy).
- Tool calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que el servidor de mlx-lm expone como `tool_calls` compatibles con OpenAI.
- Capacidades agénticas y razonamiento multi-paso, con Terminal-Bench-2.1 reportado en 70 frente a 67 del base.
- Entrada de imágenes a través de mlx-vlm (pipeline image-text-to-text), con la torre visual en bfloat16.
- Modo thinking opcional mediante la plantilla de chat (`enable_thinking`), aunque Nous Research evaluó el modelo con thinking desactivado.
- Decodificación especulativa vía cabeza MTP para acelerar la generación.

## Casos de uso

- Asistente factual en temas sensibles: el ajuste de Arete-27B reduce la tasa de respuestas con propaganda al 0,9% según el autor, lo que lo hace adecuado para aplicaciones donde se requiere neutralidad y precisión en cuestiones políticas o controvertidas.
- Generación de código en local sobre Mac: con 3/3 en pruebas de coding y tool calling funcional, puede integrarse en editores o asistentes de terminal que corran íntegramente en Apple Silicon sin conexión.
- Automatización agéntica de tareas de terminal: el rendimiento reportado en Terminal-Bench-2.1 (70) y el soporte de tool calling permiten construir agentes que ejecuten comandos y encadenen pasos multi-herramienta.
- Análisis de capturas de pantalla y documentos escaneados: la torre de visión en bfloat16 permite pasar imágenes a mlx-vlm para extraer errores de terminal, leer interfaces o interpretar diagramas.
- Servidor local compatible con OpenAI: mlx-lm expone un servidor que devuelve `tool_calls` en formato OpenAI, lo que facilita sustituir APIs en prototipos y pipelines internos sin cambiar el código cliente.
- Decodificación acelerada en producción interactiva: activando la cabeza MTP se obtienen hasta 62,2 tok/s en código (1,94x) y 47,7 tok/s en prosa (1,47x) en el build de 4 bits, útil para chat en tiempo real en Mac.
- Resumen y análisis de documentos largos: aunque el contexto exacto no está disponible, el modelo puede procesar prompts de 8K tokens con un pico de memoria de 14,6 GB en el build de 3 bits, lo que permite resumir informes extensos en equipos de 24 GB.

## Benchmarks y rendimiento

Cifras de Nous Research para los pesos originales de Arete-27B frente a Qwen3.8-27B (no medidas sobre estos builds MLX):

| Medida | Arete-27B | Qwen3.8-27B |
|---|---:|---:|
| Fact score (media) | 2,98 | 2,32 |
| Respuestas con propaganda (803 prompts, thinking off) | 0,9% | 22% |
| Hermes Bench | 65,60 | 65,77 |
| Terminal-Bench-2.1 | 70 | 67 |

Métricas de fidelidad de la cuantización medidas por el autor sobre estos builds:

| Build | Tamano | Bits por peso | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) |
|---|---:|---:|---:|---:|---:|
| 6-bit (recomendado) | 23,1 GB | 6,66 | 98,7% | 0,0018 | 46/50 |
| 8-bit | 29,9 GB | 8,63 | 99,1% | 0,0005 | no disponible |
| 4-bit | 16,3 GB | 4,70 | 95,5% | 0,0232 | 47/50 |
| 3-bit | 13,8 GB | 3,91 | 90,1% | 0,0986 | 49/50 |
| 2.5-bit | 11,8 GB | 3,65 | 84,6% | 0,2417 | 46/50 |

Rendimiento de decodificación con MTP (build de 4 bits, Mac en silencio, 20 de noviembre de 2026, 8 prompts de código y 8 de prosa, 384 tokens, greedy, thinking off):

| Modo | tok/s sin MTP | tok/s con MTP | Aceleración | Aceptación de borradores |
|---|---:|---:|---:|---:|
| Código | 32,1 | 62,2 | 1,94x | 84% |
| Prosa | 32,6 | 47,7 | 1,47x | 55% |

Ejecución anterior con otras cargas en la máquina (5 prompts mixtos, 256 tokens): 4-bit 20,5 → 39,8 tok/s (1,95x, 75% aceptación); 8-bit 13,1 → 28,6 tok/s (2,18x, 77% aceptación). Los builds de 6, 3, 2.5 bits y bf16 no se cronometraron por separado.

## Requisitos de hardware

- Inferencia exclusiva en Apple Silicon mediante MLX; no hay soporte CUDA en este repositorio.
- El build de 6 bits ocupa 23,1 GB en disco y requiere un Mac con al menos 32 GB de RAM unificada para dejar margen al sistema y al contexto.
- Pico de memoria medido: 14,6 GB con prompt de 8K tokens en el build de 3 bits; el autor indica que contextos más largos necesitan más memoria.
- Macs recomendados por el autor según el build: 24 GB o más para 3 y 2.5 bits; los builds de 6 y 8 bits no tienen recomendación explícita publicada.
- Despliegue con `mlx-lm>=0.32.2` para texto y `mlx-vlm>=0.7.11` para imágenes; compatible con LM Studio según las etiquetas del repo.
- Throughput de referencia en el build de 4 bits: 32 tok/s en decodificación normal y hasta 62 tok/s en código con MTP; el 6-bit no fue cronometrado, pero al ser mayor debería ser algo más lento.
- No se dispone de datos de latencia ni throughput para GPUs NVIDIA, ya que el formato MLX no es portable a CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Arete-27B-MTP-MLX-6bit | 27,8B | no disponible | Apache 2.0 | MLX safetensors | Build MLX 6-bit con MTP; solo Apple Silicon |
| NousResearch/Arete-27B | 27,8B | no disponible | Apache 2.0 | safetensors bf16 | Pesos originales; requiere GPU o conversión |
| Qwen/Qwen3.8-27B | 27,8B | no disponible | no disponible | safetensors | Modelo base; peor fact score y mayor tasa de propaganda según Nous |
| netprojects/Arete-27B-MTP-MLX-4bit | 27,8B | no disponible | Apache 2.0 | MLX safetensors | 16,3 GB, 95,5% de coincidencia con bf16; para Macs de 24 GB |

## Limitaciones y advertencias

- La cabeza MTP proviene del modelo base Qwen3.8-27B, no de Arete-27B; su tasa de aceptación cae al 55% en prosa libre, por lo que la aceleración es menor fuera de código.
- Con decodificación greedy, la verificación por lotes de los borradores puede redondear de forma distinta en empates cercanos, provocando divergencias en respuestas largas respecto a la decodificación plana.
- El ajuste de Arete-27B se evaluó con thinking desactivado; el comportamiento con thinking activado no está documentado en la información disponible.
- El codificador visual se congeló durante el entrenamiento y los datos fueron solo de texto, por lo que la calidad en tareas visuales depende del modelo base sin ajuste específico.
- No se especifican los idiomas soportados; la model card no ofrece lista de lenguas ni evaluaciones multilingües.
- No se publica la longitud de contexto soportada en la información disponible, lo que impide planificar despliegues con ventanas largas.
- Riesgo de alucinación inherente a un modelo de 27B; las cifras de fact score (2,98 sobre una escala no detallada) indican mejora pero no ausencia de errores.
- El formato MLX limita el despliegue a Apple Silicon; no es utilizable en GPUs NVIDIA ni en servidores x86 convencionales sin reconversión.
- El build de 6 bits no tiene mediciones de pico de memoria ni de velocidad publicadas; las cifras de rendimiento provienen de los builds de 4 y 8 bits.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.8-27B no se detallan en la información disponible y conviene verificarlas por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo base de la cabeza MTP: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 8 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-3bit
- Build de 2.5 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-bf16
