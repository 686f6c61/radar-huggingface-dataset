# rapid-mlx/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MLX-4bit

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MLX-4bit es una conversión cuantizada a 4 bits del modelo multimodal Nemotron 3.5 Super VL de NVIDIA, publicada por el usuario rapid-mlx para su ejecución en Apple Silicon mediante la librería MLX. El modelo original es un transformer híbrido (arquitectura `nemotron_h`) de tipo mezcla de expertos con 120.668 millones de parámetros totales y aproximadamente 12.000 millones activos por token, según indica el sufijo A12B de su nombre. Esta versión concreta es solo texto: se han eliminado la torre de visión, el proyector de imágenes y la cabeza MTP no utilizada, por lo que no procesa entradas visuales pese a la denominación VL del checkpoint base.

La relevancia de esta ficha radica en que permite ejecutar un modelo de escala 120B en hardware de consumo de gama alta (Mac con memoria unificada de 128 GB o superior), algo imposible con los pesos BF16 originales. El artefacto ocupa 69,541 GB y emplea cuantización afín de 4 bits con grupo de tamaño 64, manteniendo en precisión original la cabeza de salida, los routers y las proyecciones latentes. La ventana de contexto declarada es de 1.048.576 tokens, aunque la propia model card advierte que no garantiza que el contexto completo quepa en la memoria recomendada.

La conversión requiere la herramienta Rapid-MLX 0.16.2 o superior, ya que los cargadores estándar de MLX no aplican el adaptador de precisión revisado por el autor. La licencia heredada es OpenMDW 1.1, la del modelo original de NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (`nemotron_h`) |
| Parámetros totales | 120.668.692.480 (≈120,7B) |
| Parámetros activos | ≈12B (por el sufijo A12B) |
| Longitud de contexto | 1.048.576 tokens declarados |
| Tipos de cuantización | 4 bits afín, grupo 64; embeddings 8 bits grupo 64; cabeza de salida, routers y proyecciones latentes en precisión original |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (MLX) |
| Tamaño del artefacto | 69,541 GB |
| Memoria unificada recomendada | 128 GB o más (pico medido 72,7 GB a 1K de contexto en M3 Ultra) |
| Modalidad | Solo texto (sin torre de visión ni proyector de imagen) |
| Librería requerida | Rapid-MLX ≥ 0.16.2 |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 |

## Arquitectura y entrenamiento

El modelo original emplea una arquitectura de mezcla de expertos con identificador `nemotron_h`, que combina atención estándar con capas de estado recurrente (el sufijo `_h` en la nomenclatura de NVIDIA suele asociarse a variantes híbridas Mamba-Transformer, aunque la información disponible no detalla la proporción exacta de capas de cada tipo). Con 120,7B parámetros totales y unos 12B activos por token, el coste computacional por token se aproxima al de un modelo denso de 12B, lo que explica su viabilidad en memoria unificada de Apple Silicon pese al tamaño total de los pesos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO en la información proporcionada. La model card menciona que el checkpoint original incluye una cabeza MTP (multi-token prediction) para decodificación especulativa, pero esta conversión la omite y no habilita dicha decodificación especulativa. Tampoco se detalla el mecanismo de atención lineal o las innovaciones de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional y de formato largo, con plantilla de chat y tokenizador originales.
- Razonamiento multi-paso mediante el modo de razonamiento del modelo base (la model card menciona el uso de etiquetas think en el template original).
- Llamada a herramientas mediante XML tool calling, usando el template de chat original del checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Procesamiento de imágenes: no habilitado en esta conversión (torre de visión y proyector omitidos).
- Decodificación especulativa MTP: no habilitada en esta conversión.
- Ejecución local en Apple Silicon mediante MLX y Rapid-MLX.

## Casos de uso

