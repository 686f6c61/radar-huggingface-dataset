# wren6991/Amuse-Glummer-oQ4e

## Resumen

Amuse-Glummer-oQ4e es una cuantización mixta en formato MLX del modelo TheDrummer/Amuse-Glummer-30B-v1, que a su vez deriva de Muse Glimmer 1.5 30B (BF16). La publica el usuario wren6991 y está pensada para ejecutarse en Apple Silicon mediante la librería MLX y el runtime oMLX (v0.8.7 o superior, necesario para el soporte nativo de la arquitectura `muse_glimmer`).

El modelo resuelve el problema de desplegar un modelo multimodal de 30B parámetros (entrada de imagen y texto) en hardware con memoria unificada limitada, reduciendo el peso efectivo a 5,523 bits por parámetro mediante cuantización afín por grupos de 64 con escalas y sesgos en bfloat16. El layout de bits está fijado para ser idéntico al de mlx-community/Muse-Glimmer-1.5-30B-oQ4e, de modo que ambos checkpoints son intercambiables sin cambiar arquitectura, plantilla de chat ni longitud de contexto.

Es relevante porque permite inferencia multimodal conversacional de un modelo de 29,777B parámetros lógicos en un repositorio de 20,6 GB (19,147 GiB de almacenamiento real de tensores), manteniendo el codificador de visión en BF16 para no degradar la percepción visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia `muse_glimmer`; detalles internos de capas no disponibles |
| Parametros totales | 29,777B lógicos (según tabla de layout de cuantización) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ4e: afín 4/5/6 bits con grupo 64, escalas y sesgos bfloat16; codificador de visión y normas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (5 shards, 20,6 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención ni si emplea técnicas como atención lineal o decodificación especulativa). Se sabe que es un modelo multimodal de tipo image-text-to-text de la familia Muse Glimmer 1.5, con un codificador de percepción (vision encoder) que en esta cuantización se mantiene en precisión BF16 original.

El proceso de cuantización sí está documentado con detalle: se aplicó oQ de oMLX v0.8.7 con calibración sobre los propios pesos del checkpoint (128 × 512 muestras del corpus oQe integrado, 416 entradas de imatrix). La asignación de bits es: 70,019% de los pesos en 4 bits (10,922 GiB), 18,983% en 5 bits (3,619 GiB), 4,539% en 6 bits (1,023 GiB) y 6,459% en BF16 (3,582 GiB). Se promovieron a 5 bits `embed_tokens`, `mlp.down_proj` en 23 capas, `self_attn.o_proj` en 31 capas, `k_proj` en 17 capas y `q_proj`/`v_proj` en 13 capas cada uno (4 de los `v_proj` a 6 bits); `lm_head` queda a 6 bits. Respecto a la referencia de mlx-community, la sensibilidad por capa se midió sobre los pesos BF16 residentes en lugar de un proxy de 4 bits, y se ejecutó la pasada de refinamiento de código oQe (−11% de error de Hessian). No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`).
- Comprensión de imágenes y texto combinados, con el codificador de visión a precisión BF16.
- Razonamiento y generación de código: no disponible explícitamente en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de pensamiento (etiquetas think): no disponible.
- Compatibilidad con runtime oMLX 0.8.7+ y mlx-vlm; pruebas de carga y generación superadas según la model card.

## Casos de uso

- Asistente multimodal local en Mac con Apple Silicon: el modelo puede procesar imágenes y texto en conversaciones usando MLX y oMLX, aprovechando la memoria unificada del chip para cargar los 19,147 GiB de tensores sin GPU dedicada.
- Análisis de capturas de pantalla y documentos escaneados: al mantener el codificador de visión en BF16, es adecuado para tareas de lectura de texto en imagen donde la degradación de la percepción visual sería crítica.
- Prototipado de aplicaciones image-text-to-text en investigación: el layout idéntico al checkpoint de mlx-community permite comparar resultados entre cuantizaciones sin cambiar el código de integración.
- Despliegue en entornos con presupuesto de memoria ajustado: 5,523 bits por parámetro efectivos frente a 16 bits del BF16 original reduce el peso a menos de un tercio, permitiendo ejecutar un modelo de 30B en equipos que no soportarían la versión completa.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir el impacto de la cuantización mixta con imatrix frente al modelo BF16 en tareas de percepción visual.
- Integración en pipelines de chat con plantilla compatible: al conservar la plantilla de chat y la configuración del checkpoint de referencia, se puede sustituir directamente en aplicaciones existentes basadas en Muse Glimmer 1.5 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: 20,6 GB en 5 shards (19,147 GiB de tensores efectivos).
- VRAM/memoria unificada estimada para inferencia: no disponible de forma explícita; el peso de los tensores es 19,147 GiB, por lo que se necesita al menos esa cantidad más el overhead de contexto y activaciones.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (memoria unificada); no se indican modelos concretos de GPU NVIDIA.
- Cabe en GPU consumer: no disponible (depende de la memoria unificada del chip Apple; no se especifican modelos).
- Opciones de despliegue: MLX con oMLX 0.8.7 o superior (soporte nativo `muse_glimmer`) y mlx-vlm. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| wren6991/Amuse-Glummer-oQ4e | 29,777B lógicos (5,523 bpw efectivos) | No disponible | MLX safetensors, 20,6 GB | Apache 2.0 | Cuantización mixta oQ4e con refinamiento oQe |
| mlx-community/Muse-Glimmer-1.5-30B-oQ4e | No disponible | No disponible | MLX safetensors | No disponible | Checkpoint de referencia con layout de bits idéntico |
| TheDrummer/Amuse-Glummer-30B-v1 | No disponible | No disponible | No disponible | No disponible | Modelo base BF16 del que deriva esta cuantización |
| meta-models/Muse-Glimmer-1.5-30B | No disponible | No disponible | No disponible | No disponible | Modelo original de la familia Muse Glimmer 1.5 |

## Limitaciones y advertencias

- La cuantización a 4-6 bits introduce pérdida de precisión frente al BF16 original; la model card solo reporta una reducción del −11% en error de Hessian respecto a la referencia, sin métricas de calidad de tarea.
- La longitud de contexto no está declarada en la información disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Los idiomas soportados no están declarados; no se puede asumir cobertura multilingüe.
- Requiere oMLX 0.8.7 o superior para el soporte nativo de `muse_glimmer`; versiones anteriores pueden no cargar el modelo.
- El formato MLX limita el despliegue a entornos Apple Silicon; no hay pesos GGUF ni safetensors estándar para vLLM o llama.cpp.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas concretas es desconocido.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el checkpoint de referencia tienen licencias no declaradas en esta ficha; conviene verificarlas antes de producción.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de pesos o la VRAM necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/wren6991/Amuse-Glummer-oQ4e
- Modelo base: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Checkpoint de referencia: https://huggingface.co/mlx-community/Muse-Glimmer-1.5-30B-oQ4e
- Modelo original de la familia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
