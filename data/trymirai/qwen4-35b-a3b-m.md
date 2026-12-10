# trymirai/Qwen4-35B-A3B-M

## Resumen

Qwen4-35B-A3B-M es una cuantización de precisión mixta (4 bits con selección de pesos en 8 bits) del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen de Alibaba. La cuantización la firma trymirai (Mirai Labs) y está específicamente optimizada para inferencia local eficiente en Apple silicon mediante su propia librería y CLI, `mirai`/`uzu`. El modelo base es un transformer híbrido con arquitectura MoE (35B parámetros nominales, aproximadamente 30,7B reales en el checkpoint cuantizado según los safetensors) y capacidades image-text-to-text.

El interés de esta ficha radica en que se trata de un artefacto de cuantización, no de un modelo nuevo: su valor está en reducir el coste de memoria y el ancho de banda para ejecutar un MoE multimodal de gran tamaño en hardware de consumo, manteniendo una calidad cercana al original. El autor publica una evaluación de divergencia KL frente al modelo en FP32 en función del tamaño, lo que permite estimar la pérdida de calidad introducida por la cuantización.

La relevancia actual es doble: por un lado, demuestra que los MoE multimodales de ~35B pueden comprimirse agresivamente sin colapsar; por otro, está atado a un runtime propietario (`uzu`), lo que limita su portabilidad fuera del ecosistema Mirai. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE y capas DeltaNet (según referencias del método de cuantización); multimodal image-text-to-text |
| Parametros totales | 30.714.298.822 (dato real de safetensors; el nombre comercial indica 35B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits asimétrico con escalas bfloat16 y group size 64; pesos seleccionados en 8 bits; proyecciones DeltaNet en INT8 simétrico (group size 64, escalas bfloat16); proyecciones de visión en Hybrid INT8 con Hadamard-32 en ambos ejes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `uzu`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora capas DeltaNet, una variante de atención lineal con estado recurrente que reduce el coste de contexto largo. La cuantización de Mirai no reentrena el modelo: es post-training quantization (PTQ) sobre el checkpoint original. El esquema combina cuantización entera asimétrica de 4 bits con escalas bf16 y grupo de 64 para la mayoría de pesos, elevando a 8 bits un subconjunto seleccionado de tensores sensibles.

La innovación técnica principal es el uso de transformadas de Hadamard aleatorias en bloque diagonal (Block-diagonal Random Hadamard Transforms) para reducir outliers en activaciones y pesos antes de cuantizar. Los routers y las compuertas de expertos compartidos se mantienen en BF16 dentro de la base Hadamard-32 de entrada de los expertos, preservando la estabilidad del enrutamiento. Las proyecciones de entrada y salida de DeltaNet usan INT8 simétrico, y las de visión usan Hybrid INT8 con Hadamard-32 en ambos ejes. No se documentan datos de entrenamiento adicionales ni fases de RLHF/DPO específicas para esta versión; se remite a la model card del modelo original.

## Capacidades

- Generación de texto y razonamiento multi-turno heredados del modelo base.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text): descripción de imágenes, VQA y tareas que combinan entrada visual y textual.
- Razonamiento matemático y generación de código, según las capacidades del modelo base (no verificadas específicamente en esta cuantización).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no se listan en el repo).
- Inferencia local en Apple silicon mediante la CLI `mirai` y la librería `uzu`.

## Casos de uso

- Inferencia local en Mac con Apple silicon: el checkpoint está diseñado para ejecutarse con la CLI `mirai` tras `brew install mirai`, lo que permite usar un MoE multimodal de ~30B en un portátil o Mac Studio sin GPU dedicada.
- Asistente de análisis de imágenes en escritorio: al ser image-text-to-text, sirve para describir capturas, diagramas o documentos escaneados en flujos locales donde no se quiere enviar datos a la nube.
- Prototipado de aplicaciones multimodales sin infraestructura cloud: útil para desarrolladores que quieren validar pipelines de visión-lenguaje antes de contratar GPUs.
- Evaluación de cuantizaciones: la gráfica de KL frente a tamaño permite usar este checkpoint como referencia para medir la pérdida de calidad de esquemas de cuantización alternativos.
- Investigación sobre cuantización de MoE: el método (Hadamard en bloque, INT8 selectivo, BF16 en routers) es reproducible y sirve como baseline en estudios de compresión.
- Despliegue de bajo consumo en entornos con restricciones de memoria: al reducir el peso a ~254 GB de repo (con múltiples artefactos) frente al modelo original, facilita pruebas en máquinas con menos VRAM/RAM unificada.
- Docencia y demos offline: permite mostrar capacidades multimodales en talleres sin conexión ni cuentas de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor incluye únicamente una evaluación de divergencia KL (FP32) frente al tamaño del modelo, sin cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repo ocupa 254 GB, por lo que se requiere almacenamiento amplio y memoria unificada o VRAM suficiente para cargar los pesos cuantizados (el esquema 4/8 bits reduce el peso teórico muy por debajo del tamaño del repo, que incluye múltiples artefactos).
- GPU recomendadas: no disponible. El autor orienta el modelo a Apple silicon (memoria unificada de chips M-series).
- ¿Cabe en GPU de consumo? No confirmado; el tamaño real de pesos en 4 bits (~15-20 GB estimados a partir de 30,7B parámetros) podría caber en GPUs con 24 GB, pero no hay confirmación oficial.
- Opciones de despliegue: CLI `mirai` y librería `uzu` (runtime propio). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-M (este) | 30,7B (checkpoint) | no disponible | Apache 2.0 | `uzu`/`mirai` | Cuantización 4/8 bits para Apple silicon |
| Qwen4-35B-A3B (original) | 35B nominales | no disponible | Apache 2.0 | múltiples | Modelo base sin cuantizar; mayor huella de memoria |
| Otras cuantizaciones del mismo base | no disponible | no disponible | Apache 2.0 | GGUF/otros | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Es una cuantización post-training: introduce pérdida de calidad respecto al modelo FP32, cuantificada solo de forma cualitativa mediante la gráfica KL; no hay métricas absolutas publicadas.
- Dependencia de un runtime propietario (`uzu`/`mirai`): no es portable a vLLM, llama.cpp u otros motores estándar, lo que limita su uso en producción fuera del ecosistema Mirai.
- Idiomas no declarados: no se puede garantizar cobertura multilingüe sin consultar la model card original.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Sesgos del modelo base no evaluados en esta versión cuantizada.
- El nombre comercial (35B-A3B) no coincide con el recuento real de safetensors (30,7B); conviene verificar el tamaño efectivo antes de dimensionar infraestructura.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del runtime `uzu` deben revisarse por separado.
- Fecha de creación del repo (2026-12-04) y ausencia de benchmarks oficiales: tratar con cautela en decisiones de producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/trymirai/Qwen4-35B-A3B-M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/README.md
- Blog de cuantización de Mirai: https://trymirai.com/blog/quantization
- Documentación de `uzu`: https://github.com/trymirai/uzu/blob/how-to/docs/how-to-run-uzu.md
