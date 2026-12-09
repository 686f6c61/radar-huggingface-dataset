# Praha-Labs/Qwen3.5-9B-TikZ-GDPO-R3

## Resumen

Qwen3.5-9B-TikZ-GDPO-R3 es un modelo de generación de texto especializado en la conversión de descripciones en lenguaje natural a código TikZ/LaTeX para figuras científicas. Lo desarrolla Praha-Labs, un laboratorio que ha iterado tres rondas de entrenamiento por refuerzo (GDPO) sobre una base Qwen3.5 de 9B parámetros densos, partiendo de un ajuste supervisado previo (Q4-mix SFT). El modelo resuelve un problema muy concreto: generar documentos LaTeX autónomos y compilables con pdflatex que dibujen diagramas correctos a partir de una descripción textual, una tarea donde los modelos generalistas fallan con frecuencia por errores de sintaxis o de disposición espacial.

La relevancia de esta versión radica en que, con solo 9.653 millones de parámetros, supera en la métrica interna del proyecto (3-Family score de 0,861) a modelos más grandes del mismo linaje, incluido un MoE de 35B. La tercera ronda de GDPO mejora a los dos jueces VLM reservados para evaluación (Qwen3.8-27B pasa de 0,870 a 0,900; Inkling-2-Mini de 0,838 a 0,866) y reduce el solapamiento de elementos gráficos del 35,3% al 29,9%.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, con un repositorio de 19,3 GB, y está pensado para inferencia con transformers o vLLM usando un system prompt específico y el modo de razonamiento desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (linaje Qwen3.5, tag `qwen3_5`) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base se entrenó sobre datos Q4-mix, pero no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parámetros construido sobre la familia Qwen3.5. Se obtiene por ajuste fino del checkpoint Praha-Labs/Qwen3.5-9B-TikZ-Q4mix-GDPO, que a su vez deriva de un SFT sobre datos generados con un modelo mayor (Qwen4-35B-A3B con bucle de reparación de compilación). El entrenamiento es una cadena de tres rondas de GDPO (una variante de optimización por preferencias con pérdida Dr.GRPO en la segunda ronda), cada una partiendo del modelo fusionado de la ronda anterior.

La ronda 3, que produce este checkpoint, usa 12.000 prompts "difíciles" seleccionados muestreando 4 respuestas por prompt con el modelo de la ronda 2 y descartando aquellos que ya resuelve limpiamente o que nunca compilan. Se aplica LoRA con rango 32, learning rate 1,5e-5, beta 0,01 y 8 rollouts por prompt. La recompensa combina tres señales normalizadas por grupo con pesos 1,0 / 2,0 / 1,5: una puerta de compilación pdflatex con anti-cheat determinista (penaliza bucles de repetición), un juez de fidelidad Gemma-4-26B con checklist sobre la figura renderizada, y un detector de solapamiento en PDF multiplicado por la fidelidad. El entrenamiento llegó a 800 pasos, pero se conservó el paso 600 porque los pasos 700 y 800 puntuaron 0,859 y 0,856 frente a 0,861.

## Capacidades

