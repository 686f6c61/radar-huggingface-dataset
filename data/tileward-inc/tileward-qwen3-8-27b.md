# Tileward-Inc/Tileward-Qwen3.8-27B

## Resumen

Tileward-Qwen3.8-27B es una versión comprimida y cuantizada del modelo Qwen/Qwen3.8-27B, desarrollada por Tileward Inc. El modelo reduce el tamaño del original en un 64% (factor de compresión de 2,8x), pasando de 55,6 GB a 20,1 GB en disco, mediante su esquema propietario TWFP4 (Tileward Weight Format, 4 bits). Según el autor, mantiene el rendimiento del original en MMLU (5-shot) con un 82,4% de precisión, ligeramente por encima del build NVFP4 de NVIDIA (82,1%) y con un archivo un 8,5% más pequeño que este (20,1 GB frente a 21,9 GB).

El modelo acepta entrada de texto e imagen, lo que lo sitúa en la categoría de modelos multimodales de generación de texto. Está pensado para despliegues en producción con requisitos de memoria reducidos, ya que ocupa 18,9 GiB de VRAM al cargarse en GPU frente a los 20,6 GiB del build de NVIDIA. Su relevancia actual radica en la compresión agresiva a 4 bits sin pérdida apreciable de calidad en tareas de razonamiento y generación de documentos.

Es importante señalar que los pesos no están publicados en Hugging Face: el modelo se distribuye exclusivamente a través de la plataforma de Tileward para despliegue en cuenta cloud propia, on-premise o en entornos air-gapped.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.8-27B; detalles específicos no disponibles) |
| Parametros totales | 27B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TWFP4 (4 bits, formato propietario de Tileward) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pesos no publicados en Hugging Face; distribución vía plataforma Tileward) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen/Qwen3.8-27B original, comprimido por Tileward mediante su formato TWFP4 a 4 bits. No se dispone de información sobre la arquitectura interna del modelo base (tipo de atención, número de capas, mecanismos de atención lineal o decodificación especulativa) ni sobre el proceso de entrenamiento del original (número de tokens, composición del dataset, uso de RLHF o DPO). La model card no detalla el método de cuantización más allá de indicar que es un esquema propietario de Tileward y que el modelo resultante ocupa 20,1 GB en disco.