- Asistente de razonamiento local en estación de trabajo Mac: con 128 GB de memoria unificada se puede servir el modelo vía `rapid-mlx serve` para tareas de análisis y redacción sin enviar datos a la nube, aprovechando la naturaleza MoE para mantener un coste por token moderado.
- Procesamiento de documentos extensos: la ventana declarada de 1.048.576 tokens permite ingerir contratos, informes o bases de código completas en una sola pasada, siempre que el perfil de memoria del equipo lo permita (a 1K de contexto el pico medido es de 72,7 GB).
- Automatización de agentes con tool calling: el soporte de XML tool calling permite integrar el modelo en orquestadores de agentes que necesiten invocar APIs, consultar bases de datos o ejecutar comandos, todo en local.
- Generación y revisión de código en entornos con requisitos de privacidad: al ejecutarse íntegramente en el equipo, es adecuado para equipos que no pueden enviar código propietario a servicios externos.
- Investigación sobre cuantización y MoE: sirve como banco de pruebas para estudiar el impacto de la cuantización 4-bit con routers en precisión original sobre la calidad de un MoE de 120B.
- Prototipado de pipelines de razonamiento largo: útil para validar flujos de multi-step reasoning y plantillas de chat antes de migrar a despliegues en servidor con GPU.
- Sustitución de modelos densos de 12B en Mac: al tener un coste activo similar, puede compararse empíricamente con modelos densos pequeños para tareas de clasificación, extracción y resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta una medida de memoria: pico de 72,7 GB a 1K de contexto en un M3 Ultra. No hay datos de latencia, throughput ni puntuaciones en MMLU, HumanEval, GSM8K u otras pruebas.

## Requisitos de hardware

- VRAM/memoria unificada: se recomiendan 128 GB o más. El pico medido es de 72,7 GB a 1K de contexto en M3 Ultra; hay que dejar margen para prefill, cachés, macOS y aplicaciones.
- Macs de 96 GB: pueden requerir elevar el límite de memoria cableada de la GPU y no están verificados según el autor.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, ya que el formato es MLX para Apple Silicon; no se documenta soporte en CUDA.
- Cabe en GPU de consumo: solo en Mac con memoria unificada de gama alta (M3 Ultra de 128 GB o superior). No cabe en RTX 4090 (24 GB) ni en configuraciones de 64 GB.
- Despliegue: Rapid-MLX 0.16.2 o superior con `rapid-mlx serve`. Los cargadores estándar de MLX no aplican el adaptador de precisión y no están validados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX 4-bit) | 120,7B totales / ≈12B activos | 1.048.576 | safetensors MLX | OpenMDW 1.1 | Hugging Face, requiere Rapid-MLX |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | 120,7B totales / ≈12B activos | 1.048.576 | safetensors BF16 | OpenMDW 1.1 | Hugging Face, multimodal completo |
| Alternativas de escala similar en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo texto: no procesa imágenes pese a provenir de un checkpoint VL; la torre de visión y el proyector han sido eliminados.
- Sin decodificación especulativa MTP: la cabeza MTP está omitida, por lo que no se aprovecha esa aceleración.
- Dependencia de herramienta propietaria: requiere Rapid-MLX 0.16.2 o superior; otros cargadores no están validados y pueden producir resultados incorrectos por el adaptador de precisión.
- Contexto declarado frente a memoria real: los 1.048.576 tokens no garantizan que la ventana completa quepa en 128 GB; el pico medido a 1K ya es de 72,7 GB.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan evaluaciones de fidelidad.
- Sesgos: no disponibles en la información proporcionada.
- Idiomas: no disponibles; no se puede confirmar el soporte multilingüe.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial; la conversión hereda las condiciones del modelo original de NVIDIA.
- Macs de 96 GB no verificados: pueden necesitar ajustes del límite de memoria cableada y no hay garantía de funcionamiento estable.
- Repositorio con pocas descargas (717) y un solo like: menor validación comunitaria que el checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rapid-mlx/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MLX-4bit
- Modelo base original: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Instalación de Rapid-MLX: https://rapidmlx.com/install.sh