- Generación de código TikZ/LaTeX completo y autónomo (documento standalone compilable con pdflatex) a partir de descripciones en lenguaje natural.
- Generación de figuras científicas: geometría, diagramas, gráficos y esquemas descritos textualmente.
- Conversación multi-turno mediante plantilla de chat (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento desactivable mediante el parámetro `enable_thinking=False` de la plantilla de chat.
- Cumplimiento estricto de instrucciones de formato: el system prompt exige devolver solo el código LaTeX.
- Capacidad multilingüe: no documentada explícitamente; los prompts de entrenamiento y evaluación son en inglés.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado más allá del modo de razonamiento estándar de la familia Qwen.
- Capacidades de visión: no documentadas (aunque la clase de carga es `AutoModelForImageTextToText`, el uso descrito es solo texto).

## Casos de uso

- Generación automática de figuras para artículos científicos: el modelo recibe la descripción de un diagrama (por ejemplo, un triángulo rectángulo con lados etiquetados) y devuelve un documento LaTeX compilable que se inserta directamente en el manuscrito, ahorrando la edición manual de TikZ.
- Documentación técnica y libros: producción de esquemas y diagramas de flujo a partir de descripciones textuales dentro de pipelines de documentación, con la ventaja de que el resultado es código versionable en Git.
- Enseñanza y material educativo: generación de figuras geométricas o de circuitos descritas por el profesor, que se compilan y se incluyen en apuntes o presentaciones Beamer.
- Automatización de pipelines de publicación: integración como paso de generación de figuras en un flujo CI/CD que compile el LaTeX y valide el PDF resultante, aprovechando la alta tasa de compilación (98,0%) del modelo.
- Generación de datos sintéticos para entrenar otros modelos: el modelo puede producir pares descripción–TikZ de alta calidad que sirvan como corpus para ajuste de modelos mayores, dado su rendimiento en la puerta de compilación y su bajo solapamiento gráfico.
- Herramientas de autoría interactiva: asistente dentro de un editor LaTeX que, a partir de una frase del usuario, proponga el bloque TikZ correspondiente, con la ventaja de un modelo de 9B desplegable en una sola GPU.
- Reparación de figuras existentes: dado un código TikZ que no compila o con solapamientos, el modelo puede regenerar una versión corregida, ya que fue entrenado con señales explícitas de compilación y de disposición.

## Benchmarks y rendimiento

Resultados publicados en la model card. Benchmark de 150 prompts reservados (100 estilo DaTikZ + 50 generales) × 3 semillas = 450 respuestas por modelo, temperatura 0,7, top_p 0,8, top_k 20. Cada respuesta se compila con pdflatex y pasa una puerta anti-cheat determinista; la puntuación final es la media de tres jueces VLM de familias distintas (0–1).

| Modelo | Compila ↑ | Pasa puerta ↑ | Bucles ↓ | Solapamiento ↓ | Gemma-4-26B ↑ | Qwen3.8-27B (reservado) ↑ | Inkling-2-Mini (reservado) ↑ | 3-Family ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 35B MoE champion (Qwen3.6-35B-A3B GDPO v3) | 93,3% | 91,3% | 0,9% | 35,3% | 0,698 | 0,779 | 0,749 | 0,742 |
| Qwen4-35B-A3B + bucle de reparación (generador de datos) | 93,8% | 93,1% | 0,7% | 41,1% | 0,757 | 0,807 | 0,794 | 0,786 |
| Qwen3.5-9B SFT sobre datos Qwen4 (Q4-mix SFT) | 94,7% | 94,4% | 1,6% | 42,1% | 0,761 | 0,815 | 0,793 | 0,789 |
| Qwen3.5-9B Q4-mix SFT + GDPO (200 pasos) | 96,4% | 96,4% | 0,2% | 36,4% | 0,777 | 0,840 | 0,815 | 0,810 |
| Qwen3.5-9B GDPO ronda 2 (150 pasos) | 98,2% | 98,2% | 0,2% | 35,3% | 0,798 | 0,870 | 0,838 | 0,835 |
| **Qwen3.5-9B GDPO ronda 3 @600 (este modelo)** | **98,0%** | **98,0%** | **0,9%** | **29,9%** | **0,817** | **0,900** | **0,866** | **0,861** |

Desglose por subconjunto de este modelo: 0,948 en los 50 prompts generales y 0,818 en los 100 prompts estilo DaTikZ.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 19,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda una GPU de 24 GB o más.
- En cuantización de 8 bits: alrededor de 10–11 GB de VRAM; en 4 bits: alrededor de 6–7 GB (estimaciones según el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 o superiores para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 y en GPUs de 12–16 GB con cuantización.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`) y vLLM (`vllm serve Praha-Labs/Qwen3.5-9B-TikZ-GDPO-R3`), documentados en la model card. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas por el autor.
- Latencia y throughput: no disponibles. La generación se realiza con `max_new_tokens=4096`, temperatura 0,7, top_p 0,8 y top_k 20.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | 3-Family ↑ | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.5-9B-TikZ-GDPO-R3 (este) | 9,65B denso | no disponible | 0,861 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B GDPO ronda 2 | 9,65B denso | no disponible | 0,835 | Apache 2.0 | Hugging Face (checkpoint previo del proyecto) |
| Qwen3.6-35B-A3B GDPO v3 | 35B MoE | no disponible | 0,742 | no disponible | no disponible |
| Qwen3.5-9B Q4-mix SFT | 9,65B denso | no disponible | 0,789 | Apache 2.0 | Hugging Face (checkpoint previo del proyecto) |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada; la comparación se limita a los checkpoints del mismo proyecto.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para texto-a-TikZ; su rendimiento en tareas generales de texto, código o razonamiento puede degradarse respecto al modelo base Qwen3.5.
- Riesgo de alucinación: aunque la tasa de compilación es del 98,0%, un documento puede compilar y aun así no representar fielmente la descripción; la puntuación de fidelidad media es de 0,817–0,900 según el juez, no perfecta.
- Solapamiento gráfico residual: el 29,9% de las figuras que pasan la puerta presentan algún solapamiento (texto sobre texto, líneas sobre texto, texto oculto o cajas sobre datos), lo que exige revisión humana en producción.
- Bucles de repetición: la tasa es baja (0,9%) pero no nula; la puerta anti-cheat penaliza estos casos con cero.
- Idiomas: no se documentan los idiomas soportados; los datos y evaluaciones están en inglés, por lo que el rendimiento en castellano no está verificado.
- Longitud de contexto: no documentada; no se debe asumir una ventana larga para descripciones muy extensas.
- Modo de razonamiento: la model card recomienda desactivarlo (`enable_thinking=False`); su comportamiento con razonamiento activado no está evaluado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la corrección de las figuras generadas; en entornos de publicación conviene validar siempre el PDF resultante.
- Modelo muy reciente y con cero descargas en el momento de la ficha: no hay evidencia de uso en producción ni informes independientes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Praha-Labs/Qwen3.5-9B-TikZ-GDPO-R3
- Modelo base (ronda 2): https://huggingface.co/Praha-Labs/Qwen3.5-9B-TikZ-Q4mix-GDPO
- Checkpoint SFT previo: https://huggingface.co/Praha-Labs/Qwen3.5-9B-TikZ-Q4mix-SFT
- Perfil del autor: https://huggingface.co/Praha-Labs