La innovación técnica destacable es la propia compresión: el autor reporta que el modelo mantiene un 87,8% de acuerdo en la siguiente palabra con el original (frente al 88,9% del build NVFP4 de NVIDIA), con una tasa de hechos inventados del 3,8% al redactar documentos (frente al 4,7% de NVIDIA) y un 100% de acierto en llamadas a herramientas (240 de 240). Estos datos provienen de evaluaciones del propio autor y no están verificados de forma independiente.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (thinking) activable, según los datos de MMLU-Redux con thinking on.
- Comprensión de imágenes: el modelo acepta entrada de texto e imagen.
- Llamadas a herramientas (tool calling / function calling): el autor reporta 240 de 240 llamadas correctas en su evaluación.
- Redacción de documentos con control de factualidad: tasa de hechos inventados del 3,8% según el autor.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en la ficha de Hugging Face).
- Razonamiento multi-paso y uso en agentes: no se detalla explícitamente, aunque el soporte de tool calling y el modo thinking lo habilitan.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con entrada de texto e imagen (por ejemplo, capturas de pantalla o documentos adjuntos) y soporte de llamadas a herramientas para consultar sistemas internos, con un consumo de VRAM de 18,9 GiB que permite desplegarlo en una sola GPU de gama alta.
- Generación de código en producción: el soporte de tool calling verificado (240/240) permite integrarlo en pipelines de CI/CD y asistentes de programación que invocan funciones externas, con la ventaja de un tamaño de archivo un 64% menor que el original.
- Redacción documental con control de alucinaciones: la tasa reportada del 3,8% de hechos inventados lo hace adecuado para resúmenes y generación de informes donde la fidelidad factual es crítica.
- Despliegue on-premise o air-gapped: al distribuirse a través de Tileward para entornos sin conexión, encaja en organizaciones con requisitos de soberanía de datos que no pueden usar APIs externas.
- Análisis multimodal de documentos: la capacidad de aceptar imágenes permite procesar facturas, formularios o capturas en flujos de extracción de información combinados con razonamiento en modo thinking.
- Evaluación comparativa de cuantizaciones: como referencia para equipos que investigan compresión a 4 bits, ya que el autor publica comparativas frente al build NVFP4 de NVIDIA con métricas de acuerdo con el original y MMLU-Redux.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Tileward-Qwen3.8-27B | NVFP4 (NVIDIA) | Qwen3.8-27B original |
|---|---|---|---|
| MMLU (5-shot) | 82,4% | 82,1% | no disponible |
| MMLU-Redux (5.700 preguntas, thinking on) | 89,4% | 89,4% | no disponible |
| Hechos inventados al redactar documentos (menor es mejor) | 3,8% | 4,7% | no disponible |
| Llamadas a herramientas correctas (de 240) | 240 | 240 | no disponible |
| Acuerdo en siguiente palabra con el original | 87,8% | 88,9% | — |
| Tamaño en disco | 20,1 GB | 21,9 GB | 55,6 GB |
| VRAM al cargar en GPU | 18,9 GiB | 20,6 GiB | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,9 GiB al cargar el modelo en GPU (dato del autor), lo que exige una GPU con al menos 24 GB de VRAM para dejar margen a la caché KV y al contexto.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de 18,9 GiB, encaja en RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB) o L40S (48 GB).
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 4090, RTX 3090), siempre que el contexto y el batch no superen el margen restante.
- Opciones de despliegue: exclusivamente a través de la plataforma de Tileward (cuenta cloud propia, on-premise o air-gapped). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, y los pesos no están publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tileward-Qwen3.8-27B | 20,1 GB | 82,4% | Apache-2.0 | Solo vía plataforma Tileward |
| Qwen3.8-27B-NVFP4 (NVIDIA) | 21,9 GB | 82,1% | no disponible | no disponible |
| Qwen3.8-27B (original) | 55,6 GB | no disponible | Apache-2.0 | Hugging Face (Qwen/Qwen3.8-27B) |

El modelo se posiciona como una alternativa más compacta que el build NVFP4 de NVIDIA, con rendimiento equivalente o ligeramente superior en MMLU y menor huella en disco y VRAM, a cambio de un acuerdo en siguiente palabra algo inferior con el original (87,8% frente a 88,9%). Frente al original sin cuantizar, la ventaja es la reducción de tamaño de 2,8x.

## Limitaciones y advertencias

- Los pesos no están publicados en Hugging Face: el modelo solo puede ejecutarse a través de la plataforma de Tileward, lo que limita la portabilidad y la inspección independiente.
- Los benchmarks y métricas de calidad son declarados por el autor y figuran como no verificados; no hay evaluación independiente.
- El acuerdo en siguiente palabra con el original es del 87,8%, inferior al 88,9% del build NVFP4 de NVIDIA, lo que implica una divergencia mayor respecto al modelo sin cuantizar.
- No se dispone de datos sobre sesgos, idiomas soportados, longitud de contexto ni arquitectura interna, lo que dificulta evaluar su idoneidad para casos concretos.
- La tasa de hechos inventados del 3,8% implica riesgo de alucinación en tareas factuales; debe acompañarse de verificación en producción.
- Restricciones de licencia: la licencia declarada es Apache-2.0 (heredada del modelo base), aunque el formato TWFP4 y la distribución están controlados por Tileward; conviene revisar los términos de uso de la plataforma antes de un despliegue comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Investigación: https://tileward.com/research/a-smaller-qwen3-8-27b/
- Biblioteca de modelos: https://tileward.com/model-library/#model-qwen3827btwfp4
- Investigación de Tileward: https://tileward.com/research/
- Plataforma de despliegue: https://tileward.com
